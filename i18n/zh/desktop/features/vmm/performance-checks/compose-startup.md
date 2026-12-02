---
title: 计时多服务 Compose 启动
description: 测量重启已停止的 11 服务 Supabase Compose 堆栈并通过 HTTP 提供已知行所需的时间。
---

# 计时多服务 Compose 启动

此检查测量当您返回到一个项目并再次启动其整个本地环境时的等待时间。容器已消失,但磁盘上的数据库仍然存在。它使用 Supabase 的自托管 Compose 设置,固定到一个提交,包括 PostgreSQL 和网关在内的 11 个服务。

缓慢的准备工作在计时之前进行:下载镜像、初始化数据库、写入一个已知行,并在保留其数据的同时停止堆栈。计时部分将堆栈重新启动,并在通过网关的 HTTP 请求返回该行时结束。健康的堆栈还不够。计时器运行直到数据返回。

结果是您机器上的实际运行时间。在每次运行之前重复完整的准备工作。第二次启动同一堆栈会测量热缓存。

有关如何获取持续时间以及如何重复检查的信息,请参阅
[性能检查](/desktop/features/vmm/performance-checks/)。

## 附加先决条件

- Docker Compose v2.24.4 或更高版本。
- 已安装 `curl`。
- 约 12 GB 的可用磁盘空间用于镜像。
- localhost 上的端口 `18000` 是空闲的。该检查使用其自己的容器名称和 Compose 项目名称,因此不会影响现有的 Supabase 堆栈。停止使用这些名称或该端口的任何内容。

## 运行检查

1. 获取固定的 Compose 设置:

   ```console
   $ mkdir -p ~/perfcheck/compose-startup && cd ~/perfcheck/compose-startup

   $ rm -rf fixture && mkdir fixture
   $ git init -q fixture/repo
   $ git -C fixture/repo remote add origin https://github.com/supabase/supabase.git
   $ git -C fixture/repo fetch -q --depth=1 origin 86854671e95be31e24fa0785cded0579fe692fcb
   $ git -C fixture/repo checkout -q --detach FETCH_HEAD
   ```

2. 添加覆盖文件。它重命名容器,将网关移至端口 18000,停止一个服务发布端口,并将数据库放在命名卷上。`!override` 标记需要 Compose 2.24.4 或更高版本。

   ```console
   $ cat > fixture/repo/docker/docker-compose.perfcheck.yml <<'EOF'
   services:
     studio:
       container_name: perfcheck-supabase-studio
     kong:
       container_name: perfcheck-supabase-kong
       ports: !override
         - "127.0.0.1:18000:8000/tcp"
     auth:
       container_name: perfcheck-supabase-auth
     rest:
       container_name: perfcheck-supabase-rest
     realtime:
       container_name: perfcheck-supabase-realtime
     storage:
       container_name: perfcheck-supabase-storage
     imgproxy:
       container_name: perfcheck-supabase-imgproxy
     meta:
       container_name: perfcheck-supabase-meta
     functions:
       container_name: perfcheck-supabase-functions
     db:
       container_name: perfcheck-supabase-db
       volumes:
         - perfcheck-db-data:/var/lib/postgresql/data
     supavisor:
       container_name: perfcheck-supabase-supavisor
       ports: !override []
   volumes:
     perfcheck-db-data:
   EOF
   ```

3. 编写环境文件。这些密钥是 Supabase 发布的演示 API 密钥。它们在遥远的未来才会过期,因此结果不取决于您何时运行检查。

   ```console
   $ cd fixture/repo/docker

   $ ANON=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJyb2xlIjoiYW5vbiIsImlzcyI6InN1cGFiYXNlLWRlbW8iLCJpYXQiOjE2NDE3NjkyMDAsImV4cCI6NDEwMjQ0NDgwMH0.ls8OqwV1EwDuvR9mnGLHB6UF60bOS8KI7Eb9oPaGl9M
   $ SERVICE=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJyb2xlIjoic2VydmljZV9yb2xlIiwiaXNzIjoic3VwYWJhc2UtZGVtbyIsImlhdCI6MTY0MTc2OTIwMCwiZXhwIjo0MTAyNDQ0ODAwfQ.MoxRoj5EjPmaLLdlpy5y7JhpP5IwLMDhHodKE58usYk

   $ sed -e "s|^ANON_KEY=.*|ANON_KEY=$ANON|" \
         -e "s|^SERVICE_ROLE_KEY=.*|SERVICE_ROLE_KEY=$SERVICE|" \
         .env.example > .env
   ```

4. 为 Compose 命令定义一个辅助函数:

   ```bash
   compose() {
     docker compose --project-name perfcheck-supabase --env-file .env \
       --file docker-compose.yml --file docker-compose.perfcheck.yml "$@"
   }
   ```

5. 删除之前尝试留下的任何内容,下载镜像,并启动堆栈一次以便数据库初始化。此步骤不计时。这是最慢的步骤,第一次会下载约 12 GB。

   ```console
   $ compose down --volumes --remove-orphans
   $ compose pull
   $ compose up -d --wait --no-build
   ```

6. 将一个已知行写入数据库:

   ```console
   $ compose exec -T db psql -v ON_ERROR_STOP=1 -U postgres -d postgres \
     -c "CREATE TABLE public.perfcheck (value text PRIMARY KEY); INSERT INTO public.perfcheck (value) VALUES ('ready'); GRANT SELECT ON public.perfcheck TO service_role; NOTIFY pgrst, 'reload schema';"
   ```

7. 确认您可以通过 HTTP 读取该行。此步骤不计时。在 API 层检测到新表时,第一次尝试可能返回 404。

   ```console
   $ attempt=0
   $ until curl -fsS --connect-timeout 1 --max-time 2 \
       -H "apikey: $SERVICE" -H "Authorization: Bearer $SERVICE" \
       'http://127.0.0.1:18000/rest/v1/perfcheck?select=value' > response.json &&
       [ "$(tr -d '\r\n' < response.json)" = '[{"value":"ready"}]' ]; do
     attempt=$((attempt + 1)); [ "$attempt" -lt 30 ] ||
       { echo "PREPARATION FAILED - clean up and start this run again"; break; }
     sleep 1
   done
   ```

8. 停止堆栈并保留其数据:

   ```console
   $ compose down --remove-orphans
   ```

9. 运行计时命令。它启动每个服务并等待直到行返回。

   ```console
   $ time (
     compose up -d --wait --no-build &&
     attempt=0 &&
     until curl -fsS --connect-timeout 1 --max-time 2 \
         -H "apikey: $SERVICE" -H "Authorization: Bearer $SERVICE" \
         'http://127.0.0.1:18000/rest/v1/perfcheck?select=value' > response.json &&
         [ "$(tr -d '\r\n' < response.json)" = '[{"value":"ready"}]' ]; do
       attempt=$((attempt + 1)); [ "$attempt" -lt 30 ] || exit 1; sleep 1
     done
   )
   ```

   记录已用时间。

10. 检查运行是否有效。计时块必须完成且没有错误,并且 `response.json` 必须恰好包含:

   ```text
   [{"value":"ready"}]
   ```

11. 清理。即使运行失败也要这样做。运行中的堆栈会影响后续的每次测量。

    ```console
    $ compose down --volumes --remove-orphans
    $ cd ../../..
    $ rm -rf fixture
    ```

    在 Linux 上,数据库将 root 拥有的文件写入 `fixture/repo/docker/volumes`。如果 `rm -rf` 无法删除它们,请先更改它们的权限。在容器消失后,从 `fixture/repo/docker` 运行此命令:

    ```console
    $ docker run --rm --user 0:0 --entrypoint sh \
      --volume "$PWD/volumes:/cleanup" supabase/postgres:17.6.1.136 \
      -c 'chmod -R a+rwX /cleanup'
    ```

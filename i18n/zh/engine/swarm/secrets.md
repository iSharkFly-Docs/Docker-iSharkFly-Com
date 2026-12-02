---
title: 使用 Docker secrets 管理敏感数据
description: 如何使用 Docker 服务安全地存储、检索和使用敏感数据
---

# 使用 Docker secrets 管理敏感数据

## 关于 secrets

就 Docker Swarm 服务而言，_secret_ 是一个数据块，例如密码、SSH 私钥、SSL 证书或其他不应通过网络传输或未加密存储在 Dockerfile 或应用程序源代码中的数据。你可以使用 Docker _secrets_ 集中管理这些数据，并安全地将其仅传输给需要访问它的容器。Secrets 在传输过程中和 Docker swarm 中静态时都是加密的。给定的 secret 仅对被授予明确访问权限的服务可访问，并且仅在这些服务任务运行时可访问。

你可以使用 secrets 来管理容器在运行时需要但你不想存储在镜像或源代码控制中的任何敏感数据，例如：

- 用户名和密码
- TLS 证书和密钥
- SSH 密钥
- 其他重要数据，例如数据库名称或内部服务器
- 通用字符串或二进制内容（最大 500 kb）

> [!NOTE]
>
> Docker secrets 仅对 swarm 服务可用，对独立容器不可用。要使用此功能，请考虑将你的容器调整为作为服务运行。有状态容器通常可以在不更改容器代码的情况下以规模 1 运行。

使用 secrets 的另一个用例是在容器和一组凭据之间提供一层抽象。考虑这样一个场景，你的应用程序有单独的开发、测试和生产环境。这些环境中的每一个都可以有不同的凭据，存储在开发、测试和生产 swarm 中，使用相同的 secret 名称。你的容器只需要知道 secret 的名称即可在所有三个环境中运行。

你还可以使用 secrets 来管理非敏感数据，例如配置文件。但是，Docker 支持使用 [configs](/engine/swarm/configs) 来存储非敏感数据。Configs 直接挂载到容器的文件系统中，而不使用 RAM 磁盘。

### Windows 支持

Docker 包括对 Windows 容器上 secrets 的支持。在实现上存在差异的地方，会在下面的示例中指出。请记住以下显著差异：

- Microsoft Windows 没有用于管理 RAM 磁盘的内置驱动程序，因此在运行的 Windows 容器中，secrets 以明文形式持久化到容器的根磁盘。但是，当容器停止时，secrets 会被明确删除。此外，Windows 不支持使用 `docker commit` 或类似命令将正在运行的容器持久化为镜像。

- 在 Windows 上，我们建议在主机机器上包含 Docker 根目录的卷上启用 [BitLocker](https://technet.microsoft.com/en-us/library/cc732774(v=ws.11).aspx)，以确保正在运行的容器的 secrets 在静态时是加密的。

- 具有自定义目标的 Secret 文件不直接绑定挂载到 Windows 容器中，因为 Windows 不支持非目录文件绑定挂载。相反，容器的 secrets 都挂载在容器内的 `C:\ProgramData\Docker\internal\secrets`（这是一个实现细节，应用程序不应依赖）中。符号链接用于从那里指向容器内 secret 的所需目标。默认目标是 `C:\ProgramData\Docker\secrets`。

- 创建使用 Windows 容器的服务时，不支持为 secrets 指定 UID、GID 和模式的选项。Secrets 目前仅对容器内具有 `system` 访问权限的管理员和用户可访问。

## Docker 如何管理 secrets

当你向 swarm 添加 secret 时，Docker 通过互相 TLS 连接将 secret 发送到 swarm 管理器。Secret 存储在 Raft 日志中，该日志是加密的。整个 Raft 日志在其他管理器之间复制，确保 secrets 与 swarm 管理数据的其余部分具有相同的高可用性保证。

当你授予新创建或正在运行的服务访问 secret 的权限时，解密的 secret 会挂载到容器的内存文件系统中。挂载点在容器内的位置默认为 Linux 容器中的 `/run/secrets/<secret_name>`，或 Windows 容器中的 `C:\ProgramData\Docker\secrets`。你还可以指定自定义位置。

你可以随时更新服务以授予它访问额外 secrets 的权限或撤销其对给定 secret 的访问权限。

节点只有在节点是 swarm 管理器或正在运行已被授予访问 secret 的服务任务时才能访问（加密的）secrets。当容器任务停止运行时，与其共享的解密 secrets 会从该容器的内存文件系统中卸载，并从节点的内存中刷新。

如果节点在运行具有访问 secret 的任务容器时失去与 swarm 的连接，任务容器仍然可以访问其 secrets，但在节点重新连接到 swarm 之前无法接收更新。

你可以随时添加或检查单个 secret，或列出所有 secrets。你无法删除正在运行的服务正在使用的 secret。有关在不中断正在运行的服务的情况下删除 secret 的方法，请参阅[轮换 secret](/engine/swarm/secrets#example-rotate-a-secret)。

为了更轻松地更新或回滚 secrets，请考虑在 secret 名称中添加版本号或日期。这通过能够控制给定容器内 secret 的挂载点而变得更容易。

## 阅读有关 `docker secret` 命令的更多信息

使用这些链接阅读有关特定命令的信息，或继续阅读[关于在服务中使用 secrets 的示例](/engine/swarm/secrets#simple-example-get-started-with-secrets)。

- [`docker secret create`](/reference/cli/docker/secret/create)
- [`docker secret inspect`](/reference/cli/docker/secret/inspect)
- [`docker secret ls`](/reference/cli/docker/secret/ls)
- [`docker secret rm`](/reference/cli/docker/secret/rm)
- 用于 `docker service create` 的 [`--secret`](/reference/cli/docker/service/create#secret) 标志
- 用于 `docker service update` 的 [`--secret-add` 和 `--secret-rm`](/reference/cli/docker/service/update#secret-add) 标志

## 在 Compose 文件中定义和使用 secrets

在 Compose 文件中使用 secrets 以及 Docker Swarm 就像使用 `docker secret create` 定义 secret 一样简单。

```console
$ printf "my-secret" | docker secret create some_secret -
```

在 `compose.yml` 文件中，你可以在顶级 `secrets` 属性中将 secret 声明为 `external`。

```yaml
services:
    api:
        image: my-web-app
        environment:
            MY_ENV: /run/secrets/some_secret
        secrets:
            - some_secret

secrets:
    some_secret:
        external: true
```

`docker compose` 和 `docker stack` 命令都支持在 Compose 文件中定义 secrets。有关详细信息，请参阅 [Compose 文件参考](/reference/compose-file/secrets)。

## 示例

本节包括三个循序渐进的示例，说明如何使用 Docker secrets。这些示例中使用的镜像已更新，以便更容易使用 Docker secrets。要了解如何以类似方式修改你自己的镜像，请参阅[在你的镜像中构建对 Docker Secrets 的支持](#build-support-for-docker-secrets-into-your-images)。

> [!NOTE]
>
> 为了简单起见，这些示例使用单引擎 swarm 和未缩放的服务。这些示例使用 Linux 容器，但 Windows 容器也支持 secrets。请参阅 [Windows 支持](#windows-support)。

### 简单示例：开始使用 secrets

这个简单的示例展示了 secrets 如何在几个命令中工作。有关真实世界的示例，请继续阅读[中级示例：在 Nginx 服务中使用 secrets](#intermediate-example-use-secrets-with-a-nginx-service)。

1.  向 Docker 添加一个 secret。`docker secret create` 命令读取标准输入，因为最后一个参数（表示要从中读取 secret 的文件）设置为 `-`。

    ```console
    $ printf "This is a secret" | docker secret create my_secret_data -
    ```

2.  创建一个 `redis` 服务并授予它访问 secret 的权限。默认情况下，容器可以在 `/run/secrets/<secret_name>` 访问 secret，但你可以使用 `target` 选项自定义容器上的文件名。

    ```console
    $ docker service  create --name redis --secret my_secret_data redis:alpine
    ```

3.  使用 `docker service ps` 验证任务正在运行而没有问题。如果一切正常，输出看起来类似于：

    ```console
    $ docker service ps redis

    ID            NAME     IMAGE         NODE              DESIRED STATE  CURRENT STATE          ERROR  PORTS
    bkna6bpn8r1a  redis.1  redis:alpine  ip-172-31-46-109  Running        Running 8 seconds ago  
    ```

    如果有错误，并且任务失败并重复重启，你会看到类似这样的内容：

    ```console
    $ docker service ps redis

    NAME                      IMAGE         NODE  DESIRED STATE  CURRENT STATE          ERROR                      PORTS
    redis.1.siftice35gla      redis:alpine  moby  Running        Running 4 seconds ago                             
     \_ redis.1.whum5b7gu13e  redis:alpine  moby  Shutdown       Failed 20 seconds ago      "task: non-zero exit (1)"  
     \_ redis.1.2s6yorvd9zow  redis:alpine  moby  Shutdown       Failed 56 seconds ago      "task: non-zero exit (1)"  
     \_ redis.1.ulfzrcyaf6pg  redis:alpine  moby  Shutdown       Failed about a minute ago  "task: non-zero exit (1)"  
     \_ redis.1.wrny5v4xyps6  redis:alpine  moby  Shutdown       Failed 2 minutes ago       "task: non-zero exit (1)"
    ```

4.  使用 `docker ps` 获取 `redis` 服务任务容器的 ID，以便你可以使用 `docker container exec` 连接到容器并读取 secret 数据文件的内容，该文件默认对所有人可读，并且与 secret 的名称相同。下面的第一个命令说明了如何查找容器 ID，第二个和第三个命令使用 shell 完成自动执行此操作。

    ```console
    $ docker ps --filter name=redis -q

    5cb1c2348a59

    $ docker container exec $(docker ps --filter name=redis -q) ls -l /run/secrets

    total 4
    -r--r--r--    1 root     root            17 Dec 13 22:48 my_secret_data

    $ docker container exec $(docker ps --filter name=redis -q) cat /run/secrets/my_secret_data

    This is a secret
    ```

5.  验证如果你提交容器，secret 不可用。

    ```console
    $ docker commit $(docker ps --filter name=redis -q) committed_redis

    $ docker run --rm -it committed_redis cat /run/secrets/my_secret_data

    cat: can't open '/run/secrets/my_secret_data': No such file or directory
    ```

6.  尝试删除 secret。删除失败，因为 `redis` 服务正在运行并有权访问 secret。

    ```console
    $ docker secret ls

    ID                          NAME                CREATED             UPDATED
    wwwrxza8sxy025bas86593fqs   my_secret_data      4 hours ago         4 hours ago


    $ docker secret rm my_secret_data

    Error response from daemon: rpc error: code = 3 desc = secret
    'my_secret_data' is in use by the following service: redis
    ```

7.  通过更新服务从正在运行的 `redis` 服务中删除对 secret 的访问权限。

    ```console
    $ docker service update --secret-rm my_secret_data redis
    ```

8.  再次重复步骤 3 和 4，验证服务不再可以访问 secret。容器 ID 不同，因为 `service update` 命令重新部署了服务。

    ```console
    $ docker container exec -it $(docker ps --filter name=redis -q) cat /run/secrets/my_secret_data

    cat: can't open '/run/secrets/my_secret_data': No such file or directory
    ```

9.  停止并删除服务，并从 Docker 中删除 secret。

    ```console
    $ docker service rm redis

    $ docker secret rm my_secret_data
    ```

### 简单示例：在 Windows 服务中使用 secrets

这是一个非常简单的示例，展示了如何在 Docker for Windows 上运行 Windows 容器的 Microsoft IIS 服务中使用 secrets。这是一个简单的示例，将网页存储在 secret 中。

此示例假设你已安装 PowerShell。

1.  将以下内容保存到新文件 `index.html`。

    ```html
    <html lang="en">
      <head><title>Hello Docker</title></head>
      <body>
        <p>Hello Docker! You have deployed an HTML page.</p>
      </body>
    </html>
    ```

2.  如果你还没有这样做，请初始化或加入 swarm。

    ```console
    > docker swarm init
    ```

3.  将 `index.html` 文件保存为名为 `homepage` 的 swarm secret。

    ```console
    > docker secret create homepage index.html
    ```

4.  创建一个 IIS 服务并授予它访问 `homepage` secret 的权限。

    ```console
    > docker service create `
        --name my-iis `
        --publish published=8000,target=8000 `
        --secret src=homepage,target="\inetpub\wwwroot\index.html" `
        microsoft/iis:nanoserver
    ```

    > [!NOTE]
    >
    > 从技术上讲，在此示例中使用 secrets 没有理由；[configs](/engine/swarm/configs) 更适合。此示例仅用于说明。

5.  在 `http://localhost:8000/` 访问 IIS 服务。它应该提供第一步中的 HTML 内容。

6.  删除服务和 secret。

    ```console
    > docker service rm my-iis
    > docker secret rm homepage
    > docker image remove secret-test
    ```

### 中级示例：在 Nginx 服务中使用 secrets

此示例分为两部分。[第一部分](#generate-the-site-certificate)全部关于生成站点证书，并不直接涉及 Docker secrets，但它为[第二部分](#configure-the-nginx-container)做好准备，在第二部分中，你将站点证书和 Nginx 配置存储并使用为 secrets。

#### 生成站点证书

为你的站点生成根 CA 和 TLS 证书及密钥。对于生产站点，你可能想使用诸如 `Let's Encrypt` 之类的服务来生成 TLS 证书和密钥，但本示例使用命令行工具。这一步有点复杂，但只是一个设置步骤，以便你有东西存储为 Docker secret。如果你想跳过这些子步骤，可以[使用 Let's Encrypt](https://letsencrypt.org/getting-started/) 生成站点密钥和证书，将文件命名为 `site.key` 和 `site.crt`，然后跳到[配置 Nginx 容器](#configure-the-nginx-container)。

1.  生成根密钥。

    ```console
    $ openssl genrsa -out "root-ca.key" 4096
    ```

2.  使用根密钥生成 CSR。

    ```console
    $ openssl req \
              -new -key "root-ca.key" \
              -out "root-ca.csr" -sha256 \
              -subj '/C=US/ST=CA/L=San Francisco/O=Docker/CN=Swarm Secret Example CA'
    ```

3.  配置根 CA。编辑一个名为 `root-ca.cnf` 的新文件，并将以下内容粘贴到其中。这将根 CA 限制为仅签署叶证书而不是中间 CA。

    ```ini
    [root_ca]
    basicConstraints = critical,CA:TRUE,pathlen:1
    keyUsage = critical, nonRepudiation, cRLSign, keyCertSign
    subjectKeyIdentifier=hash
    ```

4.  签署证书。

    ```console
    $ openssl x509 -req  -days 3650  -in "root-ca.csr" \
                   -signkey "root-ca.key" -sha256 -out "root-ca.crt" \
                   -extfile "root-ca.cnf" -extensions \
                   root_ca
    ```

5.  生成站点密钥。

    ```console
    $ openssl genrsa -out "site.key" 4096
    ```

6.  生成站点证书并使用站点密钥签署它。

    ```console
    $ openssl req -new -key "site.key" -out "site.csr" -sha256 \
              -subj '/C=US/ST=CA/L=San Francisco/O=Docker/CN=localhost'
    ```

7.  配置站点证书。编辑一个名为 `site.cnf` 的新文件，并将以下内容粘贴到其中。这将站点证书限制为仅用于验证服务器，不能用于签署证书。

    ```ini
    [server]
    authorityKeyIdentifier=keyid,issuer
    basicConstraints = critical,CA:FALSE
    extendedKeyUsage=serverAuth
    keyUsage = critical, digitalSignature, keyEncipherment
    subjectAltName = DNS:localhost, IP:127.0.0.1
    subjectKeyIdentifier=hash
    ```

8.  签署站点证书。

    ```console
    $ openssl x509 -req -days 750 -in "site.csr" -sha256 \
        -CA "root-ca.crt" -CAkey "root-ca.key"  -CAcreateserial \
        -out "site.crt" -extfile "site.cnf" -extensions server
    ```

9.  Nginx 服务不需要 `site.csr` 和 `site.cnf` 文件，但如果你想生成新的站点证书，则需要它们。保护 `root-ca.key` 文件。

#### 配置 Nginx 容器

1.  生成一个非常基本的 Nginx 配置，通过 HTTPS 提供静态文件。TLS 证书和密钥存储为 Docker secrets，以便它们可以轻松轮换。

    在当前目录中，创建一个名为 `site.conf` 的新文件，内容如下：

    ```nginx
    server {
        listen                443 ssl;
        server_name           localhost;
        ssl_certificate       /run/secrets/site.crt;
        ssl_certificate_key   /run/secrets/site.key;

        location / {
            root   /usr/share/nginx/html;
            index  index.html index.htm;
        }
    }
    ```

2.  创建三个 secrets，分别代表密钥、证书和 `site.conf`。你可以将任何文件存储为 secret，只要它小于 500 KB。这允许你将密钥、证书和配置与使用它们的服务解耦。在这些命令中的每一个中，最后一个参数表示要从主机机器文件系统上读取 secret 的文件路径。在这些示例中，secret 名称和文件名相同。

    ```console
    $ docker secret create site.key site.key

    $ docker secret create site.crt site.crt

    $ docker secret create site.conf site.conf
    ```

    ```console
    $ docker secret ls

    ID                          NAME                  CREATED             UPDATED
    2hvoi9mnnaof7olr3z5g3g7fp   site.key       58 seconds ago      58 seconds ago
    aya1dh363719pkiuoldpter4b   site.crt       24 seconds ago      24 seconds ago
    zoa5df26f7vpcoz42qf2csth8   site.conf      11 seconds ago      11 seconds ago
    ```

3.  创建一个运行 Nginx 并可以访问这三个 secrets 的服务。`docker service create` 命令的最后一部分从 `site.conf` secret 的位置创建一个符号链接到 `/etc/nginx.conf.d/`，Nginx 在那里查找额外的配置文件。这一步在 Nginx 实际启动之前发生，因此如果你更改 Nginx 配置，则不需要重新构建镜像。

    > [!NOTE]
    >
    > 通常你会创建一个 Dockerfile，将 `site.conf` 复制到位，构建镜像，并使用自定义镜像运行容器。此示例不需要自定义镜像。它将 `site.conf` 放置到位并在一个步骤中运行容器。

    Secrets 默认位于容器中的 `/run/secrets/` 目录中，这可能需要在容器中采取额外的步骤才能使 secret 在不同的路径中可用。下面的示例创建一个到 `site.conf` 文件真实位置的符号链接，以便 Nginx 可以读取它：

    ```console
    $ docker service create \
         --name nginx \
         --secret site.key \
         --secret site.crt \
         --secret site.conf \
         --publish published=3000,target=443 \
         nginx:latest \
         sh -c "ln -s /run/secrets/site.conf /etc/nginx/conf.d/site.conf && exec nginx -g 'daemon off;'"
    ```

    你可以使用 `target` 选项指定自定义位置，而不是创建符号链接。下面的示例说明了如何将 `site.conf` secret 在容器内的 `/etc/nginx/conf.d/site.conf` 处可用，而不使用符号链接：

    ```console
    $ docker service create \
         --name nginx \
         --secret site.key \
         --secret site.crt \
         --secret source=site.conf,target=/etc/nginx/conf.d/site.conf \
         --publish published=3000,target=443 \
         nginx:latest \
         sh -c "exec nginx -g 'daemon off;'"
    ```

    `site.key` 和 `site.crt` secrets 使用简写语法，没有设置自定义 `target` 位置。简短语法将 secrets 挂载在 `/run/secrets/`中，使用与 secret 相同的名称。在运行的容器中，现在存在以下三个文件：

    - `/run/secrets/site.key`
    - `/run/secrets/site.crt`
    - `/etc/nginx/conf.d/site.conf`

4.  验证 Nginx 服务正在运行。

    ```console
    $ docker service ls

    ID            NAME   MODE        REPLICAS  IMAGE
    zeskcec62q24  nginx  replicated  1/1       nginx:latest

    $ docker service ps nginx

    NAME                  IMAGE         NODE  DESIRED STATE  CURRENT STATE          ERROR  PORTS
    nginx.1.9ls3yo9ugcls  nginx:latest  moby  Running        Running 3 minutes ago
    ```

5.  验证服务是否可操作：你可以访问 Nginx 服务器，并且正在使用正确的 TLS 证书。

    ```console
    $ curl --cacert root-ca.crt https://localhost:3000

    <!DOCTYPE html>
    <html>
    <head>
    <title>Welcome to nginx!</title>
    <style>
        body {
            width: 35em;
            margin: 0 auto;
            font-family: Tahoma, Verdana, Arial, sans-serif;
        }
    </style>
    </head>
    <body>
    <h1>Welcome to nginx!</h1>
    <p>If you see this page, the nginx web server is successfully installed and
    working. Further configuration is required.</p>

    <p>For online documentation and support. refer to
    <a href="https://nginx.org">nginx.org</a>.<br/>
    Commercial support is available at
    <a href="https://www.nginx.com">nginx.com</a>.</p>

    <p><em>Thank you for using nginx.</em></p>
    </body>
    </html>
    ```

    ```console
    $ openssl s_client -connect localhost:3000 -CAfile root-ca.crt

    CONNECTED(00000003)
    depth=1 /C=US/ST=CA/L=San Francisco/O=Docker/CN=Swarm Secret Example CA
    verify return:1
    depth=0 /C=US/ST=CA/L=San Francisco/O=Docker/CN=localhost
    verify return:1
    ---
    Certificate chain
     0 s:/C=US/ST=CA/L=San Francisco/O=Docker/CN=localhost
       i:/C=US/ST=CA/L=San Francisco/O=Docker/CN=Swarm Secret Example CA
    ---
    Server certificate
    -----BEGIN CERTIFICATE-----
    …
    -----END CERTIFICATE-----
    subject=/C=US/ST=CA/L=San Francisco/O=Docker/CN=localhost
    issuer=/C=US/ST=CA/L=San Francisco/O=Docker/CN=Swarm Secret Example CA
    ---
    No client certificate CA names sent
    ---
    SSL handshake has read 1663 bytes and written 712 bytes
    ---
    New, TLSv1/SSLv3, Cipher is AES256-SHA
    Server public key is 4096 bit
    Secure Renegotiation IS supported
    Compression: NONE
    Expansion: NONE
    SSL-Session:
        Protocol  : TLSv1
        Cipher    : AES256-SHA
        Session-ID: A1A8BF35549C5715648A12FD7B7E3D861539316B03440187D9DA6C2E48822853
        Session-ID-ctx:
        Master-Key: F39D1B12274BA16D3A906F390A61438221E381952E9E1E05D3DD784F0135FB81353DA38C6D5C021CB926E844DFC49FC4
        Key-Arg   : None
        Start Time: 1481685096
        Timeout   : 300 (sec)
        Verify return code: 0 (ok)
    ```

6.  要在运行此示例后进行清理，请删除 `nginx` 服务和存储的 secrets。

    ```console
    $ docker service rm nginx

    $ docker secret rm site.crt site.key site.conf
    ```

### 高级示例：在 WordPress 服务中使用 secrets

在此示例中，你创建一个具有自定义 root 密码的单节点 MySQL 服务，将凭据添加为 secrets，并创建一个使用这些凭据连接到 MySQL 的单节点 WordPress 服务。[下一个示例](#example-rotate-a-secret)基于此构建，并向你展示如何轮换 MySQL 密码并更新服务，以便 WordPress 服务仍然可以连接到 MySQL。

此示例说明了一些使用 Docker secrets 的技术，以避免将敏感凭据保存在镜像中或直接在命令行上传递它们。

> [!NOTE]
>
> 为简单起见，此示例使用单引擎 swarm，并使用单节点 MySQL 服务，因为单个 MySQL 服务器实例不能仅通过使用复制服务来扩展，并且设置 MySQL 集群超出了此示例的范围。
>
> 此外，更改 MySQL root 密码并不像在磁盘上更改文件那么简单。你必须使用查询或 `mysqladmin` 命令来更改 MySQL 中的密码。

1.  为 MySQL 生成一个随机字母数字密码，并使用 `docker secret create` 命令将其存储为名为 `mysql_password` 的 Docker secret。要使密码更短或更长，请调整 `openssl` 命令的最后一个参数。这只是创建一个相对随机密码的一种方法。如果你选择，可以使用另一个命令生成密码。

    > [!NOTE]
    >
    > 创建 secret 后，你无法更新它。你只能删除并重新创建它，并且你无法删除服务正在使用的 secret。但是，你可以使用 `docker service update` 授予或撤销正在运行的服务对 secrets 的访问权限。如果你需要更新 secret 的能力，请考虑在 secret 名称中添加版本组件，以便你以后可以添加新版本，更新服务以使用它，然后删除旧版本。

    最后一个参数设置为 `-`，表示从标准输入读取输入。

    ```console
    $ openssl rand -base64 20 | docker secret create mysql_password -

    l1vinzevzhj4goakjap5ya409
    ```

    返回的值不是密码，而是 secret 的 ID。在本教程的其余部分中，省略了 ID 输出。

    为 MySQL `root` 用户生成第二个 secret。此 secret 不与稍后创建的 WordPress 服务共享。它只是用于引导 `mysql` 服务。

    ```console
    $ openssl rand -base64 20 | docker secret create mysql_root_password -
    ```

    使用 `docker secret ls` 列出 Docker 管理的 secrets：

    ```console
    $ docker secret ls

    ID                          NAME                  CREATED             UPDATED
    l1vinzevzhj4goakjap5ya409   mysql_password        41 seconds ago      41 seconds ago
    yvsczlx9votfw3l0nz5rlidig   mysql_root_password   12 seconds ago      12 seconds ago
    ```

    secrets 存储在 swarm 的加密 Raft 日志中。

2.  创建一个用户定义的覆盖网络，用于 MySQL 和 WordPress 服务之间的通信。无需将 MySQL 服务暴露给任何外部主机或容器。

    ```console
    $ docker network create -d overlay mysql_private
    ```

3.  创建 MySQL 服务。MySQL 服务具有以下特征：

    - 因为规模设置为 `1`，所以只运行一个 MySQL 任务。负载均衡 MySQL 留给读者作为练习，并且不仅仅涉及扩展服务。
    - 只能被 `mysql_private` 网络上的其他容器访问。
    - 使用卷 `mydata` 存储 MySQL 数据，以便它在 `mysql` 服务重启时持久存在。
    - secrets 分别挂载在 `tmpfs` 文件系统中的 `/run/secrets/mysql_password` 和 `/run/secrets/mysql_root_password`。它们永远不会作为环境变量暴露，如果运行 `docker commit` 命令，也不能提交到镜像。`mysql_password` secret 是非特权 WordPress 容器用来连接到 MySQL 的 secret。
    - 设置环境变量 `MYSQL_PASSWORD_FILE` 和 `MYSQL_ROOT_PASSWORD_FILE` 指向文件 `/run/secrets/mysql_password` 和 `/run/secrets/mysql_root_password`。`mysql` 镜像在第一次初始化系统数据库时从这些文件中读取密码字符串。之后，密码存储在 MySQL 系统数据库本身中。
    - 设置环境变量 `MYSQL_USER` 和 `MYSQL_DATABASE`。当容器启动时，会创建一个名为 `wordpress` 的新数据库，`wordpress` 用户仅对此数据库拥有完全权限。此用户无法创建或删除数据库或更改 MySQL 配置。

      ```console
      $ docker service create \
           --name mysql \
           --replicas 1 \
           --network mysql_private \
           --mount type=volume,source=mydata,destination=/var/lib/mysql \
           --secret source=mysql_root_password,target=mysql_root_password \
           --secret source=mysql_password,target=mysql_password \
           -e MYSQL_ROOT_PASSWORD_FILE="/run/secrets/mysql_root_password" \
           -e MYSQL_PASSWORD_FILE="/run/secrets/mysql_password" \
           -e MYSQL_USER="wordpress" \
           -e MYSQL_DATABASE="wordpress" \
           mysql:latest
      ```

4.  使用 `docker service ls` 命令验证 `mysql` 容器是否正在运行。

    ```console
    $ docker service ls

    ID            NAME   MODE        REPLICAS  IMAGE
    wvnh0siktqr3  mysql  replicated  1/1       mysql:latest
    ```

5.  现在 MySQL 已设置好，创建一个连接到 MySQL 服务的 WordPress 服务。WordPress 服务具有以下特征：

    - 因为规模设置为 `1`，所以只运行一个 WordPress 任务。由于在容器文件系统上存储 WordPress 会话数据的限制，负载均衡 WordPress 留给读者作为练习。
    - 在主机机器的端口 30000 上暴露 WordPress，以便你可以从外部主机访问它。如果主机机器的端口 80 上没有运行 Web 服务器，你可以暴露端口 80。
    - 连接到 `mysql_private` 网络，以便它可以与 `mysql` 容器通信，并且还将端口 80 发布到所有 swarm 节点上的端口 30000。
    - 可以访问 `mysql_password` secret，但在容器内指定了不同的目标文件名。WordPress 容器使用挂载点 `/run/secrets/wp_db_password`。
    - 将环境变量 `WORDPRESS_DB_PASSWORD_FILE` 设置为 secret 挂载的文件路径。WordPress 服务从该文件读取 MySQL 密码字符串并将其添加到 `wp-config.php` 配置文件中。
    - 使用用户名 `wordpress` 和 `/run/secrets/wp_db_password` 中的密码连接到 MySQL 容器，并创建 `wordpress` 数据库（如果它尚不存在）。
    - 将其数据（例如主题和插件）存储在名为 `wpdata` 的卷中，以便这些文件在服务重启时持久存在。

    ```console
    $ docker service create \
         --name wordpress \
         --replicas 1 \
         --network mysql_private \
         --publish published=30000,target=80 \
         --mount type=volume,source=wpdata,destination=/var/www/html \
         --secret source=mysql_password,target=wp_db_password \
         -e WORDPRESS_DB_USER="wordpress" \
         -e WORDPRESS_DB_PASSWORD_FILE="/run/secrets/wp_db_password" \
         -e WORDPRESS_DB_HOST="mysql:3306" \
         -e WORDPRESS_DB_NAME="wordpress" \
         wordpress:latest
    ```

6.  使用 `docker service ls` 和 `docker service ps` 命令验证服务正在运行。

    ```console
    $ docker service ls

    ID            NAME       MODE        REPLICAS  IMAGE
    wvnh0siktqr3  mysql      replicated  1/1       mysql:latest
    nzt5xzae4n62  wordpress  replicated  1/1       wordpress:latest
    ```

    ```console
    $ docker service ps wordpress

    ID            NAME         IMAGE             NODE  DESIRED STATE  CURRENT STATE           ERROR  PORTS
    aukx6hgs9gwc  wordpress.1  wordpress:latest  moby  Running        Running 52 seconds ago   
    ```

    此时，你实际上可以撤销 WordPress 服务对 `mysql_password` secret 的访问权限，因为 WordPress 已将 secret 复制到其配置文件 `wp-config.php`。现在不要这样做，因为我们稍后将使用它来促进轮换 MySQL 密码。

7.  从任何 swarm 节点访问 `http://localhost:30000/`，并使用基于 Web 的向导设置 WordPress。所有这些设置都存储在 MySQL `wordpress` 数据库中。WordPress 自动为你的 WordPress 用户生成一个密码，这与 WordPress 用于访问 MySQL 的密码完全不同。请安全地存储此密码，例如在密码管理器中。在[轮换 secret](#example-rotate-a-secret) 后，你需要它来登录 WordPress。

    继续写一两篇博客文章并安装 WordPress 插件或主题，以验证 WordPress 完全可操作，并且其状态在服务重启时保存。

8.  如果你打算继续下一个示例（演示如何轮换 MySQL root 密码），请不要清理任何服务或 secrets。

### 示例：轮换 secret

此示例基于前一个示例。在这种情况下，你创建一个具有新 MySQL 密码的新 secret，更新 `mysql` 和 `wordpress` 服务以使用它，然后删除旧 secret。

> [!NOTE]
>
> 更改 MySQL 数据库上的密码涉及运行额外的查询或命令，而不仅仅是更改单个环境变量或文件，因为镜像仅在数据库尚不存在时设置 MySQL 密码，并且 MySQL 默认将密码存储在 MySQL 数据库中。轮换密码或其他 secrets 可能涉及 Docker 之外的其他步骤。

1.  创建新密码并将其存储为名为 `mysql_password_v2` 的 secret。

    ```console
    $ openssl rand -base64 20 | docker secret create mysql_password_v2 -
    ```

2.  更新 MySQL 服务以授予它访问新旧 secrets 的权限。请记住，你无法更新或重命名 secret，但你可以撤销 secret 并使用新的目标文件名授予对它的访问权限。

    ```console
    $ docker service update \
         --secret-rm mysql_password mysql

    $ docker service update \
         --secret-add source=mysql_password,target=old_mysql_password \
         --secret-add source=mysql_password_v2,target=mysql_password \
         mysql
    ```

    更新服务会导致它重启，当 MySQL 服务第二次重启时，它可以访问 `/run/secrets/old_mysql_password` 下的旧 secret 和 `/run/secrets/mysql_password` 下的新 secret。

    即使 MySQL 服务现在可以访问新旧 secrets，WordPress 用户的 MySQL 密码尚未更改。

    > [!NOTE]
    >
    > 此示例不轮换 MySQL `root` 密码。

3.  现在，使用 `mysqladmin` CLI 更改 `wordpress` 用户的 MySQL 密码。此命令从 `/run/secrets` 中的文件读取旧密码和新密码，但不会在命令行上暴露它们或将它们保存在 shell 历史记录中。

    快速完成此操作并继续下一步，因为 WordPress 失去了连接到 MySQL 的能力。

    首先，找到 `mysql` 容器任务的 ID。

    ```console
    $ docker ps --filter name=mysql -q

    c7705cf6176f
    ```

    在下面的命令中替换 ID，或使用第二个变体，它使用 shell 扩展在一步中完成所有操作。

    ```console
    $ docker container exec <CONTAINER_ID> \
        bash -c 'mysqladmin --user=wordpress --password="$(< /run/secrets/old_mysql_password)" password "$(< /run/secrets/mysql_password)"'
    ```

    或者：

    ```console
    $ docker container exec $(docker ps --filter name=mysql -q) \
        bash -c 'mysqladmin --user=wordpress --password="$(< /run/secrets/old_mysql_password)" password "$(< /run/secrets/mysql_password)"'
    ```

4.  更新 `wordpress` 服务以使用新密码，将目标路径保持在 `/run/secrets/wp_db_password`。这会触发 WordPress 服务的滚动重启，并使用新 secret。

    ```console
    $ docker service update \
         --secret-rm mysql_password \
         --secret-add source=mysql_password_v2,target=wp_db_password \
         wordpress    
    ```

5.  通过在任何 swarm 节点上再次浏览到 http://localhost:30000/ 来验证 WordPress 是否正常工作。使用你在前一个任务中运行 WordPress 向导时的 WordPress 用户名和密码。

    验证你写的博客文章仍然存在，如果你更改了任何配置值，请验证它们仍然更改。

6.  从 MySQL 服务撤销对旧 secret 的访问权限，并从 Docker 中删除旧 secret。

    ```console
    $ docker service update \
         --secret-rm mysql_password \
         mysql

    $ docker secret rm mysql_password
    ```


7.  运行以下命令删除 WordPress 服务、MySQL 容器、`mydata` 和 `wpdata` 卷以及 Docker secrets：

    ```console
    $ docker service rm wordpress mysql

    $ docker volume rm mydata wpdata

    $ docker secret rm mysql_password_v2 mysql_root_password
    ```

## 在你的镜像中构建对 Docker Secrets 的支持

如果你开发的容器可以作为服务部署并且需要敏感数据（例如凭据）作为环境变量，请考虑调整你的镜像以利用 Docker secrets。一种方法是确保你在创建容器时传递给镜像的每个参数也可以从文件中读取。

[Docker 库](https://github.com/docker-library/)中的许多 Docker 官方镜像，例如上述示例中使用的 [wordpress](https://github.com/docker-library/wordpress/) 镜像，已以这种方式更新。

当你启动 WordPress 容器时，你通过将它们设置为环境变量来提供它所需的参数。WordPress 镜像已更新，以便包含 WordPress 重要数据的环境变量（例如 `WORDPRESS_DB_PASSWORD`）也具有可以从文件（`WORDPRESS_DB_PASSWORD_FILE`）读取其值的变体。这种策略确保保持向后兼容性，同时允许你的容器从 Docker 管理的 secret 中读取信息，而不是直接传递。

> [!NOTE]
>
> Docker secrets 不直接设置环境变量。这是一个有意识的决定，因为环境变量可能会无意中在容器之间泄漏（例如，如果你使用 `--link`）。

## 在 Compose 中使用 Secrets

```yaml

services:
   db:
     image: mysql:latest
     volumes:
       - db_data:/var/lib/mysql
     environment:
       MYSQL_ROOT_PASSWORD_FILE: /run/secrets/db_root_password
       MYSQL_DATABASE: wordpress
       MYSQL_USER: wordpress
       MYSQL_PASSWORD_FILE: /run/secrets/db_password
     secrets:
       - db_root_password
       - db_password

   wordpress:
     depends_on:
       - db
     image: wordpress:latest
     ports:
       - "8000:80"
     environment:
       WORDPRESS_DB_HOST: db:3306
       WORDPRESS_DB_USER: wordpress
       WORDPRESS_DB_PASSWORD_FILE: /run/secrets/db_password
     secrets:
       - db_password


secrets:
   db_password:
     file: db_password.txt
   db_root_password:
     file: db_root_password.txt

volumes:
    db_data:
```

此示例使用 Compose 文件中的两个 secrets 创建一个简单的 WordPress 站点。

顶级元素 `secrets` 定义了两个 secrets：`db_password` 和 `db_root_password`。

部署时，Docker 创建这两个 secrets，并使用 Compose 文件中指定的文件内容填充它们。

`db` 服务使用两个 secrets，`wordpress` 使用一个。

部署时，Docker 在服务中的 `/run/secrets/<secret_name>` 下挂载一个文件。这些文件永远不会持久化到磁盘上，而是在内存中管理。

每个服务使用环境变量来指定服务应在何处查找该 secret 数据。

有关 secrets 的简短和长语法的更多信息，请参阅 [Compose 规范](/reference/compose-file/secrets)。

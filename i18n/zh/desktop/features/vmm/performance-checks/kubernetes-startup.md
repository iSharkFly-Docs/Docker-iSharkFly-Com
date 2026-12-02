---
title: 计时安装到本地 Kubernetes
description: 测量将 OpenTelemetry 演示安装到本地 Kubernetes 集群直到测试结账成功所需的时间。
---

# 计时安装到本地 Kubernetes

此检查测量在将应用程序安装到本地 Kubernetes 集群与应用程序工作之间的等待时间。它使用 OpenTelemetry 演示,这是一个包含 19 个服务(包括 Kafka 和缓存)的网上商店,从其固定版本的官方 Helm chart 安装。

镜像下载不计入计时。您首先安装应用程序以将镜像拉取到节点,然后将其删除。计时部分从空的命名空间开始,到通过运行中的商店成功购买结束:查看产品、将其添加到购物车、读回购物车并结账。Pod 就绪不会结束计时器。结账会。

结果是您机器上的实际运行时间。

有关如何获取持续时间以及如何重复检查的信息,请参阅
[性能检查](/desktop/features/vmm/performance-checks/)。

## 附加先决条件

- 来自您正在测量的引擎的单节点 Kubernetes 集群,并且 `kubectl` 指向它。为集群提供几 GB 的内存。19 个服务,其中一些在 JVM 上,无法适应小型集群。
- `helm`、`curl` 和 `jq`。

## 设置

1. 下载固定的 chart 并验证其摘要。如果摘要不匹配,请停止。您没有获得发布数字来自的 chart。

   ```console
   $ mkdir -p ~/perfcheck/kubernetes-startup && cd ~/perfcheck/kubernetes-startup

   $ helm repo add open-telemetry \
     https://open-telemetry.github.io/opentelemetry-helm-charts --force-update
   $ helm repo update open-telemetry
   $ helm pull open-telemetry/opentelemetry-demo --version 0.35.1

   $ echo 'cd0650001eead436ad7af3e2a1ff94ebb019039dcf0de76f49f2ce0fd5b65aee  opentelemetry-demo-0.35.1.tgz' | shasum -a 256 --check

   $ tar -xzf opentelemetry-demo-0.35.1.tgz
   ```

   在 Linux 上,使用 `sha256sum -c` 而不是 `shasum -a 256 --check`。

2. 为计时结账请求编写购买详细信息。卡号是演示的测试值,不会离开您的集群。

   ```console
   $ cat > checkout.json <<'EOF'
   {
     "email": "perfcheck@example.com",
     "address": {
       "streetAddress": "1 Benchmark Way",
       "zipCode": "94105",
       "city": "San Francisco",
       "state": "CA",
       "country": "United States"
     },
     "userCurrency": "USD",
     "creditCard": {
       "creditCardNumber": "4432-8015-6152-0454",
       "creditCardExpirationMonth": 1,
       "creditCardExpirationYear": 2039,
       "creditCardCvv": 672
     }
   }
   EOF
   ```

3. 使用安装选项定义一个辅助函数,以便未计时和计时安装相同。这些选项关闭演示的流量生成器和监控界面,这些是购买不使用的并且会增加负载。

   ```bash
   otel_helm() {
     helm "$@" otel-demo ./opentelemetry-demo \
       --namespace perfcheck-otel --create-namespace \
       --set components.loadgenerator.enabled=false \
       --set-json 'components.flagd.sidecarContainers=[]' \
       --set grafana.enabled=false \
       --set jaeger.enabled=false \
       --set prometheus.enabled=false \
       --set opensearch.enabled=false \
       --wait --timeout 5m
   }
   ```

   确认 chart 描述了正确的应用程序:

   ```console
   $ otel_helm template | grep -c '^kind: Deployment'
   19
   ```

## 运行检查

1. 在计时之外将镜像拉取到节点。安装应用程序,将其删除,并等待命名空间消失。第一次运行会下载几 GB。

   ```console
   $ kubectl delete namespace perfcheck-otel --ignore-not-found=true --wait=true --timeout=2m
   $ otel_helm upgrade --install
   $ helm uninstall otel-demo --namespace perfcheck-otel --wait --timeout 2m
   $ kubectl delete namespace perfcheck-otel --ignore-not-found=true --wait=true --timeout=2m
   ```

   最后一个命令必须完成。安装到仍在终止的命名空间会使运行无效。

2. 在 bash 或 zsh 中运行计时命令:

   ```console
   $ time (
     otel_helm upgrade --install || exit 1

     kubectl port-forward --namespace perfcheck-otel \
       service/frontendproxy 18080:8080 > port-forward.log 2>&1 &
     port_forward_pid=$!
     trap 'kill "$port_forward_pid" 2>/dev/null' EXIT

     attempt=0
     until curl -fsS --connect-timeout 1 --max-time 10 \
         http://127.0.0.1:18080/api/products/OLJCESPC7Z > product.json &&
         jq -e '.id == "OLJCESPC7Z"' product.json >/dev/null; do
       attempt=$((attempt + 1)); [ "$attempt" -lt 30 ] || exit 1; sleep 0.2
     done

     curl -fsS --connect-timeout 1 --max-time 10 -H 'Content-Type: application/json' \
       -d '{"item":{"productId":"OLJCESPC7Z","quantity":1},"userId":"perfcheck"}' \
       http://127.0.0.1:18080/api/cart >/dev/null &&
     curl -fsS --connect-timeout 1 --max-time 10 \
       'http://127.0.0.1:18080/api/cart?sessionId=perfcheck&currencyCode=USD' > cart.json &&
     jq -e '.items[0].productId == "OLJCESPC7Z" and .items[0].quantity == 1' cart.json >/dev/null &&
     jq --arg user_id perfcheck '. + {userId: $user_id}' checkout.json > checkout.request.json &&
     curl -fsS --connect-timeout 1 --max-time 30 -H 'Content-Type: application/json' \
       --data-binary @checkout.request.json \
       http://127.0.0.1:18080/api/checkout > checkout.response.json &&
     jq -e '.orderId != null and .shippingTrackingId != null' checkout.response.json >/dev/null
   )
   ```

3. 记录已用时间。非零退出状态意味着商店从未变得可用,并且运行不计数。

4. 检查运行是否有效:

   ```console
   $ jq '.orderId, .shippingTrackingId' checkout.response.json
   $ kubectl get deployment --namespace perfcheck-otel \
     --selector app.kubernetes.io/instance=otel-demo --no-headers | wc -l
   19
   ```

   第一个命令的两个值都必须存在,而不是 `null`。如果在运行期间与商店的连接断开,`port-forward.log` 会显示原因。该运行无效。

5. 清理。即使运行失败也要这样做,否则机器上的后续测量无效。

   ```console
   $ pkill -f 'port-forward.*frontendproxy' 2>/dev/null
   $ helm uninstall otel-demo --namespace perfcheck-otel --ignore-not-found --wait --timeout 2m
   $ kubectl delete namespace perfcheck-otel --ignore-not-found=true --wait=true --timeout=2m
   ```

# K8s Observability

## Стек

- Kubernetes
- Prometheus, Grafana, Loki
- FastAPI

## Как запускать

```bash
# сборка образов
docker build -t demo-app:local ./app
docker build -t exporter:local ./exporters/exporter

# загрузка образов в куб
minikube image load demo-app:local
minikube image load random-exporter:local

# установка стека
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo add grafana https://grafana.github.io/helm-charts
helm repo update

helm upgrade --install kube-prometheus-stack prometheus-community/kube-prometheus-stack \
  --namespace observability --create-namespace \
  --set grafana.service.type=NodePort \
  --set grafana.adminPassword=admin \
  --set prometheus.prometheusSpec.serviceMonitorSelectorNilUsesHelmValues=false

helm upgrade --install loki grafana/loki-stack \
  --namespace observability \
  --set promtail.enabled=true

# применение манифестов
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/app/
kubectl apply -f k8s/custom-exporter/

# ссылка графаны
minikube service -n observability kube-prometheus-stack-grafana --url
```

![Метрики](img/metrics.png)

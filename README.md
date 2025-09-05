### 飞书webhook

#### build
```
podman build -f .docker/Dockerfile --build-arg="CODENAME=bookworm" -t registry.image.com/webhook .
podman push registry.image.com/webhook
```

#### deploy
```
# 修改deploy/deployment.yaml中的LARK_URL
kubectl apply -f deploy/deployment.yaml
```

#### 修改alertmanager cm
```
  alertmanager.yml: |
    receivers:
    - name: AlertWebhook
      webhook_configs:
      - url: http://feishu-webhook:8888/webhook
        send_resolved: true
        http_config:
          follow_redirects: true
    route:
      group_by:
      - alertname
      - pod_name
      group_interval: 5m
      group_wait: 10s
      receiver: AlertWebhook
      repeat_interval: 3h
      routes:
      - receiver: AlertWebhook
```

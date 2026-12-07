# Cloud-Native Kubernetes Platform: GitOps & Full-Stack Observability

End-to-end Cloud & SRE reference project built at **Hochschule Kempten**:

- -*LaC:** Terraform (hcloud) + cloud-init (k3s Cluster auf Hetzner Cloud)
- **App & Packaging:** Python FastAPI + Docker + Helm Chart (charts/cloud-api)
- -*CI:** GitHub Actions -> GitHub Container Registry (ghcr.io)
- **GitOps CD:** Argo CD (mit automatischem prune & selfHeal)
- **Observability:** Prometheus & Grafana (kube-prometheus-stack + ServiceMonitor)

## Quickstart Runbook

1. **Infrastruktur starten:** `cd terraform && terraform init && terraform apply -auto-approve && cd ..`
2. **Kubeconfig setzen:** `export KUBECONFIG=$(pwd)/kubeconfig.yaml`
3. **Argo CD installieren:** `kubectl create namespace argocd && kubectl apply -n argocd -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml`
4. **App & Monitoring ausrollen:** `kubectl apply -f argocd/monitoring-app.yaml && kubectl apply -f argocd/cloud-api-app.yaml`
5. **Teardown (0,0' €):** `cd terraform && terraform destroy -auto-approve`

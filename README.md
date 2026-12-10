# Currency Converter API

## About the project

Currency Converter is a REST API application that allows users to convert an amount of money using a configurable exchange rate.

The project demonstrates how to build, containerize, test, deploy, monitor, and maintain a backend application using modern DevOps practices.

The application is built with Python and packaged with Docker. It runs on Kubernetes, while Argo CD manages deployments through GitOps. GitHub Actions automates testing, Kubernetes validation, Docker image building, security scanning, and publishing images to GitHub Container Registry (GHCR).

The project also includes infrastructure configuration with Terraform and Ansible, and monitoring with Prometheus and Grafana.

### Main goals

- Provide a simple currency conversion API.
- Automate testing and CI/CD workflows.
- Deploy and manage the application on Kubernetes.
- Apply GitOps principles using Argo CD.
- Monitor application health, request rates, errors, and latency.
- Support reproducible deployments using Docker images tagged with Git commit SHAs.

## Requirements

- Python 3
- Docker
- kubectl
- Kubernetes cluster
- Argo CD (for GitOps deployment)

## Run locally

Start the application:

```bash
./scripts/run.sh
```

The application runs on port `8080` by default.

To use a custom port:

```bash
PORT=8081 ./scripts/run.sh
```

## API endpoints

| Endpoint | Description |
|---|---|
| `/` | API root |
| `/healthz` | Health check |
| `/convert?amount=10` | Currency conversion |

## Run tests

```bash
./scripts/test.sh
```

The script starts the application, checks the root endpoint, health endpoint and conversion endpoint, then stops the application.

## Docker

Build the image:

```bash
docker build -t currency-converter .
```

Run the container:

```bash
docker run -p 8080:8080 currency-converter
```

## Kubernetes deployment

The Kubernetes manifests are located in `k8s/`.

Apply the manifests:

```bash
kubectl apply -f k8s/
```

Check the deployment:

```bash
kubectl get pods
kubectl get services
```

Check application rollout:

```bash
kubectl rollout status deployment/currency-converter
```

## Argo CD

The Argo CD Application configuration is located in `argocd/application.yaml`.

Argo CD monitors the `main` branch and the `k8s/` directory. Automated sync, pruning and self-healing are enabled.

## Rollback

The application image is pinned to a Git commit SHA in `k8s/deployment.yaml`.

To roll back to a previous version:

1. Find the commit that changed the image:

   ```bash
   git log --oneline -- k8s/deployment.yaml
   ```

2. Revert the commit:

   ```bash
   git revert <commit>
   ```

3. Push the revert commit:

   ```bash
   git push origin main
   ```

Argo CD detects the change in Git and automatically deploys the previous configuration.

## CI/CD

GitHub Actions runs automated tests and validates the Kubernetes deployment.

On pushes to `main`, the workflow builds the Docker image, scans it with Trivy and publishes it to GitHub Container Registry (GHCR).

Images are tagged with the full Git commit SHA. The published image supports `linux/amd64` and `linux/arm64`.

## Project structure

- `.github/workflows/` — CI/CD workflows
- `k8s/` — Kubernetes manifests
- `argocd/` — Argo CD application configuration
- `infra/` — Terraform configuration
- `ansible/` — Ansible configuration
- `monitoring/` — Prometheus and Grafana configuration
- `dashboards/` — Grafana dashboard
- `scripts/` — Run and test scripts

## Kubernetes Deployment

### Overview

Extended the existing Flask monitoring application project by deploying the Dockerized application on Kubernetes using Minikube on a separate AWS EC2 instance.

### Kubernetes Architecture

Docker Hub → Kubernetes Deployment → 3 Flask Pods → ClusterIP Service

### Implementation

- Installed Docker, kubectl and Minikube on Ubuntu EC2.
- Created a Kubernetes Deployment using `deployment.yaml`.
- Deployed the Flask application with 3 replicas.
- Created a ClusterIP Service using `service.yaml`.
- Verified application health and Prometheus metrics endpoints using port forwarding.
- Scaled the deployment from 2 to 3 replicas.
- Tested Kubernetes self-healing by deleting a Pod.
- Performed a rolling update using Docker image version 7.
- Practiced rollback after encountering an ImagePullBackOff error.

### Kubernetes Commands

```bash
kubectl get nodes
kubectl get pods
kubectl get deployments
kubectl get services
kubectl scale deployment monitoring-app --replicas=3
kubectl rollout status deployment/monitoring-app
kubectl rollout history deployment/monitoring-app
kubectl rollout undo deployment/monitoring-app
```

### Troubleshooting

**Issue:** ImagePullBackOff during rolling update.

**Cause:** Docker Hub did not contain the requested image tag `:5`.

**Resolution:**
- Inspected the failed Pod using `kubectl describe pod`.
- Identified the image pull error.
- Restored the working image version 6.
- Built and pushed version 7 to Docker Hub.
- Successfully deployed version 7.

### Key Learnings

Kubernetes Deployments, Services, replica scaling, self-healing, rolling updates, rollback, Docker image versioning and troubleshooting.

# Wisecow DevOps Practical Assessment

**Candidate:** Sahiba Shaikh  
**Assessment:** AccuKnox DevOps Trainee Practical Assessment

## 1. Project Overview

This repository demonstrates the containerization, Kubernetes
deployment, CI/CD automation, TLS configuration, and system
monitoring of the Wisecow application.

Wisecow is a lightweight web application that displays random
fortune messages using ASCII cow illustrations.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Docker | Application containerization |
| Kubernetes | Container orchestration |
| Minikube | Local Kubernetes environment |
| GitHub Actions | CI/CD automation |
| GitHub Container Registry | Docker image storage |
| Kind | Automated Kubernetes deployment testing |
| NGINX Ingress | HTTPS routing |
| OpenSSL | TLS certificate generation |
| Python | Monitoring and automation scripts |
| psutil | System resource monitoring |
| Git | Version control |

## 3. Project Architecture

```text
Developer
    |
    v
GitHub Repository
    |
    v
GitHub Actions
    |
    +--> Build Docker Image
    |
    +--> Test Application
    |
    +--> Push Image to GHCR
    |
    v
Kubernetes Deployment
    |
    v
Kubernetes Service
    |
    v
NGINX Ingress + TLS
    |
    v
End User
```

The CI/CD workflow tests deployment using a temporary Kind
cluster. TLS and Ingress are configured separately in the
local Minikube environment.

## 4. Repository Structure

```text
wisecow-devops/
├── .github/
│   └── workflows/
│       └── ci-cd.yaml
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
├── scripts/
│   ├── system_health_monitor.py
│   └── application_health_checker.py
├── .gitignore
├── Dockerfile
├── LICENSE
├── README.md
├── requirements.txt
└── wisecow.sh
```

## 5. Problem Statement 1: Wisecow Deployment

### 5.1 Prerequisites

- Git
- Docker
- kubectl
- Minikube
- OpenSSL
- GitHub account

### 5.2 Clone Repository

```bash
git clone https://github.com/sahibaGalaxy02/wisecow-devops.git
cd wisecow-devops
```

### 5.3 Build Docker Image

```bash
docker build -t wisecow:v1 .
```

### 5.4 Run Docker Container

```bash
docker run -d --name wisecow-container -p 4499:4499 wisecow:v1
```

Access the application at:

```text
http://localhost:4499
```

### 5.5 Docker Security Features

- Lightweight Debian slim base image.
- Non-root application user.
- Minimal required dependencies.
- Removal of unnecessary package cache.
- Dedicated application working directory.

### 5.6 Kubernetes Deployment

Start Minikube:

```bash
minikube start --driver=docker
```

Apply Kubernetes manifests:

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

Verify deployment:

```bash
kubectl get deployments
kubectl get pods
kubectl get services
kubectl rollout status deployment/wisecow-deployment
```

Access the application:

```bash
minikube service wisecow-service
```

### 5.7 Kubernetes Features

- Two application replicas.
- NodePort service.
- CPU and memory resource requests and limits.
- Non-root container execution.
- Disabled privilege escalation.
- Dropped Linux capabilities.
- Container images pulled from GHCR.

## 6. CI/CD Pipeline

The GitHub Actions workflow automates the following operations:

1. Checkout source code.
2. Configure Docker Buildx.
3. Build the Docker image.
4. Test application availability.
5. Authenticate with GitHub Container Registry.
6. Tag and push the Docker image.
7. Create a temporary Kind Kubernetes cluster.
8. Deploy the application.
9. Verify deployment rollout.
10. Test the Kubernetes service.
11. Collect diagnostics if deployment fails.

The workflow is triggered by pushes to the main branch,
pull requests, and manual execution.

Image publishing and Kubernetes deployment are skipped
for pull request events.

### Container Registry

```bash
docker pull ghcr.io/sahibagalaxy02/wisecow-devops:latest
```

Images are published with both latest and commit SHA tags.

## 7. TLS and HTTPS Configuration

TLS is implemented using NGINX Ingress and a self-signed
certificate for the hostname wisecow.local.

Enable the Minikube Ingress addon:

```bash
minikube addons enable ingress
```

Generate a certificate using OpenSSL in a Bash terminal:

```bash
openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
-keyout /tmp/wisecow-tls.key \
-out /tmp/wisecow-tls.crt \
-subj "/CN=wisecow.local" \
-addext "subjectAltName=DNS:wisecow.local"
```

Create the Kubernetes TLS secret:

```bash
kubectl create secret tls wisecow-tls \
--cert=/tmp/wisecow-tls.crt \
--key=/tmp/wisecow-tls.key
```

Apply the Ingress manifest:

```bash
kubectl apply -f k8s/ingress.yaml
```

Start the Minikube tunnel in a separate terminal:

```bash
minikube tunnel
```

For Windows PowerShell, when the certificate is generated
in the Windows temporary directory and the tunnel exposes
Ingress on localhost, verify HTTPS using:

```powershell
curl.exe --cacert "$env:TEMP\wisecow-tls.crt" --resolve wisecow.local:443:127.0.0.1 https://wisecow.local
```

Verify HTTP to HTTPS redirection:

```powershell
curl.exe -I --resolve wisecow.local:80:127.0.0.1 http://wisecow.local
```

Expected redirect status: HTTP 308 Permanent Redirect.

Private keys and certificates are excluded from Git tracking.

## 8. Problem Statement 2: Automation Scripts

Two Python automation scripts are implemented:

- System Health Monitoring
- Application Health Checker

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

On Linux, use Python 3 and an appropriate virtual environment,
or install psutil through the system package manager.

## 9. System Health Monitoring Script

File: `scripts/system_health_monitor.py`

### Features

- CPU utilization monitoring.
- Memory utilization monitoring.
- Root filesystem disk utilization monitoring.
- Running process count.
- Configurable alert thresholds.
- Automatic timestamped logging.
- Continuous monitoring.
- Graceful shutdown using Ctrl+C.

### Default Thresholds

| Resource | Threshold |
|---|---|
| CPU | 80% |
| Memory | 80% |
| Disk | 85% |
| Monitoring interval | 10 seconds |

### Execution

Windows:

```powershell
python scripts/system_health_monitor.py
```

Linux:

```bash
python3 scripts/system_health_monitor.py
```

### Log File

```text
system_health.log
```

The script was successfully tested on Windows and Ubuntu
using WSL 2.

## 10. Application Health Checker

File: `scripts/application_health_checker.py`

### Features

- HTTP status code verification.
- Application UP and DOWN detection.
- Response time measurement.
- Multiple application support.
- Retry mechanism.
- Connection error handling.
- Request timeout.
- Automatic logging.
- Health check summary.
- Exit codes for automation integration.

### Default Configuration

| Parameter | Value |
|---|---|
| Request timeout | 5 seconds |
| Maximum attempts | 3 |
| Retry delay | 2 seconds |

### Check a Single Application

```bash
python scripts/application_health_checker.py http://localhost:4499
```

### Check Multiple Applications

```bash
python scripts/application_health_checker.py http://localhost:4499 http://127.0.0.1:65534
```

The second address represents an intentionally unavailable
endpoint when no service is listening on that port.

### Example Test Result

```text
HTTP Status     : 200
Response Time   : 463.74 ms
Health Status   : UP
Attempt         : 1

--- HEALTH CHECK SUMMARY ---
Total Applications : 2
Applications UP    : 1
Applications DOWN  : 1
```

### Log File

```text
application_health.log
```

The script uses Python standard libraries and does not
require additional third-party dependencies.

## 11. Testing and Validation

| Test | Result |
|---|---|
| Docker image build | Passed |
| Docker application execution | Passed |
| Kubernetes deployment | Passed |
| Kubernetes service accessibility | Passed |
| GHCR image publishing | Passed |
| GitHub Actions CI/CD | Passed |
| Automated Kind deployment | Passed |
| Local HTTPS verification | Passed |
| HTTP to HTTPS redirection | Passed |
| Windows system monitoring | Passed |
| Ubuntu WSL system monitoring | Passed |
| Application UP detection | Passed |
| Application DOWN detection | Passed |
| Retry mechanism | Passed |
| Multiple application monitoring | Passed |
| Automatic logging | Passed |

## 12. Security Practices

- Non-root Docker container execution.
- Kubernetes security context.
- Disabled privilege escalation.
- Dropped container capabilities.
- CPU and memory resource limits.
- TLS encryption.
- GitHub token-based registry authentication.
- Exclusion of private keys and generated log files.
- Limited GitHub Actions permissions.

## 13. Limitations and Future Enhancements

- Automated Kubernetes deployment uses an ephemeral Kind
  cluster rather than a persistent production cluster.
- TLS is verified locally using a self-signed certificate.
- TLS is not currently tested in the CI/CD workflow.
- The application health checker performs one monitoring
  cycle per execution.
- System monitoring checks the root filesystem rather than
  every mounted disk.
- Future improvements could include Prometheus, Grafana,
  container vulnerability scanning, production certificate
  management, and persistent cloud deployment.

## 14. Acknowledgements

The original Wisecow application was developed by nyrahul.

Upstream repository:
https://github.com/nyrahul/wisecow

This repository extends the original application with Docker,
Kubernetes, CI/CD automation, TLS configuration, and Python
monitoring scripts for the AccuKnox practical assessment.

The original LICENSE file is retained.

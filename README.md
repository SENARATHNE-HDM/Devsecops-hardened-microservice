# Hardened Containerized Microservice & DevSecOps CI Pipeline

![CI Security Gate](https://github.com/SENARATHNE-HDM/devsecops-hardened-microservice/actions/workflows/devsecops-pipeline.yml/badge.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python](https://img.shields.io/badge/Python-3.12--alpine-blue.svg)
![Security](https://img.shields.io/badge/Trivy-0%20High%2FCritical-brightgreen.svg)

A production-ready Python Flask microservice hardened using **Alpine Linux**, **least-privilege non-root execution**, and an **automated Trivy vulnerability security gate** in GitHub Actions.

> **Engineering Case Study:** [Read the full architecture & hardening walkthrough on Medium](https://medium.com/@dewsjgh/beyond-it-works-on-my-machine-hardening-a-python-flask-microservice-with-automated-ci-security-87ac350f3106)

![Hardened Flask Microservice Architecture](screenshots/banner.jpeg)

---

## Security & Optimization Highlights

- **Minimal Attack Surface:** Migrated base image from `python:3.12-slim` (Debian 13.8) to `python:3.12-alpine` (Alpine 3.24.4) and enforced `.dockerignore`, cutting image footprint by **52% (`198 MB` → `94.5 MB`)**.
- **Zero Known Vulnerabilities:** Automated OS-level patching (`apk upgrade --no-cache`) eliminated all **54 baseline vulnerabilities**, verified via Trivy (`0 HIGH`, `0 CRITICAL`).
- **Least-Privilege Runtime:** Created a dedicated system user (`appuser`) and transferred `/app` ownership so the Flask application never runs with `root` privileges.
- **Automated CI Security Gate:** Every push to `main` triggers a GitHub Actions pipeline that builds the image, fails the build on any fixable `HIGH` or `CRITICAL` CVE (`--exit-code 1`), and runs automated runtime user and HTTP health checks.

---

## Before vs. After Hardening Metrics

| Metric | Baseline (`v1` — Debian Slim) | Hardened (`v2` — Alpine + Patched) | Impact |
| :--- | :--- | :--- | :--- |
| **Base Image** | `python:3.12-slim` | `python:3.12-alpine` | Minimal OS footprint |
| **Image Disk Size** | `198 MB` | `94.5 MB` | **-52% size reduction** |
| **Vulnerabilities (Trivy)** | `54` (`54 HIGH`, `0 CRITICAL`) | **`0`** (`0 HIGH`, `0 CRITICAL`) | **100% CVEs resolved** |
| **Container Runtime User** | `root` (High Risk) | `appuser` (Non-Root) | Least-privilege enforced |
| **Security Verification** | Manual local check | Automated GitHub Actions Gate | Zero-trust CI enforcement |

---

## Repository Structure

```text
devsecops-hardened-microservice/
├── .github/
│   └── workflows/
│       └── devsecops-pipeline.yml   # Automated Docker build, Trivy scan & runtime tests
├── screenshots/                     # Scan logs & verification evidence
├── .dockerignore                    # Excludes unnecessary files from build context
├── .gitignore
├── app.py                           # Python Flask microservice
├── Dockerfile                       # Hardened multi-layer Alpine container definition
├── LICENSE                          # MIT License
├── README.md
└── requirements.txt                 # Pinned Python dependencies
```

---

## Quick Start (Local Build & Verification)

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/SENARATHNE-HDM/devsecops-hardened-microservice.git](https://github.com/SENARATHNE-HDM/devsecops-hardened-microservice.git)
   cd devsecops-hardened-microservice
   ```

2. **Build the hardened image:**
   ```bash
   docker build -t my-secure-app:v2 .
   ```

3. **Scan with Trivy (enforce 0 HIGH/CRITICAL):**
   ```bash
   docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
     aquasecurity/trivy:latest image --ignore-unfixed --severity HIGH,CRITICAL --exit-code 1 my-secure-app:v2
   ```

4. **Run and verify non-root runtime & HTTP response:**
   ```bash
   docker run -d --name project1-v2 -p 8080:8080 my-secure-app:v2
   docker exec project1-v2 whoami   # Expected output: appuser
   curl http://localhost:8080       # Expected output: HTTP 200 OK
   ```

---

## Verification & Engineering Proof

### 1. Baseline Vulnerability Scan (`v1` — 54 Vulnerabilities)
![Baseline Trivy Scan](screenshots/trivy-v1.jpeg)

### 2. Image Footprint Reduction (`198 MB` → `94.5 MB`)
![Docker Image Size](screenshots/docker-size.jpeg)

### 3. Hardened Vulnerability Scan (`v2` — 0 Vulnerabilities)
![Hardened Trivy Scan](screenshots/trivy-v2.jpeg)

### 4. Least-Privilege Runtime & Endpoint Verification
![Runtime Verification](screenshots/runtime-verify.jpeg)

### 5. Automated GitHub Actions Security Gate
![CI Pipeline Summary](screenshots/ci-trivy-summary.jpeg)

# Project 1: Hardened Containerized Microservice & DevSecOps CI Pipeline

A production-ready Python Flask microservice containerized with security hardening and automated vulnerability gating via GitHub Actions and Trivy.

## Key Security & Optimization Highlights
- **Minimal Base Image:** Migrated from `python:3.12-slim` (Debian) to `python:3.12-alpine`, reducing image footprint by **52%** (`198MB` to `94.5MB`).
- **Zero Known HIGH/CRITICAL CVEs:** Automated OS package patching (`apk upgrade`) verified by Trivy (`0 HIGH, 0 CRITICAL`).
- **Least Privilege Execution:** Configured dedicated non-root `appuser` inside the container (`whoami` verified as `appuser`).
- **Automated CI Security Gate:** GitHub Actions builds the image, blocks builds on any fixable `HIGH`/`CRITICAL` CVE (`--exit-code 1`), and runs automated non-root and HTTP health checks.

## Before vs. After Hardening Metrics
| Metric | v1 (`python:3.12-slim`) | v2 (`python:3.12-alpine` + Patched) |
| :--- | :--- | :--- |
| **Image Disk Size** | 198 MB | **94.5 MB (-52%)** |
| **HIGH / CRITICAL CVEs** | 54 HIGH, 0 CRITICAL | **0 HIGH, 0 CRITICAL** |
| **Runtime User** | `appuser` (Non-Root) | `appuser` (Non-Root) |

## Verification & Screenshots

### 1. Vulnerability Scan Before Hardening
*Before hardening: Trivy scan on `my-secure-app:v1` (Debian 13.8) showing 54 vulnerabilities before migrating to Alpine and patching.*
![Before Hardening Trivy Scan](screenshots/v1-debian-scan.png)

### 2. Docker Image Footprint Reduction
*Image size comparison: `my-secure-app:v2` reduced to 94.5 MB compared to 198 MB for `my-secure-app:v1` (~52% smaller footprint).*
![Docker Image Size Comparison](screenshots/docker-image-sizes.png)

### 3. Vulnerability Scan After Hardening
*After hardening: Trivy scan on `my-secure-app:v2` (Alpine 3.24.4) showing 0 vulnerabilities across OS and Python packages.*
![After Hardening Trivy Scan](screenshots/v2-alpine-scan.png)

### 4. Microservice Runtime Verification
*Live microservice check: Flask app running inside the container and responding on `localhost:8080`.*
![Running Microservice](screenshots/app-running.png)

### 5. Automated GitHub Actions CI Pipeline
*Automated CI/CD gate: GitHub Actions `DevSecOps Container CI Pipeline` passing in 37s with a green checkmark.*
![GitHub Actions CI Pipeline](screenshots/github-actions-pass.png)

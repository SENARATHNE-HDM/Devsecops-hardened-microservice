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

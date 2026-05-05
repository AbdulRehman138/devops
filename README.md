# DevOps Quest PHP Website

A simple PHP website scaffold that runs on Ubuntu.

## Requirements

- Ubuntu 22.04+ or similar
- PHP CLI

## Setup on Ubuntu

```bash
sudo apt update
sudo apt install -y php-cli
```

## Run the website

```bash
php -S 0.0.0.0:8000 router.php
```

Then open:

- http://<vm-ip>:8000

## GitHub Actions deployment

This repo includes a deployment workflow at `.github/workflows/deploy.yml`.

### GitHub Secrets required

- `DEPLOY_HOST` – Ubuntu VM IP or hostname (e.g., `223.123.16.123`)
- `DEPLOY_USER` – SSH username (e.g., `root`)
- `DEPLOY_PASSWORD` – SSH password for the user
- `DEPLOY_PATH` – target folder on the Ubuntu VM (e.g., `/root/app`)
- `DEPLOY_PORT` – optional SSH port (default `22`)

### What the workflow does

- checks out the repo
- packages the app (excluding `.git`, `.github`, `.venv`, `deploy.tar.gz`)
- copies it to the Ubuntu VM via SCP
- installs `php-cli` on the VM
- creates and starts a systemd service for the PHP website (persistent across reboots)

> Make sure the VM user has SSH access and permission to write to `DEPLOY_PATH`.

## Endpoints

- `/` - homepage HTML
- `/api/status` - JSON status response

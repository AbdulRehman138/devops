# DevOps Quest FastAPI Website

A simple FastAPI website scaffold that runs on Ubuntu.

## Requirements

- Ubuntu 22.04+ or similar
- Python 3.11+
- pip

## Setup on Ubuntu

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

## Run the website

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Then open:

- http://<vm-ip>:8000
- http://<vm-ip>:8000/docs
- http://<vm-ip>:8000/redoc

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
- validates `requirements.txt`
- packages the app (excluding `.git`, `.github`, `.venv`, `deploy.tar.gz`)
- copies it to the Ubuntu VM via SCP
- installs dependencies on the VM
- creates and starts a systemd service for the FastAPI app (persistent across reboots)

> Make sure the VM user has SSH access and permission to write to `DEPLOY_PATH`.

## Endpoints

- `/` - homepage HTML
- `/api/status` - JSON status response
- `/docs` - Swagger UI
- `/redoc` - ReDoc UI

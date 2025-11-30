# DevOps Tools Lab — Simple HTML Web App in Docker

This repository contains a simple HTML web app and a Dockerfile to run it in a container using nginx.

## Files

- `index.html` — Simple HTML page with styling
- `Dockerfile` — Builds a container image using nginx:alpine
- `.dockerignore`, `.gitignore` — Ignore files

## Build and Run

Build the Docker image:
```bash
cd "/Users/tharun/Desktop/devops tools lab"
docker build -t devops-tools-lab:latest .
```

Run the container:
```bash
docker run -d --name devops-tools-lab_container -p 8080:80 devops-tools-lab:latest
```

Visit http://localhost:8080 in your browser.

Stop and remove the container:
```bash
docker stop devops-tools-lab_container
docker rm devops-tools-lab_container
```

## List and Remove Unused Images

List all Docker images:
```bash
docker images
```

Remove unused images:
```bash
docker image prune -a -f
```

## Push to GitHub

```bash
git add .
git commit -m "Add HTML web app and Dockerfile"
git push origin main
```

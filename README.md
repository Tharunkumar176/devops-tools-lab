# DevOps Tools Lab — Simple Flask app in Docker

This repository contains a tiny Flask web app and a Dockerfile so you can build and run it in a container.

Files added:

- `app.py` — simple Flask app that serves a static HTML page on `/`.
- `requirements.txt` — Python dependencies.
- `Dockerfile` — builds a container image.
- `.dockerignore`, `.gitignore` — ignores.

Build and run (macOS / Linux):

```bash
# from workspace root (where Dockerfile is)
docker build -t devops-tools-lab:latest .
docker run -d -p 5000:5000 --name devops-tools-lab_container devops-tools-lab:latest

# visit http://localhost:5000
```

Push to GitHub (replace remote URL if needed):

```bash
git add .
git commit -m "Add Flask app and Dockerfile"
git remote add origin git@github.com:Tharunkumar176/devops-tools-lab.git
git push -u origin main
```

List Docker images and remove unused:

```bash
docker images
docker image prune -a -f
```

# ☁️ CloudTasks: Cloud-Native To-Do API on OpenShift

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?logo=flask&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-multi--stage-2496ED?logo=docker&logoColor=white)
![OpenShift](https://img.shields.io/badge/OpenShift-manifests-EE0000?logo=redhatopenshift&logoColor=white)
![Status](https://img.shields.io/badge/status-learning%20project-orange)

> A learning project built for the course **Foundations of Red Hat Cloud-native Development**: a small to-do API, packaged with Docker and described for OpenShift.

## 🏗️ Architecture

![CloudTasks architecture](docs/architecture.svg)

Glowing boxes and moving lines show the request path defined in this repository. Dashed parts are missing or not verified.

## ✅ Current status

| Area | State |
|------|-------|
| Flask REST API | 🟢 Works locally (`/health` and task list checked) |
| Dockerfile | 🟢 Multi-stage, non-root user |
| OpenShift manifests | 🟢 Deployment (3 replicas, health probes), Service, Route with TLS |
| GitHub Actions workflow | 🟡 Written, run not verified |
| Web page | 🔴 In `frontend/`, but the app does not serve it yet |
| Database | ⚪ Not added: tasks are kept in memory, so each pod has its own list |

## 🔌 API

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/health` | Health check |
| `GET` | `/api/tasks` | List all tasks |
| `POST` | `/api/tasks` | Create a task |
| `PATCH` | `/api/tasks/:id` | Update a task |
| `DELETE` | `/api/tasks/:id` | Delete a task |

## 🛠️ Run locally

```bash
git clone https://github.com/Faddy01/cloudnative-todo-openshift.git
cd cloudnative-todo-openshift
docker build -t cloudtasks .
docker run -p 5000:5000 cloudtasks

# in a second terminal
curl http://localhost:5000/health
curl http://localhost:5000/api/tasks
```

## ☸️ Deploy to OpenShift

1. Log in with `oc login` and create the project: `oc new-project fawad-dev`
2. Push the image to Quay.io and set your username in `k8s/deployment.yaml`
3. Apply the manifests: `oc apply -f k8s/`

The workflow needs these GitHub secrets: `QUAY_USERNAME`, `QUAY_PASSWORD`, `OPENSHIFT_SERVER`, `OPENSHIFT_TOKEN`.

## 📁 Project structure

    app/                 Flask API
    frontend/            web page (not served yet)
    k8s/                 Deployment, Service, Route
    .github/workflows/   CI/CD workflow
    docs/                diagram and certificate
    Dockerfile           multi-stage build

## 🗺️ Next steps

- [ ] Serve the web page from Flask
- [ ] Deploy again and check the pipeline
- [ ] Add a database so all pods share the tasks
- [ ] Add tests

## 📜 Certificate

I completed the Red Hat specialization **Cloud-Native Development with OpenShift and Kubernetes** (3 courses) on Coursera on April 17, 2026. This project was built for its course [Foundations of Red Hat Cloud-native Development](https://www.coursera.org/learn/foundations-of-red-hat-cloud-native-development).

[![Coursera specialization certificate](docs/certificate.png)](https://coursera.org/verify/specialization/6EMP6T6IS2XE)

[Verify this certificate](https://coursera.org/verify/specialization/6EMP6T6IS2XE)


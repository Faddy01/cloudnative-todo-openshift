# ☁️ CloudTasks — Cloud-Native To-Do App on OpenShift

> A fully containerized task management app demonstrating Red Hat Cloud-Native development principles. Built as a portfolio project for the **Foundations of Red Hat Cloud-native Development** (Coursera) course.

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────┐
│                  OpenShift Cluster               │
│                                                 │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐  │
│  │  Pod 1   │    │  Pod 2   │    │  Pod 3   │  │
│  │ Flask App│    │ Flask App│    │ Flask App│  │
│  └────┬─────┘    └────┬─────┘    └────┬─────┘  │
│       └───────────────┼───────────────┘         │
│                  ┌────┴─────┐                   │
│                  │ Service  │                   │
│                  └────┬─────┘                   │
│                  ┌────┴─────┐                   │
│                  │  Route   │ (TLS edge)         │
│                  └────┬─────┘                   │
└───────────────────────┼─────────────────────────┘
                        │
                   [ Internet ]
```

---

## 🚀 Tech Stack

| Layer       | Technology                  |
|-------------|-----------------------------|
| Backend     | Python 3.12 + Flask         |
| Frontend    | Vanilla HTML/CSS/JS         |
| Container   | Docker (multi-stage build)  |
| Orchestration | Kubernetes / OpenShift    |
| Registry    | Quay.io                     |
| CI/CD       | GitHub Actions              |

---

## 📁 Project Structure

```
cloudnative-todo-openshift/
├── app/
│   ├── main.py              # Flask REST API
│   └── requirements.txt
├── frontend/
│   └── index.html           # Single-page UI
├── k8s/
│   ├── deployment.yaml      # Kubernetes Deployment (3 replicas)
│   ├── service.yaml         # ClusterIP Service
│   └── route.yaml           # OpenShift Route (TLS)
├── .github/
│   └── workflows/
│       └── ci-cd.yml        # GitHub Actions pipeline
├── Dockerfile               # Multi-stage build
├── .gitignore
└── README.md
```

---

## 🛠️ Local Development

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/cloudnative-todo-openshift.git
cd cloudnative-todo-openshift

# Install dependencies
pip install -r app/requirements.txt

# Run locally
python app/main.py
# App running at http://localhost:5000
```

---

## 🐳 Docker

```bash
# Build the image
docker build -t cloudtasks .

# Run the container
docker run -p 5000:5000 cloudtasks

# Visit http://localhost:5000
```

---

## ☸️ Deploy to OpenShift

### Prerequisites
- OpenShift CLI (`oc`) installed
- Logged in: `oc login --token=... --server=...`
- Quay.io account

### Steps

```bash
# 1. Create namespace
oc new-project fawad-dev

# 2. Update image in k8s/deployment.yaml with your Quay.io username

# 3. Apply manifests
oc apply -f k8s/deployment.yaml
oc apply -f k8s/service.yaml
oc apply -f k8s/route.yaml

# 4. Check status
oc get pods -n fawad-dev
oc get route -n fawad-dev
```

---

## ⚙️ CI/CD Pipeline

The GitHub Actions workflow automatically:

1. **On PR** → builds Docker image (no push)
2. **On merge to main** → builds, tags, and pushes to Quay.io → deploys to OpenShift

### Required GitHub Secrets

| Secret               | Description                    |
|----------------------|--------------------------------|
| `QUAY_USERNAME`      | Your Quay.io username          |
| `QUAY_PASSWORD`      | Your Quay.io password/token    |
| `OPENSHIFT_SERVER`   | Your OpenShift cluster URL     |
| `OPENSHIFT_TOKEN`    | Your OpenShift service account token |

---

## 🔌 API Endpoints

| Method   | Endpoint           | Description         |
|----------|--------------------|---------------------|
| `GET`    | `/health`          | Liveness check      |
| `GET`    | `/api/tasks`       | List all tasks      |
| `POST`   | `/api/tasks`       | Create a task       |
| `PATCH`  | `/api/tasks/:id`   | Update a task       |
| `DELETE` | `/api/tasks/:id`   | Delete a task       |

---

## 📜 Certificate

I completed the Red Hat specialization **Cloud-Native Development with OpenShift and Kubernetes** (3 courses) on Coursera on April 17, 2026. This project was built for its course [Foundations of Red Hat Cloud-native Development](https://www.coursera.org/learn/foundations-of-red-hat-cloud-native-development).

[![Coursera specialization certificate](docs/certificate.png)](https://coursera.org/verify/specialization/6EMP6T6IS2XE)

[Verify this certificate](https://coursera.org/verify/specialization/6EMP6T6IS2XE)

---

## 📄 License

MIT

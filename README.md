# TaskGlide

TaskGlide is a **cloud-native task management API** built with **FastAPI**.  
This starter repo runs locally with **Docker Compose** and shows off clean API design, containerization, and JWT authentication.

Future versions will integrate:
- MongoDB Atlas for persistence
- Kafka for event-driven analytics
- Kubernetes (local + AWS EKS)
- Prometheus + Grafana for monitoring

---

## Features
- Health check endpoint (`/healthz`)
- JWT-based auth (`/auth/token`)
- Task CRUD (create, list) with demo in-memory store
- Containerized with Docker

---

## Quickstart (Local)
1. Clone the repo:
   ```bash
   git clone https://github.com/YOURNAME/taskglide.git
   cd taskglide
   ```

2. Build and run:
   ```bash
   docker compose up --build
   ```

3. Open your browser at:
   - Health: [http://localhost:8080/healthz](http://localhost:8080/healthz)
   - Swagger Docs: [http://localhost:8080/docs](http://localhost:8080/docs)

---

## Usage

### Get a Token
```bash
curl -X POST -F "username=alice" -F "password=secret" http://localhost:8080/auth/token
```

### Create a Task
```bash
curl -X POST http://localhost:8080/tasks/       -H "Content-Type: application/json"       -d '{"title": "Write resume", "labels": ["career"], "due_at": null}'
```

### List Tasks
```bash
curl http://localhost:8080/tasks/
```

---

## Project Roadmap
- [ ] Replace in-memory store with MongoDB Atlas
- [ ] Add Kafka producer/consumer for task events
- [ ] Deploy to Kubernetes (minikube → EKS)
- [ ] Add Prometheus metrics and Grafana dashboards
- [ ] CI/CD with GitHub Actions and Helm

---

## Tech Stack
- **Languages:** Python
- **Frameworks:** FastAPI, Pydantic
- **Tools & Platforms:** Docker, JWT, (future) MongoDB, Kafka, Kubernetes, AWS

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path


AGENTS_DIR = Path(__file__).resolve().parent
ROOT_DIR = AGENTS_DIR.parent


def read_first_existing(paths: list[Path]) -> str:
        for path in paths:
                if path.exists():
                        return path.read_text(encoding="utf-8")
        raise FileNotFoundError(f"None of these files were found: {paths}")


def maybe_create_pr(title: str, body: str, branch: str = "main") -> None:
        if os.getenv("TOURISTA_CREATE_PR", "0") != "1":
                print("[deployment] Skipping PR creation (set TOURISTA_CREATE_PR=1 to enable).")
                return
        if shutil.which("gh") is None:
                print("[deployment] GitHub CLI not found. Skipping PR creation.")
                return

        subprocess.run(
                ["gh", "pr", "create", "--title", title, "--body", body, "--base", branch],
                cwd=str(ROOT_DIR),
                check=False,
        )


def main() -> int:
        system_md = read_first_existing([AGENTS_DIR / "System.md", AGENTS_DIR / "system.md"])
        context_md = read_first_existing([AGENTS_DIR / "context.md"])
        skills_md = read_first_existing([AGENTS_DIR / "skills" / "deployment.md"])

        prompt = f"""
You are Deployment Agent for Tourista.
System Instructions: {system_md}
Skills: {skills_md}
Project Context: {context_md}

Task: Generate Dockerfile, docker-compose.yml, and GitHub Actions workflow
for backend and frontend. Ensure scalability and production readiness.
""".strip()

        deployment_dir = ROOT_DIR / "deployment"
        workflows_dir = ROOT_DIR / ".github" / "workflows"
        deployment_dir.mkdir(parents=True, exist_ok=True)
        workflows_dir.mkdir(parents=True, exist_ok=True)

        backend_dockerfile = """FROM python:3.12-slim
WORKDIR /app
COPY backend/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt
COPY backend /app
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
"""

        frontend_dockerfile = """FROM node:20-alpine
WORKDIR /app
COPY frontend /app
RUN npm install
EXPOSE 3000
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0", "--port", "3000"]
"""

        compose = """version: '3.9'
services:
    backend:
        build:
            context: .
            dockerfile: deployment/backend.Dockerfile
        ports:
            - "8000:8000"
        environment:
            - DATABASE_URL=postgresql://tourista:tourista@db:5432/tourista
            - REDIS_URL=redis://redis:6379/0
        depends_on:
            - db
            - redis

    frontend:
        build:
            context: .
            dockerfile: deployment/frontend.Dockerfile
        ports:
            - "3000:3000"
        depends_on:
            - backend

    db:
        image: postgres:16
        environment:
            - POSTGRES_USER=tourista
            - POSTGRES_PASSWORD=tourista
            - POSTGRES_DB=tourista
        ports:
            - "5432:5432"
        volumes:
            - postgres_data:/var/lib/postgresql/data

    redis:
        image: redis:7-alpine
        ports:
            - "6379:6379"

volumes:
    postgres_data:
"""

        workflow = """name: tourista-ci

on:
    push:
        branches: [main]
    pull_request:
        branches: [main]

jobs:
    backend-lint:
        runs-on: ubuntu-latest
        steps:
            - uses: actions/checkout@v4
            - uses: actions/setup-python@v5
              with:
                python-version: '3.12'
            - name: Install backend deps
              run: |
                python -m pip install --upgrade pip
                pip install -r backend/requirements.txt
            - name: Validate FastAPI import
              run: python -c "from app.main import app; print(app.title)"
              working-directory: backend

    docker-build:
        runs-on: ubuntu-latest
        steps:
            - uses: actions/checkout@v4
            - name: Build compose services
              run: docker compose -f deployment/docker-compose.yml config
"""

        (deployment_dir / "backend.Dockerfile").write_text(backend_dockerfile, encoding="utf-8")
        (deployment_dir / "frontend.Dockerfile").write_text(frontend_dockerfile, encoding="utf-8")
        (deployment_dir / "docker-compose.yml").write_text(compose, encoding="utf-8")
        (workflows_dir / "ci.yml").write_text(workflow, encoding="utf-8")
        (deployment_dir / "deployment_prompt_snapshot.txt").write_text(prompt, encoding="utf-8")

        print("[deployment] Generated deployment scaffolds in deployment/ and .github/workflows/")
        maybe_create_pr(
                title="Deployment Agent: Generate Docker and CI scaffolds",
                body="Generated Dockerfiles, docker-compose, and CI workflow.",
        )
        return 0


if __name__ == "__main__":
        raise SystemExit(main())
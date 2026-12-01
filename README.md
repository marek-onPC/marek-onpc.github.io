# marek_onpc.github.io
## Description
This repository contains a codebase for my personal project, a web application for managing cheat sheets, code snippets, and other useful information. The application consists of a backend server built with Python + FastAPI and a frontend client developed using SvelteKit (SPA).

I'm always trying to modify and improve the codebase. If I can, I will add new features, fix bugs, or refactor existing code to make it cleaner and more efficient. It serves as a personal project to enhance my skills in web development and software engineering - a programming playground.

**Architecture overview:**
<details>
    <summary><strong>Login flow</strong></summary>
    <img src="architecture/login.svg" alt="architecture overview - login flow"/>
</details>
<details>
    <summary><strong>Cheat-sheet flow (deprecated, under feature flag)</strong></summary>
    <img src="architecture/cheat-sheet.svg" alt="architecture overview - cheat-sheet flow"/>
</details>
<br>


## AI agants setup

Ollama + OpenCode + gemma4

AGENTS.md tells the coding agent how I want it to work.
SPEC.md defines what the project must do.
ROADMAP.md breaks the work into phases with exit criteria.
TASKS.md can track the small jobs inside the current phase.
Skills capture reusable knowledge for a tool or technology.

## Docker setup

Instal docker via homebrew (this provides everything - the daemon, GUI dashboard, and Docker CLI integration):
```bash
brew install --cask docker
```

## Commands
### Server

Run those from the `./server` directory.

#### Run server
`APP_TYPE=fastapi poetry run uvicorn main:app --host 0.0.0.0 --port 8000`

#### Run server (in dev mode - reload on changes)
`APP_TYPE=fastapi poetry run fastapi dev main.py`

#### Run message broker worker (Celery)
`APP_TYPE=celery poetry run celery -A main worker --loglevel=info`

#### Run RabbitMQ (via Docker)
`docker run -it --rm --name rabbitmq -p 5672:5672 -p 15672:15672 rabbitmq:4-management`

#### Run MongoDB (via Docker)
`docker run -d --name mongodb -p 27017:27017 mongo`

#### Tests
`APP_TYPE=fastapi poetry run python -m pytest . -vv`

#### Formatting, types, imports
`isort . && flake8 . && mypy .`

---
### Dockerized server

#### Build image
`docker build -t server .`

#### Run container
`docker run -dp 8000:8000 server`

---
### Client

Run those from the `./client` directory.

#### Run dev server (SvelteKit)
`yarn dev`

#### Build client
`yarn build`

#### Tests
`yarn test`

#### Format, types, imports
`yarn format && yarn check && yarn lint`

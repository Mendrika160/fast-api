# Demo FastAPI

## Objectif
API REST en Python avec FastAPI, validation Pydantic, Postgres, gestion d’erreurs, et auth par API Key.

## Stack technique
- ORM : SQLAlchemy
- Adaptateur DB : psycopg2-binary
- Validation des données : Pydantic

## Prérequis
- Python 3.10+ : runtime du projet.
- `python3.10-venv` : création d’un environnement virtuel isolé.
- `pip` : installation des dépendances Python.
- PostgreSQL : base de données (locale ou cloud).
- Uvicorn : serveur ASGI (installé via `fastapi[standard]` ou `pip install uvicorn`).
- Alembic : migrations SQLAlchemy (installé via `pip install alembic`).

## Installation
```bash
python3 -m venv venv
source venv/bin/activate
pip install "fastapi[standard]"
pip install sqlalchemy alembic psycopg2-binary
```

## Tests
```bash
source venv/bin/activate
python3 -m pip install fastapi "uvicorn[standard]" sqlalchemy alembic psycopg2-binary pytest httpx
python3 -m pytest
```

## Configuration
Crée un fichier `.env` à la racine :
```bash
DATABASE_URL=postgresql+psycopg2://USER:PASSWORD@HOST:5432/DBNAME
API_KEY=change-me
```

## Lancer le projet
```bash
uvicorn app.main:app --reload
```

## Docker (Compose)
```bash
docker compose up --build
```

Swagger:
- http://127.0.0.1:8000/docs

## Auth API Key
Toutes les routes `/api/*` exigent le header :
```
X-API-Key: <API_KEY>
```

## Migrations (Alembic)
Si Alembic est déjà initialisé :
```bash
alembic revision --autogenerate -m "create users"
alembic upgrade head
```

Si besoin d’initialiser :
```bash
alembic init alembic
```

## Commandes utiles
Recharger le `.env` explicitement :
```bash
uvicorn app.main:app --reload --env-file .env
```

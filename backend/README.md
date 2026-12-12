# Connect People — Backend

API em Python/FastAPI com SQLAlchemy, autenticação JWT por papel (candidato, tutor, empresa) e persistência configurável (SQLite por padrão; PostgreSQL via `DATABASE_URL`).

## Requisitos

- Python 3.12+
- Dependências: `pip install -r requirements-dev.txt`

## Variáveis de ambiente

| Variável | Default | Descrição |
|---|---|---|
| `DATABASE_URL` | `sqlite:///./connect_people.db` | URL do banco (ex.: `postgresql+psycopg://user:pass@host/db`) |
| `SECRET_KEY` | valor inseguro de dev | Chave HMAC do JWT (mínimo 32 bytes em produção) |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | `1440` | Expiração do token |
| `CORS_ORIGINS` | `http://localhost:5173,http://127.0.0.1:5173` | Origens liberadas |
| `LEVELS` | `iniciante,junior,pleno,senior` | Régua de níveis |
| `APPROVALS_FOR_PROMOTION` | `2` | Aprovações para progressão de nível |

## Execução local

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload --port 8000
```

- Documentação interativa: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

## Testes

```bash
cd backend
python -m pytest
```

A suíte usa SQLite em memória, cobre autenticação, autorização por papel, níveis, tentativas, feedback obrigatório, visibilidade de perfis, vagas, candidaturas, notificações e progressão de nível. A cobertura mínima configurada é 80% (atual: ~97%).

## Deploy (AWS Lambda)

`lambda_handler.py` expõe `handler = Mangum(app)` para API Gateway. O workflow `.github/workflows/deploy-backend.yml` publica o pacote quando `vars.AWS_DEPLOY_ENABLED == 'true'`, usando OIDC (`vars.AWS_ROLE_ARN`) e o nome da função (`vars.AWS_LAMBDA_FUNCTION`).
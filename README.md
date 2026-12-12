# Connect People

Plataforma que ajuda pessoas a conquistar a vaga desejada: tutores cadastram desafios por nível, candidatos submetem soluções em repositórios e recebem feedback estruturado, e empresas encontram profissionais por perfil e divulgam vagas.

## Documentação

A documentação completa do produto está em [`docs/`](./docs):

| Documento | Conteúdo |
|---|---|
| [01 — Descritivo de Negócio](./docs/01-descritivo-negocio.md) | Contexto, situação atual, dores, oportunidades e premissas |
| [02 — Fluxogramas de Processos](./docs/02-fluxograma-processos/README.md) | Fluxos As-Is e To-Be (imagens PNG e fontes Python) |
| [03 — Especificação Técnica](./docs/03-especificacao-tecnica.md) | Requisitos funcionais e não funcionais, integrações, modelo de dados, regras de negócio, fases e riscos |
| [04 — Resumo Executivo](./docs/04-resumo-executivo.md) | Visão executiva para decisores |

## Stack

- **Frontend:** Vue 3 + Vite + Vue Router (`frontend/`)
- **Backend:** Python + FastAPI + SQLAlchemy (`backend/`)
- **Deploy:** AWS Lambda + API Gateway (backend) e GitHub Pages/CloudFront (frontend)
- **CI/CD:** GitHub Actions (`.github/workflows/`)

## Pitch (5 minutos)

- Português: [HTML](./docs/apresentacao/pitch-connect-people.html) · [PDF](./docs/apresentacao/pitch-connect-people.pdf) — 9 slides com tempo e roteiro por slide
- English: [HTML](./docs/apresentacao/pitch-connect-people-en.html) · [PDF](./docs/apresentacao/pitch-connect-people-en.pdf) — 9 slides with timing and speaker notes

## Execução local

### Backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload --port 8000
```

API em http://127.0.0.1:8000 · Documentação interativa em http://127.0.0.1:8000/docs

### Frontend

```bash
cd frontend
npm install
npm start
```

Aplicação em http://localhost:5173 (ou próxima porta livre). A URL da API pode ser ajustada com `VITE_API_URL`.

## Testes

```bash
cd backend
python -m pytest
```

Cobertura mínima configurada: 80% (atual: ~97%). O CI executa os testes do backend e o build do frontend em cada pull request.

## Insumo original

- [`plataforma.md`](./plataforma.md) — features e tecnologias definidas na concepção
- [`1-ideia.md`](./1-ideia.md) — ideia inicial
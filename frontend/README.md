# Connect People — Frontend

SPA em Vue 3 + Vite + Vue Router consumindo a API do Connect People.

## Requisitos

- Node.js 20+
- API do backend rodando (por padrão em `http://127.0.0.1:8000`)

## Configuração

| Variável | Default | Descrição |
|---|---|---|
| `VITE_API_URL` | `http://127.0.0.1:8000` | URL base da API |

Crie `frontend/.env.local` para sobrescrever localmente:

```bash
VITE_API_URL=http://127.0.0.1:8000
```

## Execução local

```bash
cd frontend
npm install
npm start
```

`npm start` abre o Vite em http://localhost:5173 (ou próxima porta livre). `npm run dev` também funciona; `npm run build` gera `dist/` e `npm run preview` serve o build.

## Rotas

| Rota | Acesso | Conteúdo |
|---|---|---|
| `/` | público | Apresentação da plataforma |
| `/vagas` | público | Vagas abertas e candidatura |
| `/perfil/:id` | público | Perfil público do candidato com histórico |
| `/login`, `/cadastro` | público | Autenticação |
| `/candidato`, `/desafios` | candidato | Perfil, submissões, notificações e desafios |
| `/tutor` | tutor | Cadastro, desafios e avaliação de submissões |
| `/empresa` | empresa | Cadastro, busca de candidatos, vagas e candidaturas |

## Deploy

O workflow `.github/workflows/deploy-frontend.yml` publica o build no GitHub Pages a cada push na `main` que altere `frontend/**`. Defina `vars.VITE_API_URL` no repositório para apontar para a API em produção.
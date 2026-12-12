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

- **Frontend:** Vue.js
- **Backend:** Python com FastAPI
- **Deploy:** AWS Lambda + API Gateway; frontend em GitHub Pages (MVP) e CloudFront (produção)
- **CI/CD:** GitHub Actions

## Insumo original

- [`plataforma.md`](./plataforma.md) — features e tecnologias definidas na concepção
- [`1-ideia.md`](./1-ideia.md) — ideia inicial
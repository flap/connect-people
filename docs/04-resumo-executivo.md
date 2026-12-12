---
title: "Connect People — Resumo Executivo"
author: "Select Soluções"
date: "2026-12-12"
---

<div style="page-break-after: always;"></div>

# Resumo Executivo

## Sobre Este Documento

Resumo executivo da plataforma Connect People, destinado a decisores de negócio e patrocinadores. Consolida contexto, solução, fases, investimento e próximos passos. O detalhamento funcional e técnico está nos documentos `01-descritivo-negocio.md`, `02-fluxograma-processos/` e `03-especificacao-tecnica.md`.

<div style="page-break-after: always;"></div>

## Contexto e Problema

Contratar bem e ser contratado continua dependendo de sinais fracos: currículos autodeclarados, triagens por palavras-chave e entrevistas sem padrão. Candidatos competentes sem "nome no papel" ficam de fora; empresas gastam semanas para descobrir, na prática, o que uma entrevista deveria ter revelado.

- Currículo não comprova competência prática.
- Não há régua de avaliação por nível entre empresas.
- Candidatos raramente recebem feedback aproveitável.
- Mentoria e orientação dependem de networking prévio.
- Empresas pesquisam profissionais por histórico formal, não por evidências.

<div style="page-break-after: always;"></div>

## Solução Proposta

O Connect People é uma plataforma web que transforma desafios práticos em evidência de competência. Tutores cadastram desafios por nível; candidatos submetem repositórios com suas soluções; tutores avaliam e registram feedback; empresas encontram profissionais por perfil e divulgam vagas.

```mermaid
flowchart LR
    A[Tutor cadastra<br/>desafio por nível] --> B[Candidato submete<br/>repositório]
    B --> C[Tutor avalia<br/>e dá feedback]
    C --> D[Perfil com<br/>histórico verificável]
    D --> E[Empresa busca<br/>profissionais]
    E --> F[Vaga divulgada<br/>e contratação]
```

**Benefícios esperados**

- Triagem baseada em evidências práticas, não em palavras-chave.
- Feedback estruturado para 100% das submissões, com histórico permanente.
- Avaliação reutilizável: uma submissão serve para múltiplas empresas.
- Democratização do acesso a mentoria e a boas vagas.
- Redução do tempo e do custo de contratação.

<div style="page-break-after: always;"></div>

## Escopo e Fases

| Fase | Objetivo | Entregáveis principais | Prazo estimado |
|---|---|---|---|
| 1 — MVP | Fechar o ciclo de desafios | Cadastros, desafios por nível, submissões, avaliação com feedback, perfil profissional | 8 a 10 semanas |
| 2 — Empresas | Conectar oferta e demanda | Busca de profissionais, divulgação de vagas, candidatura | 6 a 8 semanas |
| 3 — Escala | Engajar e endurecer operação | Notificações, progressão de nível, observabilidade e performance | 4 a 6 semanas |

**Premissas de escopo:** sem aplicativo nativo, sem pagamentos e sem integração com a API do LinkedIn no MVP (apenas o link do perfil).

<div style="page-break-after: always;"></div>

## Investimento e Retorno

**Estrutura de custos**

| Categoria | Itens | Observação |
|---|---|---|
| Desenvolvimento | Frontend Vue.js, backend FastAPI, testes, CI/CD | Principal investimento do projeto |
| Infraestrutura AWS | Lambda, API Gateway, banco gerenciado, CloudFront/S3 | Serverless, com camada gratuita no piloto |
| Operação | Domínio, e-mail transacional, monitoramento | Baixo custo fixo mensal |

**Retorno esperado**

- Ganhos operacionais: menos horas de triagem por vaga e menor retrabalho de avaliação técnica.
- Para candidatos: evolução mensurável (meta: 25% sobem de nível em 90 dias) e mais entrevistas qualificadas.
- Para empresas: funil menor e mais assertivo, com evidências práticas antes da entrevista.
- O payback depende da adesão de empresas ao piloto; recomenda-se validar com ao menos 5 empresas e medir contratações originadas na plataforma antes de escalar investimento.

## Próximos Passos

1. Validar as decisões em aberto: banco de dados e hospedagem do frontend (GitHub Pages no MVP vs CloudFront em produção).
2. Recrutar a turma piloto de tutores e curar os primeiros desafios por nível.
3. Implementar a Fase 1 (MVP) com pipeline de CI/CD desde o primeiro deploy.
4. Convidar empresas para o piloto e acompanhar as métricas de sucesso definidas no descritivo de negócio.
5. Revisar escopo da Fase 2 com base nos aprendizados do piloto.

<div style="page-break-after: always;"></div>

## Anexos

- Especificação completa: [`03-especificacao-tecnica.md`](./03-especificacao-tecnica.md)
- Descritivo de negócio e desafios: [`01-descritivo-negocio.md`](./01-descritivo-negocio.md)
- Fluxogramas de processos: [`02-fluxograma-processos/`](./02-fluxograma-processos/README.md)
- Insumo original de features: [`plataforma.md`](../plataforma.md)
# Connect People — Fluxogramas de Processos

Fluxogramas do processo de recrutamento e desenvolvimento de candidatos, no cenário atual (As-Is) e no cenário proposto com a plataforma Connect People (To-Be). Os diagramas foram gerados com o pacote Python `diagrams` a partir dos scripts `.py` desta pasta; as imagens estão em PNG com 200 dpi.

## Processo Atual (As-Is)

### Recrutamento sem a plataforma

![Fluxo As-Is](./as-is-recrutamento.png)

#### Descrição das Etapas

| # | Etapa | Responsável | Sistema | Tempo Estimado | Observações |
|---|---|---|---|---|---|
| 1 | Busca por uma vaga | Candidato | Job boards, redes sociais | Dias a semanas | Esforço disperso em múltiplos canais |
| 2 | Envio de currículo | Candidato | E-mail, portais | Por vaga | Competências autodeclaradas, sem comprovação |
| 3 | Divulgação da vaga | Empresa | Job boards | Contínuo | Alcance genérico |
| 4 | Triagem manual de currículos | Recrutador | Planilhas, ATS | Horas por vaga | Baseada em palavras-chave |
| 5 | Entrevistas sem critério padronizado | Gestor/técnico | Reuniões | 1 a 3 semanas | Avaliação varia por entrevistador |
| 6 | Feedback ao candidato | Recrutador | E-mail (quando ocorre) | Indefinido | Genérico, sem histórico |
| 7 | Contratação | Empresa | — | Semanas | Decisão com sinais fracos |

## Processo Proposto (To-Be)

### Jornada do candidato

![Fluxo To-Be - Jornada do Candidato](./to-be-jornada-candidato.png)

#### Descrição das Etapas

| # | Etapa | Responsável | Sistema | Tempo Estimado | Observações |
|---|---|---|---|---|---|
| 1 | Cadastro na plataforma | Candidato | Connect People | Minutos | Autenticação e aceite de termos |
| 2 | Perfil profissional ou link do LinkedIn | Candidato | Connect People | Minutos | Reduz atrito de cadastro |
| 3 | Seleção de nível | Candidato | Connect People | Minutos | Régua de níveis configurável |
| 4 | Escolha de desafio por nível | Candidato | Connect People | Minutos | Desafios cadastrados por tutores |
| 5 | Submissão do repositório | Candidato | Connect People | Horas a dias | Evidência prática de competência |
| 6 | Avaliação do repositório | Tutor | Connect People | Até 7 dias (meta) | Critérios explícitos por desafio |
| 7 | Feedback estruturado | Tutor | Connect People | Junto à avaliação | Registrado e consultável no perfil |
| 8 | Evolução de nível | Plataforma/Tutor | Connect People | Após aprovação | Histórico verificável no perfil |
| 9 | Busca de profissionais | Empresa | Connect People | Sob demanda | Filtro por perfil e nível |
| 10 | Divulgação de vaga e contratação | Empresa | Connect People | Sob demanda | Candidatos com evidências práticas |

#### Ganhos Esperados

- Etapas manuais de triagem por currículo substituídas por filtro por evidências.
- Feedback garantido para 100% das submissões, com histórico permanente.
- Avaliação reutilizável: uma submissão serve para múltiplas empresas.
- Redução do tempo de triagem e do custo por contratação.

### Avaliação de desafios

![Fluxo To-Be - Avaliação de Desafios](./to-be-avaliacao-desafio.png)

#### Descrição das Etapas

| # | Etapa | Responsável | Sistema | Tempo Estimado | Observações |
|---|---|---|---|---|---|
| 1 | Cadastro do desafio por nível | Tutor | Connect People | Minutos | Define nível alvo |
| 2 | Registro dos critérios de avaliação | Tutor | Connect People | Minutos | Critérios explícitos e públicos |
| 3 | Disponibilização do desafio | Plataforma | Connect People | Imediato | Desafio entra no catálogo por nível |
| 4 | Submissão do repositório | Candidato | Connect People | Horas a dias | Referência ao repositório Git |
| 5 | Avaliação do repositório | Tutor | Connect People | Até 7 dias (meta) | Análise com base nos critérios |
| 6 | Decisão de aprovação | Tutor | Connect People | Junto à avaliação | Aprovado ou nova tentativa |
| 7 | Feedback registrado | Tutor | Connect People | Junto à avaliação | Obrigatório em ambos os resultados |
| 8 | Atualização de nível e histórico | Plataforma | Connect People | Imediato | Perfil passa a exibir a conquista |

#### Ganhos Esperados

- Padronização da avaliação por critérios públicos, reduzindo subjetividade.
- Ciclo de melhoria contínua: feedback negativo direciona nova tentativa.
- Perfil profissional com histórico verificável de desafios e níveis.

## Regeneração dos diagramas

Os PNGs são gerados a partir dos scripts Python desta pasta. Pré-requisitos: Python 3, Graphviz e o pacote `diagrams` (`pip install diagrams`).

```bash
cd docs/02-fluxograma-processos
python3 as-is-recrutamento.py
python3 to-be-jornada-candidato.py
python3 to-be-avaliacao-desafio.py
```
# Connect People — Especificação Técnica

## 1. Escopo do Projeto

### 1.1 Objetivo

Especificar funcional e tecnicamente a plataforma Connect People, cujo objetivo de negócio é ajudar pessoas a conquistar a vaga desejada por meio de desafios práticos organizados por nível, avaliados por tutores, com feedback estruturado e perfil profissional verificável, conectando candidatos a empresas que buscam profissionais e divulgam vagas.

Esta especificação deriva dos insumos registrados em `plataforma.md` e detalha requisitos funcionais, não funcionais, integrações, modelo de dados, regras de negócio, fases de implementação e riscos. Toda premissa que extrapola o insumo original está identificada como tal.

### 1.2 Fora de Escopo

- Hospedagem do código-fonte dos desafios: a plataforma armazena apenas a referência ao repositório.
- Integração com a API oficial do LinkedIn (no MVP, apenas o link é armazenado).
- Processamento de pagamentos, planos comerciais ou cobrança de empresas.
- Aplicativo mobile nativo (a entrega é web responsiva).
- Videoconferência ou agendamento de entrevistas.
- Emissão de certificados formais com validade externa.
- Moderação automatizada de conteúdo por IA.

### 1.3 Fases de Entrega

| Fase | Nome | Objetivo |
|---|---|---|
| 1 | MVP — Ciclo de desafios | Cadastros, autenticação, desafios por nível, submissões, avaliação com feedback e perfil profissional |
| 2 | Conexão com empresas | Busca de profissionais por perfil, divulgação de vagas e candidatura |
| 3 | Engajamento e escala | Notificações, evolução de níveis automatizada, observabilidade avançada e endurecimento de infraestrutura |

## 2. Requisitos Funcionais

### RF-001: Cadastro e autenticação de usuários
- **Descrição:** O sistema deve permitir cadastro, login e logout de três perfis de acesso: candidato, tutor e empresa, com autenticação por e-mail e senha.
- **Regra de negócio:** Cada conta possui exatamente um papel (candidato, tutor ou empresa). E-mail é único por conta.
- **Critério de aceite:** Um visitante consegue criar conta escolhendo o papel, autenticar-se e acessar apenas as funcionalidades do seu papel; tentativas de acesso cruzado retornam erro de autorização.
- **Prioridade:** Must
- **Fase:** 1

### RF-002: Cadastro de tutores
- **Descrição:** O sistema deve permitir que tutores completem seu cadastro com nome, área de atuação e bio, habilitando-os a cadastrar desafios e avaliar submissões.
- **Regra de aceite:** Um tutor com cadastro completo consegue acessar o painel de desafios; sem bio e área, o sistema bloqueia o cadastro de desafios.
- **Regra de negócio:** Somente usuários com papel de tutor acessam funcionalidades de tutoria.
- **Critério de aceite:** Um tutor autenticado com cadastro completo cria um desafio; um candidato autenticado recebe 403 ao tentar a mesma operação.
- **Prioridade:** Must
- **Fase:** 1

### RF-003: Cadastro de desafios por nível
- **Descrição:** O tutor deve cadastrar desafios informando título, descrição, nível alvo, critérios de avaliação e prazo sugerido de resolução.
- **Regra de negócio:** Todo desafio pertence a exatamente um nível. Os níveis são configuráveis (premissa: iniciante, júnior, pleno, sênior). O desafio pode ser ativado ou desativado pelo tutor.
- **Critério de aceite:** Um desafio cadastrado aparece no catálogo do nível correspondente para candidatos; ao desativá-lo, deixa de aceitar novas submissões sem apagar o histórico.
- **Prioridade:** Must
- **Fase:** 1

### RF-004: Opinião e avaliação em repositório (feedback do tutor)
- **Descrição:** O tutor deve registrar, sobre uma submissão, uma avaliação contendo parecer (aprovado/reprovado), nota opcional por critério e texto de feedback.
- **Regra de negócio:** Toda avaliação exige feedback textual. A avaliação registra data, tutor e versão da submissão avaliada. Uma submissão pode ter múltiplas avaliações ao longo de tentativas.
- **Critério de aceite:** Ao concluir a avaliação, o candidato visualiza o parecer e o feedback na submissão e no seu perfil; o sistema impede concluir avaliação sem texto de feedback.
- **Prioridade:** Must
- **Fase:** 1

### RF-005: Submissão de desafios de acordo com o nível
- **Descrição:** O candidato deve submeter a solução de um desafio do seu nível informando a URL do repositório e observações opcionais.
- **Regra de negócio:** O candidato só submete desafios do nível atual ou inferiores. Cada nova submissão para o mesmo desafio cria uma nova tentativa, preservando o histórico.
- **Critério de aceite:** Um candidato de nível júnior visualiza e submete desafios júnior e iniciante; o sistema bloqueia submissão em nível superior com mensagem explicativa; tentativas anteriores permanecem consultáveis.
- **Prioridade:** Must
- **Fase:** 1

### RF-006: Criação de perfil profissional ou inclusão de link do LinkedIn
- **Descrição:** O candidato deve montar seu perfil profissional com resumo, skills, cidade/remoto e link do LinkedIn; alternativamente, pode informar apenas o link do LinkedIn para compor o perfil público.
- **Regra de negócio:** O perfil público exibe dados profissionais e o histórico de desafios e feedbacks. Dados de contato e credenciais nunca são expostos publicamente.
- **Critério de aceite:** O candidato salva o perfil e o visualiza em uma URL pública; a página pública não expõe e-mail nem dados sensíveis; um link de LinkedIn inválido é rejeitado por validação de formato.
- **Prioridade:** Must
- **Fase:** 1

### RF-007: Cadastro de empresas
- **Descrição:** O sistema deve permitir que empresas completem o cadastro com nome, segmento, site e descrição, habilitando busca de profissionais e divulgação de vagas.
- **Regra de negócio:** Somente usuários com papel de empresa acessam as funcionalidades de empresa.
- **Critério de aceite:** Uma empresa autenticada com cadastro completo acessa a busca e publica uma vaga; candidato e tutor recebem 403 nessas rotas.
- **Prioridade:** Must
- **Fase:** 2

### RF-008: Busca de profissionais por perfil
- **Descrição:** A empresa deve pesquisar candidatos por filtros de nível, skills, área e disponibilidade, visualizando o perfil público com histórico de desafios e feedbacks.
- **Regra de negócio:** Apenas perfis marcados como públicos e com cadastro completo aparecem na busca. A busca não expõe dados de contato diretos.
- **Critério de aceite:** Uma empresa filtra candidatos por nível e skill e obtém apenas perfis aderentes; perfis incompletos ou privados não aparecem.
- **Prioridade:** Must
- **Fase:** 2

### RF-009: Divulgação de vagas
- **Descrição:** A empresa deve publicar vagas com título, descrição, nível desejado, modelo de trabalho (remoto/híbrido/presencial), localização e status (aberta/encerrada).
- **Regra de negócio:** A vaga pertence à empresa que a criou. Vagas encerradas deixam de aparecer na listagem pública, mas preservam o histórico.
- **Critério de aceite:** Uma vaga aberta aparece na listagem pública com os filtros correspondentes; ao encerrá-la, some da listagem e permanece no painel da empresa.
- **Prioridade:** Must
- **Fase:** 2

### RF-010: Candidatura a vagas (premissa)
- **Descrição:** O candidato deve se candidatar a uma vaga aberta, opcionalmente anexando uma mensagem, e acompanhar o status da candidatura.
- **Regra de negócio:** Uma candidatura por candidato por vaga. A empresa visualiza o perfil do candidato com evidências práticas.
- **Critério de aceite:** O candidato se candidata uma única vez por vaga; a empresa lista as candidaturas recebidas com link para o perfil; nova tentativa de candidatura duplicada é bloqueada.
- **Prioridade:** Should
- **Fase:** 2

### RF-011: Histórico de feedbacks e evolução de nível no perfil
- **Descrição:** O perfil do candidato deve exibir o histórico de submissões, pareceres, feedbacks e níveis conquistados em ordem cronológica.
- **Regra de negócio:** Ao acumular aprovações suficientes no nível atual (premissa: 2 desafios aprovados), o sistema sugere a progressão de nível, efetivada por um tutor.
- **Critério de aceite:** O perfil exibe a linha do tempo completa; com 2 aprovações no nível, o candidato aparece como elegível à progressão no painel do tutor.
- **Prioridade:** Should
- **Fase:** 3

### RF-012: Notificações de eventos (premissa)
- **Descrição:** O sistema deve notificar o candidato quando sua submissão for avaliada e o tutor quando houver nova submissão pendente.
- **Regra de negócio:** Notificação por e-mail no MVP da fase 3; preferências de notificação configuráveis.
- **Critério de aceite:** Após uma avaliação, o candidato recebe e-mail com o parecer e link para o feedback; o tutor recebe e-mail ao surgir nova submissão.
- **Prioridade:** Could
- **Fase:** 3

## 3. Requisitos Não-Funcionais

### RNF-001: Performance
- **Categoria:** Performance
- **Descrição:** As APIs devem responder com baixa latência para manter a navegação fluida.
- **Métrica:** 95% das requisições de leitura com resposta em até 500 ms e 95% das de escrita em até 800 ms, sob carga de 50 requisições/segundo; páginas públicas com carregamento inicial em até 2,5 s em conexão 4G.

### RNF-002: Segurança
- **Categoria:** Segurança
- **Descrição:** Proteger credenciais, dados pessoais e autorização por papel, seguindo OWASP Top 10 e princípios de menor privilégio.
- **Métrica:** Senhas com hash forte (bcrypt/argon2); tokens JWT com expiração; 100% das rotas protegidas validando papel no backend; nenhum segredo em repositório (verificação em pipeline); conformidade com LGPD para dados pessoais.

### RNF-003: Disponibilidade
- **Categoria:** Disponibilidade
- **Descrição:** A plataforma deve permanecer acessível para as jornadas principais.
- **Métrica:** Disponibilidade mensal ≥ 99,5% para as APIs e o frontend, excluídas janelas de manutenção comunicadas.

### RNF-004: Escalabilidade
- **Categoria:** Escalabilidade
- **Descrição:** O backend serverless deve absorver picos sem provisionamento manual.
- **Métrica:** Suportar aumento de 10x no tráfego do piloto sem degradação acima dos limites do RNF-001, usando concorrência de Lambda e limites de API Gateway.

### RNF-005: Usabilidade e acessibilidade
- **Categoria:** Usabilidade
- **Descrição:** A interface deve ser responsiva e acessível.
- **Métrica:** Conformidade com WCAG 2.1 nível AA nas jornadas principais; navegação completa por teclado; layout funcional a partir de 360 px de largura.

### RNF-006: Observabilidade
- **Categoria:** Operação
- **Descrição:** Logs, métricas e rastreamento de erros para operação e diagnóstico.
- **Métrica:** 100% das requisições com correlation ID; logs estruturados centralizados; alarmes para taxa de erro > 2% em 5 minutos e latência acima do RNF-001.

### RNF-007: CI/CD e qualidade
- **Categoria:** Manutenibilidade
- **Descrição:** Pipeline automatizado de build, testes e deploy.
- **Métrica:** GitHub Actions executando lint e testes a cada pull request; cobertura mínima de 80% no backend; deploy automatizado para ambiente de homologação a cada merge na branch principal.

## 4. Integrações

### INT-001: Frontend Vue.js ↔ Backend FastAPI
- **Direção:** Bidirecional
- **Protocolo:** API REST/JSON sobre HTTPS, via API Gateway
- **Dados trafegados:** Credenciais e tokens, perfis, desafios, submissões, avaliações, vagas e candidaturas
- **Frequência:** Real-time (sob demanda do usuário)
- **Fallback:** Mensagens de erro padronizadas com retry no cliente para falhas transitórias; circuit breaker no frontend para indisponibilidade prolongada

### INT-002: Backend ↔ GitHub (repositórios)
- **Direção:** Unidirecional (leitura de metadados)
- **Protocolo:** API REST do GitHub
- **Dados trafegados:** Validação de existência e acessibilidade do repositório submetido; metadados básicos (nome, visibilidade)
- **Frequência:** On-demand, no momento da submissão
- **Fallback:** Se a API estiver indisponível, aceitar a submissão com validação pendente e reprocessar; nunca bloquear o candidato por falha de terceiro

### INT-003: Perfil do candidato ↔ LinkedIn
- **Direção:** Unidirecional (referência)
- **Protocolo:** URL pública armazenada e exibida
- **Dados trafegados:** Link do perfil do LinkedIn
- **Frequência:** On-demand (cadastro/edição do perfil)
- **Fallback:** Se o link estiver fora do ar, o perfil interno do candidato continua válido

### INT-004: GitHub Actions ↔ AWS
- **Direção:** Unidirecional (deploy)
- **Protocolo:** AWS CLI/API com credenciais de pipeline (OIDC)
- **Dados trafegados:** Artefatos de build do backend (pacote Lambda) e do frontend (arquivos estáticos)
- **Frequência:** A cada merge na branch principal e em releases
- **Fallback:** Rollback para a versão anterior publicada em caso de falha de health check pós-deploy

### INT-005: Usuário ↔ Frontend (CloudFront/GitHub Pages)
- **Direção:** Bidirecional
- **Protocolo:** HTTPS
- **Dados trafegados:** Aplicação Vue.js (HTML, JS, CSS e assets)
- **Frequência:** Contínuo
- **Fallback:** Cache de borda; em indisponibilidade da origem, página de manutenção estática

## 5. Modelo de Dados

### Entidades principais

```mermaid
erDiagram
    USUARIO ||--o| PERFIL_CANDIDATO : possui
    USUARIO ||--o| PERFIL_TUTOR : possui
    USUARIO ||--o| EMPRESA : possui
    PERFIL_TUTOR ||--o{ DESAFIO : cadastra
    DESAFIO ||--o{ SUBMISSAO : recebe
    PERFIL_CANDIDATO ||--o{ SUBMISSAO : realiza
    SUBMISSAO ||--o{ AVALIACAO : recebe
    PERFIL_TUTOR ||--o{ AVALIACAO : registra
    EMPRESA ||--o{ VAGA : publica
    VAGA ||--o{ CANDIDATURA : recebe
    PERFIL_CANDIDATO ||--o{ CANDIDATURA : realiza

    USUARIO {
        uuid id PK
        string email UK
        string senha_hash
        string papel "candidato|tutor|empresa"
        datetime criado_em
    }
    PERFIL_CANDIDATO {
        uuid id PK
        uuid usuario_id FK
        string nome
        string resumo
        string skills
        string linkedin_url
        string nivel
        boolean publico
    }
    PERFIL_TUTOR {
        uuid id PK
        uuid usuario_id FK
        string nome
        string area_atuacao
        string bio
    }
    EMPRESA {
        uuid id PK
        uuid usuario_id FK
        string nome
        string segmento
        string site
        string descricao
    }
    DESAFIO {
        uuid id PK
        uuid tutor_id FK
        string titulo
        string descricao
        string nivel
        string criterios
        integer prazo_sugerido_dias
        boolean ativo
    }
    SUBMISSAO {
        uuid id PK
        uuid desafio_id FK
        uuid candidato_id FK
        string repositorio_url
        integer tentativa
        string status "pendente|avaliada"
        datetime criado_em
    }
    AVALIACAO {
        uuid id PK
        uuid submissao_id FK
        uuid tutor_id FK
        string parecer "aprovado|reprovado"
        string feedback
        datetime criado_em
    }
    VAGA {
        uuid id PK
        uuid empresa_id FK
        string titulo
        string descricao
        string nivel_desejado
        string modelo "remoto|hibrido|presencial"
        string localizacao
        string status "aberta|encerrada"
    }
    CANDIDATURA {
        uuid id PK
        uuid vaga_id FK
        uuid candidato_id FK
        string mensagem
        string status
        datetime criado_em
    }
```

### Descrição dos campos críticos

- **USUARIO.papel:** define a autorização de todas as rotas; um usuário tem exatamente um papel.
- **PERFIL_CANDIDATO.nivel:** controla quais desafios podem ser submetidos (RN-002) e alimenta a busca das empresas.
- **PERFIL_CANDIDATO.publico:** controla a visibilidade na busca (RN-006); padrão verdadeiro após perfil completo.
- **DESAFIO.criterios:** texto estruturado que orienta o candidato e padroniza a avaliação do tutor.
- **SUBMISSAO.repositorio_url:** referência ao repositório Git; a plataforma não armazena código.
- **SUBMISSAO.tentativa:** incremental por candidato e desafio; preserva o histórico (RN-003).
- **AVALIACAO.feedback:** texto obrigatório (RN-004), ativo permanente do candidato.
- **VAGA.status:** controla a visibilidade pública da vaga (RN-007).

## 6. Regras de Negócio

### RN-001: Unicidade de papel por usuário
- **Condição:** Se um usuário se cadastra,
- **Ação:** Então deve escolher exatamente um papel (candidato, tutor ou empresa).
- **Exceção:** Mudança de papel exige fluxo administrativo e não é oferecida no MVP.

### RN-002: Submissão limitada ao nível do candidato
- **Condição:** Se o candidato tenta submeter um desafio,
- **Ação:** Então o sistema valida que o nível do desafio é igual ou inferior ao nível atual do candidato.
- **Exceção:** Desafios de nível superior ficam bloqueados com mensagem explicativa.

### RN-003: Histórico de tentativas
- **Condição:** Se o candidato submete novamente um desafio já submetido,
- **Ação:** Então uma nova tentativa é criada com número incremental, sem sobrescrever anteriores.
- **Exceção:** Submissões em avaliação não podem ser duplicadas até o parecer.

### RN-004: Feedback obrigatório na avaliação
- **Condição:** Se o tutor conclui uma avaliação,
- **Ação:** Então deve registrar parecer e texto de feedback, com data e identificação do tutor.
- **Exceção:** Nenhuma; avaliações sem feedback são rejeitadas pelo sistema.

### RN-005: Cadastro completo para operar
- **Condição:** Se tutor ou empresa tenta usar funcionalidades do seu papel,
- **Ação:** Então o sistema exige cadastro completo (tutor: bio e área; empresa: nome, segmento e descrição).
- **Exceção:** Visualização de páginas públicas independe de cadastro completo.

### RN-006: Visibilidade de perfil na busca
- **Condição:** Se uma empresa realiza busca de profissionais,
- **Ação:** Então apenas perfis públicos e completos são retornados, sem dados de contato diretos.
- **Exceção:** O próprio candidato sempre visualiza seu perfil completo.

### RN-007: Ciclo de vida da vaga
- **Condição:** Se a empresa encerra uma vaga,
- **Ação:** Então ela deixa de aparecer na listagem pública e de receber candidaturas.
- **Exceção:** O histórico de candidaturas permanece acessível à empresa.

### RN-008: Progressão de nível
- **Condição:** Se o candidato acumula 2 aprovações no nível atual,
- **Ação:** Então fica elegível à progressão, efetivada por um tutor.
- **Exceção:** Progressão nunca é automática no MVP; depende de confirmação de tutor.

### RN-009: Unicidade de candidatura
- **Condição:** Se o candidato se candidata a uma vaga,
- **Ação:** Então o sistema permite uma única candidatura por vaga.
- **Exceção:** Candidatura retirada pode ser refeita enquanto a vaga estiver aberta.

## 7. Arquitetura Técnica de Referência

- **Frontend:** aplicação Vue.js (SPA) com roteamento client-side, consumo da API REST via HTTPS e build estático.
- **Backend:** Python com FastAPI, empacotado para AWS Lambda com adaptador ASGI (premissa: Mangum), exposto por API Gateway.
- **Banco de dados:** premissa de banco relacional gerenciado (PostgreSQL) pela natureza relacional do modelo; a definição final entre RDS/Aurora e alternativas deve ser validada antes da Fase 1.
- **Autenticação:** premissa de JWT emitido pelo backend com refresh token; alternativa a validar: Amazon Cognito.
- **Hospedagem do frontend:** o insumo cita CloudFront + API Gateway e GitHub Pages. Proposta: GitHub Pages na Fase 1 (simplicidade e custo zero) e CloudFront com origem S3 na Fase 2 (domínio próprio, cache de borda e cabeçalhos de segurança), com decisão registrada antes do deploy.
- **CI/CD:** GitHub Actions com autenticação OIDC na AWS, pipelines de lint, testes, build e deploy.

## 8. Fases de Implementação

| Fase | Escopo | Entregáveis | Dependências |
|---|---|---|---|
| 1 | MVP — Ciclo de desafios | RF-001 a RF-006, RNF-001/002/006/007, INT-001/002/004, deploy inicial | Conta AWS, decisão de banco, repositório GitHub |
| 2 | Conexão com empresas | RF-007 a RF-010, INT-005 com CloudFront, busca e vagas | Fase 1 estável, empresas piloto |
| 3 | Engajamento e escala | RF-011, RF-012, RNF-003/004/005 completos, progressão de nível | Tutores ativos, volume mínimo de submissões |

## 9. Riscos e Mitigações

| Risco | Probabilidade | Impacto | Mitigação |
|---|---|---|---|
| Falta de tutores ativos, quebrando o ciclo de feedback | Alta | Alto | Recrutar tutores antes do piloto; metas de SLA de avaliação; painel de pendências |
| Ambiguidade de deploy do frontend (CloudFront vs GitHub Pages) | Alta | Médio | Decisão registrada antes da Fase 1; proposta faseada na seção 7 |
| Banco de dados não definido no insumo | Alta | Médio | Validar PostgreSQL gerenciado na abertura da Fase 1; evitar lock-in com camada de acesso a dados |
| Baixa adesão de candidatos (falta de desafios atrativos) | Média | Alto | Curadoria inicial de desafios com tutores; divulgação em comunidades |
| Baixa adesão de empresas no piloto | Média | Alto | Demonstrar valor com perfis reais; gratuidade no piloto; métricas de contratação |
| Dependência da API do GitHub para validar repositórios | Média | Médio | Validação assíncrona com fallback (INT-002); cache de metadados |
| Exposição indevida de dados pessoais (LGPD) | Baixa | Alto | Perfil público opt-in, minimização de dados, revisão de segurança antes da Fase 2 |
| Escopo de notificação e progressão atrasar o MVP | Média | Médio | Manter RF-011/RF-012 na Fase 3; MVP estritamente no ciclo de desafios |
| Custo de infraestrutura acima do previsto | Baixa | Médio | Serverless com camada gratuita; alarmes de billing; revisão mensal de custos |
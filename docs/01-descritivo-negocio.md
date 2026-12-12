# Connect People — Descritivo de Negócio

## Visão Geral

O **Connect People** é uma plataforma que conecta pessoas em busca de uma oportunidade profissional a empresas que precisam contratar, usando desafios práticos como mecanismo de comprovação de competências. A proposta central, definida no insumo de concepção do produto, é "ajudar pessoas a conquistar a vaga desejada": em vez de depender apenas de currículos e palavras-chave, o candidato demonstra o que sabe fazer por meio de desafios organizados por nível, recebe avaliação estruturada de tutores e constrói um perfil profissional com histórico verificável de evolução.

O produto nasce da percepção de que o recrutamento tradicional tem duas falhas estruturais. De um lado, candidatos — especialmente juniores, pessoas em transição de carreira e profissionais sem rede de contatos — têm dificuldade de comprovar suas habilidades reais e de receber feedback que os ajude a evoluir. De outro, empresas gastam tempo e dinheiro com triagens baseadas em currículos que dizem pouco sobre a capacidade prática de quem se candidata. O Connect People ataca as duas pontas com um fluxo único: tutores cadastram desafios por nível, candidatos submetem soluções em repositórios, tutores avaliam e dão feedback, e empresas encontram profissionais por perfil, com evidências concretas de competência, além de divulgar vagas.

### Stakeholders envolvidos

| Papel | Descrição | Responsabilidades no produto |
|---|---|---|
| Candidato | Pessoa em busca de emprego ou recolocação | Criar perfil profissional ou informar LinkedIn, submeter desafios do seu nível, acompanhar feedbacks e evoluir de nível |
| Tutor | Profissional experiente que avalia desafios | Cadastrar desafios por nível, avaliar repositórios submetidos, registrar opinião e feedback |
| Empresa | Organização contratante | Buscar profissionais por perfil, divulgar vagas, analisar candidatos com evidências práticas |
| Equipe de produto/engenharia | Time responsável pela plataforma | Operar a plataforma, moderar conteúdo, evoluir features, manter pipeline e infraestrutura |

O escopo macro da solução cobre três jornadas: a **jornada do candidato** (cadastro, perfil, desafios, feedback, evolução), a **jornada do tutor** (cadastro de desafios, avaliação, feedback) e a **jornada da empresa** (busca de profissionais e divulgação de vagas). A plataforma é web, com frontend em Vue.js e backend em Python com FastAPI, implantada em infraestrutura serverless na AWS.

## Situação Atual (As-Is)

Hoje, sem a plataforma, o processo que o Connect People pretende transformar funciona de forma fragmentada e manual. O candidato monta um currículo, distribui esse documento por múltiplos canais — portais de vagas, redes sociais, indicações — e torce para ser encontrado. A informação sobre suas competências é autodeclarada: ele afirma que "sabe Vue.js", mas não há, no fluxo tradicional, um mecanismo padronizado e confiável para demonstrar isso antes da entrevista.

Do lado da empresa, o processo começa com a divulgação de uma vaga em job boards ou redes sociais, seguida de triagem manual de currículos. Em volumes altos, a triagem vira uma peneira grossa baseada em palavras-chave, tempo de experiência e formação. Quem não tem o "perfil de papel" esperado é descartado antes de ter chance de mostrar o que sabe fazer. As entrevistas tentam corrigir essa distorção, mas consomem horas de pessoas técnicas e, sem critérios padronizados por nível, produzem avaliações inconsistentes entre entrevistadores.

O acompanhamento de evolução do candidato praticamente não existe nesse modelo. Quando alguém é reprovado, raramente recebe feedback estruturado; no máximo, uma mensagem genérica. O candidato não sabe o que precisa melhorar, repete os mesmos erros em processos seguintes e perde confiança. Mentoria, quando ocorre, é informal e depende de networking prévio — o que exclui justamente quem mais precisa de orientação.

### Sistemas e ferramentas utilizados no cenário atual

| Atividade | Ferramentas típicas | Limitação |
|---|---|---|
| Divulgação de vagas | Job boards, LinkedIn, redes sociais | Alcance genérico, sem correspondência por competência prática |
| Triagem de candidatos | Planilhas, e-mail, ATS diversos | Manual, baseada em currículo autodeclarado |
| Avaliação técnica | Entrevistas, testes avulsos por empresa | Sem padrão entre empresas, não reutilizável pelo candidato |
| Feedback ao candidato | E-mail, quando ocorre | Genérico, sem critério, sem histórico |
| Mentoria e orientação | WhatsApp, networking, comunidades | Informal, depende de acesso prévio a mentores |

### Equipe envolvida e volumes operacionais

No cenário atual, a operação de um processo seletivo típico envolve recrutadores para triagem, gestores e pessoas técnicas para entrevistas e, opcionalmente, mentores informais. Não há dados quantitativos de volume no insumo original; como premissa de planejamento, considera-se que o produto será validado inicialmente com uma comunidade enxuta de candidatos e tutores voluntários antes de escalar para empresas, o que reduz a necessidade de volumes operacionais relevantes na fase de MVP.

## Desafios e Dores

Os principais problemas identificados a partir do insumo de concepção são listados a seguir, com impacto operacional e priorização.

1. **Currículo não comprova competência (prioridade: crítica).** O candidato afirma skills que não consegue demonstrar, e o candidato competente sem "nome no papel" não consegue provar valor. Impacto: empresas contratam com base em sinais fracos e perdem bons profissionais na triagem. Consequência: custo de contratação elevado, rotatividade e times incompletos.

2. **Ausência de avaliação por nível (prioridade: crítica).** Sem uma régua de níveis, juniores competem com seniores nas mesmas vagas e empresas não conseguem calibrar expectativas. Impacto: entrevistas desalinhadas e decisões inconsistentes. Consequência: frustração dos dois lados e processos seletivos longos.

3. **Falta de feedback estruturado (prioridade: alta).** O candidato investe tempo em processos e desafios e não recebe retorno útil. Impacto: estagnação da evolução profissional e abandono. Consequência: menor engajamento e menor empregabilidade no médio prazo.

4. **Avaliação técnica artesanal e não reutilizável (prioridade: alta).** Cada empresa cria seus próprios testes; o candidato refaz avaliações equivalentes a cada processo. Impacto: retrabalho para candidatos e para empresas. Consequência: ineficiência sistêmica do mercado.

5. **Acesso desigual a mentoria (prioridade: alta).** Quem tem networking recebe orientação; quem não tem, fica sem referência. Impacto: desigualdade de oportunidades. Consequência: reforço de bolhas sociais no acesso a boas vagas.

6. **Busca de profissionais por sinais fracos (prioridade: média).** Empresas pesquisam por cargo anterior e formação, não por evidências de habilidade. Impacto: funil de contratação inchado no topo e pobre em qualidade. Consequência: tempo até a contratação maior e maior custo por contratação.

7. **Dispersão de canais (prioridade: média).** Vagas, desafios, avaliações e conversas espalhados por várias ferramentas. Impacto: perda de contexto e de histórico. Consequência: decisões baseadas em memória e impressões, não em dados.

## Oportunidades de Melhoria

### Quick wins identificados

- **Perfil profissional com histórico verificável:** permitir que o candidato tenha uma página pública com desafios concluídos, feedbacks e nível atual. É a entrega de maior percepção de valor com menor esforço técnico.
- **Cadastro de desafios por nível com critérios explícitos:** tutores estruturam o que "bom" significa em cada nível, criando a régua que hoje não existe.
- **Feedback registrado e consultável:** cada avaliação vira um ativo permanente do candidato, não uma conversa perdida.
- **Inclusão do link do LinkedIn no perfil:** reduz o atrito de cadastro ao reutilizar um ativo que o candidato já mantém.

### Ganhos esperados com automação/otimização

- Redução do tempo de triagem das empresas, que passam a filtrar por evidências práticas e nível em vez de palavras-chave.
- Aumento da taxa de evolução dos candidatos, que recebem feedback acionável e podem repetir a jornada de desafios em níveis progressivos.
- Reuso de avaliação: uma submissão avaliada serve para múltiplas empresas, eliminando testes redundantes.
- Democratização da mentoria: tutores alcançam candidatos que não teriam acesso por networking.

### Métricas de sucesso sugeridas

| Métrica | Definição | Meta inicial sugerida (pós-MVP) |
|---|---|---|
| Candidatos com perfil completo | % de cadastros com perfil ou LinkedIn preenchido | ≥ 80% |
| Taxa de submissão | % de candidatos que submetem ao menos 1 desafio | ≥ 40% |
| Cobertura de feedback | % de submissões com feedback registrado | 100% |
| Tempo médio de avaliação | Dias entre submissão e feedback | ≤ 7 dias |
| Evolução de nível | % de candidatos que sobem de nível em 90 dias | ≥ 25% |
| Empresas ativas | Empresas que publicam ao menos 1 vaga | ≥ 5 no piloto |
| Contratações originadas | Contratações com origem na plataforma | Acompanhar desde o piloto |

## Premissas e Restrições

### Premissas assumidas

- Os níveis de senioridade (por exemplo: iniciante, júnior, pleno e sênior) serão configuráveis, e cada desafio declarará o nível alvo e seus critérios de avaliação.
- A submissão de desafio será feita por referência a um repositório Git público ou acessível ao tutor; a plataforma não hospedará o código-fonte no MVP.
- O feedback do tutor é obrigatório para concluir uma avaliação e fica visível no perfil do candidato, salvo decisão futura de moderação.
- Empresas e candidatos terão cadastros distintos, com autenticação própria; um mesmo usuário não acumula os papéis de empresa e candidato.
- O link do LinkedIn é apenas armazenado e exibido no MVP; integração com a API do LinkedIn não faz parte do escopo inicial.
- O volume inicial de usuários é pequeno (comunidade piloto), permitindo que decisões de arquitetura priorizem simplicidade e custo baixo.

### Restrições técnicas, orçamentárias ou de prazo

- **Stack definida pelo insumo:** frontend obrigatoriamente em Vue.js; backend obrigatoriamente em Python com FastAPI.
- **Deploy serverless:** backend em AWS Lambda atrás de API Gateway; pipeline de CI/CD em GitHub Actions.
- **Hospedagem do frontend em definição:** o insumo menciona CloudFront + API Gateway e também GitHub Pages para o frontend. A decisão entre GitHub Pages (MVP) e CloudFront (produção) precisa ser consolidada, pois são abordagens distintas.
- **Orçamento:** não há orçamento declarado; assume-se uso de camadas gratuitas e serviços de baixo custo na fase de validação.
- **Prazo:** não há prazo declarado; a especificação propõe fases incrementais para viabilizar entregas curtas.

### Dependências externas

- Disponibilidade e limites das APIs do GitHub para leitura de repositórios submetidos.
- Conta AWS com permissões para provisionar Lambda, API Gateway, CloudFront e serviços de apoio.
- Adesão de tutores voluntários para avaliar submissões com prazo razoável; sem tutores ativos, o ciclo de feedback quebra.
- Adesão de empresas para o piloto, validando a ponta de demanda por profissionais.
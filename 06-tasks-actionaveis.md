# Tasks Actionaveis

**Fonte:** CLA-01 | **Data:** 03/03/2026 | **Participantes:** Carlos, Illumi, Sandro, Flavio

---

**Nota sobre Continuidade:** Primeira chamada -- todos os IDs iniciam em T001. Nao ha tasks anteriores para reportar status.

---

## Indice de Novas Tasks

| ID | Descricao Resumida | Owner | Prioridade | Categoria | Status |
|---|---|---|---|---|---|
| T001 | Criar repositorio Git do framework | Time | P0 | Desenvolvimento | Pendente |
| T002 | Desenvolver orquestracao de agentes no framework | Illumi | P1 | Desenvolvimento | Pendente |
| T003 | Definir arquitetura LangGraph (grafos, modulos, skills) | Sandro | P1 | Desenvolvimento | Pendente |
| T004 | Aplicar conceito PDD ao framework | Sandro/Flavio | P1 | Estrategia | Pendente |
| T005 | Fornecer feedback operacional baseado em clientes atuais | Carlos | P1 | Discovery | Pendente |
| T006 | Definir arquitetura multi-tenant vs single-tenant no Supabase | Time | P0 | Arquitetura | Pendente |
| T007 | Desenvolver modulo de recuperacao de vendas no LangGraph | Time | P1 | Desenvolvimento | Pendente |
| T008 | Desenvolver modulo de disparo no LangGraph | Time | P2 | Desenvolvimento | Pendente |
| T009 | Desenvolver agente de estrutura de prompt | Time | P1 | Automacao | Pendente |
| T010 | Avaliar Data Crazy como provider alternativo ao ManyChat | Carlos | P2 | Analise | Pendente |
| T011 | Implementar agente de feedback/CS para clientes | Illumi | P2 | Automacao | Pendente |
| T012 | Configurar fallback multi-LLM (Grok/Gemini/GPT) no LangGraph | Time | P2 | Desenvolvimento | Pendente |
| T013 | Validar framework com primeiro cliente real | Carlos + Time | P0 | Discovery | Pendente |

---

## Detalhamento das Tasks

### T001 -- Criar repositorio Git do framework

- **Descricao:** Criar repositorio Git centralizado para o framework de automacao. Sera a fundacao sobre a qual todos os modulos, agentes e configuracoes serao versionados. "Vamos fazer um repositorio no Git e vamos trabalhar nele em partes" (linha 173).
- **Owner:** Time
- **Prioridade:** P0 (critica)
- **Dependencias:** Nenhuma
- **Categoria:** Desenvolvimento
- **Status:** Pendente
- **Resolve:** Fundacao do projeto -- pre-requisito para todas as demais tasks

---

### T002 -- Desenvolver orquestracao de agentes no framework

- **Descricao:** Construir a camada de orquestracao que coordena os agentes especializados dentro do framework. "Eu posso trabalhar na orquestracao da gente" (linha 175). A orquestracao deve permitir que agentes acessem SSH, VPS, bancos de dados e executem alteracoes de forma coordenada, conforme ja validado nos projetos atuais (linhas 49-51).
- **Owner:** Illumi
- **Prioridade:** P1 (alta)
- **Dependencias:** T001
- **Categoria:** Desenvolvimento
- **Status:** Pendente

---

### T003 -- Definir arquitetura LangGraph (grafos, modulos, skills)

- **Descricao:** Projetar a arquitetura do LangGraph que sustentara o framework: quais grafos serao necessarios, como os modulos se conectam e quais skills cada agente tera. "O Sandro pode trabalhar na arquitetura do LangGraph, la faz skills do LangGraph e entender quais vao ser os grafos bons" (linha 175).
- **Owner:** Sandro
- **Prioridade:** P1 (alta)
- **Dependencias:** T001
- **Categoria:** Desenvolvimento
- **Status:** Pendente

---

### T004 -- Aplicar conceito PDD ao framework

- **Descricao:** Incorporar o conceito de PDD (Problem-Driven Development) ao framework para garantir que o desenvolvimento seja orientado por problemas reais dos clientes. "O Flavio pode aplicar, ou o Sandro pode aplicar o conceito do PDD aqui" (linha 175).
- **Owner:** Sandro/Flavio
- **Prioridade:** P1 (alta)
- **Dependencias:** T001
- **Categoria:** Estrategia
- **Status:** Pendente

---

### T005 -- Fornecer feedback operacional baseado em clientes atuais

- **Descricao:** Carlos deve consolidar feedback da operacao atual com clientes (Joao, Clarissa, Brion) para alimentar o desenvolvimento do framework com requisitos reais. "Voce pode ir dando feedback pra gente com base naquilo que voce ja tem" (linha 175).
- **Owner:** Carlos
- **Prioridade:** P1 (alta)
- **Dependencias:** Nenhuma
- **Categoria:** Discovery
- **Status:** Pendente

---

### T006 -- Definir arquitetura multi-tenant vs single-tenant no Supabase

- **Descricao:** Definir se o framework usara um Supabase compartilhado entre clientes (multi-tenant) ou instancias separadas (single-tenant). "Teria que estudar se o Supabase ia comportar varios clientes" (linha 179). "Se um agente vai rodar um cliente ou um agente vai rodar varios clientes. Como e que vai ser?" (linha 181). Decisao arquitetural critica que impacta custos, seguranca e escalabilidade.
- **Owner:** Time
- **Prioridade:** P0 (critica)
- **Dependencias:** T001
- **Categoria:** Arquitetura
- **Status:** Pendente

---

### T007 -- Desenvolver modulo de recuperacao de vendas no LangGraph

- **Descricao:** Construir o modulo de recuperacao de vendas como primeiro componente funcional do framework. A recuperacao de vendas ja e o primeiro produto entregue a clientes (linha 41) e e o caso de uso mais validado. "Voce tem a recuperacao de vendas" (linha 81). "Construir uma feature de recuperacao nao e nada. Da pra fazer bem rapido" (linha 55).
- **Owner:** Time
- **Prioridade:** P1 (alta)
- **Dependencias:** T003, T006
- **Categoria:** Desenvolvimento
- **Status:** Pendente

---

### T008 -- Desenvolver modulo de disparo no LangGraph

- **Descricao:** Criar o modulo de disparo de mensagens via WhatsApp API oficial como segundo componente do framework. "Ai o modulo de disparo. Um agente para implantar o modulo de disparo" (linhas 83-85).
- **Owner:** Time
- **Prioridade:** P2 (media)
- **Dependencias:** T007
- **Categoria:** Desenvolvimento
- **Status:** Pendente

---

### T009 -- Desenvolver agente de estrutura de prompt

- **Descricao:** Criar agente que recebe a problematica do cliente e adapta os prompts necessarios para cada modulo. "O agente de estrutura de prompt para poder ele pegar toda a problematica do cliente e poder adaptar o prompt que precisa" (linhas 81-83). Deve integrar com o fluxo de calls/briefing do cliente.
- **Owner:** Time
- **Prioridade:** P1 (alta)
- **Dependencias:** T003
- **Categoria:** Automacao
- **Status:** Pendente

---

### T010 -- Avaliar Data Crazy como provider alternativo ao ManyChat

- **Descricao:** Avaliar viabilidade tecnica e financeira de adotar o Data Crazy como provider padrao do framework, em substituicao ou complemento ao ManyChat. "A Data Crazy voce usa para API oficial porque ela e 50% mais barata que o ManyChat" (linha 95). Verificar integracao via API propria (linha 99), consumo de eventos (linha 101) e compatibilidade com o fluxo LangGraph.
- **Owner:** Carlos
- **Prioridade:** P2 (media)
- **Dependencias:** Nenhuma
- **Categoria:** Analise
- **Status:** Pendente

---

### T011 -- Implementar agente de feedback/CS para clientes

- **Descricao:** Desenvolver agente que coleta alteracoes feitas nas aplicacoes dos clientes e envia resumos em linguagem natural via WhatsApp. "Eu fiz um skill no meu Cloud client feedback e eu liguei o MCP nele. Ai ele pega as alteracoes que fez na aplicacao em linguagem natural e joga no WhatsApp" (linhas 139-141). Ja validado parcialmente no projeto Clarissa (linha 141).
- **Owner:** Illumi
- **Prioridade:** P2 (media)
- **Dependencias:** T001
- **Categoria:** Automacao
- **Status:** Pendente

---

### T012 -- Configurar fallback multi-LLM (Grok/Gemini/GPT) no LangGraph

- **Descricao:** Implementar sistema de fallback entre multiplas LLMs no framework para garantir resiliencia e otimizacao de custo. "Eu estava colocando para o Fallback, para o da OpenAI. Coloquei aqui. Vou colocar aqui do Grok. Vou colocar os 3" (linhas 241-243). O LangGraph permite abstrair as diferencas entre LLMs (linha 231).
- **Owner:** Time
- **Prioridade:** P2 (media)
- **Dependencias:** T003
- **Categoria:** Desenvolvimento
- **Status:** Pendente

---

### T013 -- Validar framework com primeiro cliente real

- **Descricao:** Testar o framework completo com um cliente real de Carlos para validar a operacao ponta a ponta. "Daqui a 15 dias..." (linha 247), indicando prazo alvo de validacao. A validacao deve cobrir: deploy, recuperacao de vendas, disparo e atendimento ao cliente.
- **Owner:** Carlos + Time
- **Prioridade:** P0 (critica)
- **Dependencias:** T007, T008
- **Categoria:** Discovery
- **Status:** Pendente
- **Prazo:** ~15 dias (ate aproximadamente 18/03/2026)

---

## Resumo por Owner

| Owner | P0 | P1 | P2 | Total |
|---|---|---|---|---|
| Time | 2 | 2 | 2 | 6 |
| Illumi | 0 | 1 | 1 | 2 |
| Sandro | 0 | 1 | 0 | 1 |
| Sandro/Flavio | 0 | 1 | 0 | 1 |
| Carlos | 0 | 1 | 1 | 2 |
| Carlos + Time | 1 | 0 | 0 | 1 |
| **Total** | **3** | **6** | **4** | **13** |

---

## Resumo por Categoria

| Categoria | Quantidade | Tasks |
|---|---|---|
| Desenvolvimento | 6 | T001, T002, T003, T007, T008, T012 |
| Automacao | 2 | T009, T011 |
| Arquitetura | 1 | T006 |
| Estrategia | 1 | T004 |
| Discovery | 2 | T005, T013 |
| Analise | 1 | T010 |
| **Total** | **13** | |

---

## Cadeia de Dependencias Critica

```
T001 (Repositorio Git)
 |
 +---> T003 (Arquitetura LangGraph) ---> T007 (Modulo Recuperacao) ---> T008 (Modulo Disparo)
 |                                         ^                            |
 +---> T006 (Arquitetura Supabase) --------+                            |
 |                                                                      v
 +---> T002 (Orquestracao)                                         T013 (Validacao Cliente)
 |
 +---> T004 (PDD)
 |
 +---> T011 (Agente Feedback/CS)
 |
 T003 ---> T009 (Agente Prompt)
 T003 ---> T012 (Fallback Multi-LLM)

 T005 (Feedback Carlos) --- sem dependencia, pode iniciar imediatamente
 T010 (Avaliar Data Crazy) --- sem dependencia, pode iniciar imediatamente
```

**Caminho critico:** T001 -> T003 -> T007 -> T013 (e T001 -> T006 -> T007 em paralelo)

---

## Sequenciamento Recomendado

### Fase 0 -- Imediato (Dia 1)

| Task | Descricao | Owner |
|---|---|---|
| T001 | Criar repositorio Git do framework | Time |

Fundacao obrigatoria. Nenhuma outra task de desenvolvimento pode iniciar sem o repositorio.

### Fase 1 -- Semana 1 (Dias 2-7)

| Task | Descricao | Owner |
|---|---|---|
| T002 | Desenvolver orquestracao de agentes | Illumi |
| T003 | Definir arquitetura LangGraph | Sandro |
| T004 | Aplicar conceito PDD | Sandro/Flavio |
| T005 | Fornecer feedback operacional | Carlos |
| T006 | Definir arquitetura Supabase | Time |

Todas dependem apenas de T001. Podem ser executadas em paralelo entre os owners.

### Fase 2 -- Semana 2 (Dias 8-14)

| Task | Descricao | Owner |
|---|---|---|
| T007 | Modulo de recuperacao de vendas | Time |
| T008 | Modulo de disparo | Time |
| T009 | Agente de estrutura de prompt | Time |
| T010 | Avaliar Data Crazy | Carlos |
| T011 | Agente de feedback/CS | Illumi |
| T012 | Fallback multi-LLM | Time |

Dependem dos resultados da Fase 1. T008 depende de T007; as demais podem ser paralelas.

### Fase 3 -- Semana 3 (Dias 15-20)

| Task | Descricao | Owner |
|---|---|---|
| T013 | Validar framework com cliente real | Carlos + Time |

Validacao ponta a ponta. Requer T007 e T008 completas. Prazo alvo: ~18/03/2026 (linha 247).

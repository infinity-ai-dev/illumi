# Briefing para Proxima Reuniao (CLA-02)

**Fonte:** CLA-01 | **Data:** 03/03/2026 | **Participantes:** Carlos, Illumi, Sandro, Flavio

---

## 1. Contexto

A CLA-01 foi a primeira reuniao de alinhamento entre Carlos, Illumi, Sandro e Flavio para a criacao de um framework escalavel de automacoes via WhatsApp API oficial. Carlos apresentou a demanda: opera uma estrutura de vendas via webinario semanal (linha 3) e precisa de um time tecnico para escalar entregas (linha 19). O modelo atual de atendimento nao comporta o volume crescente, e o ticket precisa migrar de R$500-R$4.500 (linha 7) para a faixa de R$20k (linha 13) (a confirmar com dados reais). A reuniao definiu a visao estrategica, a divisao de responsabilidades, o prazo de 15 dias (linha 247) e o modelo comercial baseado em valor fechado sem sociedade (linhas 151-159). O framework sera construido com LangGraph e Supabase (linhas 109, 175, 179).

---

## 2. Por que o Tema da Proxima Reuniao Foi Escolhido

A CLA-01 estabeleceu a visao estrategica e o alinhamento inicial entre os participantes. No entanto, decisoes tecnicas e comerciais fundamentais ficaram em aberto:

- **Arquitetura:** A discussao sobre multi-tenant vs single-tenant no Supabase foi levantada mas nao resolvida (linhas 179-183). Carlos mencionou "um agente vai rodar um cliente ou um agente vai rodar varios clientes" (linha 181) sem conclusao.
- **Escopo da oferta:** Os modulos foram listados (recuperacao, follow-up, disparo, interface), mas o escopo exato do produto de entrada nao foi definido (linhas 79-87).
- **Modelo de custos:** O custo de tokens foi mencionado (~R$5k/mes, linha 237), mas nao ha modelo de repasse ao cliente formalizado.
- **Capacidade de entrega:** Nao foi discutido quantas automacoes/mes o time consegue entregar com o framework.

A proxima reuniao deve focar em validacao tecnica e definicao da oferta core para que o desenvolvimento possa comecar com parametros concretos.

---

## 3. O que Ja Sabemos

### Arquitetura e Tecnologia
- Framework sera baseado em LangGraph com Supabase como banco de dados (linhas 109, 175, 179)
- Possibilidade de usar multi-LLM: Grok 4.1 (linha 69), GPT, Gemini, modelos open source (linhas 233, 241-243)
- LangGraph permite abstrair a dependencia de uma unica LLM (linhas 221, 231, 239)
- Estrutura de repositorios Git compartilhando mesma base de dados (linhas 173, 189)
- Deploy flexivel por projeto do GitHub (linhas 191-193)
- Pivotagem validada: caso Joao para Brion em 53 minutos (linha 65)
- Orquestracao de agentes ja funciona em projetos existentes (Joao, Clarissa, Recflow) (linhas 45-51)

### Modelo Comercial
- Valor fechado por automacao, sem sociedade com clientes (linhas 151-159, 171)
- Referencia de ticket: mentor do Carlos cobra R$20k com entregaveis similares (linha 13) (a confirmar com dados reais)
- Esteira de upsell: produto de entrada abre portas para novas ofertas (linhas 21-25)
- Vendas via webinario semanal com captacao continua (linhas 1-5, 29)

### Esteira de Produtos
- Modulo 1: Recuperacao de vendas (linhas 41, 81)
- Modulo 2: Follow-up com WhatsApp oficial (linha 43)
- Modulo 3: Disparo (linhas 83-84)
- Modulo 4: Interface/painel administrativo (linhas 85-87)
- Agente de estrutura de prompt para adaptacao por cliente (linhas 82-83)
- Agente de CS/feedback para comunicacao com cliente (linhas 139-143, 195-199)

### Validacoes Existentes
- Agente de feedback ja funciona na operacao Clarissa (linhas 139-143)
- Data Crazy como provider 50% mais barato que ManyChat (linha 95)
- Custo de tokens atual: ~R$5k/mes (linhas 237-239), sendo ~R$3k so do projeto Joao (linha 239)
- Conceito de Cloud MD com contexto do cliente ja aplicado (linha 57)

### Divisao de Responsabilidades
- Illumi: Orquestracao de agentes (linha 175)
- Sandro: Arquitetura LangGraph, skills e grafos (linha 175)
- Flavio: Aplicacao do conceito PDD (linha 175)
- Carlos: Feedback com base na operacao existente (linha 175)

---

## 4. Perguntas que Precisam Ser Respondidas

1. **Arquitetura multi-tenant ou single-tenant no Supabase?** A discussao foi iniciada (linhas 179-183) mas nao houve conclusao. Impacta diretamente custos de infra e escalabilidade.
2. **Qual o escopo exato da oferta de entrada?** Quais modulos estao inclusos no ticket de R$20k (a confirmar com dados reais)? Apenas recuperacao ou recuperacao + follow-up?
3. **Quantas automacoes/mes o time consegue entregar com o framework?** Nao foi estimado. Necessario para definir capacidade operacional e metas comerciais.
4. **Qual o custo de infra por cliente?** VPS, Supabase, tokens, provider (ManyChat/Data Crazy) -- cada item precisa de estimativa individual.
5. **Qual o modelo de repasse de custos ao cliente?** Carlos mencionou "bota tudo para o cliente pagar" (linha 237) mas sem formalizacao.
6. **Qual o SLA e termos contratuais?** O modelo de "valor fechado, contrato certinho" (linha 171) foi mencionado mas nao detalhado.
7. **Quais as metricas de conversao do webinario do Carlos?** Referencia a "10 reunioes" por webinario (linha 31), mas sem dados confirmados.
8. **Qual o processo de onboarding padrao?** Carlos enfatizou a importancia do onboarding (linha 113), mas nao ha processo documentado.

---

## 5. Agenda Sugerida

| Tempo | Topico | Responsavel |
|-------|--------|-------------|
| 5 min | Recap CLA-01 e status das tasks atribuidas | Illumi |
| 20 min | Apresentacao da arquitetura LangGraph: grafos mapeados, skills, fluxo de dados | Sandro |
| 15 min | Decisao: multi-tenant vs single-tenant no Supabase | Todos |
| 15 min | Definicao da oferta core: escopo, modulos inclusos, preco | Carlos + Illumi |
| 10 min | Modelo de custos por cliente e regra de repasse | Todos |
| 10 min | Processo de onboarding padrao e SLA | Carlos + Illumi |
| 5 min | Proximos passos, prazos intermediarios e data da CLA-03 | Todos |

**Duracao total estimada:** 80 minutos

---

## 6. Materiais Necessarios

| Responsavel | Material | Descricao |
|-------------|----------|-----------|
| Sandro | Proposta de arquitetura LangGraph | Grafos mapeados, definicao de nodes e edges, fluxo de dados entre modulos |
| Sandro/Flavio | Conceito PDD aplicado ao framework | Documento descrevendo como o PDD se aplica ao desenvolvimento dos modulos (linha 175) |
| Carlos | Metricas atuais da operacao | Numero de clientes ativos, ticket medio real, taxa de conversao do webinario, volume de reunioes/semana |
| Carlos | Processos do webinario | Funil completo: captacao, webinario, reuniao, fechamento, onboarding |
| Illumi | Prototipo da orquestracao de agentes | Estrutura de repositorios, fluxo de orquestracao, MCPs utilizados (referencia linhas 49-51, 185-207) |

---

## 7. Riscos da Reuniao

| Risco | Probabilidade | Impacto | Mitigacao |
|-------|---------------|---------|-----------|
| Discussao abstrata demais sem deliverables concretos | Media | Alto | Manter agenda fixa com tempos cronometrados; cada topico deve gerar uma decisao documentada |
| Carlos nao trazer dados reais de metricas e processos | Media | Alto | Solicitar materiais com antecedencia minima de 3 dias uteis; enviar checklist do que e necessario |
| Divergencia sobre arquitetura (multi-tenant vs single-tenant) | Media | Medio | Sandro deve apresentar proposta pre-elaborada com pros/contras para votacao objetiva |
| Escopo creep no framework -- querer incluir tudo no MVP | Alta | Alto | Definir criterio claro: MVP = apenas modulo de recuperacao de vendas funcional (linha 55) |
| Falta de alinhamento sobre modelo de split financeiro | Media | Alto | Apresentar opcoes pre-definidas para facilitar decisao, nao discussao aberta |

---

## 8. Metricas de Sucesso da Reuniao

A CLA-02 sera considerada bem-sucedida se, ao final, os seguintes itens estiverem documentados:

1. **Arquitetura tecnica definida:** Decisao formal sobre multi-tenant ou single-tenant no Supabase, com justificativa tecnica.
2. **Escopo da oferta core documentado:** Lista exata de modulos inclusos no produto de entrada, com descricao funcional de cada um.
3. **Modelo de custos estimado:** Custo de infra por cliente (VPS, Supabase, tokens, provider) com margem calculada.
4. **Pipeline de desenvolvimento com datas intermediarias:** Cronograma detalhado do framework com marcos semanais dentro do prazo de 15 dias (linha 247).
5. **Responsaveis e entregas da semana seguinte atribuidos:** Cada participante sai com tasks claras e datas de entrega.

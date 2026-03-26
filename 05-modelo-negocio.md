# Modelo de Negocio

**Fonte:** CLA-01 | **Data:** 03/03/2026 | **Participantes:** Carlos, Illumi, Sandro, Flavio

---

## 1. Visao Geral da Operacao

Operacao de venda e entrega de automacoes WhatsApp via API oficial para infoprodutores e negocios tradicionais (linha 23). O modelo consiste em: webinario semanal para captacao de leads qualificados (linhas 1-5) -> reuniao de vendas com lead de alto nivel de consciencia (linhas 31-33) -> fechamento high ticket (linha 13) -> entrega via framework LangGraph padronizado (linhas 109, 173-175) -> upsell via esteira de produtos (linhas 23-27).

A premissa central e criar uma oferta replicavel que permita volume sem sacrificar personalizacao percebida pelo cliente (linhas 1, 15-17). A hiperpersonalizacao e tratada como commodity pela orquestracao de agentes (linha 49), permitindo que solucoes aparentemente customizadas sejam, na pratica, padronizadas internamente (linha 27).

---

## 2. Segmentos do Negocio

### Segmento 1 -- Automacao WhatsApp (Core)

| Atributo | Detalhe |
|---|---|
| **Descricao** | Recuperacao de vendas, follow-up, disparo via API oficial do WhatsApp |
| **Estado Atual** | Operacional -- projetos Joao, Clarissa e Brion em execucao (linhas 45-47, 63-65) |
| **Maturidade** | 3/5 |
| **Potencial** | Alto |
| **Evidencias** | Agente de recuperacao de vendas ja entregue a clientes (linhas 41-43). Follow-up com WhatsApp oficial como segundo produto da esteira (linha 43). Ecossistema de mais de nove prompts operando no projeto Joao (linha 51). Pivotagem Joao -> Brion executada em menos de duas horas (linhas 65-66). |

### Segmento 2 -- Webinario/Comercial

| Atributo | Detalhe |
|---|---|
| **Descricao** | Captacao via webinario semanal gravado, geracao de reunioes qualificadas |
| **Estado Atual** | Em estruturacao -- Carlos em mentoria com especialista (linhas 5-7) |
| **Maturidade** | 2/5 |
| **Potencial** | Alto |
| **Evidencias** | Estrategia de webinario semanal definida (linhas 1-5). Mentor com case de R$ 300.000/mes de faturamento (linha 9). Direcionamento completo: oferta, mecanismo unico, script de reuniao (linha 7). Meta de 10 reunioes qualificadas por webinario (linha 31). |

### Segmento 3 -- Framework/Plataforma

| Atributo | Detalhe |
|---|---|
| **Descricao** | Framework LangGraph replicavel entre clientes, com banco de dados compartilhado e agentes especializados |
| **Estado Atual** | Conceitual -- decisao tomada nesta chamada (linhas 109, 173) |
| **Maturidade** | 1/5 |
| **Potencial** | Alto |
| **Evidencias** | Decisao explicita de criar framework (linha 109). Repositorio Git a ser criado (linha 173). Pipeline de desenvolvimento com prazo de ~15 dias proposto (linhas 177-178). Arquitetura multi-projeto com Supabase compartilhado ja validada parcialmente na Clarissa (linhas 201-205). |

---

## 3. Estrutura de Dados e Ferramentas

| Ferramenta | Funcao | Status | API Disponivel | Observacoes |
|---|---|---|---|---|
| **LangGraph** | Orquestracao de agentes | Funcional | Sim | Base tecnica do framework. Mais estavel que N8N (linha 53). Permite uso de qualquer LLM (linhas 221, 231). |
| **Supabase** | Banco de dados compartilhado | Funcional | Sim | Armazena prompts, tabelas e contexto de clientes (linha 57). Compartilhado entre projetos (linha 189). |
| **Claude Code** | Desenvolvimento e manutencao | Funcional | Sim | Agentes especializados para manutencao, deploy e pivotagem de projetos (linhas 49-51, 65). |
| **N8N** | Orquestracao legada | Com limitacoes | Sim | Em migracao para LangGraph (linhas 51-53, 67). Nao escala para o modelo proposto. |
| **ManyChat** | Provider WhatsApp | Funcional | Sim | Custo alto. Funciona como interface de gestao para o cliente (linhas 89, 103-105). |
| **Data Crazy** | Provider WhatsApp | Funcional | Sim | 50% mais barato que ManyChat para disparo (linha 95). Conecta numero da API oficial (linha 99). |
| **WhatsApp API Oficial** | Canal de comunicacao | Funcional | Sim | Via Meta Developer (linha 105). Risco de bloqueio de numeros (linha 67). |
| **Grok 4.1** | LLM | Funcional | Sim | Bom custo-beneficio (linha 73). Dobro da janela de contexto (linha 217). Nao suporta system prompt nativo (linhas 223-229). |
| **Gemini 3** | LLM | Em avaliacao | Sim | Promissor mas com instabilidade recente (linha 71). |
| **GPT (OpenAI)** | LLM fallback | Funcional | Sim | Referencia de mercado. Usado como fallback na configuracao multi-LLM (linhas 241-243). |

---

## 4. Modelo Financeiro

| Item | Valor | Fonte | Observacao |
|---|---|---|---|
| **Ticket referencia (mentor)** | R$ 20.000 por automacao | linha 13 | Referencia do mentor de Carlos; a confirmar com dados reais da operacao |
| **Ticket anterior Carlos** | R$ 500 a R$ 4.500 por automacao | linha 7 | Antes da mentoria |
| **Faturamento referencia (mentor)** | R$ 300.000/mes | linha 9 | Case do mentor vendendo para medicos |
| **Custo tokens total estimado** | ~R$ 5.000/mes | linhas 237-239 | Estimativa agregada de todos os clientes; a confirmar com dados reais |
| **Custo tokens Joao** | ~R$ 3.000/mes | linha 239 | Projeto individual mais caro; a confirmar com dados reais |
| **Data Crazy vs ManyChat** | 50% mais barato para disparo | linha 95 | Reducao direta de custo operacional |
| **Esteira de produtos** | Automacoes adicionais de R$ 15.000 a R$ 20.000 | linhas 23-25 | Upsell apos primeira entrega com resultado comprovado |

**Nota:** Os valores de ticket de R$ 20.000 sao baseados na referencia do mentor (linha 13). Os valores reais praticados por Carlos ainda nao foram definidos nesta chamada. Custos de tokens sao estimativas mencionadas em conversa (linhas 237-239) e precisam de validacao com dados de billing.

---

## 5. Limitacoes Identificadas

| # | Limitacao | Impacto | Evidencia | Mitigacao Proposta |
|---|---|---|---|---|
| L01 | Carlos nao tem capacidade de execucao sozinha | Gargalo na entrega com volume crescente | linha 19 | Formacao de time tecnico (Illumi, Sandro, Flavio) |
| L02 | N8N nao escala para o modelo proposto | Manutencao manual excessiva, instabilidade | linhas 51-53 | Migracao para LangGraph como base do framework |
| L03 | Grok nao suporta system prompt nativo | Impossibilita prompt dinamico direto | linhas 223-229 | LangGraph abstrai a limitacao (linha 231) |
| L04 | Risco de bloqueio de numeros WhatsApp | Interrupcao da operacao do cliente | linha 67-68 | Ainda sem mitigacao definida nesta chamada |
| L05 | Custo de tokens pode comprometer margem | R$ 5.000/mes sem repasse ao cliente | linhas 237-239 | Uso de modelos mais baratos (Grok) e repasse ao cliente (linha 237) |
| L06 | Gemini 3 com instabilidade recente | Risco de depender de LLM unica | linha 71 | Fallback multi-LLM no LangGraph (linhas 241-243) |
| L07 | Vacilo no atendimento perde cliente high ticket | Perda irreversivel de receita e indicacoes | linhas 113-121 | Agente de feedback/CS automatizado (linhas 139-143) |

---

## 6. Evolucao entre Chamadas

N/A -- Primeira chamada (CLA-01). Este documento serve como baseline para comparacao com chamadas futuras.

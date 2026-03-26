# Mapa de Stakeholders — CLA-01

**Fonte:** CLA-01 | **Data:** 03/03/2026 | **Participantes:** Carlos, Illumi, Sandro, Flavio

---

## 1. Stakeholders Internos

| Nome    | Papel                    | Responsabilidades Principais                                                                                      | Referencia         |
|---------|--------------------------|-------------------------------------------------------------------------------------------------------------------|--------------------|
| Carlos  | Consultor / Vendedor     | Captacao de clientes via webinario semanal, conduccao de reunioes de vendas, relacionamento pos-venda, feedback operacional para o time tecnico | linhas 1-5, 175    |
| Illumi  | Orquestracao Tecnica     | Coordenacao geral do framework, arquitetura de agentes, deploy de projetos, integracao de MCPs, narrador principal da chamada | linhas 45-57, 173  |
| Sandro  | Arquiteto LangGraph      | Definicao de grafos, modulos e skills no LangGraph, aplicacao de PDD ao framework                                 | linha 175           |
| Flavio  | Desenvolvimento / PDD    | Aplicacao de PDD, desenvolvimento de modulos do framework, construcao de agentes especializados                   | linhas 49, 175      |

---

## 2. Stakeholders Externos

| Nome / Entidade         | Tipo                  | Relacao com o Framework                                                                                          | Referencia         |
|-------------------------|-----------------------|------------------------------------------------------------------------------------------------------------------|--------------------|
| Mentor do Carlos        | Consultoria           | Referencia de modelo de negocio; case do irmao que faturou R$300k/mes vendendo IA para medicos; orienta estrategia de webinario, oferta e script de vendas | linhas 5, 9-11     |
| Clientes do Carlos      | Clientes finais       | Infoprodutores e negocios tradicionais que consomem automacoes WhatsApp API oficial; publico-alvo da oferta padronizada | linhas 23, 31      |
| Matheus (Recflow)       | Parceiro / Projeto    | Operacao em andamento com LangGraph; citado como caso de narrativa de "projeto milionario" sem retorno concreto imediato | linhas 45-47, 163-165 |
| Clarissa                | Cliente / Projeto     | Possui dashboard + apps (Botox, FitFace); exemplo concreto de arquitetura multi-projeto com contexto compartilhado; validacao do agente de feedback | linhas 47, 141, 201-205 |
| Joao                    | Projeto / Referencia  | Agente de WhatsApp com LangGraph, mais de nove prompts, ecossistema completo com SSH/VPS/PM2/Supabase; base para pivotagem do Brion | linhas 47, 51, 63-65 |
| Bruno (Brion)           | Cliente / Projeto     | Sommelier de vinho; projeto pivotado a partir do Joao em ~2 horas, demonstrando capacidade de replicacao do framework | linhas 63-65       |
| Rodrigo                 | Cliente               | Utiliza relatorios quantificaveis gerados pelo sistema de contexto persistente dos agentes                        | linhas 215-216     |
| Joao Pedro              | Referencia            | Modelo de referencia para a Data Crazy como provider de API oficial WhatsApp                                      | linha 93           |

---

## 3. Mapa de Influencia / Interesse

```
                          ALTO INTERESSE
                               |
                               |
          Carlos               |           Illumi
       (consultor/vendedor)    |        (orquestracao)
       Alta influencia         |        Alta influencia
       Alto interesse          |        Alto interesse
                               |
                               |
          Mentor do Carlos     |           Sandro
       (consultoria externa)   |        (arquitetura)
       Alta influencia         |        Alta influencia
       Medio interesse         |        Alto interesse
                               |
  ALTA INFLUENCIA -------------|------------- BAIXA INFLUENCIA
                               |
          Flavio               |           Matheus (Recflow)
       (PDD/desenvolvimento)   |        (parceiro/projeto)
       Media influencia        |        Baixa influencia
       Alto interesse          |        Medio interesse
                               |
          Clarissa / Joao      |           Bruno (Brion)
       (projetos referencia)   |        (cliente novo)
       Baixa influencia        |        Baixa influencia
       Medio interesse         |        Baixo interesse
                               |
                          BAIXO INTERESSE
```

**Quadrante Alto-Alto (Gerenciar de perto):** Carlos, Illumi, Sandro. Sao os decisores e executores diretos do framework. Todas as decisoes tecnicas e comerciais passam por eles (linhas 173-179).

**Quadrante Alto-Medio (Manter satisfeito):** Mentor do Carlos. Alta influencia indireta sobre o modelo de negocio e precificacao, mas nao participa da execucao tecnica (linhas 5, 9-11).

**Quadrante Medio-Alto (Manter informado):** Flavio. Executa desenvolvimento conforme direcionamento de Illumi e Sandro, com interesse direto no sucesso do framework (linhas 49, 175).

**Quadrante Baixo-Medio (Monitorar):** Matheus (Recflow), Clarissa, Joao. Sao projetos ativos que validam e alimentam o framework, mas nao influenciam decisoes estrategicas diretamente (linhas 45-47, 163-165, 201-205).

**Quadrante Baixo-Baixo (Informar quando relevante):** Bruno (Brion), Rodrigo, Joao Pedro. Sao referencias pontuais ou clientes em estagio inicial cuja participacao e passiva (linhas 63-65, 93, 215-216).

---

## 4. Necessidades por Stakeholder

### 4.1 Carlos (Consultor / Vendedor)

| Dimensao       | Detalhe                                                                                                   |
|----------------|-----------------------------------------------------------------------------------------------------------|
| O que precisa  | Framework funcional e replicavel para entregar automacoes com velocidade e qualidade; oferta padronizada que sustente high ticket (~R$20k); esteira de upsell pos-venda (linhas 1, 17, 23-25) |
| O que oferece  | Fluxo continuo de clientes via webinario semanal; feedback operacional sobre dores e expectativas dos clientes; validacao comercial da oferta (linhas 1-5, 175) |
| Prioridades    | 1. Entrega rapida e confiavel para manter reputacao (linhas 113, 121). 2. Atendimento pos-venda impecavel para viabilizar recorrencia (linhas 125-131). 3. Independencia operacional — valor fechado, sem sociedade (linhas 151-155) |

### 4.2 Illumi (Orquestracao Tecnica)

| Dimensao       | Detalhe                                                                                                   |
|----------------|-----------------------------------------------------------------------------------------------------------|
| O que precisa  | Definicao clara de escopo e modulos do framework; feedback continuo de Carlos sobre necessidades dos clientes; colaboracao de Sandro na arquitetura LangGraph (linhas 173-175, 179-183) |
| O que oferece  | Coordenacao tecnica do framework; experiencia comprovada em orquestracao de agentes (Joao, Clarissa, Recflow); capacidade de pivotagem rapida entre projetos (linhas 45-57, 63-65) |
| Prioridades    | 1. Arquitetura multi-projeto com contexto compartilhado (linhas 185-207). 2. Automacao de processos manuais via agentes (linhas 49-51). 3. Reducao de custos de tokens com modelos alternativos (linhas 239-243) |

### 4.3 Sandro (Arquiteto LangGraph)

| Dimensao       | Detalhe                                                                                                   |
|----------------|-----------------------------------------------------------------------------------------------------------|
| O que precisa  | Requisitos claros dos modulos e skills necessarios; acesso ao repositorio Git; alinhamento com Illumi sobre padrao de grafos e integracao com Supabase (linhas 175, 179) |
| O que oferece  | Expertise em arquitetura LangGraph; definicao de grafos, modulos e skills reutilizaveis; aplicacao de PDD ao processo de desenvolvimento (linha 175) |
| Prioridades    | 1. Estruturar os grafos base do framework em 7 dias (linhas 175, 177). 2. Definir padrao de modulos replicaveis (linhas 79-83). 3. Garantir estabilidade da arquitetura LangGraph (linha 53) |

### 4.4 Flavio (Desenvolvimento / PDD)

| Dimensao       | Detalhe                                                                                                   |
|----------------|-----------------------------------------------------------------------------------------------------------|
| O que precisa  | Especificacao tecnica dos modulos a desenvolver; acesso ao repositorio e ambiente de desenvolvimento; direcionamento de Sandro sobre padrao PDD (linhas 49, 175) |
| O que oferece  | Capacidade de desenvolvimento de modulos e agentes especializados; aplicacao pratica de PDD nos projetos; construcao de agentes para operacoes internas (linhas 49, 175) |
| Prioridades    | 1. Implementar modulos conforme arquitetura definida por Sandro (linha 175). 2. Aplicar PDD de forma consistente (linha 175). 3. Entregar dentro do prazo de 7 dias de desenvolvimento (linhas 177-179) |

"""Node de engenharia de prompts.

Agente que absorve a problematica do cliente e adapta os prompts
necessarios para cada modulo do framework (T009).
"""

from __future__ import annotations

from langchain_core.messages import SystemMessage, AIMessage

from illumi.state import IllumiState
from illumi.llm.multi_model import LLMFallbackChain
from illumi.config import get_config

PROMPT_ENGINEER_SYSTEM_PROMPT = """Voce e um engenheiro de prompts especializado em automacoes de WhatsApp.
Sua funcao e absorver a problematica do cliente e gerar/adaptar prompts otimizados
para cada modulo do framework Illumi.

Modulos para os quais voce gera prompts:
1. sales_recovery - Recuperacao de vendas
2. followup - Follow-up automatizado
3. dispatch - Disparo de campanhas
4. cs_feedback - Customer Success

Ao receber informacoes sobre o negocio do cliente, voce deve:
1. Entender o segmento e tom de voz
2. Identificar os produtos/servicos principais
3. Mapear as dores do publico-alvo
4. Gerar prompts otimizados para cada modulo solicitado

Formato de saida para cada prompt:
---
MODULO: [nome_do_modulo]
ROLE: system
PROMPT:
[conteudo do prompt]
---

Contexto do projeto:
{cloud_md}"""


async def prompt_engineer_node(state: IllumiState) -> dict:
    """Gera ou adapta prompts para os modulos do framework."""
    config = get_config()
    llm_chain = LLMFallbackChain(config)
    llm = llm_chain.get_fallback_llm()

    cloud_md = state.get("cloud_md", "")

    system_msg = PROMPT_ENGINEER_SYSTEM_PROMPT.format(cloud_md=cloud_md)

    messages = [SystemMessage(content=system_msg)] + list(state.get("messages", []))

    response = await llm.ainvoke(messages)

    return {
        "messages": [AIMessage(content=response.content)],
        "current_module": "prompt_engineer",
    }

"""Node de recuperacao de vendas - modulo core do framework.

Processa eventos de carrinho abandonado, pagamento falho e checkout incompleto,
gerando mensagens personalizadas via WhatsApp para recuperar a venda.
"""

from __future__ import annotations

from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

from illumi.state import IllumiState
from illumi.llm.multi_model import LLMFallbackChain
from illumi.config import get_config

SALES_RECOVERY_SYSTEM_PROMPT = """Voce e um especialista em recuperacao de vendas via WhatsApp.
Seu objetivo e recuperar vendas perdidas de forma natural, empatica e persuasiva.

Diretrizes:
- Seja empático e nao agressivo
- Use o nome do contato quando disponivel
- Mencione o produto/servico especifico quando possivel
- Ofereca ajuda genuina, nao pressao
- Mantenha mensagens curtas e diretas (WhatsApp nao e email)
- Use no maximo 2-3 paragrafos
- Nao use emojis em excesso (maximo 1-2 por mensagem)
- Adapte o tom ao segmento do negocio

Contexto do projeto/negocio:
{cloud_md}

Dados da recuperacao:
{recovery_data}

Prompts customizados do cliente:
{custom_prompt}"""


async def sales_recovery_node(state: IllumiState) -> dict:
    """Gera mensagem de recuperacao de venda personalizada."""
    config = get_config()
    llm_chain = LLMFallbackChain(config)
    llm = llm_chain.get_fallback_llm()

    cloud_md = state.get("cloud_md", "")
    recovery_data = state.get("recovery_data", {})
    active_prompts = state.get("active_prompts", {})
    custom_prompt = active_prompts.get("sales_recovery", "Sem prompt customizado")

    system_msg = SALES_RECOVERY_SYSTEM_PROMPT.format(
        cloud_md=cloud_md,
        recovery_data=str(recovery_data),
        custom_prompt=custom_prompt,
    )

    messages = [SystemMessage(content=system_msg)] + list(state.get("messages", []))

    response = await llm.ainvoke(messages)

    return {
        "messages": [AIMessage(content=response.content)],
        "current_module": "sales_recovery",
    }

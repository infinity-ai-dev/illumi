"""Node de follow-up automatizado.

Gerencia sequencias de follow-up pos-venda, pos-webinario e pos-reuniao.
"""

from __future__ import annotations

from langchain_core.messages import SystemMessage, AIMessage

from illumi.state import IllumiState
from illumi.llm.multi_model import LLMFallbackChain
from illumi.config import get_config

FOLLOWUP_SYSTEM_PROMPT = """Voce e um especialista em follow-up via WhatsApp.
Seu objetivo e manter o relacionamento com o cliente ativo e engajado.

Diretrizes:
- Adapte a mensagem ao estagio do follow-up (primeiro contato, segundo, terceiro...)
- Seja genuino e nao robotico
- Gere valor em cada mensagem (dica, insight, resultado)
- Mantenha mensagens curtas
- Nao repita a mesma abordagem
- Pergunte sobre resultados obtidos quando aplicavel

Contexto do projeto/negocio:
{cloud_md}

Dados do follow-up:
{followup_data}

Prompt customizado:
{custom_prompt}"""


async def followup_node(state: IllumiState) -> dict:
    """Gera mensagem de follow-up personalizada."""
    config = get_config()
    llm_chain = LLMFallbackChain(config)
    llm = llm_chain.get_fallback_llm()

    cloud_md = state.get("cloud_md", "")
    followup_data = state.get("followup_data", {})
    active_prompts = state.get("active_prompts", {})
    custom_prompt = active_prompts.get("followup", "Sem prompt customizado")

    system_msg = FOLLOWUP_SYSTEM_PROMPT.format(
        cloud_md=cloud_md,
        followup_data=str(followup_data),
        custom_prompt=custom_prompt,
    )

    messages = [SystemMessage(content=system_msg)] + list(state.get("messages", []))

    response = await llm.ainvoke(messages)

    return {
        "messages": [AIMessage(content=response.content)],
        "current_module": "followup",
    }

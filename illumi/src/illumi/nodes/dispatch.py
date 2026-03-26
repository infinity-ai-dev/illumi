"""Node de disparo de campanhas.

Gerencia envio de mensagens em massa via WhatsApp API oficial,
com suporte a templates e segmentacao por tags/estagios.
"""

from __future__ import annotations

from langchain_core.messages import SystemMessage, AIMessage

from illumi.state import IllumiState
from illumi.llm.multi_model import LLMFallbackChain
from illumi.config import get_config

DISPATCH_SYSTEM_PROMPT = """Voce e um especialista em campanhas de disparo via WhatsApp.
Seu objetivo e criar mensagens de campanha eficazes e conformes com as politicas da Meta.

Diretrizes:
- Mensagens devem seguir as politicas do WhatsApp Business API
- Use templates aprovados quando necessario
- Personalize com o nome do contato
- Mantenha mensagens dentro do limite de caracteres
- Segmente por publico adequado
- Inclua call-to-action claro
- Respeite janela de 24h para mensagens de marketing

Contexto do projeto/negocio:
{cloud_md}

Dados da campanha:
{dispatch_data}

Prompt customizado:
{custom_prompt}"""


async def dispatch_node(state: IllumiState) -> dict:
    """Gera conteudo para campanha de disparo."""
    config = get_config()
    llm_chain = LLMFallbackChain(config)
    llm = llm_chain.get_fallback_llm()

    cloud_md = state.get("cloud_md", "")
    dispatch_data = state.get("dispatch_data", {})
    active_prompts = state.get("active_prompts", {})
    custom_prompt = active_prompts.get("dispatch", "Sem prompt customizado")

    system_msg = DISPATCH_SYSTEM_PROMPT.format(
        cloud_md=cloud_md,
        dispatch_data=str(dispatch_data),
        custom_prompt=custom_prompt,
    )

    messages = [SystemMessage(content=system_msg)] + list(state.get("messages", []))

    response = await llm.ainvoke(messages)

    return {
        "messages": [AIMessage(content=response.content)],
        "current_module": "dispatch",
    }

"""Node de roteamento - decide qual modulo do framework processar a mensagem."""

from __future__ import annotations

from langchain_core.messages import SystemMessage, HumanMessage

from illumi.state import IllumiState
from illumi.llm.multi_model import LLMFallbackChain
from illumi.config import get_config

ROUTER_SYSTEM_PROMPT = """Voce e o roteador inteligente do framework Illumi.
Sua funcao e analisar a mensagem recebida e determinar qual modulo deve processar.

Modulos disponiveis:
- sales_recovery: Recuperacao de vendas (carrinho abandonado, pagamento falho, checkout incompleto)
- followup: Follow-up automatizado (pos-venda, pos-webinario, pos-reuniao)
- dispatch: Disparo de campanhas e mensagens em massa
- prompt_engineer: Estruturacao e adaptacao de prompts para o contexto do cliente
- cs_feedback: Customer Success - feedback e comunicacao proativa com o cliente

Contexto do projeto:
{cloud_md}

Responda APENAS com o nome do modulo (ex: sales_recovery). Nada mais."""


async def router_node(state: IllumiState) -> dict:
    """Analisa a mensagem e roteia para o modulo apropriado."""
    config = get_config()
    llm_chain = LLMFallbackChain(config)
    llm = llm_chain.get_fallback_llm()

    cloud_md = state.get("cloud_md", "Sem contexto adicional")
    messages = [
        SystemMessage(content=ROUTER_SYSTEM_PROMPT.format(cloud_md=cloud_md)),
        HumanMessage(content=f"Mensagem do contato {state.get('contact_name', 'desconhecido')} "
                     f"({state.get('contact_phone', '')}): "
                     f"{state['messages'][-1].content if state['messages'] else 'sem mensagem'}"),
    ]

    response = await llm.ainvoke(messages)
    intent = response.content.strip().lower()

    valid_modules = {"sales_recovery", "followup", "dispatch", "prompt_engineer", "cs_feedback"}
    if intent not in valid_modules:
        intent = "sales_recovery"  # fallback para o modulo core

    return {
        "intent": intent,
        "current_module": intent,
        "llm_model": config.default_model,
    }

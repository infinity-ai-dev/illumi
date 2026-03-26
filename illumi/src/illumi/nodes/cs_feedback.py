"""Node de Customer Success / Feedback automatizado.

Monitora alteracoes feitas nos projetos dos clientes e envia
resumos em linguagem natural via WhatsApp (T011).
Validado no projeto da Clarissa (CLA-01, linha 141).
"""

from __future__ import annotations

from langchain_core.messages import SystemMessage, AIMessage

from illumi.state import IllumiState
from illumi.llm.multi_model import LLMFallbackChain
from illumi.config import get_config

CS_FEEDBACK_SYSTEM_PROMPT = """Voce e um agente de Customer Success do framework Illumi.
Sua funcao e manter o cliente informado sobre o andamento do trabalho
de forma proativa, em linguagem acessivel e amigavel.

Diretrizes:
- Traduza alteracoes tecnicas para linguagem que o cliente entende
- Seja breve e objetivo
- Mostre progresso e resultados
- Faca o cliente se sentir visto e lembrado
- Use tom profissional mas caloroso
- Nao use jargoes tecnicos
- Agrupe alteracoes por categoria quando houver muitas

Formato sugerido:
"Ola [nome]! Segue um resumo das alteracoes de hoje:
- [alteracao 1 em linguagem simples]
- [alteracao 2 em linguagem simples]
Qualquer duvida estou a disposicao!"

Contexto do projeto:
{cloud_md}

Changelog recente:
{changelog}"""


async def cs_feedback_node(state: IllumiState) -> dict:
    """Gera resumo de alteracoes em linguagem natural para o cliente."""
    config = get_config()
    llm_chain = LLMFallbackChain(config)
    llm = llm_chain.get_fallback_llm()

    cloud_md = state.get("cloud_md", "")
    metadata = state.get("metadata", {})
    changelog = metadata.get("changelog", "Sem alteracoes recentes")

    system_msg = CS_FEEDBACK_SYSTEM_PROMPT.format(
        cloud_md=cloud_md,
        changelog=str(changelog),
    )

    messages = [SystemMessage(content=system_msg)] + list(state.get("messages", []))

    response = await llm.ainvoke(messages)

    return {
        "messages": [AIMessage(content=response.content)],
        "current_module": "cs_feedback",
    }

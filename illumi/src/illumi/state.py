"""Estado compartilhado do grafo LangGraph do Illumi."""

from __future__ import annotations

from typing import Annotated, Literal
from typing_extensions import TypedDict

from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage


class IllumiState(TypedDict):
    """Estado principal do grafo de orquestracao Illumi.

    Campos:
        messages: historico de mensagens da conversa (LangGraph message reducer)
        tenant_id: identificador do tenant/cliente
        project_id: identificador do projeto ativo
        contact_phone: telefone do contato na conversa
        contact_name: nome do contato
        current_module: modulo ativo no momento
        intent: intencao detectada pelo router
        cloud_md: contexto do projeto em markdown
        active_prompts: prompts ativos carregados do Supabase
        recovery_data: dados da campanha de recuperacao de vendas
        dispatch_data: dados da campanha de disparo
        followup_data: dados da sequencia de follow-up
        llm_model: modelo LLM em uso
        metadata: dados extras
    """
    messages: Annotated[list[BaseMessage], add_messages]
    tenant_id: str
    project_id: str
    contact_phone: str
    contact_name: str
    current_module: Literal[
        "router",
        "sales_recovery",
        "followup",
        "dispatch",
        "prompt_engineer",
        "cs_feedback",
    ] | None
    intent: str
    cloud_md: str
    active_prompts: dict[str, str]
    recovery_data: dict
    dispatch_data: dict
    followup_data: dict
    llm_model: str
    metadata: dict

"""Tools de integracao com Supabase para o framework Illumi."""

from __future__ import annotations

from langchain_core.tools import tool
from supabase import create_client, Client

from illumi.config import get_config


def get_supabase_client() -> Client:
    config = get_config()
    return create_client(config.supabase.url, config.supabase.service_key)


@tool
def load_tenant_config(tenant_id: str) -> dict:
    """Carrega a configuracao completa de um tenant incluindo projetos e prompts."""
    sb = get_supabase_client()
    tenant = sb.table("tenants").select("*").eq("id", tenant_id).single().execute()
    projects = sb.table("projects").select("*").eq("tenant_id", tenant_id).eq("status", "active").execute()
    return {
        "tenant": tenant.data,
        "projects": projects.data,
    }


@tool
def load_project_prompts(project_id: str, module: str) -> list[dict]:
    """Carrega os prompts ativos de um modulo especifico de um projeto."""
    sb = get_supabase_client()
    result = (
        sb.table("prompts")
        .select("*")
        .eq("project_id", project_id)
        .eq("module", module)
        .eq("active", True)
        .order("version", desc=True)
        .execute()
    )
    return result.data


@tool
def save_message(
    conversation_id: str,
    tenant_id: str,
    direction: str,
    content: str,
    message_type: str = "text",
    llm_model: str | None = None,
    tokens_input: int = 0,
    tokens_output: int = 0,
) -> dict:
    """Salva uma mensagem no historico da conversa."""
    sb = get_supabase_client()
    result = sb.table("messages").insert({
        "conversation_id": conversation_id,
        "tenant_id": tenant_id,
        "direction": direction,
        "content": content,
        "message_type": message_type,
        "llm_model": llm_model,
        "llm_tokens_input": tokens_input,
        "llm_tokens_output": tokens_output,
    }).execute()
    return result.data[0]


@tool
def get_or_create_conversation(
    tenant_id: str,
    project_id: str,
    contact_phone: str,
    contact_name: str = "",
) -> dict:
    """Busca conversa ativa ou cria uma nova para o contato."""
    sb = get_supabase_client()
    existing = (
        sb.table("conversations")
        .select("*")
        .eq("tenant_id", tenant_id)
        .eq("contact_phone", contact_phone)
        .eq("status", "active")
        .limit(1)
        .execute()
    )
    if existing.data:
        return existing.data[0]
    result = sb.table("conversations").insert({
        "tenant_id": tenant_id,
        "project_id": project_id,
        "contact_phone": contact_phone,
        "contact_name": contact_name,
    }).execute()
    return result.data[0]


@tool
def get_contact(tenant_id: str, phone: str) -> dict | None:
    """Busca informacoes de um contato pelo telefone."""
    sb = get_supabase_client()
    result = (
        sb.table("contacts")
        .select("*")
        .eq("tenant_id", tenant_id)
        .eq("phone", phone)
        .limit(1)
        .execute()
    )
    return result.data[0] if result.data else None


@tool
def upsert_contact(
    tenant_id: str,
    phone: str,
    name: str = "",
    stage: str = "lead",
    tags: list[str] | None = None,
) -> dict:
    """Cria ou atualiza um contato no CRM."""
    sb = get_supabase_client()
    data = {
        "tenant_id": tenant_id,
        "phone": phone,
        "name": name,
        "stage": stage,
    }
    if tags:
        data["tags"] = tags
    result = sb.table("contacts").upsert(data, on_conflict="tenant_id,phone").execute()
    return result.data[0]


@tool
def log_agent_execution(
    tenant_id: str,
    agent_type: str,
    llm_model: str,
    tokens_input: int = 0,
    tokens_output: int = 0,
    cost_usd: float = 0.0,
    duration_ms: int = 0,
    success: bool = True,
    project_id: str | None = None,
    error_message: str | None = None,
) -> dict:
    """Registra a execucao de um agente para tracking de custos e performance."""
    sb = get_supabase_client()
    result = sb.table("agent_executions").insert({
        "tenant_id": tenant_id,
        "project_id": project_id,
        "agent_type": agent_type,
        "llm_model": llm_model,
        "tokens_input": tokens_input,
        "tokens_output": tokens_output,
        "cost_usd": cost_usd,
        "duration_ms": duration_ms,
        "success": success,
        "error_message": error_message,
    }).execute()
    return result.data[0]


@tool
def get_pending_recovery_events(tenant_id: str, limit: int = 10) -> list[dict]:
    """Busca eventos de recuperacao de vendas pendentes para processar."""
    sb = get_supabase_client()
    result = (
        sb.table("sales_recovery_events")
        .select("*, sales_recovery_campaigns(*)")
        .eq("tenant_id", tenant_id)
        .eq("status", "pending")
        .order("created_at")
        .limit(limit)
        .execute()
    )
    return result.data


@tool
def update_recovery_event_status(event_id: str, status: str, recovered_value: float | None = None) -> dict:
    """Atualiza o status de um evento de recuperacao de vendas."""
    sb = get_supabase_client()
    data: dict = {"status": status}
    if status == "processing":
        data["processed_at"] = "now()"
    if status == "converted" and recovered_value is not None:
        data["converted_at"] = "now()"
        data["recovered_value"] = recovered_value
    result = sb.table("sales_recovery_events").update(data).eq("id", event_id).execute()
    return result.data[0]

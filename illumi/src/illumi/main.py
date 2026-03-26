"""Entrypoint principal do framework Illumi.

Processa mensagens recebidas via webhook do WhatsApp,
orquestra os agentes e envia a resposta.
"""

from __future__ import annotations

import asyncio
from langchain_core.messages import HumanMessage

from illumi.graph import illumi_graph
from illumi.state import IllumiState
from illumi.tools.supabase_tools import (
    get_or_create_conversation,
    load_project_prompts,
    load_tenant_config,
    save_message,
    log_agent_execution,
    get_contact,
)
from illumi.tools.whatsapp import send_whatsapp_message


async def process_incoming_message(
    tenant_id: str,
    project_id: str,
    contact_phone: str,
    contact_name: str,
    message_text: str,
    cloud_md: str = "",
) -> str:
    """Processa uma mensagem recebida e retorna a resposta gerada.

    Fluxo:
    1. Busca/cria conversa no Supabase
    2. Carrega prompts do projeto
    3. Executa o grafo LangGraph (router -> modulo)
    4. Salva mensagens e envia resposta via WhatsApp
    """
    # Buscar/criar conversa
    conversation = get_or_create_conversation.invoke({
        "tenant_id": tenant_id,
        "project_id": project_id,
        "contact_phone": contact_phone,
        "contact_name": contact_name,
    })

    # Salvar mensagem recebida
    save_message.invoke({
        "conversation_id": conversation["id"],
        "tenant_id": tenant_id,
        "direction": "inbound",
        "content": message_text,
    })

    # Carregar prompts ativos
    prompts = {}
    for module in ["sales_recovery", "followup", "dispatch", "cs_feedback"]:
        module_prompts = load_project_prompts.invoke({
            "project_id": project_id,
            "module": module,
        })
        if module_prompts:
            prompts[module] = module_prompts[0].get("content", "")

    # Montar estado inicial
    initial_state: IllumiState = {
        "messages": [HumanMessage(content=message_text)],
        "tenant_id": tenant_id,
        "project_id": project_id,
        "contact_phone": contact_phone,
        "contact_name": contact_name,
        "current_module": None,
        "intent": "",
        "cloud_md": cloud_md,
        "active_prompts": prompts,
        "recovery_data": {},
        "dispatch_data": {},
        "followup_data": {},
        "llm_model": "",
        "metadata": {},
    }

    # Executar grafo
    result = await illumi_graph.ainvoke(initial_state)

    # Extrair resposta
    response_text = ""
    if result.get("messages"):
        last_msg = result["messages"][-1]
        response_text = last_msg.content

    # Salvar resposta no Supabase
    save_message.invoke({
        "conversation_id": conversation["id"],
        "tenant_id": tenant_id,
        "direction": "outbound",
        "content": response_text,
        "llm_model": result.get("llm_model", ""),
    })

    # Enviar via WhatsApp
    send_whatsapp_message.invoke({
        "phone": contact_phone,
        "message": response_text,
    })

    return response_text


async def process_recovery_event(
    tenant_id: str,
    project_id: str,
    contact_phone: str,
    contact_name: str,
    event_type: str,
    event_data: dict,
    cloud_md: str = "",
) -> str:
    """Processa um evento de recuperacao de vendas.

    Chamado quando um evento como carrinho abandonado e detectado.
    """
    message = f"Evento de {event_type} detectado para o contato {contact_name}"

    initial_state: IllumiState = {
        "messages": [HumanMessage(content=message)],
        "tenant_id": tenant_id,
        "project_id": project_id,
        "contact_phone": contact_phone,
        "contact_name": contact_name,
        "current_module": "sales_recovery",
        "intent": "sales_recovery",
        "cloud_md": cloud_md,
        "active_prompts": {},
        "recovery_data": {
            "event_type": event_type,
            **event_data,
        },
        "dispatch_data": {},
        "followup_data": {},
        "llm_model": "",
        "metadata": {},
    }

    result = await illumi_graph.ainvoke(initial_state)

    response_text = ""
    if result.get("messages"):
        response_text = result["messages"][-1].content

    send_whatsapp_message.invoke({
        "phone": contact_phone,
        "message": response_text,
    })

    return response_text


if __name__ == "__main__":
    # Exemplo de uso para testes
    asyncio.run(process_incoming_message(
        tenant_id="test-tenant",
        project_id="test-project",
        contact_phone="5511999999999",
        contact_name="Teste",
        message_text="Ola, quero saber mais sobre o produto",
        cloud_md="Negocio de infoprodutos focado em marketing digital",
    ))

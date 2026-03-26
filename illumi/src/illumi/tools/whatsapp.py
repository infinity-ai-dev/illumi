"""Tools de integracao com WhatsApp API (Data Crazy / ManyChat).

Suporta Data Crazy (50% mais barato) e ManyChat como providers.
"""

from __future__ import annotations

import httpx
from langchain_core.tools import tool

from illumi.config import get_config


def _get_whatsapp_client() -> tuple[str, dict[str, str], str]:
    """Retorna (base_url, headers, provider) com base na config."""
    config = get_config()
    wa = config.whatsapp
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {wa.api_key}",
    }
    return wa.api_url, headers, wa.provider


@tool
def send_whatsapp_message(phone: str, message: str) -> dict:
    """Envia uma mensagem de texto via WhatsApp API oficial.

    Args:
        phone: Numero do destinatario com codigo do pais (ex: 5511999999999)
        message: Texto da mensagem a enviar
    """
    base_url, headers, provider = _get_whatsapp_client()
    config = get_config()

    if provider == "data_crazy":
        payload = {
            "messaging_product": "whatsapp",
            "to": phone,
            "type": "text",
            "text": {"body": message},
        }
        url = f"{base_url}/messages"
    else:
        payload = {
            "subscriber": {"phone": phone},
            "message": {"text": message},
        }
        url = f"{base_url}/sending/sendContent"

    with httpx.Client(timeout=30) as client:
        response = client.post(url, json=payload, headers=headers)
        response.raise_for_status()
        return response.json()


@tool
def send_whatsapp_template(phone: str, template_name: str, parameters: list[str] | None = None) -> dict:
    """Envia uma mensagem de template via WhatsApp API oficial.

    Args:
        phone: Numero do destinatario
        template_name: Nome do template aprovado pela Meta
        parameters: Lista de parametros para substituir no template
    """
    base_url, headers, provider = _get_whatsapp_client()

    components = []
    if parameters:
        components.append({
            "type": "body",
            "parameters": [{"type": "text", "text": p} for p in parameters],
        })

    payload = {
        "messaging_product": "whatsapp",
        "to": phone,
        "type": "template",
        "template": {
            "name": template_name,
            "language": {"code": "pt_BR"},
            "components": components,
        },
    }

    with httpx.Client(timeout=30) as client:
        response = client.post(f"{base_url}/messages", json=payload, headers=headers)
        response.raise_for_status()
        return response.json()

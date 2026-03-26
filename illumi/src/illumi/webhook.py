"""Webhook server para receber mensagens do WhatsApp.

Recebe webhooks do Data Crazy ou ManyChat e processa via grafo Illumi.
"""

from __future__ import annotations

import asyncio
import json
import os
from http.server import HTTPServer, BaseHTTPRequestHandler

from illumi.main import process_incoming_message
from illumi.tools.supabase_tools import load_tenant_config


class WebhookHandler(BaseHTTPRequestHandler):
    """Handler HTTP para webhooks do WhatsApp."""

    def do_GET(self):
        """Verificacao do webhook (challenge da Meta)."""
        if "hub.verify_token" in self.path:
            verify_token = os.getenv("WEBHOOK_VERIFY_TOKEN", "illumi_verify")
            # Extrair token da query string
            params = dict(p.split("=") for p in self.path.split("?")[1].split("&")) if "?" in self.path else {}
            if params.get("hub.verify_token") == verify_token:
                self.send_response(200)
                self.end_headers()
                self.wfile.write(params.get("hub.challenge", "").encode())
                return
        self.send_response(403)
        self.end_headers()

    def do_POST(self):
        """Recebe mensagens do WhatsApp via webhook."""
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length)

        try:
            data = json.loads(body)
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b'{"status": "ok"}')

            # Processar em background
            asyncio.run(self._handle_webhook(data))

        except Exception as e:
            self.send_response(500)
            self.end_headers()
            self.wfile.write(json.dumps({"error": str(e)}).encode())

    async def _handle_webhook(self, data: dict):
        """Processa o payload do webhook."""
        # Formato Data Crazy / WhatsApp Cloud API
        entry = data.get("entry", [{}])[0]
        changes = entry.get("changes", [{}])[0]
        value = changes.get("value", {})
        messages = value.get("messages", [])

        if not messages:
            return

        for msg in messages:
            contact_phone = msg.get("from", "")
            message_text = msg.get("text", {}).get("body", "")
            contact_name = ""

            contacts = value.get("contacts", [])
            if contacts:
                contact_name = contacts[0].get("profile", {}).get("name", "")

            if message_text and contact_phone:
                tenant_id = os.getenv("DEFAULT_TENANT_ID", "")
                project_id = os.getenv("DEFAULT_PROJECT_ID", "")

                await process_incoming_message(
                    tenant_id=tenant_id,
                    project_id=project_id,
                    contact_phone=contact_phone,
                    contact_name=contact_name,
                    message_text=message_text,
                )


def start_server(host: str = "0.0.0.0", port: int = 8000):
    """Inicia o servidor webhook."""
    server = HTTPServer((host, port), WebhookHandler)
    print(f"Illumi webhook server rodando em {host}:{port}")
    server.serve_forever()


if __name__ == "__main__":
    start_server()

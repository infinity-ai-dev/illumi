"""Configuracao central do framework Illumi."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from dotenv import load_dotenv

load_dotenv()


@dataclass
class SupabaseConfig:
    url: str = field(default_factory=lambda: os.getenv("SUPABASE_URL", ""))
    service_key: str = field(default_factory=lambda: os.getenv("SUPABASE_SERVICE_KEY", ""))


@dataclass
class WhatsAppConfig:
    provider: str = field(default_factory=lambda: os.getenv("WHATSAPP_PROVIDER", "data_crazy"))
    api_key: str = field(default_factory=lambda: os.getenv("WHATSAPP_API_KEY", ""))
    api_url: str = field(default_factory=lambda: os.getenv("WHATSAPP_API_URL", ""))
    phone_number_id: str = field(default_factory=lambda: os.getenv("WHATSAPP_PHONE_NUMBER_ID", ""))


@dataclass
class LLMModelConfig:
    model_name: str
    provider: str  # openai | xai | google | local
    api_key: str = ""
    priority: int = 0
    max_tokens: int = 4096
    temperature: float = 0.7


@dataclass
class IllumiConfig:
    supabase: SupabaseConfig = field(default_factory=SupabaseConfig)
    whatsapp: WhatsAppConfig = field(default_factory=WhatsAppConfig)
    llm_models: list[LLMModelConfig] = field(default_factory=list)
    default_model: str = field(default_factory=lambda: os.getenv("DEFAULT_LLM_MODEL", "gpt-4o"))

    def __post_init__(self):
        if not self.llm_models:
            self.llm_models = self._load_llm_models_from_env()

    def _load_llm_models_from_env(self) -> list[LLMModelConfig]:
        models = []
        if api_key := os.getenv("OPENAI_API_KEY"):
            models.append(LLMModelConfig(
                model_name="gpt-4o",
                provider="openai",
                api_key=api_key,
                priority=0,
            ))
        if api_key := os.getenv("XAI_API_KEY"):
            models.append(LLMModelConfig(
                model_name="grok-4.1",
                provider="xai",
                api_key=api_key,
                priority=1,
            ))
        if api_key := os.getenv("GOOGLE_API_KEY"):
            models.append(LLMModelConfig(
                model_name="gemini-2.5-flash",
                provider="google",
                api_key=api_key,
                priority=2,
            ))
        return models


def get_config() -> IllumiConfig:
    return IllumiConfig()

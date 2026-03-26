"""Multi-model LLM com fallback chain.

Permite usar Grok, Gemini, GPT e modelos open source como fallback,
otimizando custo vs qualidade conforme descrito na reuniao CLA-01.
"""

from __future__ import annotations

from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.language_models import BaseChatModel

from illumi.config import IllumiConfig, LLMModelConfig


def create_llm(model_config: LLMModelConfig) -> BaseChatModel:
    """Cria uma instancia de LLM baseada na configuracao do modelo."""
    if model_config.provider == "openai":
        return ChatOpenAI(
            model=model_config.model_name,
            api_key=model_config.api_key,
            max_tokens=model_config.max_tokens,
            temperature=model_config.temperature,
        )
    elif model_config.provider == "xai":
        return ChatOpenAI(
            model=model_config.model_name,
            api_key=model_config.api_key,
            base_url="https://api.x.ai/v1",
            max_tokens=model_config.max_tokens,
            temperature=model_config.temperature,
        )
    elif model_config.provider == "google":
        return ChatGoogleGenerativeAI(
            model=model_config.model_name,
            google_api_key=model_config.api_key,
            max_output_tokens=model_config.max_tokens,
            temperature=model_config.temperature,
        )
    else:
        raise ValueError(f"Provider nao suportado: {model_config.provider}")


class LLMFallbackChain:
    """Chain de fallback entre multiplos modelos LLM.

    Tenta o modelo primario e, em caso de falha, tenta os modelos
    subsequentes na ordem de prioridade.
    """

    def __init__(self, config: IllumiConfig):
        self.models = sorted(config.llm_models, key=lambda m: m.priority)
        self._cache: dict[str, BaseChatModel] = {}

    def get_llm(self, model_name: str | None = None) -> BaseChatModel:
        """Retorna um LLM especifico ou o primario."""
        if model_name:
            for m in self.models:
                if m.model_name == model_name:
                    return self._get_or_create(m)
            raise ValueError(f"Modelo {model_name} nao configurado")
        if not self.models:
            raise ValueError("Nenhum modelo LLM configurado")
        return self._get_or_create(self.models[0])

    def get_fallback_llm(self) -> BaseChatModel:
        """Retorna um LLM com fallback chain configurado."""
        if not self.models:
            raise ValueError("Nenhum modelo LLM configurado")
        primary = self._get_or_create(self.models[0])
        if len(self.models) == 1:
            return primary
        fallbacks = [self._get_or_create(m) for m in self.models[1:]]
        return primary.with_fallbacks(fallbacks)

    def _get_or_create(self, model_config: LLMModelConfig) -> BaseChatModel:
        key = f"{model_config.provider}:{model_config.model_name}"
        if key not in self._cache:
            self._cache[key] = create_llm(model_config)
        return self._cache[key]

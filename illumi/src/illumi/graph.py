"""Grafo principal do framework Illumi.

Orquestra os agentes especializados usando LangGraph:
- Router: classifica a intencao e roteia
- Sales Recovery: recuperacao de vendas (modulo core)
- Follow-up: sequencias automatizadas pos-venda/webinario
- Dispatch: disparos de campanhas em massa
- Prompt Engineer: adaptacao de prompts por cliente
- CS Feedback: comunicacao proativa com o cliente
"""

from __future__ import annotations

from langgraph.graph import StateGraph, END

from illumi.state import IllumiState
from illumi.nodes.router import router_node
from illumi.nodes.sales_recovery import sales_recovery_node
from illumi.nodes.followup import followup_node
from illumi.nodes.dispatch import dispatch_node
from illumi.nodes.prompt_engineer import prompt_engineer_node
from illumi.nodes.cs_feedback import cs_feedback_node


def route_by_intent(state: IllumiState) -> str:
    """Decide qual node executar baseado na intencao detectada pelo router."""
    intent = state.get("intent", "sales_recovery")
    valid = {"sales_recovery", "followup", "dispatch", "prompt_engineer", "cs_feedback"}
    return intent if intent in valid else "sales_recovery"


def build_graph() -> StateGraph:
    """Constroi e retorna o grafo compilado do Illumi."""
    graph = StateGraph(IllumiState)

    # Adicionar nodes
    graph.add_node("router", router_node)
    graph.add_node("sales_recovery", sales_recovery_node)
    graph.add_node("followup", followup_node)
    graph.add_node("dispatch", dispatch_node)
    graph.add_node("prompt_engineer", prompt_engineer_node)
    graph.add_node("cs_feedback", cs_feedback_node)

    # Entry point
    graph.set_entry_point("router")

    # Roteamento condicional apos o router
    graph.add_conditional_edges(
        "router",
        route_by_intent,
        {
            "sales_recovery": "sales_recovery",
            "followup": "followup",
            "dispatch": "dispatch",
            "prompt_engineer": "prompt_engineer",
            "cs_feedback": "cs_feedback",
        },
    )

    # Todos os modulos terminam apos executar
    graph.add_edge("sales_recovery", END)
    graph.add_edge("followup", END)
    graph.add_edge("dispatch", END)
    graph.add_edge("prompt_engineer", END)
    graph.add_edge("cs_feedback", END)

    return graph.compile()


# Grafo compilado pronto para uso
illumi_graph = build_graph()

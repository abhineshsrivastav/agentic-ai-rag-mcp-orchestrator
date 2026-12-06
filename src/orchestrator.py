"""AI Orchestrator and Multi-Engine Decision Engine routing to specialized MCP agents."""

from dataclasses import dataclass
from typing import Dict


AGENT_MCP_MAP: Dict[str, str] = {
    "kubernetes": "K8s MCP",
    "ado": "ADO MCP",
    "github": "GitHub MCP",
    "azure": "Azure MCP",
    "rag": "Vector DB",
}


@dataclass(frozen=True)
class RoutingDecision:
    intent: str
    selected_agent: str
    target_mcp: str


class MultiEngineDecisionEngine:
    """Routes incoming operational prompts to the right domain agent and MCP server."""

    def decide(self, intent: str) -> RoutingDecision:
        normalized = intent.lower()
        for domain, mcp_target in AGENT_MCP_MAP.items():
            if domain in normalized:
                return RoutingDecision(
                    intent=intent,
                    selected_agent=f"{domain.upper()} Agent",
                    target_mcp=mcp_target,
                )
        return RoutingDecision(
            intent=intent,
            selected_agent="RAG Agent",
            target_mcp=AGENT_MCP_MAP["rag"],
        )


class AIOrchestrator:
    """Top-level orchestrator coordinating the Multi-Engine Decision Engine."""

    def __init__(self) -> None:
        self.engine = MultiEngineDecisionEngine()

    def dispatch(self, intent: str) -> RoutingDecision:
        return self.engine.decide(intent)


if __name__ == "__main__":
    orchestrator = AIOrchestrator()
    for sample in [
        "Inspect kubernetes pod health",
        "Trigger ado release pipeline",
        "Audit github branch protection",
        "Verify azure front door failover",
        "Search architecture runbooks",
    ]:
        print(orchestrator.dispatch(sample))

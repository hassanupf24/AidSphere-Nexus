"""
AidSphere Nexus - Explainability Agent
Provides human-readable explanations for all AI outputs.
"""
from app.agents.base_agent import BaseAgent, AgentOutput


class ExplainabilityAgent(BaseAgent):
    """Generates human-readable explanations for AI agent outputs."""

    def __init__(self):
        super().__init__(name="ExplainabilityAgent", version="1.0.0")

    def get_model_limitations(self) -> str:
        return (
            "Explanations are generated from factor weights and scores. "
            "They simplify complex model internals and may not capture all nuances."
        )

    async def analyze(self, data: dict) -> AgentOutput:
        """Generate explanations for an agent output."""
        agent_output = data.get("agent_output", {})
        factors = agent_output.get("contributing_factors", [])
        explanation = self._build_explanation(factors, agent_output)
        plain_language = self._to_plain_language(explanation, data.get("language", "en"))

        return self.create_output(
            result={
                "explanation": explanation,
                "plain_language_summary": plain_language,
                "factor_importance": self._rank_factors(factors),
                "model_info": {
                    "agent": agent_output.get("agent_name", "unknown"),
                    "version": agent_output.get("model_version", "unknown"),
                    "confidence": agent_output.get("confidence_level", 0),
                },
            },
            confidence_level=0.85,
            methodology="Feature importance ranking with natural language generation.",
        )

    def _build_explanation(self, factors: list, output: dict) -> dict:
        sorted_factors = sorted(factors, key=lambda f: f.get("weight", 0), reverse=True)
        return {
            "top_factors": sorted_factors[:5],
            "confidence": output.get("confidence_level", 0),
            "uncertainty": output.get("uncertainty_range", {}),
            "limitations": output.get("limitations", ""),
        }

    def _to_plain_language(self, explanation: dict, language: str) -> str:
        factors = explanation.get("top_factors", [])
        if not factors:
            return "No contributing factors identified."
        parts = []
        for f in factors[:3]:
            name = f.get("factor", "Unknown")
            weight = f.get("weight", 0)
            parts.append(f"{name} (importance: {weight:.0%})")
        conf = explanation.get("confidence", 0)
        summary = (
            f"This result was primarily driven by: {', '.join(parts)}. "
            f"Model confidence: {conf:.0%}. "
            f"This is an AI-generated insight requiring human review."
        )
        return summary

    def _rank_factors(self, factors: list) -> list:
        return sorted(
            [{"factor": f.get("factor"), "importance": f.get("weight", 0)} for f in factors],
            key=lambda x: x["importance"], reverse=True,
        )

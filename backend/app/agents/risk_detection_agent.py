"""
AidSphere Nexus - Risk Detection Agent
Resource burn-rate forecasting, supply risk prediction, conflict proximity analysis.
"""
import numpy as np
from typing import Any
from app.agents.base_agent import BaseAgent, AgentOutput


class RiskDetectionAgent(BaseAgent):
    """
    Detects and forecasts operational risks across project portfolios.

    Capabilities:
    - Budget burn-rate analysis and forecasting
    - Supply chain risk scoring
    - Timeline slippage detection
    - Contextual risk factor aggregation
    """

    def __init__(self):
        super().__init__(name="RiskDetectionAgent", version="1.0.0")

    def get_model_limitations(self) -> str:
        return (
            "Risk detection relies on historical project data and statistical models. "
            "Limitations: (1) External shocks (conflict, natural disasters) cannot be predicted. "
            "(2) Small project portfolios limit pattern detection accuracy. "
            "(3) Currency fluctuations and inflation are not modeled. "
            "(4) Supply chain risks are estimated from procurement patterns, not real-time data. "
            "(5) Conflict proximity scores are based on available datasets which may be incomplete. "
            "All risk assessments should be validated by operational staff with local context."
        )

    async def analyze(self, data: dict) -> AgentOutput:
        """Analyze project data for operational risks."""
        risks = []
        risk_scores = {}

        project = data.get("project", {})
        milestones = data.get("milestones", [])
        budget_history = data.get("budget_history", [])
        procurement_data = data.get("procurement_data", [])

        # 1. Budget Burn Rate Analysis
        burn_rate = self._analyze_burn_rate(project, budget_history)
        risk_scores["budget"] = burn_rate["risk_score"]
        risks.append({
            "category": "budget",
            "title": "Budget Burn Rate Analysis",
            "risk_level": self._score_to_level(burn_rate["risk_score"]),
            "details": burn_rate,
        })

        # 2. Timeline Risk
        timeline_risk = self._analyze_timeline(project, milestones)
        risk_scores["timeline"] = timeline_risk["risk_score"]
        risks.append({
            "category": "timeline",
            "title": "Timeline Slippage Risk",
            "risk_level": self._score_to_level(timeline_risk["risk_score"]),
            "details": timeline_risk,
        })

        # 3. Supply Chain Risk
        if procurement_data:
            supply_risk = self._analyze_supply_chain(procurement_data)
            risk_scores["supply_chain"] = supply_risk["risk_score"]
            risks.append({
                "category": "supply_chain",
                "title": "Supply Chain Risk",
                "risk_level": self._score_to_level(supply_risk["risk_score"]),
                "details": supply_risk,
            })

        # Overall risk score
        overall_risk = float(np.mean(list(risk_scores.values()))) if risk_scores else 0.0
        confidence = self._calculate_confidence(data)

        return self.create_output(
            result={
                "overall_risk_score": round(overall_risk, 3),
                "risk_level": self._score_to_level(overall_risk),
                "risk_breakdown": risk_scores,
                "individual_risks": risks,
                "recommended_actions": self._generate_recommendations(risks),
            },
            confidence_level=confidence,
            uncertainty_range={
                "low": max(0, overall_risk - 0.15),
                "high": min(1, overall_risk + 0.15),
            },
            structured_insights=[{
                "type": "risk_summary",
                "message": f"Overall risk: {self._score_to_level(overall_risk)} "
                           f"(score: {overall_risk:.2f}). {len(risks)} risk areas analyzed.",
                "severity": "critical" if overall_risk > 0.7 else "warning" if overall_risk > 0.4 else "info",
            }],
            methodology="Multi-factor risk analysis combining linear burn-rate projection, "
                        "milestone delay analysis, and procurement pattern scoring.",
        )

    def _analyze_burn_rate(self, project: dict, history: list) -> dict:
        """Analyze budget burn rate and project remaining funds for the timeline."""
        total_budget = project.get("total_budget", 0)
        spent = project.get("spent_budget", 0)
        utilization = (spent / total_budget * 100) if total_budget > 0 else 0

        # Simple linear projection
        elapsed_pct = project.get("elapsed_percentage", 50)
        expected_spend = total_budget * (elapsed_pct / 100)
        deviation = (spent - expected_spend) / total_budget if total_budget > 0 else 0

        risk_score = min(1.0, max(0.0, abs(deviation) * 2))

        return {
            "risk_score": round(risk_score, 3),
            "budget_utilization": round(utilization, 2),
            "expected_utilization": round(elapsed_pct, 2),
            "deviation_percentage": round(deviation * 100, 2),
            "projected_overrun": deviation > 0.1,
            "months_until_depletion": self._estimate_depletion(total_budget, spent, history),
        }

    def _analyze_timeline(self, project: dict, milestones: list) -> dict:
        """Analyze milestone completion rates and timeline risks."""
        if not milestones:
            return {"risk_score": 0.3, "message": "No milestones defined"}

        overdue = sum(1 for m in milestones if m.get("is_overdue", False))
        delayed = sum(1 for m in milestones if m.get("status") == "delayed")
        at_risk = sum(1 for m in milestones if m.get("status") == "at_risk")
        completed = sum(1 for m in milestones if m.get("status") == "completed")

        total = len(milestones)
        risk_score = (overdue + delayed * 0.7 + at_risk * 0.5) / total if total > 0 else 0

        return {
            "risk_score": round(min(1.0, risk_score), 3),
            "total_milestones": total,
            "completed": completed,
            "overdue": overdue,
            "delayed": delayed,
            "at_risk": at_risk,
            "completion_rate": round(completed / total * 100, 2) if total > 0 else 0,
        }

    def _analyze_supply_chain(self, procurement: list) -> dict:
        """Analyze procurement patterns for supply chain risks."""
        sole_source = sum(1 for p in procurement if not p.get("is_competitive", True))
        total = len(procurement)
        sole_source_ratio = sole_source / total if total > 0 else 0

        vendor_counts = {}
        for p in procurement:
            vendor = p.get("vendor_name", "unknown")
            vendor_counts[vendor] = vendor_counts.get(vendor, 0) + 1

        concentration = max(vendor_counts.values()) / total if total > 0 and vendor_counts else 0

        risk_score = (sole_source_ratio * 0.5 + concentration * 0.5)

        return {
            "risk_score": round(min(1.0, risk_score), 3),
            "sole_source_percentage": round(sole_source_ratio * 100, 2),
            "vendor_concentration": round(concentration * 100, 2),
            "unique_vendors": len(vendor_counts),
            "total_procurements": total,
        }

    def _score_to_level(self, score: float) -> str:
        if score >= 0.75:
            return "critical"
        elif score >= 0.5:
            return "high"
        elif score >= 0.25:
            return "medium"
        return "low"

    def _estimate_depletion(self, total: float, spent: float, history: list) -> float | None:
        """Estimate months until budget depletion."""
        if not history or total <= 0:
            return None
        monthly_rates = [h.get("monthly_spend", 0) for h in history[-6:]]
        avg_rate = np.mean(monthly_rates) if monthly_rates else 0
        if avg_rate <= 0:
            return None
        remaining = total - spent
        return round(remaining / avg_rate, 1)

    def _generate_recommendations(self, risks: list) -> list:
        """Generate prioritized recommendations based on detected risks."""
        recommendations = []
        for risk in risks:
            level = risk.get("risk_level", "low")
            category = risk.get("category", "")

            if level in ("critical", "high"):
                if category == "budget":
                    recommendations.append({
                        "priority": "high",
                        "action": "Review budget allocation and spending patterns. "
                                  "Consider cost-reduction measures or budget revision request.",
                        "category": "budget",
                    })
                elif category == "timeline":
                    recommendations.append({
                        "priority": "high",
                        "action": "Conduct milestone review with project team. "
                                  "Identify bottlenecks and adjust timeline or resources.",
                        "category": "timeline",
                    })
                elif category == "supply_chain":
                    recommendations.append({
                        "priority": "medium",
                        "action": "Diversify vendor base and review sole-source justifications. "
                                  "Consider competitive bidding for upcoming procurements.",
                        "category": "supply_chain",
                    })
        return recommendations

    def _calculate_confidence(self, data: dict) -> float:
        factors = []
        if data.get("budget_history"):
            factors.append(min(1.0, len(data["budget_history"]) / 12))
        if data.get("milestones"):
            factors.append(0.85)
        if data.get("procurement_data"):
            factors.append(0.8)
        factors.append(0.7)  # Base confidence
        return self.validate_confidence(float(np.mean(factors)))

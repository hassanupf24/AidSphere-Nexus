"""
AidSphere Nexus - Impact Modeling Agent
Before/after analysis, counterfactual estimation, SDG alignment mapping.
"""
import numpy as np
from typing import Any
from app.agents.base_agent import BaseAgent, AgentOutput


class ImpactModelingAgent(BaseAgent):
    """
    Supports impact evaluation through analytical modeling.
    Provides visual analytics ONLY — no formal report generation.

    Capabilities:
    - Before/after comparative analysis
    - Counterfactual estimation (Difference-in-Differences)
    - SDG alignment mapping (review-only)
    - Effect size estimation with confidence intervals
    """

    def __init__(self):
        super().__init__(name="ImpactModelingAgent", version="1.0.0")

    def get_model_limitations(self) -> str:
        return (
            "Impact modeling uses simplified statistical approaches. "
            "Limitations: (1) Counterfactual estimates are approximations — true causal inference "
            "requires experimental or quasi-experimental design which this tool does not replace. "
            "(2) Confounding factors may not be fully captured. "
            "(3) SDG alignment is based on keyword and indicator mapping, not formal assessment. "
            "(4) Before/after comparisons do not account for secular trends. "
            "(5) Sample size and data quality directly affect estimate reliability. "
            "(6) This module does NOT generate formal impact evaluation reports — "
            "it provides analytical support for human evaluators only."
        )

    async def analyze(self, data: dict) -> AgentOutput:
        """Run impact analysis on project data."""
        results = {}
        insights = []

        baseline = data.get("baseline_data", [])
        endline = data.get("endline_data", [])
        indicators = data.get("indicators", [])
        sdg_targets = data.get("sdg_targets", [])

        # 1. Before/After Analysis
        if baseline and endline:
            comparison = self._before_after_analysis(baseline, endline, indicators)
            results["before_after"] = comparison
            insights.append({
                "type": "impact_comparison",
                "message": f"Analyzed {len(indicators)} indicators. "
                           f"{comparison['improved_count']} improved, "
                           f"{comparison['declined_count']} declined.",
                "severity": "info",
            })

        # 2. Counterfactual Estimation
        control = data.get("control_group", [])
        treatment = data.get("treatment_group", [])
        if control and treatment:
            did_results = self._difference_in_differences(
                baseline, endline, control, treatment, indicators
            )
            results["counterfactual"] = did_results

        # 3. SDG Alignment
        if sdg_targets:
            sdg_mapping = self._map_sdg_alignment(indicators, sdg_targets)
            results["sdg_alignment"] = sdg_mapping
            insights.append({
                "type": "sdg_mapping",
                "message": f"Mapped {len(sdg_mapping['aligned_indicators'])} indicators "
                           f"to {len(sdg_mapping['sdg_goals'])} SDG goals.",
                "severity": "info",
            })

        confidence = self._calculate_confidence(data)

        return self.create_output(
            result=results,
            confidence_level=confidence,
            uncertainty_range={
                "low": max(0, confidence - 0.2),
                "high": min(1, confidence + 0.1),
            },
            structured_insights=insights,
            methodology="Before/after comparison with optional Difference-in-Differences "
                        "estimation. Effect sizes computed using Cohen's d.",
        )

    def _before_after_analysis(self, baseline: list, endline: list, indicators: list) -> dict:
        """Compare baseline and endline values for each indicator."""
        comparisons = []
        improved = 0
        declined = 0

        for indicator in indicators:
            name = indicator.get("name", "")
            bl_values = [b.get(name) for b in baseline if b.get(name) is not None]
            el_values = [e.get(name) for e in endline if e.get(name) is not None]

            if not bl_values or not el_values:
                continue

            bl_mean = float(np.mean(bl_values))
            el_mean = float(np.mean(el_values))
            change = el_mean - bl_mean
            pct_change = (change / bl_mean * 100) if bl_mean != 0 else 0

            # Cohen's d effect size
            pooled_std = float(np.sqrt((np.var(bl_values) + np.var(el_values)) / 2))
            effect_size = (change / pooled_std) if pooled_std > 0 else 0

            if change > 0 and indicator.get("direction", "increase") == "increase":
                improved += 1
            elif change < 0 and indicator.get("direction", "increase") == "increase":
                declined += 1

            comparisons.append({
                "indicator": name,
                "baseline_mean": round(bl_mean, 3),
                "endline_mean": round(el_mean, 3),
                "absolute_change": round(change, 3),
                "percentage_change": round(pct_change, 2),
                "effect_size_cohens_d": round(effect_size, 3),
                "effect_interpretation": self._interpret_effect_size(effect_size),
                "sample_size_baseline": len(bl_values),
                "sample_size_endline": len(el_values),
            })

        return {
            "comparisons": comparisons,
            "improved_count": improved,
            "declined_count": declined,
            "total_indicators": len(indicators),
        }

    def _difference_in_differences(
        self, baseline: list, endline: list,
        control: list, treatment: list, indicators: list
    ) -> dict:
        """Simplified DiD estimation."""
        did_results = []

        for indicator in indicators:
            name = indicator.get("name", "")

            # Treatment group changes
            t_bl = [b.get(name) for b in treatment if b.get(name) is not None]
            t_el = [e.get(name) for e in endline if e.get(name) is not None]

            # Control group changes
            c_bl = [b.get(name) for b in control if b.get(name) is not None]
            c_el_data = [e.get(name) for e in control if e.get(name) is not None]

            if not all([t_bl, t_el, c_bl, c_el_data]):
                continue

            treatment_change = float(np.mean(t_el)) - float(np.mean(t_bl))
            control_change = float(np.mean(c_el_data)) - float(np.mean(c_bl))
            did_estimate = treatment_change - control_change

            did_results.append({
                "indicator": name,
                "did_estimate": round(did_estimate, 3),
                "treatment_change": round(treatment_change, 3),
                "control_change": round(control_change, 3),
                "interpretation": (
                    f"Estimated causal effect: {did_estimate:.3f}. "
                    f"This is an approximation and requires validation."
                ),
            })

        return {"estimates": did_results}

    def _map_sdg_alignment(self, indicators: list, sdg_targets: list) -> dict:
        """Map project indicators to SDG goals."""
        aligned = []
        sdg_goals = set()

        for indicator in indicators:
            for target in sdg_targets:
                if indicator.get("sdg_goal") == target.get("goal"):
                    aligned.append({
                        "indicator": indicator.get("name"),
                        "sdg_goal": target.get("goal"),
                        "sdg_target": target.get("target"),
                        "alignment_notes": "Review required",
                    })
                    sdg_goals.add(target.get("goal"))

        return {
            "aligned_indicators": aligned,
            "sdg_goals": list(sdg_goals),
            "disclaimer": "SDG alignment is for review purposes only and "
                          "does not constitute formal SDG reporting.",
        }

    def _interpret_effect_size(self, d: float) -> str:
        """Interpret Cohen's d effect size."""
        abs_d = abs(d)
        if abs_d < 0.2:
            return "negligible"
        elif abs_d < 0.5:
            return "small"
        elif abs_d < 0.8:
            return "medium"
        return "large"

    def _calculate_confidence(self, data: dict) -> float:
        factors = [0.5]  # Base
        if data.get("baseline_data") and data.get("endline_data"):
            sample = min(len(data["baseline_data"]), len(data["endline_data"]))
            factors.append(min(1.0, sample / 200))
        if data.get("control_group"):
            factors.append(0.8)
        return self.validate_confidence(float(np.mean(factors)))

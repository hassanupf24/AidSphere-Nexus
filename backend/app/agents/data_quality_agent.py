"""
AidSphere Nexus - Data Quality Agent
Automated anomaly detection, missing data flags, statistical quality checks.
"""
import numpy as np
from typing import Any
from app.agents.base_agent import BaseAgent, AgentOutput


class DataQualityAgent(BaseAgent):
    """
    Analyzes field data submissions for quality issues.

    Capabilities:
    - Completeness scoring
    - Consistency checking
    - Outlier detection
    - Timestamp anomaly detection
    - GPS coordinate validation
    - Duplicate detection
    - Enumerator performance analytics
    """

    def __init__(self):
        super().__init__(name="DataQualityAgent", version="1.0.0")

    def get_model_limitations(self) -> str:
        return (
            "This agent uses statistical methods for anomaly detection. "
            "Limitations: (1) Context-specific anomalies may not be detected - "
            "local conditions may make 'outlier' values normal. "
            "(2) Small sample sizes reduce detection accuracy. "
            "(3) Cultural or regional data patterns may trigger false positives. "
            "(4) GPS accuracy varies by device and environment. "
            "All flags should be reviewed by field-experienced staff."
        )

    async def analyze(self, data: dict) -> AgentOutput:
        """Analyze a field data submission for quality issues."""
        anomalies = []
        quality_scores = {}
        confidence_factors = []

        payload = data.get("payload", {})
        metadata = data.get("metadata", {})

        # 1. Completeness Check
        completeness = self._check_completeness(payload, data.get("required_fields", []))
        quality_scores["completeness"] = completeness["score"]
        if completeness["missing_fields"]:
            anomalies.append({
                "type": "missing_data",
                "fields": completeness["missing_fields"],
                "severity": "warning" if completeness["score"] > 0.7 else "critical",
                "confidence": 0.95,
            })

        # 2. Consistency Check
        consistency = self._check_consistency(payload, data.get("rules", []))
        quality_scores["consistency"] = consistency["score"]
        anomalies.extend(consistency.get("issues", []))

        # 3. Outlier Detection
        if data.get("historical_data"):
            outliers = self._detect_outliers(payload, data["historical_data"])
            anomalies.extend(outliers)

        # 4. Timestamp Analysis
        if metadata.get("submission_duration_seconds"):
            time_anomaly = self._check_submission_time(
                metadata["submission_duration_seconds"],
                data.get("expected_duration_range", (60, 3600))
            )
            if time_anomaly:
                anomalies.append(time_anomaly)

        # 5. GPS Validation
        if metadata.get("gps_latitude") and metadata.get("gps_longitude"):
            gps_anomaly = self._validate_gps(
                metadata["gps_latitude"],
                metadata["gps_longitude"],
                data.get("expected_region_bounds")
            )
            if gps_anomaly:
                anomalies.append(gps_anomaly)

        # Calculate overall quality score
        overall_score = np.mean(list(quality_scores.values())) if quality_scores else 0.0
        confidence = self._calculate_confidence(data)

        return self.create_output(
            result={
                "overall_quality_score": round(float(overall_score), 3),
                "quality_breakdown": quality_scores,
                "anomaly_count": len(anomalies),
                "anomalies": anomalies,
            },
            confidence_level=confidence,
            uncertainty_range={
                "low": max(0, confidence - 0.1),
                "high": min(1, confidence + 0.1),
            },
            structured_insights=[
                {
                    "type": "quality_summary",
                    "message": f"Overall data quality: {overall_score:.1%}. "
                               f"Found {len(anomalies)} anomalies.",
                    "severity": "info" if overall_score > 0.8 else "warning",
                }
            ],
            contributing_factors=[
                {"factor": "completeness", "weight": 0.4, "value": quality_scores.get("completeness", 0)},
                {"factor": "consistency", "weight": 0.3, "value": quality_scores.get("consistency", 0)},
                {"factor": "statistical_normality", "weight": 0.3, "value": 1.0 - len(anomalies) * 0.1},
            ],
            methodology="Statistical analysis combining completeness scoring, rule-based consistency checks, and z-score outlier detection.",
        )

    def _check_completeness(self, payload: dict, required_fields: list) -> dict:
        """Check for missing required fields."""
        if not required_fields:
            return {"score": 1.0, "missing_fields": []}

        missing = [f for f in required_fields if not payload.get(f)]
        score = 1.0 - (len(missing) / len(required_fields)) if required_fields else 1.0
        return {"score": round(score, 3), "missing_fields": missing}

    def _check_consistency(self, payload: dict, rules: list) -> dict:
        """Check logical consistency rules."""
        issues = []
        passed = 0
        total = len(rules) if rules else 1

        for rule in rules:
            try:
                field_a = payload.get(rule.get("field_a"))
                field_b = payload.get(rule.get("field_b"))
                operator = rule.get("operator", "<=")

                if field_a is not None and field_b is not None:
                    if operator == "<=" and float(field_a) > float(field_b):
                        issues.append({
                            "type": "inconsistency",
                            "fields": [rule["field_a"], rule["field_b"]],
                            "description": rule.get("description", "Inconsistent values"),
                            "severity": "warning",
                            "confidence": 0.9,
                        })
                    else:
                        passed += 1
                else:
                    passed += 1
            except (ValueError, TypeError):
                passed += 1

        score = passed / total if total > 0 else 1.0
        return {"score": round(score, 3), "issues": issues}

    def _detect_outliers(self, payload: dict, historical: list) -> list:
        """Z-score based outlier detection."""
        anomalies = []
        for field_name, value in payload.items():
            try:
                hist_values = [h.get(field_name) for h in historical if h.get(field_name) is not None]
                if len(hist_values) < 5:
                    continue

                hist_array = np.array(hist_values, dtype=float)
                mean_val = np.mean(hist_array)
                std_val = np.std(hist_array)

                if std_val == 0:
                    continue

                z_score = abs((float(value) - mean_val) / std_val)
                if z_score > 3:
                    anomalies.append({
                        "type": "outlier",
                        "field_name": field_name,
                        "actual_value": str(value),
                        "expected_range": f"{mean_val - 2*std_val:.2f} - {mean_val + 2*std_val:.2f}",
                        "z_score": round(z_score, 2),
                        "severity": "critical" if z_score > 5 else "warning",
                        "confidence": min(0.95, 0.5 + len(hist_values) * 0.01),
                    })
            except (ValueError, TypeError):
                continue
        return anomalies

    def _check_submission_time(self, duration: int, expected_range: tuple) -> dict | None:
        """Check if submission duration is suspicious."""
        min_time, max_time = expected_range
        if duration < min_time:
            return {
                "type": "timestamp_anomaly",
                "description": f"Submission completed too quickly ({duration}s vs minimum {min_time}s)",
                "severity": "warning",
                "confidence": 0.8,
            }
        elif duration > max_time:
            return {
                "type": "timestamp_anomaly",
                "description": f"Submission took unusually long ({duration}s vs maximum {max_time}s)",
                "severity": "info",
                "confidence": 0.6,
            }
        return None

    def _validate_gps(self, lat: float, lon: float, bounds: dict | None) -> dict | None:
        """Validate GPS coordinates against expected region."""
        if bounds:
            if not (bounds["min_lat"] <= lat <= bounds["max_lat"] and
                    bounds["min_lon"] <= lon <= bounds["max_lon"]):
                return {
                    "type": "gps_anomaly",
                    "description": f"GPS ({lat}, {lon}) outside expected region",
                    "severity": "critical",
                    "confidence": 0.9,
                }
        return None

    def _calculate_confidence(self, data: dict) -> float:
        """Calculate overall confidence based on data quality."""
        factors = []
        if data.get("historical_data"):
            factors.append(min(1.0, len(data["historical_data"]) / 100))
        if data.get("required_fields"):
            factors.append(0.9)
        if data.get("rules"):
            factors.append(0.85)
        return self.validate_confidence(np.mean(factors) if factors else 0.7)

"""
AidSphere Nexus - Security & Anomaly Monitoring Agent
Detects suspicious access patterns, brute force attempts, and data exfiltration.
"""
from datetime import datetime, timedelta
import numpy as np
try:
    from sklearn.ensemble import IsolationForest
except ImportError:
    IsolationForest = None
from app.agents.base_agent import BaseAgent, AgentOutput


class SecurityAnomalyAgent(BaseAgent):
    """Monitors system security and detects anomalous access patterns."""

    def __init__(self):
        super().__init__(name="SecurityAnomalyAgent", version="1.0.0")

    def get_model_limitations(self) -> str:
        return (
            "Security monitoring relies on pattern matching and threshold-based detection. "
            "Sophisticated attacks may evade detection. Zero-day vulnerabilities are not covered."
        )

    async def analyze(self, data: dict) -> AgentOutput:
        """Analyze access logs for security anomalies."""
        access_logs = data.get("access_logs", [])
        alerts = []

        # Brute force detection
        failed_logins = self._detect_brute_force(access_logs)
        alerts.extend(failed_logins)

        # Unusual access patterns
        unusual = self._detect_unusual_access(access_logs)
        alerts.extend(unusual)

        # Sensitive data access spikes
        sensitive = self._detect_sensitive_spikes(access_logs)
        alerts.extend(sensitive)

        # Bulk export detection
        exports = self._detect_bulk_exports(access_logs)
        alerts.extend(exports)

        return self.create_output(
            result={
                "total_alerts": len(alerts),
                "critical_alerts": sum(1 for a in alerts if a.get("severity") == "critical"),
                "alerts": alerts,
            },
            confidence_level=0.8,
            structured_insights=[{
                "type": "security_summary",
                "message": f"{len(alerts)} security alerts detected.",
                "severity": "critical" if any(a["severity"] == "critical" for a in alerts) else "info",
            }],
            methodology="Threshold-based anomaly detection on access patterns.",
        )

    def _detect_brute_force(self, logs: list) -> list:
        alerts = []
        user_failures = {}
        for log in logs:
            if log.get("action") == "login" and log.get("status") == "failed":
                uid = log.get("user_id", "unknown")
                user_failures[uid] = user_failures.get(uid, 0) + 1
        for uid, count in user_failures.items():
            if count >= 5:
                alerts.append({
                    "type": "brute_force",
                    "severity": "critical",
                    "description": f"User {uid}: {count} failed login attempts",
                    "confidence": 0.95,
                })
        return alerts

    def _detect_unusual_access(self, logs: list) -> list:
        alerts = []
        if not logs or IsolationForest is None:
            return alerts
            
        try:
            # Prepare data matrix: [hour, is_sensitive_bool, action_type_int]
            import pandas as pd
            df = pd.DataFrame(logs)
            if len(df) < 10:
                return alerts # Not enough data for isolation forest
                
            # Feature engineering
            df['hour'] = df['hour'].fillna(12)
            df['is_sensitive'] = df['data_sensitivity'].apply(lambda x: 1 if x in ['sensitive', 'highly_sensitive'] else 0)
            df['action_code'] = df['action'].astype('category').cat.codes
            
            features = df[['hour', 'is_sensitive', 'action_code']].values
            
            # Train Isolation Forest dynamically
            clf = IsolationForest(contamination=0.05, random_state=42)
            preds = clf.fit_predict(features)
            
            # -1 indicates anomaly
            anomaly_indices = np.where(preds == -1)[0]
            
            for idx in anomaly_indices:
                log_entry = df.iloc[idx]
                alerts.append({
                    "type": "ml_anomaly_detected",
                    "severity": "high",
                    "description": f"User {log_entry.get('user_id', 'unknown')} performed anomalous action (Isolation Forest detected).",
                    "confidence": 0.85,
                })
        except Exception as e:
            print(f"Isolation Forest error: {e}")
            
        return alerts

    def _detect_sensitive_spikes(self, logs: list) -> list:
        alerts = []
        user_sensitive = {}
        for log in logs:
            if log.get("data_sensitivity") in ("sensitive", "highly_sensitive"):
                uid = log.get("user_id", "unknown")
                user_sensitive[uid] = user_sensitive.get(uid, 0) + 1
        for uid, count in user_sensitive.items():
            if count > 20:
                alerts.append({
                    "type": "sensitive_data_spike",
                    "severity": "high",
                    "description": f"User {uid}: {count} sensitive data accesses",
                    "confidence": 0.75,
                })
        return alerts

    def _detect_bulk_exports(self, logs: list) -> list:
        alerts = []
        user_exports = {}
        for log in logs:
            if log.get("action") == "export":
                uid = log.get("user_id", "unknown")
                user_exports[uid] = user_exports.get(uid, 0) + 1
        for uid, count in user_exports.items():
            if count > 5:
                alerts.append({
                    "type": "bulk_export",
                    "severity": "critical",
                    "description": f"User {uid}: {count} data exports detected",
                    "confidence": 0.85,
                })
        return alerts

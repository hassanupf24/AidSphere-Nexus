"""
AidSphere Nexus - NLP Agent
Analyzes unstructured text (field notes, beneficiary narratives) using TF-IDF.
"""
from typing import List, Dict
import numpy as np
try:
    from sklearn.feature_extraction.text import TfidfVectorizer
except ImportError:
    TfidfVectorizer = None  # Graceful fallback

from app.agents.base_agent import BaseAgent, AgentOutput


class NLPAgent(BaseAgent):
    """
    Analyzes unstructured field notes for critical keywords and sentiment shifts.
    """
    def __init__(self):
        super().__init__(name="NLPAgent", version="1.0.0")
        
        # Simple predefined emergency corpus for mock TF-IDF priority
        self.critical_terms = [
            "water shortage", "cholera", "malnutrition", "starvation",
            "violence", "attack", "outbreak", "famine", "disease",
            "urgent", "emergency", "death"
        ]

    def get_model_limitations(self) -> str:
        return (
            "NLP analysis is currently based on TF-IDF tokenization. "
            "It does not fully understand deep semantic context, sarcasm, or complex Arabic dialects. "
            "It primarily identifies the mathematical significance of critical keywords."
        )

    async def analyze(self, data: dict) -> AgentOutput:
        """Analyze an array of text notes."""
        notes = data.get("notes", [])
        if not notes:
            return self.create_output(result={"message": "No notes provided"}, confidence_level=0.0)

        if TfidfVectorizer is None:
             return self.create_output(result={"error": "scikit-learn not installed"}, confidence_level=0.0)

        alerts = []
        
        # Extract text
        texts = [n.get("text", "") for n in notes]
        
        # Run TF-IDF
        vectorizer = TfidfVectorizer(stop_words='english', lowercase=True)
        try:
            tfidf_matrix = vectorizer.fit_transform(texts)
            feature_names = vectorizer.get_feature_names_out()
            
            # Analyze each note
            for i, note in enumerate(notes):
                text_idx = tfidf_matrix[i].nonzero()[1]
                scores = zip(text_idx, [tfidf_matrix[i, x] for x in text_idx])
                
                # Sort by score
                top_terms = sorted(scores, key=lambda x: x[1], reverse=True)
                keywords = [feature_names[i] for i, score in top_terms[:5]]
                
                # Check for critical overlaps
                note_text = note.get("text", "").lower()
                critical_matches = [term for term in self.critical_terms if term in note_text]
                
                if critical_matches:
                    alerts.append({
                        "note_id": note.get("id", f"note_{i}"),
                        "severity": "high",
                        "detected_critical_terms": critical_matches,
                        "top_keywords": keywords
                    })
        except ValueError:
            # Handles empty vocabulary errors
            pass

        return self.create_output(
            result={
                "analyzed_count": len(notes),
                "critical_alerts": len(alerts),
                "alerts": alerts
            },
            confidence_level=0.75,
            structured_insights=[{
                "type": "nlp_summary",
                "message": f"Analyzed {len(notes)} notes. Found {len(alerts)} critical narratives.",
                "severity": "high" if alerts else "info"
            }],
            methodology="TF-IDF Vectorization with critical keyword cross-referencing."
        )

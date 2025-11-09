"""
Explainable AI (XAI) Module
Provides explanations using LIME, SHAP, and attention heatmaps
"""
import numpy as np
from typing import Dict, List, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class XAIExplainer:
    def __init__(self):
        """Initialize XAI explainer"""
        self.lime_available = False
        self.shap_available = False
        
        # Try to import LIME
        try:
            import lime
            import lime.lime_text
            self.lime_available = True
            logger.info("LIME available for explanations")
        except ImportError:
            logger.warning("LIME not available. Install with: pip install lime")
        
        # Try to import SHAP
        try:
            import shap
            self.shap_available = True
            logger.info("SHAP available for explanations")
        except ImportError:
            logger.warning("SHAP not available. Install with: pip install shap")
    
    def explain_text(self, text: str, detection_result: Dict) -> Dict:
        """
        Explain text detection using attention and LIME/SHAP
        
        Args:
            text: Input text
            detection_result: Detection result from text detector
            
        Returns:
            Dictionary with explanations
        """
        explanations = {
            "important_words": detection_result.get("important_tokens", []),
            "prediction": detection_result.get("prediction", "Unknown"),
            "confidence": detection_result.get("confidence", 0.0)
        }
        
        # Add LIME explanation if available
        if self.lime_available:
            try:
                lime_explanation = self._lime_explain_text(text, detection_result)
                explanations["lime_explanation"] = lime_explanation
            except Exception as e:
                logger.warning(f"LIME explanation failed: {e}")
        
        # Add SHAP explanation if available
        if self.shap_available:
            try:
                shap_explanation = self._shap_explain_text(text, detection_result)
                explanations["shap_explanation"] = shap_explanation
            except Exception as e:
                logger.warning(f"SHAP explanation failed: {e}")
        
        # Generate attention heatmap data
        explanations["attention_heatmap"] = self._generate_attention_heatmap(
            text, detection_result.get("important_tokens", [])
        )
        
        return explanations
    
    def explain_clip_mismatch(self, clip_result: Dict) -> Dict:
        """Explain CLIP image-text mismatch"""
        similarity = clip_result.get("similarity_score", 0.5)
        
        explanation = {
            "similarity_score": similarity,
            "explanation": clip_result.get("explanation", ""),
            "key_factors": []
        }
        
        if similarity < 0.5:
            explanation["key_factors"].append(
                "Low semantic similarity between image and text suggests potential manipulation"
            )
        elif similarity < 0.7:
            explanation["key_factors"].append(
                "Moderate similarity - some discrepancies detected"
            )
        else:
            explanation["key_factors"].append(
                "High similarity - image and text are consistent"
            )
        
        return explanation
    
    def explain_deepfake(self, deepfake_result: Dict) -> Dict:
        """Explain deepfake detection results"""
        deepfake_score = deepfake_result.get("deepfake_score", 0.0)
        
        explanation = {
            "deepfake_score": deepfake_score,
            "is_deepfake": deepfake_result.get("is_deepfake", False),
            "reasoning_flags": []
        }
        
        # Pixel artifacts
        pixel_score = deepfake_result.get("pixel_artifacts_score", 0.0)
        if pixel_score > 0.5:
            explanation["reasoning_flags"].append(
                f"High pixel artifact score ({pixel_score:.2f}) - indicates potential GAN manipulation"
            )
        
        # Face embedding
        face_score = deepfake_result.get("face_embedding_score", 0.0)
        if face_score > 0.5:
            explanation["reasoning_flags"].append(
                f"Face embedding mismatch detected ({face_score:.2f}) - possible face swap"
            )
        
        # Frequency artifacts
        freq_score = deepfake_result.get("frequency_artifacts_score", 0.0)
        if freq_score > 0.3:
            explanation["reasoning_flags"].append(
                f"Frequency domain artifacts detected ({freq_score:.2f}) - GAN fingerprint present"
            )
        
        # Video-specific
        if "blinking_score" in deepfake_result:
            blinking = deepfake_result.get("blinking_score", 0.5)
            if blinking < 0.4:
                explanation["reasoning_flags"].append(
                    "Unnatural blinking pattern detected"
                )
        
        if "lip_sync_score" in deepfake_result:
            lip_sync = deepfake_result.get("lip_sync_score", 0.5)
            if lip_sync < 0.4:
                explanation["reasoning_flags"].append(
                    "Lip-sync inconsistencies detected"
                )
        
        if not explanation["reasoning_flags"]:
            explanation["reasoning_flags"].append(
                "No significant deepfake indicators detected"
            )
        
        return explanation
    
    def explain_full_analysis(self, results: Dict, headline: str, body_text: str) -> Dict:
        """Provide comprehensive XAI explanation for full analysis"""
        explanation = {
            "summary": "",
            "module_explanations": {},
            "decision_factors": []
        }
        
        # Text detection explanation
        if "text_detection" in results:
            text_expl = self.explain_text(headline + " " + body_text, results["text_detection"])
            explanation["module_explanations"]["text_detection"] = text_expl
        
        # CLIP explanation
        if "image_text_consistency" in results:
            clip_expl = self.explain_clip_mismatch(results["image_text_consistency"])
            explanation["module_explanations"]["image_text_consistency"] = clip_expl
        
        # Deepfake explanation
        if "deepfake_detection" in results:
            deepfake_expl = self.explain_deepfake(results["deepfake_detection"])
            explanation["module_explanations"]["deepfake_detection"] = deepfake_expl
        
        # Source credibility
        if "source_credibility" in results:
            source = results["source_credibility"]
            explanation["module_explanations"]["source_credibility"] = {
                "domain": source.get("domain", "unknown"),
                "score": source.get("score", 0.5),
                "message": source.get("message", "")
            }
        
        # Social spread
        if "social_spread" in results:
            social = results["social_spread"]
            explanation["module_explanations"]["social_spread"] = {
                "credibility_score": social.get("credibility_score", 0.5),
                "analysis": social.get("analysis", "")
            }
        
        # Final decision factors
        final_decision = results.get("final_decision", {})
        verdict = final_decision.get("verdict", "Unknown")
        score = final_decision.get("overall_credibility_score", 0.5)
        
        explanation["summary"] = f"Final verdict: {verdict} (credibility score: {score:.2f})"
        
        # Add decision factors
        if "text_detection" in results:
            text_pred = results["text_detection"].get("prediction", "Unknown")
            explanation["decision_factors"].append(
                f"Text analysis: {text_pred} (confidence: {results['text_detection'].get('confidence', 0):.2f})"
            )
        
        if "source_credibility" in results:
            source_score = results["source_credibility"].get("score", 0.5)
            explanation["decision_factors"].append(
                f"Source credibility: {source_score:.2f}"
            )
        
        if "deepfake_detection" in results:
            deepfake_score = results["deepfake_detection"].get("deepfake_score", 0.0)
            explanation["decision_factors"].append(
                f"Deepfake detection: {deepfake_score:.2f} (lower is better)"
            )
        
        return explanation
    
    def _lime_explain_text(self, text: str, detection_result: Dict) -> Optional[Dict]:
        """Generate LIME explanation for text"""
        # Placeholder - would require model access
        # In production, this would use the actual model
        return {
            "note": "LIME explanation requires model access. Implement with actual model.",
            "method": "LIME (Local Interpretable Model-agnostic Explanations)"
        }
    
    def _shap_explain_text(self, text: str, detection_result: Dict) -> Optional[Dict]:
        """Generate SHAP explanation for text"""
        # Placeholder - would require model access
        return {
            "note": "SHAP explanation requires model access. Implement with actual model.",
            "method": "SHAP (SHapley Additive exPlanations)"
        }
    
    def _generate_attention_heatmap(self, text: str, important_tokens: List) -> Dict:
        """Generate attention heatmap data"""
        words = text.split()
        
        # Create word scores based on important tokens
        word_scores = {}
        for token, score in important_tokens:
            # Find matching words
            for word in words:
                if token.lower() in word.lower() or word.lower() in token.lower():
                    word_scores[word] = max(word_scores.get(word, 0), score)
        
        # Normalize scores
        if word_scores:
            max_score = max(word_scores.values())
            word_scores = {word: score / max_score if max_score > 0 else 0 
                          for word, score in word_scores.items()}
        
        return {
            "words": words,
            "scores": [word_scores.get(word, 0.0) for word in words],
            "format": "List of words with corresponding attention scores (0-1)"
        }


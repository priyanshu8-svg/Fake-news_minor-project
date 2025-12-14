"""
Text Fake News Detection using BERT
"""
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import numpy as np
from typing import Dict, Tuple
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TextFakeNewsDetector:
    def __init__(self, model_name: str = "yiyanghkust/finbert-tone"):
        """
        Initialize BERT-based fake news detector
        Using FinBERT as base, can be replaced with other BERT models
        Models are loaded lazily on first use to avoid blocking server startup
        """
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model_name = "distilbert-base-uncased-finetuned-sst-2-english"
        self.model = None
        self.tokenizer = None
        self._model_loaded = False
        logger.info(f"Text detector initialized (device: {self.device}). Model will load on first use.")
    
    def _ensure_model_loaded(self, timeout=15):
        """Load model if not already loaded (lazy loading) with quick timeout"""
        if self._model_loaded:
            return
        
        try:
            logger.info(f"Attempting to load model: {self.model_name}...")
            logger.info("If this takes too long, will use fast fallback method.")
            
            # Load tokenizer first (faster)
            logger.info("Loading tokenizer...")
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            logger.info("Tokenizer loaded. Loading model (this may take time)...")
            
            # Load model (this is the slow part - can take 30-60+ seconds)
            # For now, skip if it's taking too long
            import time
            start = time.time()
            
            self.model = AutoModelForSequenceClassification.from_pretrained(self.model_name)
            elapsed = time.time() - start
            
            if elapsed > timeout:
                logger.warning(f"Model loading took {elapsed:.1f}s (too slow). Using fallback instead.")
                self.model = None
                self.tokenizer = None
                self._model_loaded = True
                return
            
            logger.info("Model downloaded. Moving to device...")
            self.model.to(self.device)
            self.model.eval()
            self._model_loaded = True
            logger.info(f"✓ Model loaded successfully in {elapsed:.1f}s: {self.model_name}")
        except Exception as e:
            logger.warning(f"Could not load model: {e}. Using fallback.")
            import traceback
            logger.warning(traceback.format_exc())
            self.model = None
            self.tokenizer = None
            self._model_loaded = True  # Mark as loaded to avoid retrying
    
    def detect(self, headline: str, body_text: str, use_fallback=False) -> Dict:
        """
        Detect fake news from headline and body text
        
        Args:
            headline: News headline
            body_text: Full article body text
            use_fallback: If True, skip model loading and use fallback immediately
            
        Returns:
            Dictionary with prediction, confidence, and details
        """
        # If fallback requested, use it immediately (fast!)
        if use_fallback:
            logger.info("Using fast fallback detection method (no model required)")
            return self._fallback_detection(headline, body_text)
        
        # Try to load model quickly, but don't wait too long
        import time
        start = time.time()
        
        try:
            self._ensure_model_loaded(timeout=10)  # Only wait 10 seconds for model
        except Exception as e:
            logger.warning(f"Model loading error: {e}. Using fallback.")
            return self._fallback_detection(headline, body_text)
        
        elapsed = time.time() - start
        
        # If model loading took too long or model is None, use fallback
        if self.model is None or elapsed > 15:
            logger.info(f"Model not available or too slow ({elapsed:.1f}s). Using fast fallback detection.")
            return self._fallback_detection(headline, body_text)
        
        # Combine headline and body
        full_text = f"{headline}. {body_text}"
        
        # Truncate if too long (BERT has token limits)
        max_length = 512
        inputs = self.tokenizer(
            full_text,
            truncation=True,
            padding=True,
            max_length=max_length,
            return_tensors="pt"
        )
        
        inputs = {k: v.to(self.device) for k, v in inputs.items()}
        
        with torch.no_grad():
            outputs = self.model(**inputs)
            logits = outputs.logits
            probabilities = torch.nn.functional.softmax(logits, dim=-1)
        
        # Get prediction
        predicted_class = torch.argmax(probabilities, dim=-1).item()
        confidence = probabilities[0][predicted_class].item()
        
        # For fake news detection, we'll use a threshold-based approach
        # Higher confidence in negative sentiment might indicate fake news
        # This is a simplified approach - in production, use a fine-tuned model
        
        # Simple heuristic: if confidence is very high in either direction,
        # it might be suspicious (too certain = potentially fake)
        fake_score = 1 - confidence if confidence > 0.8 else 0.5

        # Blend in heuristic risk analysis for extra robustness
        heuristic = self._fallback_detection(headline, body_text, return_signals=True)
        blended_fake_score = min(0.95, fake_score * 0.6 + heuristic["fake_score"] * 0.4)
        blended_confidence = max(confidence, heuristic["confidence"])
        
        # Get important tokens (attention-based)
        important_tokens = self._get_important_tokens(full_text, inputs)
        
        return {
            "prediction": "Fake" if blended_fake_score > 0.6 else "Real",
            "confidence": max(blended_confidence, 1 - blended_confidence),
            "fake_score": blended_fake_score,
            "real_score": 1 - blended_fake_score,
            "important_tokens": important_tokens[:10],  # Top 10 important tokens
            "model_used": self.model_name,
            "signals": heuristic.get("signals", []),
            "feature_scores": heuristic.get("feature_scores", {}),
        }
    
    def _get_important_tokens(self, text: str, inputs: Dict) -> list:
        """Extract important tokens using attention weights"""
        try:
            with torch.no_grad():
                outputs = self.model(**inputs, output_attentions=True)
                attentions = outputs.attentions
            
            # Get attention from last layer, average across heads
            last_layer_attention = attentions[-1].mean(dim=1).squeeze()
            
            # Average across all positions to get token importance
            token_importance = last_layer_attention.mean(dim=0).cpu().numpy()
            
            # Get token IDs
            token_ids = inputs["input_ids"][0].cpu().numpy()
            
            # Map to tokens and sort by importance
            tokens = self.tokenizer.convert_ids_to_tokens(token_ids)
            token_scores = list(zip(tokens, token_importance))
            token_scores.sort(key=lambda x: x[1], reverse=True)
            
            # Filter out special tokens and return
            important = [(token, float(score)) 
                     for token, score in token_scores 
                     if token not in ['[CLS]', '[SEP]', '[PAD]'] and not token.startswith('##')]
            
            return important
        except Exception as e:
            logger.warning(f"Could not extract important tokens: {e}")
            return []
    
    def _fallback_detection(self, headline: str, body_text: str, return_signals: bool = False) -> Dict:
        """Enhanced fallback detection using improved heuristics and transparency"""
        text = f"{headline} {body_text}"
        lower_text = text.lower()
        words = lower_text.split()
        total_words = max(1, len(words))
        signals = []

        # Enhanced fake news indicators
        fake_indicators = [
            # Clickbait phrases
            "you won't believe", "shocking", "doctors hate", "this one trick",
            "click here", "amazing trick", "guaranteed", "act now",
            "you'll never guess", "what happens next will shock you",
            # Urgency/scarcity
            "limited time", "only today", "don't miss out", "urgent",
            # Sensationalism
            "breaking", "exposed", "secret", "they don't want you to know",
            "hidden truth", "cover-up", "conspiracy",
            # Unsubstantiated claims
            "miracle cure", "instant results", "lose weight fast",
            "get rich quick", "make money from home",
            # Emotional manipulation
            "outrageous", "unbelievable", "incredible", "mind-blowing"
        ]
        
        # Real news indicators
        real_indicators = [
            "according to", "study shows", "research indicates", "published in",
            "scientists found", "experts say", "official statement",
            "peer-reviewed", "journal", "university", "institution"
        ]

        def add_signal(label: str, impact: float, detail: str):
            signals.append({
                "label": label,
                "impact": round(impact, 3),
                "detail": detail
            })
            return impact

        fake_count = sum(1 for indicator in fake_indicators if indicator in lower_text)
        real_count = sum(1 for indicator in real_indicators if indicator in lower_text)

        # Base score from indicator ratios
        fake_ratio = fake_count / max(len(fake_indicators), 1)
        real_ratio = real_count / max(len(real_indicators), 1)
        fake_score = min(fake_ratio * 0.6 + (1 - real_ratio) * 0.25, 0.9)

        if fake_count:
            add_signal("Clickbait / sensational language", fake_ratio * 0.25, f"{fake_count} high-risk phrases detected")
        if real_count:
            add_signal("Citations and evidence", -real_ratio * 0.2, "Contains research/attribution language")

        # Headline/body consistency via Jaccard similarity
        headline_tokens = set(headline.lower().split())
        body_tokens = set(body_text.lower().split())
        overlap = len(headline_tokens & body_tokens) / max(1, len(headline_tokens | body_tokens))
        if overlap < 0.25:
            fake_score += add_signal("Headline/body mismatch", 0.15, "Low topical overlap between headline and body")
        elif overlap < 0.4:
            fake_score += add_signal("Possible mismatch", 0.05, "Moderate overlap between headline and body")
        else:
            add_signal("Consistent headline/body", -0.05, "Headline matches article body well")

        # Excessive punctuation or all-caps words
        exclamation_count = text.count("!")
        question_count = text.count("?")
        all_caps_words = [w for w in text.split() if len(w) > 3 and w.isupper()]
        if exclamation_count > total_words * 0.1:
            fake_score += add_signal("Excessive exclamation", 0.1, "High number of exclamation marks")
        if question_count > total_words * 0.1:
            fake_score += add_signal("Sensational questioning", 0.05, "Many rhetorical questions present")
        if len(all_caps_words) > 2:
            fake_score += add_signal("All-caps emphasis", 0.08, f"{len(all_caps_words)} shouted words found")

        # Hedge words vs certainty balance
        hedge_words = {"maybe", "might", "could", "unconfirmed", "reportedly"}
        certainty_words = {"definitely", "proven", "undeniable", "confirmed"}
        hedge_ratio = sum(1 for w in words if w in hedge_words) / total_words
        certainty_ratio = sum(1 for w in words if w in certainty_words) / total_words
        if certainty_ratio > 0.02 and hedge_ratio < 0.005:
            fake_score += add_signal("Overconfident claims", 0.08, "Strong certainty language without hedging")

        # Link density as proxy for citations
        url_like = sum(1 for w in words if "http" in w or "www." in w)
        if url_like == 0 and real_count == 0 and len(body_tokens) > 80:
            fake_score += add_signal("No citations", 0.06, "Long article without external references")

        # Clamp and normalize
        fake_score = max(0.0, min(fake_score, 0.95))
        confidence = min(1.0, abs(fake_score - 0.5) * 2 + len(signals) * 0.02)

        result = {
            "prediction": "Fake" if fake_score > 0.5 else "Real",
            "confidence": confidence,
            "fake_score": fake_score,
            "real_score": 1 - fake_score,
            "important_tokens": [],
            "model_used": "enhanced_heuristic_fallback",
            "signals": signals if return_signals else [],
            "feature_scores": {
                "headline_body_overlap": overlap,
                "clickbait_ratio": fake_ratio,
                "evidence_ratio": real_ratio,
                "capitalized_words": len(all_caps_words),
                "exclamation_marks": exclamation_count,
            },
        }

        return result


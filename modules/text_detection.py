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
        
        # Get important tokens (attention-based)
        important_tokens = self._get_important_tokens(full_text, inputs)
        
        return {
            "prediction": "Fake" if fake_score > 0.6 else "Real",
            "confidence": max(confidence, 1 - confidence),
            "fake_score": fake_score,
            "real_score": 1 - fake_score,
            "important_tokens": important_tokens[:10],  # Top 10 important tokens
            "model_used": self.model_name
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
    
    def _fallback_detection(self, headline: str, body_text: str) -> Dict:
        """Enhanced fallback detection using improved heuristics"""
        text = f"{headline} {body_text}".lower()
        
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
        
        fake_count = sum(1 for indicator in fake_indicators if indicator in text)
        real_count = sum(1 for indicator in real_indicators if indicator in text)
        
        # Calculate scores
        total_indicators = len(fake_indicators) + len(real_indicators)
        fake_ratio = fake_count / max(len(fake_indicators), 1)
        real_ratio = real_count / max(len(real_indicators), 1)
        
        # Normalize and combine
        fake_score = min(fake_ratio * 0.7 + (1 - real_ratio) * 0.3, 0.9)
        
        # Check for excessive punctuation (common in fake news)
        exclamation_count = text.count('!')
        question_count = text.count('?')
        if exclamation_count > len(text.split()) * 0.1:  # More than 10% exclamation
            fake_score = min(fake_score + 0.2, 0.9)
        
        return {
            "prediction": "Fake" if fake_score > 0.5 else "Real",
            "confidence": abs(fake_score - 0.5) * 2,  # Convert to 0-1 confidence
            "fake_score": fake_score,
            "real_score": 1 - fake_score,
            "important_tokens": [],
            "model_used": "enhanced_heuristic_fallback"
        }


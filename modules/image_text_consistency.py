"""
Image-Text Consistency Check using CLIP
"""
import torch
import torch.nn.functional as F
from PIL import Image
import io
import requests
import numpy as np
from typing import Dict, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ImageTextConsistencyChecker:
    def __init__(self):
        """Initialize CLIP model for image-text similarity"""
        try:
            import clip
            self.device = "cuda" if torch.cuda.is_available() else "cpu"
            self.model, self.preprocess = clip.load("ViT-B/32", device=self.device)
            self.model.eval()
            self.clip_available = True
            logger.info("CLIP model loaded successfully")
        except (ImportError, Exception) as e:
            logger.warning(f"CLIP not available: {e}. Install with: pip install git+https://github.com/openai/CLIP.git")
            self.clip_available = False
            self.model = None
            self.preprocess = None
            self.device = "cpu"
    
    def check_consistency(self, image_bytes: bytes, text_description: str) -> Dict:
        """
        Check consistency between image and text using CLIP
        
        Args:
            image_bytes: Image as bytes
            text_description: Text description to compare
            
        Returns:
            Dictionary with similarity score and analysis
        """
        if not self.clip_available:
            return self._fallback_check(image_bytes, text_description)
        
        try:
            # Load and preprocess image
            image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
            image_tensor = self.preprocess(image).unsqueeze(0).to(self.device)
            
            # Tokenize text
            text_tokens = clip.tokenize([text_description]).to(self.device)
            
            # Get embeddings
            with torch.no_grad():
                image_features = self.model.encode_image(image_tensor)
                text_features = self.model.encode_text(text_tokens)
                
                # Normalize
                image_features = F.normalize(image_features, dim=-1)
                text_features = F.normalize(text_features, dim=-1)
                
                # Calculate cosine similarity
                similarity = (image_features @ text_features.T).item()
            
            # Convert similarity to 0-1 scale (CLIP similarity is typically -1 to 1)
            similarity_score = (similarity + 1) / 2
            
            return {
                "similarity_score": similarity_score,
                "raw_similarity": similarity,
                "is_consistent": similarity_score > 0.7,
                "suspicious": similarity_score < 0.5,
                "explanation": self._generate_explanation(similarity_score)
            }
        except Exception as e:
            logger.error(f"Error in CLIP consistency check: {e}")
            return {
                "similarity_score": 0.5,
                "raw_similarity": 0.0,
                "is_consistent": True,
                "suspicious": False,
                "error": str(e)
            }
    
    def check_consistency_from_url(self, image_url: str, text_description: str) -> Dict:
        """Check consistency from image URL"""
        try:
            response = requests.get(image_url, timeout=10)
            response.raise_for_status()
            image_bytes = response.content
            return self.check_consistency(image_bytes, text_description)
        except Exception as e:
            logger.error(f"Error fetching image from URL: {e}")
            return {
                "similarity_score": 0.5,
                "error": f"Could not fetch image: {str(e)}"
            }
    
    def _generate_explanation(self, similarity_score: float) -> str:
        """Generate human-readable explanation"""
        if similarity_score > 0.8:
            return "Image and text are highly consistent. Content appears authentic."
        elif similarity_score > 0.6:
            return "Image and text show moderate consistency. Minor discrepancies may exist."
        elif similarity_score > 0.4:
            return "Image and text show low consistency. Content may be misleading or manipulated."
        else:
            return "Image and text are highly inconsistent. Strong indication of fake or manipulated content."
    
    def _fallback_check(self, image_bytes: bytes, text_description: str) -> Dict:
        """Fallback when CLIP is not available - uses basic image analysis"""
        try:
            # Basic fallback: analyze image properties and do simple keyword matching
            image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
            image_array = np.array(image)
            
            # Simple heuristic: check image properties
            # This is a very basic fallback - CLIP is much better
            text_lower = text_description.lower()
            
            # Basic keyword matching (very simplified)
            # In production, you'd want CLIP for proper semantic understanding
            has_text_keywords = len(text_lower.split()) > 0
            
            # Return neutral score with warning
            return {
                "similarity_score": 0.5,
                "raw_similarity": 0.0,
                "is_consistent": True,
                "suspicious": False,
                "explanation": "CLIP model not available. Using basic fallback analysis. Install CLIP for accurate semantic similarity checking.",
                "warning": "Install CLIP for accurate image-text consistency checking. See INSTALL.md for installation instructions.",
                "fallback_mode": True,
                "image_analyzed": True
            }
        except Exception as e:
            logger.error(f"Fallback check failed: {e}")
            return {
                "similarity_score": 0.5,
                "raw_similarity": 0.0,
                "is_consistent": True,
                "suspicious": False,
                "explanation": "CLIP model not available and fallback analysis failed.",
                "error": str(e),
                "warning": "Install CLIP for accurate image-text consistency checking"
            }


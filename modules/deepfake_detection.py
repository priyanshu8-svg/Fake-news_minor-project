"""
Deepfake Detection Module
- Image: XceptionNet, FaceNet, frequency-domain analysis
- Video: Temporal consistency, blinking, lip-sync
"""
import torch
import torch.nn as nn
import numpy as np
from PIL import Image
import io
import cv2
import requests
from typing import Dict, Optional, List
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DeepfakeDetector:
    def __init__(self):
        """Initialize deepfake detection models"""
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        
        # Try to load XceptionNet for deepfake detection
        try:
            # Using a pre-trained model structure (simplified)
            self.xception_model = self._load_xception_model()
            logger.info("XceptionNet model initialized")
        except Exception as e:
            logger.warning(f"Could not load XceptionNet: {e}")
            self.xception_model = None
        
        # Try to load FaceNet for face embedding
        try:
            from deepface import DeepFace
            self.deepface_available = True
            logger.info("DeepFace available for face analysis")
        except ImportError:
            logger.warning("DeepFace not available. Install with: pip install deepface")
            self.deepface_available = False
    
    def detect_image(self, image_bytes: bytes) -> Dict:
        """
        Detect deepfake in image
        
        Args:
            image_bytes: Image as bytes
            
        Returns:
            Dictionary with deepfake score and analysis
        """
        try:
            image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
            image_array = np.array(image)
            
            results = {}
            
            # 1. Pixel artifacts detection (XceptionNet)
            pixel_score = self._detect_pixel_artifacts(image_array)
            results["pixel_artifacts_score"] = pixel_score
            
            # 2. Face embedding mismatch (FaceNet/DeepFace)
            face_score = self._detect_face_mismatch(image_array)
            results["face_embedding_score"] = face_score
            
            # 3. Frequency-domain GAN fingerprinting
            frequency_score = self._detect_frequency_artifacts(image_array)
            results["frequency_artifacts_score"] = frequency_score
            
            # Combine scores
            deepfake_score = (pixel_score * 0.4 + face_score * 0.3 + frequency_score * 0.3)
            
            results["deepfake_score"] = float(deepfake_score)
            results["is_deepfake"] = deepfake_score > 0.5
            results["confidence"] = abs(deepfake_score - 0.5) * 2
            
            return results
        except Exception as e:
            logger.error(f"Error in image deepfake detection: {e}")
            return {
                "deepfake_score": 0.0,
                "is_deepfake": False,
                "error": str(e)
            }
    
    def detect_image_from_url(self, image_url: str) -> Dict:
        """Detect deepfake from image URL"""
        try:
            response = requests.get(image_url, timeout=10)
            response.raise_for_status()
            image_bytes = response.content
            return self.detect_image(image_bytes)
        except Exception as e:
            logger.error(f"Error fetching image from URL: {e}")
            return {
                "deepfake_score": 0.0,
                "error": f"Could not fetch image: {str(e)}"
            }
    
    def detect_video(self, video_bytes: bytes) -> Dict:
        """
        Detect deepfake in video
        
        Args:
            video_bytes: Video as bytes
            
        Returns:
            Dictionary with deepfake score and temporal analysis
        """
        try:
            # Save video to temporary file
            import tempfile
            import os
            
            with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tmp_file:
                tmp_file.write(video_bytes)
                tmp_path = tmp_file.name
            
            try:
                # Load video
                cap = cv2.VideoCapture(tmp_path)
                frames = []
                
                while cap.isOpened():
                    ret, frame = cap.read()
                    if not ret:
                        break
                    frames.append(frame)
                
                cap.release()
                
                if len(frames) == 0:
                    return {"deepfake_score": 0.0, "error": "No frames extracted"}
                
                # Temporal consistency checks
                blinking_score = self._check_blinking_pattern(frames)
                lip_sync_score = self._check_lip_sync(frames)
                temporal_score = self._check_temporal_consistency(frames)
                
                # Average frame deepfake scores
                frame_scores = []
                for frame in frames[::10]:  # Sample every 10th frame
                    frame_score = self.detect_image(cv2.imencode('.jpg', frame)[1].tobytes())
                    frame_scores.append(frame_score.get("deepfake_score", 0.0))
                
                avg_frame_score = np.mean(frame_scores) if frame_scores else 0.0
                
                # Combine scores
                deepfake_score = (
                    avg_frame_score * 0.4 +
                    (1 - blinking_score) * 0.2 +
                    (1 - lip_sync_score) * 0.2 +
                    (1 - temporal_score) * 0.2
                )
                
                return {
                    "deepfake_score": float(deepfake_score),
                    "is_deepfake": deepfake_score > 0.5,
                    "blinking_score": blinking_score,
                    "lip_sync_score": lip_sync_score,
                    "temporal_consistency_score": temporal_score,
                    "frame_analysis": {
                        "frames_analyzed": len(frames),
                        "avg_frame_deepfake_score": float(avg_frame_score)
                    }
                }
            finally:
                os.unlink(tmp_path)
        except Exception as e:
            logger.error(f"Error in video deepfake detection: {e}")
            return {
                "deepfake_score": 0.0,
                "is_deepfake": False,
                "error": str(e)
            }
    
    def _detect_pixel_artifacts(self, image_array: np.ndarray) -> float:
        """Detect pixel-level artifacts using XceptionNet approach"""
        if self.xception_model is None:
            # Fallback: simple artifact detection
            return self._simple_artifact_detection(image_array)
        
        try:
            # Preprocess image
            image_tensor = self._preprocess_image(image_array)
            
            with torch.no_grad():
                output = self.xception_model(image_tensor)
                # Assuming binary classification: [real_prob, fake_prob]
                fake_prob = torch.softmax(output, dim=1)[0][1].item()
            
            return fake_prob
        except Exception as e:
            logger.warning(f"XceptionNet detection failed: {e}")
            return self._simple_artifact_detection(image_array)
    
    def _detect_face_mismatch(self, image_array: np.ndarray) -> float:
        """Detect face embedding mismatches using FaceNet/DeepFace"""
        if not self.deepface_available:
            return 0.0
        
        try:
            from deepface import DeepFace
            
            # Analyze face
            result = DeepFace.analyze(
                image_array,
                actions=['age', 'gender', 'race', 'emotion'],
                enforce_detection=False,
                silent=True
            )
            
            # Check for inconsistencies
            # If analysis fails or shows anomalies, might be deepfake
            if isinstance(result, dict) and 'error' not in result:
                # Simple heuristic: if confidence is very low, might be fake
                confidence = result.get('confidence', 0.5)
                return 1 - confidence
            else:
                return 0.7  # High suspicion if face detection fails
        except Exception as e:
            logger.warning(f"Face analysis failed: {e}")
            return 0.3
    
    def _detect_frequency_artifacts(self, image_array: np.ndarray) -> float:
        """Detect GAN fingerprints in frequency domain"""
        try:
            # Convert to grayscale
            if len(image_array.shape) == 3:
                gray = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)
            else:
                gray = image_array
            
            # FFT
            fft = np.fft.fft2(gray)
            fft_shift = np.fft.fftshift(fft)
            magnitude = np.abs(fft_shift)
            
            # Check for unusual patterns (GANs often leave artifacts in frequency domain)
            # High frequency artifacts
            h, w = magnitude.shape
            center_h, center_w = h // 2, w // 2
            
            # Check for grid-like patterns (common in GAN artifacts)
            edge_magnitude = np.mean([
                np.mean(magnitude[:center_h//4, :]),
                np.mean(magnitude[-center_h//4:, :]),
                np.mean(magnitude[:, :center_w//4]),
                np.mean(magnitude[:, -center_w//4:])
            ])
            
            center_magnitude = np.mean(magnitude[center_h//2:center_h//2+center_h//4,
                                                 center_w//2:center_w//2+center_w//4])
            
            # If edges have unusually high magnitude, might be artifacts
            artifact_score = min(edge_magnitude / (center_magnitude + 1e-6), 1.0)
            
            return artifact_score * 0.5  # Scale down
        except Exception as e:
            logger.warning(f"Frequency analysis failed: {e}")
            return 0.0
    
    def _check_blinking_pattern(self, frames: List[np.ndarray]) -> float:
        """Check for natural blinking patterns"""
        # Simplified: check for eye region consistency
        # In production, use proper eye detection
        try:
            if len(frames) < 10:
                return 0.5
            
            # Sample frames
            sample_frames = frames[::max(1, len(frames)//10)]
            
            # Simple consistency check
            # This is a placeholder - real implementation would detect eyes
            consistency_scores = []
            for i in range(len(sample_frames) - 1):
                # Compare consecutive frames
                diff = np.mean(np.abs(sample_frames[i].astype(float) - 
                                     sample_frames[i+1].astype(float)))
                consistency_scores.append(1.0 / (1.0 + diff / 255.0))
            
            return np.mean(consistency_scores) if consistency_scores else 0.5
        except Exception as e:
            logger.warning(f"Blinking check failed: {e}")
            return 0.5
    
    def _check_lip_sync(self, frames: List[np.ndarray]) -> float:
        """Check lip-sync consistency"""
        # Placeholder - would require audio analysis
        return 0.5
    
    def _check_temporal_consistency(self, frames: List[np.ndarray]) -> float:
        """Check temporal consistency across frames"""
        try:
            if len(frames) < 5:
                return 0.5
            
            # Calculate optical flow or frame differences
            consistency_scores = []
            for i in range(len(frames) - 1):
                frame1 = cv2.cvtColor(frames[i], cv2.COLOR_RGB2GRAY) if len(frames[i].shape) == 3 else frames[i]
                frame2 = cv2.cvtColor(frames[i+1], cv2.COLOR_RGB2GRAY) if len(frames[i+1].shape) == 3 else frames[i+1]
                
                # Calculate structural similarity
                diff = np.mean(np.abs(frame1.astype(float) - frame2.astype(float)))
                consistency = 1.0 / (1.0 + diff / 255.0)
                consistency_scores.append(consistency)
            
            return np.mean(consistency_scores) if consistency_scores else 0.5
        except Exception as e:
            logger.warning(f"Temporal consistency check failed: {e}")
            return 0.5
    
    def _simple_artifact_detection(self, image_array: np.ndarray) -> float:
        """Simple fallback artifact detection"""
        try:
            # Check for compression artifacts, unusual patterns
            gray = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY) if len(image_array.shape) == 3 else image_array
            
            # Laplacian variance (blur detection)
            laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
            
            # Very low variance might indicate manipulation
            if laplacian_var < 100:
                return 0.6
            elif laplacian_var > 1000:
                return 0.3
            else:
                return 0.1
        except:
            return 0.0
    
    def _preprocess_image(self, image_array: np.ndarray) -> torch.Tensor:
        """Preprocess image for XceptionNet"""
        # Resize to 299x299 (XceptionNet input size)
        image_resized = cv2.resize(image_array, (299, 299))
        # Normalize
        image_normalized = image_resized.astype(np.float32) / 255.0
        # Convert to tensor and add batch dimension
        image_tensor = torch.from_numpy(image_normalized).permute(2, 0, 1).unsqueeze(0)
        return image_tensor.to(self.device)
    
    def _load_xception_model(self) -> Optional[nn.Module]:
        """Load XceptionNet model (simplified version)"""
        # In production, load a pre-trained deepfake detection model
        # For now, return None to use fallback
        return None


from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
import uvicorn
import logging
from pydantic import BaseModel
from modules.text_detection import TextFakeNewsDetector
from modules.image_text_consistency import ImageTextConsistencyChecker
from modules.deepfake_detection import DeepfakeDetector
from modules.source_credibility import SourceCredibilityScorer
from modules.social_spread import SocialSpreadAnalyzer
from modules.xai import XAIExplainer

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Fake News Detection API",
    description="Comprehensive fake news detection system with NLP, CLIP, Deepfake detection, and XAI",
    version="1.0.0"
)

# Add CORS middleware for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize modules (lazy loading - models load on first use)
text_detector = None
image_text_checker = None
deepfake_detector = None
source_scorer = None
social_analyzer = None
xai_explainer = None

def get_text_detector():
    global text_detector
    if text_detector is None:
        text_detector = TextFakeNewsDetector()
    return text_detector

def get_image_text_checker():
    global image_text_checker
    if image_text_checker is None:
        image_text_checker = ImageTextConsistencyChecker()
    return image_text_checker

def get_deepfake_detector():
    global deepfake_detector
    if deepfake_detector is None:
        deepfake_detector = DeepfakeDetector()
    return deepfake_detector

def get_source_scorer():
    global source_scorer
    if source_scorer is None:
        source_scorer = SourceCredibilityScorer()
    return source_scorer

def get_social_analyzer():
    global social_analyzer
    if social_analyzer is None:
        social_analyzer = SocialSpreadAnalyzer()
    return social_analyzer

def get_xai_explainer():
    global xai_explainer
    if xai_explainer is None:
        xai_explainer = XAIExplainer()
    return xai_explainer


class TextInput(BaseModel):
    headline: str
    body_text: str
    source_url: Optional[str] = None


class ImageInput(BaseModel):
    image_url: Optional[str] = None
    text_description: str


@app.get("/")
async def root():
    return {
        "message": "Fake News Detection API",
        "endpoints": {
            "text_detection": "/api/detect/text",
            "image_text_consistency": "/api/detect/image-text",
            "deepfake_detection": "/api/detect/deepfake",
            "full_analysis": "/api/detect/full",
            "docs": "/docs"
        }
    }


@app.post("/api/detect/text")
async def detect_text_fake_news(input_data: TextInput):
    """Detect fake news from text using BERT"""
    try:
        detector = get_text_detector()
        result = detector.detect(input_data.headline, input_data.body_text)
        
        # Add XAI explanation
        explainer = get_xai_explainer()
        explanation = explainer.explain_text(
            input_data.headline + " " + input_data.body_text,
            result
        )
        result["explanation"] = explanation
        
        return JSONResponse(content=result)
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )


@app.post("/api/detect/image-text")
async def check_image_text_consistency(
    image: UploadFile = File(None),
    text_description: str = Form(...),
    image_url: Optional[str] = Form(None)
):
    """Check consistency between image and text using CLIP"""
    try:
        checker = get_image_text_checker()
        if image:
            image_bytes = await image.read()
            result = checker.check_consistency(image_bytes, text_description)
        elif image_url:
            result = checker.check_consistency_from_url(image_url, text_description)
        else:
            return JSONResponse(
                status_code=400,
                content={"error": "Either image file or image_url must be provided"}
            )
        
        # Add XAI explanation
        explainer = get_xai_explainer()
        explanation = explainer.explain_clip_mismatch(result)
        result["explanation"] = explanation
        
        return JSONResponse(content=result)
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )


@app.post("/api/detect/deepfake")
async def detect_deepfake(
    image: UploadFile = File(None),
    video: UploadFile = File(None),
    image_url: Optional[str] = Form(None)
):
    """Detect deepfakes in images or videos"""
    try:
        detector = get_deepfake_detector()
        if image:
            image_bytes = await image.read()
            result = detector.detect_image(image_bytes)
        elif image_url:
            result = detector.detect_image_from_url(image_url)
        elif video:
            video_bytes = await video.read()
            result = detector.detect_video(video_bytes)
        else:
            return JSONResponse(
                status_code=400,
                content={"error": "Either image, video, or image_url must be provided"}
            )
        
        # Add XAI explanation
        explainer = get_xai_explainer()
        explanation = explainer.explain_deepfake(result)
        result["explanation"] = explanation
        
        return JSONResponse(content=result)
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )


@app.post("/api/detect/full")
async def full_analysis(
    headline: str = Form(...),
    body_text: str = Form(...),
    source_url: Optional[str] = Form(None),
    image: UploadFile = File(None),
    video: UploadFile = File(None),
    image_url: Optional[str] = Form(None),
    text_description: Optional[str] = Form(None)
):
    """Comprehensive fake news detection combining all modules"""
    import logging
    logger = logging.getLogger(__name__)
    
    try:
        results = {}
        
        # 1. Text Detection - Use fast fallback by default for now
        # Model can load in background for future requests
        try:
            text_det = get_text_detector()
            # Use fallback immediately for fast results
            # The enhanced fallback is quite good and works instantly
            logger.info("Using fast detection method (fallback)")
            text_result = text_det.detect(headline, body_text, use_fallback=True)
            results["text_detection"] = text_result
        except Exception as e:
            logger.error(f"Text detection failed: {e}")
            import traceback
            traceback.print_exc()
            # Last resort: use fallback
            try:
                text_det = get_text_detector()
                text_result = text_det.detect(headline, body_text, use_fallback=True)
                results["text_detection"] = text_result
            except:
                results["text_detection"] = {
                    "error": str(e),
                    "prediction": "Unknown",
                    "confidence": 0.0
                }
        
        # 2. Source Credibility
        try:
            source_sc = get_source_scorer()
            if source_url:
                source_result = source_sc.score(source_url)
                results["source_credibility"] = source_result
            else:
                results["source_credibility"] = {"score": 0.5, "message": "No source URL provided"}
        except Exception as e:
            logger.error(f"Source credibility check failed: {e}")
            results["source_credibility"] = {
                "error": str(e),
                "score": 0.5
            }
        
        # 3. Image-Text Consistency (if image provided)
        image_bytes = None
        if image or image_url:
            try:
                img_checker = get_image_text_checker()
                if image:
                    # Read image once and reuse
                    image_bytes = await image.read()
                    clip_result = img_checker.check_consistency(
                        image_bytes, 
                        text_description or headline
                    )
                else:
                    clip_result = img_checker.check_consistency_from_url(
                        image_url, 
                        text_description or headline
                    )
                results["image_text_consistency"] = clip_result
            except Exception as e:
                logger.error(f"Image-text consistency check failed: {e}")
                results["image_text_consistency"] = {
                    "error": str(e),
                    "similarity_score": 0.5
                }
        
        # 4. Deepfake Detection (if image/video provided)
        if image or image_url or video:
            try:
                deepfake_det = get_deepfake_detector()
                if image:
                    # Reuse image_bytes if already read
                    if image_bytes is None:
                        image_bytes = await image.read()
                    deepfake_result = deepfake_det.detect_image(image_bytes)
                    results["deepfake_detection"] = deepfake_result
                elif image_url:
                    deepfake_result = deepfake_det.detect_image_from_url(image_url)
                    results["deepfake_detection"] = deepfake_result
                elif video:
                    video_bytes = await video.read()
                    deepfake_result = deepfake_det.detect_video(video_bytes)
                    results["deepfake_detection"] = deepfake_result
            except Exception as e:
                logger.error(f"Deepfake detection failed: {e}")
                results["deepfake_detection"] = {
                    "error": str(e),
                    "deepfake_score": 0.0
                }
        
        # 5. Social Spread Analysis (if source_url provided)
        if source_url:
            try:
                social_an = get_social_analyzer()
                social_result = social_an.analyze(source_url)
                results["social_spread"] = social_result
            except Exception as e:
                logger.error(f"Social spread analysis failed: {e}")
                results["social_spread"] = {
                    "error": str(e),
                    "credibility_score": 0.5
                }
        
        # 6. Calculate Final Score
        try:
            final_score = calculate_final_score(results)
            results["final_decision"] = final_score
        except Exception as e:
            logger.error(f"Final score calculation failed: {e}")
            results["final_decision"] = {
                "overall_credibility_score": 0.5,
                "verdict": "Unknown",
                "confidence": 0.0,
                "error": str(e)
            }
        
        # 7. XAI Explanations
        try:
            xai_exp = get_xai_explainer()
            xai_explanation = xai_exp.explain_full_analysis(results, headline, body_text)
            results["xai_explanation"] = xai_explanation
        except Exception as e:
            logger.error(f"XAI explanation failed: {e}")
            results["xai_explanation"] = {
                "error": str(e),
                "summary": "Explanation unavailable"
            }
        
        return JSONResponse(content=results)
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        logger.error(f"Full analysis failed: {e}\n{error_details}")
        return JSONResponse(
            status_code=500,
            content={
                "error": str(e),
                "details": error_details,
                "message": "An error occurred during analysis. Please check the server logs for details."
            }
        )


def calculate_final_score(results: dict) -> dict:
    """Calculate weighted final score from all modules"""
    weights = {
        "text_detection": 0.4,
        "source_credibility": 0.2,
        "image_text_consistency": 0.15,
        "deepfake_detection": 0.15,
        "social_spread": 0.1
    }
    
    scores = []
    total_weight = 0
    
    # Text detection score (0 = fake, 1 = real)
    if "text_detection" in results:
        text_score = results["text_detection"].get("confidence", 0.5)
        if results["text_detection"].get("prediction") == "Fake":
            text_score = 1 - text_score
        scores.append(text_score * weights["text_detection"])
        total_weight += weights["text_detection"]
    
    # Source credibility
    if "source_credibility" in results:
        source_score = results["source_credibility"].get("score", 0.5)
        scores.append(source_score * weights["source_credibility"])
        total_weight += weights["source_credibility"]
    
    # Image-text consistency (high similarity = more real)
    if "image_text_consistency" in results:
        clip_score = results["image_text_consistency"].get("similarity_score", 0.5)
        scores.append(clip_score * weights["image_text_consistency"])
        total_weight += weights["image_text_consistency"]
    
    # Deepfake detection (low deepfake score = more real)
    if "deepfake_detection" in results:
        deepfake_score = results["deepfake_detection"].get("deepfake_score", 0.0)
        real_score = 1 - deepfake_score
        scores.append(real_score * weights["deepfake_detection"])
        total_weight += weights["deepfake_detection"]
    
    # Social spread
    if "social_spread" in results:
        social_score = results["social_spread"].get("credibility_score", 0.5)
        scores.append(social_score * weights["social_spread"])
        total_weight += weights["social_spread"]
    
    if total_weight == 0:
        final_score = 0.5
    else:
        final_score = sum(scores) / total_weight
    
    return {
        "overall_credibility_score": final_score,
        "verdict": "Real" if final_score >= 0.6 else "Fake" if final_score <= 0.4 else "Uncertain",
        "confidence": abs(final_score - 0.5) * 2  # Convert to 0-1 scale
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

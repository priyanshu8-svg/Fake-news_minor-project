# Fake News Detection API

A comprehensive fake news detection system built with FastAPI that combines multiple detection modules:

1. **Text Fake News Detection (NLP)** - Uses BERT models from HuggingFace
2. **Image-Text Consistency Check** - Uses OpenAI CLIP to measure similarity
3. **Deepfake Detection** - Detects deepfakes in images and videos using multiple techniques
4. **Source Credibility Score** - Checks domain trust level
5. **Social Spread Analysis** - Analyzes content spread patterns
6. **Explainable AI (XAI)** - Provides explanations using LIME, SHAP, and attention heatmaps

## Installation

1. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

2. **Install CLIP (for image-text consistency):**
```bash
pip install git+https://github.com/openai/CLIP.git
```

3. **Note:** Some models will be downloaded automatically on first use:
   - BERT models from HuggingFace
   - CLIP models
   - DeepFace models

## Running the API

Start the server:
```bash
uvicorn main:app --reload
```

The API will be available at:
- **API Base:** http://127.0.0.1:8000
- **Interactive Docs:** http://127.0.0.1:8000/docs
- **Alternative Docs:** http://127.0.0.1:8000/redoc

## Authentication

Detection endpoints are now protected. Obtain a bearer token via:
```bash
curl -X POST http://127.0.0.1:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "demo@fakenews.ai", "password": "secure123"}'
```
Use the returned token in the `Authorization: Bearer <token>` header for `/api/detect/*` requests. The React frontend handles this automatically after you log in with the same demo credentials.

## API Endpoints

### 1. Root Endpoint
```
GET /
```
Returns API information and available endpoints.

### 2. Text Detection
```
POST /api/detect/text
```
Detects fake news from text using BERT.

**Request Body:**
```json
{
  "headline": "Breaking: Shocking news!",
  "body_text": "Full article text here...",
  "source_url": "https://example.com/article" (optional)
}
```

**Response:**
```json
{
  "prediction": "Fake" or "Real",
  "confidence": 0.85,
  "fake_score": 0.75,
  "real_score": 0.25,
  "important_tokens": [["word", 0.95], ...],
  "explanation": {...}
}
```

### 3. Image-Text Consistency
```
POST /api/detect/image-text
```
Checks consistency between image and text using CLIP.

**Form Data:**
- `image`: Image file (optional)
- `image_url`: URL to image (optional)
- `text_description`: Text description

**Response:**
```json
{
  "similarity_score": 0.75,
  "is_consistent": true,
  "suspicious": false,
  "explanation": {...}
}
```

### 4. Deepfake Detection
```
POST /api/detect/deepfake
```
Detects deepfakes in images or videos.

**Form Data:**
- `image`: Image file (optional)
- `video`: Video file (optional)
- `image_url`: URL to image (optional)

**Response:**
```json
{
  "deepfake_score": 0.3,
  "is_deepfake": false,
  "pixel_artifacts_score": 0.2,
  "face_embedding_score": 0.1,
  "frequency_artifacts_score": 0.15,
  "explanation": {...}
}
```

### 5. Full Analysis
```
POST /api/detect/full
```
Comprehensive analysis combining all modules.

**Form Data:**
- `headline`: News headline (required)
- `body_text`: Article body text (required)
- `source_url`: Source URL (optional)
- `image`: Image file (optional)
- `video`: Video file (optional)
- `image_url`: URL to image (optional)
- `text_description`: Image description (optional)

**Response:**
```json
{
  "text_detection": {...},
  "source_credibility": {...},
  "image_text_consistency": {...},
  "deepfake_detection": {...},
  "social_spread": {...},
  "final_decision": {
    "overall_credibility_score": 0.75,
    "verdict": "Real",
    "confidence": 0.5
  },
  "xai_explanation": {...}
}
```

## Module Details

### Text Detection
- Uses BERT-based models (DistilBERT as base, can be replaced with fine-tuned models)
- Extracts important tokens using attention weights
- Provides confidence scores

### Image-Text Consistency
- Uses OpenAI CLIP (ViT-B/32)
- Calculates cosine similarity between image and text embeddings
- Flags suspicious mismatches

### Deepfake Detection
- **Images:**
  - Pixel artifacts detection (XceptionNet approach)
  - Face embedding mismatch (DeepFace)
  - Frequency-domain GAN fingerprinting
- **Videos:**
  - Temporal consistency checks
  - Blinking pattern analysis
  - Lip-sync verification

### Source Credibility
- Checks against trusted/suspicious domain databases
- Pattern matching for suspicious URLs
- HTTPS verification

### Social Spread Analysis
- Analyzes account patterns (simulated - connect to real APIs for production)
- Flags suspicious account ratios
- Detects coordinated spread

### Explainable AI
- **LIME:** Local interpretable explanations
- **SHAP:** SHapley Additive exPlanations
- **Attention Heatmaps:** Visualize important words/tokens
- Comprehensive reasoning for each detection

## Usage Examples

### Using cURL

**Text Detection:**
```bash
curl -X POST "http://127.0.0.1:8000/api/detect/text" \
  -H "Content-Type: application/json" \
  -d '{
    "headline": "Breaking news!",
    "body_text": "This is the article content..."
  }'
```

**Full Analysis:**
```bash
curl -X POST "http://127.0.0.1:8000/api/detect/full" \
  -F "headline=Breaking news!" \
  -F "body_text=Article content..." \
  -F "source_url=https://example.com/article" \
  -F "image=@image.jpg"
```

### Using Python

```python
import requests

# Text detection
response = requests.post(
    "http://127.0.0.1:8000/api/detect/text",
    json={
        "headline": "Breaking news!",
        "body_text": "Article content..."
    }
)
print(response.json())

# Full analysis with image
with open("image.jpg", "rb") as f:
    response = requests.post(
        "http://127.0.0.1:8000/api/detect/full",
        data={
            "headline": "Breaking news!",
            "body_text": "Article content...",
            "source_url": "https://example.com"
        },
        files={"image": f}
    )
print(response.json())
```

## Notes

- **Model Downloads:** First run will download models (BERT, CLIP, etc.) - this may take time
- **GPU Support:** Automatically uses GPU if available, falls back to CPU
- **Production:** For production use, consider:
  - Fine-tuning BERT on fake news datasets
  - Connecting to real social media APIs
  - Using production-grade deepfake detection models
  - Implementing caching for models
  - Adding authentication/rate limiting

## License

This project is provided as-is for educational and research purposes.


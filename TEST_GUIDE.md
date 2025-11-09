# Step-by-Step Testing Guide

## Step 1: Verify Installation

First, make sure all dependencies are installed:

```powershell
pip install -r requirements.txt
```

## Step 2: Start the Server

Open a terminal in your project directory and run:

```powershell
uvicorn main:app --reload
```

You should see output like:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
```

**Keep this terminal open!** The server needs to keep running.

## Step 3: Test in Browser

### Test 1: Root Endpoint
Open your browser and go to:
```
http://127.0.0.1:8000/
```

You should see a JSON response with API information.

### Test 2: Interactive API Documentation
Go to:
```
http://127.0.0.1:8000/docs
```

This is Swagger UI - you can test all endpoints here interactively!

## Step 4: Test Text Detection Endpoint

### Using Browser (Swagger UI)
1. Go to http://127.0.0.1:8000/docs
2. Click on `POST /api/detect/text`
3. Click "Try it out"
4. Enter test data:
```json
{
  "headline": "Breaking: Scientists discover new planet",
  "body_text": "Scientists have made an incredible discovery of a new planet that could support life. The planet is located in a habitable zone and shows signs of water.",
  "source_url": "https://example.com/news"
}
```
5. Click "Execute"
6. Check the response

### Using PowerShell (cURL)
```powershell
$body = @{
    headline = "Breaking: Scientists discover new planet"
    body_text = "Scientists have made an incredible discovery of a new planet that could support life."
    source_url = "https://example.com/news"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/detect/text" -Method Post -Body $body -ContentType "application/json"
```

### Using Python
```python
import requests

response = requests.post(
    "http://127.0.0.1:8000/api/detect/text",
    json={
        "headline": "Breaking: Scientists discover new planet",
        "body_text": "Scientists have made an incredible discovery of a new planet that could support life.",
        "source_url": "https://example.com/news"
    }
)
print(response.json())
```

## Step 5: Test Image-Text Consistency

### Using Swagger UI (Easiest)
1. Go to http://127.0.0.1:8000/docs
2. Click on `POST /api/detect/image-text`
3. Click "Try it out"
4. Upload an image file
5. Enter text description
6. Click "Execute"

### Using PowerShell
```powershell
$form = @{
    text_description = "A cat sitting on a chair"
    image = Get-Item "path\to\your\image.jpg"
}

Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/detect/image-text" -Method Post -Form $form
```

## Step 6: Test Deepfake Detection

### Using Swagger UI
1. Go to http://127.0.0.1:8000/docs
2. Click on `POST /api/detect/deepfake`
3. Click "Try it out"
4. Upload an image or video file
5. Click "Execute"

## Step 7: Test Full Analysis (All Modules)

### Using Swagger UI (Recommended)
1. Go to http://127.0.0.1:8000/docs
2. Click on `POST /api/detect/full`
3. Click "Try it out"
4. Fill in:
   - headline: "Breaking news story"
   - body_text: "Full article text here..."
   - source_url: "https://bbc.com/news" (optional)
   - image: Upload an image (optional)
   - text_description: "Description of image" (optional)
5. Click "Execute"
6. Review the comprehensive response with all module results

### Using PowerShell
```powershell
$form = @{
    headline = "Breaking: Major discovery announced"
    body_text = "Scientists have announced a major breakthrough in their research..."
    source_url = "https://bbc.com/news"
}

# If you have an image:
$form['image'] = Get-Item "path\to\image.jpg"

Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/detect/full" -Method Post -Form $form
```

## Step 8: Test with Real Examples

### Example 1: Fake News (Should detect as fake)
```json
{
  "headline": "SHOCKING: Doctors HATE this one trick!",
  "body_text": "You won't believe what happens next! Click here now to discover the amazing secret that doctors don't want you to know!",
  "source_url": "https://suspicious-site.com/article"
}
```

### Example 2: Real News (Should detect as real)
```json
{
  "headline": "New Study Shows Benefits of Exercise",
  "body_text": "A recent study published in the Journal of Health Sciences found that regular exercise has significant benefits for cardiovascular health. The research involved 10,000 participants over five years.",
  "source_url": "https://bbc.com/news"
}
```

## Expected Responses

### Text Detection Response:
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

### Full Analysis Response:
```json
{
  "text_detection": {...},
  "source_credibility": {
    "score": 0.9,
    "domain": "bbc.com",
    "level": "high"
  },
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

## Troubleshooting

### Server won't start
- Check if port 8000 is already in use
- Try: `uvicorn main:app --reload --port 8001`

### Models downloading slowly
- First run downloads models - this is normal
- Wait for "Model loaded successfully" messages

### CLIP not available warning
- This is OK! The API works without CLIP
- See INSTALL.md to install CLIP later

### Import errors
- Make sure you're in the project directory
- Run: `pip install -r requirements.txt` again

## Quick Test Script

Save this as `test_api.py`:

```python
import requests
import json

BASE_URL = "http://127.0.0.1:8000"

# Test 1: Root endpoint
print("Test 1: Root endpoint")
response = requests.get(f"{BASE_URL}/")
print(json.dumps(response.json(), indent=2))
print()

# Test 2: Text detection
print("Test 2: Text detection")
response = requests.post(
    f"{BASE_URL}/api/detect/text",
    json={
        "headline": "Breaking: Scientists discover new planet",
        "body_text": "Scientists have made an incredible discovery..."
    }
)
print(json.dumps(response.json(), indent=2))
print()

# Test 3: Source credibility
print("Test 3: Full analysis (text only)")
response = requests.post(
    f"{BASE_URL}/api/detect/full",
    data={
        "headline": "Breaking news",
        "body_text": "This is a test article...",
        "source_url": "https://bbc.com/news"
    }
)
print(json.dumps(response.json(), indent=2))
```

Run with: `python test_api.py`



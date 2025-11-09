# Troubleshooting 500 Error

## Common Causes and Solutions

### 1. Model Loading Error (Most Common)

**Symptom:** 500 error on first request, takes 10-30 seconds

**Cause:** BERT model downloading/loading

**Solution:**
- Wait for model to download (first time only)
- Check internet connection
- Check server terminal for download progress

**Check:** Look for messages like:
```
Loading model: distilbert-base-uncased-finetuned-sst-2-english...
```

### 2. Missing Dependencies

**Symptom:** Import errors in server logs

**Solution:**
```powershell
pip install -r requirements.txt
```

**Check:** Look for `ModuleNotFoundError` in server logs

### 3. Image Upload Issue

**Symptom:** Error when uploading image

**Solution:**
- Check image file size (should be < 10MB)
- Check image format (JPG, PNG supported)
- Try without image first

### 4. Memory Error

**Symptom:** Server crashes or hangs

**Solution:**
- Close other applications
- Restart server
- Use smaller text inputs

### 5. Port Already in Use

**Symptom:** Server won't start

**Solution:**
```powershell
# Check what's using port 8000
netstat -ano | findstr :8000

# Use different port
uvicorn main:app --reload --port 8001
```

## Debugging Steps

### Step 1: Check Server Logs

Look at the terminal where you ran `uvicorn main:app --reload`

You should see:
- Model loading messages
- Error tracebacks
- Request logs

### Step 2: Check Browser Console

1. Open browser DevTools (F12)
2. Go to Console tab
3. Look for error messages
4. Go to Network tab
5. Check the failed request
6. Click on it to see response

### Step 3: Test Backend Directly

```powershell
# Test with curl
curl -X POST "http://127.0.0.1:8000/api/detect/text" -H "Content-Type: application/json" -d "{\"headline\":\"Test\",\"body_text\":\"Test article\"}"
```

### Step 4: Check Error Response

The improved error handling now shows:
- Error message
- Error details (in server logs)
- Which module failed

## Quick Fixes

### Fix 1: Restart Server
```powershell
# Stop server (Ctrl+C)
# Restart
uvicorn main:app --reload
```

### Fix 2: Clear Python Cache
```powershell
# Delete __pycache__ folders
Get-ChildItem -Path . -Filter __pycache__ -Recurse -Directory | Remove-Item -Recurse -Force
```

### Fix 3: Reinstall Dependencies
```powershell
pip install --upgrade -r requirements.txt
```

### Fix 4: Check Python Version
```powershell
python --version
# Should be Python 3.8+
```

## Error Messages Explained

### "Text detection failed"
- Model not loading
- Missing transformers library
- Memory issue

### "Source credibility check failed"
- Usually works, check server logs

### "Image-text consistency check failed"
- CLIP not installed (optional)
- Image format issue
- Network issue (if using image_url)

### "Deepfake detection failed"
- DeepFace not installed (optional)
- Image format issue
- Memory issue

## Getting Help

If error persists:

1. **Copy the full error message** from:
   - Server terminal
   - Browser console
   - Network tab response

2. **Check which module failed:**
   - Look at error message
   - Check server logs

3. **Try minimal test:**
   - Just headline and body text
   - No image, no URL
   - Simple text

4. **Check requirements:**
   ```powershell
   pip list | findstr -i "torch transformers fastapi"
   ```

## Expected Behavior

### First Request (Model Loading)
- Takes 10-30 seconds
- Shows "Loading model..." in server logs
- May show warnings (normal)
- Should complete successfully

### Subsequent Requests
- Much faster (1-5 seconds)
- No model loading messages
- Quick response

### With Errors
- Shows error message in frontend
- Logs detailed error in server
- Other modules still work (if possible)

## Still Having Issues?

1. Check server terminal for full error
2. Check browser console for client errors
3. Try the test script: `python test_api.py`
4. Verify backend is accessible: http://127.0.0.1:8000/


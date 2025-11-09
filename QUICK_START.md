# Quick Start Guide

## ✅ Fixed: Server Now Starts Immediately!

The server was hanging because models were loading at startup. I've fixed this - **models now load on first use**, so the server starts instantly!

## 🚀 Start the Server

### Option 1: Simple Command (Recommended)
```powershell
uvicorn main:app --reload
```

### Option 2: Using the Startup Script
```powershell
python start_server.py
```

## ✅ Verify Server is Running

1. **Open your browser** and go to:
   ```
   http://127.0.0.1:8000/
   ```
   You should see API information.

2. **Or go to interactive docs:**
   ```
   http://127.0.0.1:8000/docs
   ```

## 🧪 Quick Test

### Test 1: Root Endpoint
Open browser: http://127.0.0.1:8000/

### Test 2: Text Detection
1. Go to http://127.0.0.1:8000/docs
2. Click `POST /api/detect/text`
3. Click "Try it out"
4. Paste this:
```json
{
  "headline": "Breaking news",
  "body_text": "This is a test article"
}
```
5. Click "Execute"

**Note:** First request may take 10-30 seconds to download/load the BERT model. Subsequent requests will be fast!

## 📝 What Changed?

- ✅ Models now load **lazily** (on first use)
- ✅ Server starts **immediately** 
- ✅ No more hanging during startup
- ✅ First API call will load models (one-time delay)

## 🐛 Troubleshooting

### Server won't start?
```powershell
# Check if port 8000 is in use
netstat -ano | findstr :8000

# Try different port
uvicorn main:app --reload --port 8001
```

### Import errors?
```powershell
pip install -r requirements.txt
```

### Models downloading slowly?
- This is normal on first use
- Models download from HuggingFace (can take 1-2 minutes)
- They're cached after first download

## 🎯 Next Steps

1. Start the server
2. Open http://127.0.0.1:8000/docs
3. Test the endpoints!
4. See TEST_GUIDE.md for detailed testing instructions


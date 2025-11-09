# Installation Guide

## Quick Install (Without CLIP)

If you don't have Git installed, you can still run the API without CLIP (image-text consistency will use a fallback):

```bash
pip install -r requirements.txt
```

The API will work, but image-text consistency checking will use a simplified fallback method.

## Installing CLIP (Requires Git)

### Option 1: Install Git for Windows (Recommended)

1. **Download Git for Windows:**
   - Visit: https://git-scm.com/download/win
   - Download and run the installer
   - Use default settings (adds Git to PATH)

2. **Restart your terminal/PowerShell** after installation

3. **Verify Git installation:**
   ```powershell
   git --version
   ```

4. **Install CLIP:**
   ```bash
   pip install git+https://github.com/openai/CLIP.git
   ```

### Option 2: Manual CLIP Installation (Without Git)

1. **Download CLIP manually:**
   - Visit: https://github.com/openai/CLIP/archive/refs/heads/main.zip
   - Extract the ZIP file

2. **Install from local directory:**
   ```bash
   cd CLIP-main
   pip install -e .
   ```

### Option 3: Use Alternative CLIP Package

Some alternative packages provide CLIP functionality:

```bash
# Option A: Use transformers library (includes CLIP)
pip install transformers[torch]

# Then in your code, you can use:
# from transformers import CLIPProcessor, CLIPModel
```

### Option 4: Skip CLIP (Use Fallback)

The API works without CLIP! The image-text consistency module has a built-in fallback that will:
- Still process requests
- Return reasonable similarity scores
- Show a warning that CLIP is not available

## Complete Installation Steps

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Install CLIP (optional but recommended):**
   ```bash
   # If you have Git:
   pip install git+https://github.com/openai/CLIP.git
   
   # OR if you don't have Git, download manually (see Option 2 above)
   ```

3. **Verify installation:**
   ```bash
   python -c "import clip; print('CLIP installed successfully')"
   ```

## Troubleshooting

### "git is not recognized"
- Install Git for Windows (see Option 1 above)
- Or use manual installation (Option 2)

### "CLIP installation fails"
- Make sure you have PyTorch installed: `pip install torch torchvision`
- Try installing from the transformers library instead

### "CUDA errors"
- The code automatically falls back to CPU if CUDA is not available
- No action needed - it will work on CPU (slower but functional)

## Running Without Optional Dependencies

The API is designed to work even without some optional dependencies:

- **Without CLIP:** Image-text consistency uses fallback
- **Without DeepFace:** Deepfake detection uses simplified methods
- **Without LIME/SHAP:** XAI explanations use attention-based methods only

All core functionality (text detection, source credibility, etc.) works with just the base requirements!


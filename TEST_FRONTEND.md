# Frontend Testing Guide

## Prerequisites

1. **Backend must be running:**
   ```powershell
   uvicorn main:app --reload
   ```
   Should be on http://127.0.0.1:8000

2. **Frontend must be running:**
   ```powershell
   cd frontend
   npm start
   ```
   Should open at http://localhost:3000

## Quick Test Steps

### Step 1: Open the Frontend
1. Navigate to http://localhost:3000
2. You should see the hero section with animations

### Step 2: Use Test Examples
1. Click the **"Test Examples"** button in the input section
2. Select a test case from the dropdown
3. Click **"Analyze Content"**
4. Watch the loading animation
5. View the results

### Step 3: Manual Testing
1. Enter your own headline and body text
2. Optionally add source URL
3. Optionally upload an image
4. Click **"Analyze Content"**
5. Review the results

## Test Cases Available

### 1. Fake News Example
- **Headline:** "SHOCKING: Doctors HATE This One Simple Trick!"
- **Expected:** Should show **FAKE** with red indicators

### 2. Real News Example
- **Headline:** "New Study Shows Benefits of Regular Exercise"
- **Expected:** Should show **REAL** with green indicators

### 3. Borderline Case
- **Headline:** "BREAKING: Major Discovery Announced!"
- **Expected:** May show **REAL** or **UNCERTAIN** (depends on body text)

### 4. Clickbait
- **Headline:** "You'll Never Guess What This Celebrity Did!"
- **Expected:** Should show **FAKE** with high fake score

### 5. Scientific Article
- **Headline:** "Research Indicates Climate Change Impact"
- **Expected:** Should show **REAL** with high credibility

### 6. Conspiracy Theory
- **Headline:** "The Hidden Truth They Don't Want You to Know"
- **Expected:** Should show **FAKE** with low credibility

## What to Check

### Visual Elements
- [ ] Hero section animates on load
- [ ] Navigation menu works (especially mobile hamburger)
- [ ] Input form is responsive
- [ ] Test examples dropdown appears
- [ ] Loading spinner shows during analysis
- [ ] Results cards animate in
- [ ] Progress bars animate
- [ ] Colors match verdict (green=real, red=fake, yellow=uncertain)

### Functionality
- [ ] Can enter headline and body text
- [ ] Can add source URL
- [ ] Can upload image
- [ ] Form validation works
- [ ] Submit button triggers analysis
- [ ] Results display correctly
- [ ] All module results show
- [ ] XAI explanations appear

### Responsive Design
- [ ] Works on mobile (test at 375px width)
- [ ] Works on tablet (test at 768px width)
- [ ] Works on desktop (test at 1920px width)
- [ ] Hamburger menu works on mobile
- [ ] Cards stack properly on mobile

### Performance
- [ ] First request loads (may take 10-30s for model)
- [ ] Subsequent requests are faster
- [ ] Animations are smooth
- [ ] No console errors

## Expected Results Format

### For Fake News:
```json
{
  "final_decision": {
    "verdict": "Fake",
    "overall_credibility_score": 0.3,
    "confidence": 0.7
  },
  "text_detection": {
    "prediction": "Fake",
    "confidence": 0.85,
    "fake_score": 0.8
  },
  "source_credibility": {
    "score": 0.2,
    "level": "low"
  }
}
```

### For Real News:
```json
{
  "final_decision": {
    "verdict": "Real",
    "overall_credibility_score": 0.85,
    "confidence": 0.7
  },
  "text_detection": {
    "prediction": "Real",
    "confidence": 0.9,
    "real_score": 0.85
  },
  "source_credibility": {
    "score": 0.9,
    "level": "high"
  }
}
```

## Troubleshooting

### Frontend won't start
```powershell
# Clear cache
cd frontend
rm -rf node_modules package-lock.json
npm install
npm start
```

### API connection fails
- Check backend is running on port 8000
- Check browser console for CORS errors
- Verify CORS is enabled in main.py

### Results don't show
- Check browser console for errors
- Verify API response in Network tab
- Check that backend returned valid JSON

### Animations not working
- Check browser supports Framer Motion
- Clear browser cache
- Try different browser

## Performance Benchmarks

- **First Request:** 10-30 seconds (model loading)
- **Subsequent Requests:** 1-5 seconds
- **Page Load:** < 2 seconds
- **Animation FPS:** 60fps

## Browser Compatibility

Test in:
- ✅ Chrome/Edge (recommended)
- ✅ Firefox
- ✅ Safari
- ✅ Mobile browsers

## Next Steps After Testing

1. **If everything works:**
   - Try with your own news articles
   - Test edge cases
   - Test with images

2. **If issues found:**
   - Check browser console
   - Check backend logs
   - Review error messages
   - Check network requests

3. **For production:**
   - Build optimized version: `npm run build`
   - Test production build
   - Deploy to hosting service


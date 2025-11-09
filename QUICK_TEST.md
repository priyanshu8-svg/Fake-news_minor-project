# Quick Frontend Testing Guide

## 🚀 Quick Start

### Step 1: Start Backend
```powershell
uvicorn main:app --reload
```
Wait for: `INFO:     Application startup complete.`

### Step 2: Start Frontend
```powershell
cd frontend
npm start
```
Wait for browser to open at http://localhost:3000

### Step 3: Test with Examples
1. Click **"Test Examples"** button in the input section
2. Select any test case (e.g., "fake1" or "real1")
3. Click **"Analyze Content"**
4. Watch the results appear!

## 📋 Test Cases Built-In

The frontend now includes 6 pre-loaded test cases:

1. **fake1** - Obviously fake news (should show FAKE)
2. **real1** - Real news article (should show REAL)
3. **borderline** - Sensationalist but real (may show REAL)
4. **clickbait** - Clickbait article (should show FAKE)
5. **scientific** - Scientific article (should show REAL)
6. **conspiracy** - Conspiracy theory (should show FAKE)

## ✅ What to Check

### Visual Checks:
- [ ] Hero section animates smoothly
- [ ] "Test Examples" button appears
- [ ] Test cases dropdown shows 6 examples
- [ ] Clicking a test case fills the form
- [ ] Loading spinner appears during analysis
- [ ] Results cards animate in
- [ ] Progress bars animate
- [ ] Colors are correct (green=real, red=fake)

### Functional Checks:
- [ ] Can select test case
- [ ] Form fills automatically
- [ ] Submit button works
- [ ] Results display correctly
- [ ] All modules show results
- [ ] XAI explanations appear

## 🎯 Expected Results

### Test Case: fake1
- **Verdict:** FAKE (red)
- **Confidence:** High
- **Fake Score:** > 0.6
- **Source:** Low credibility

### Test Case: real1
- **Verdict:** REAL (green)
- **Confidence:** High
- **Real Score:** > 0.6
- **Source:** High credibility (BBC)

## 🐛 Troubleshooting

### Test Examples button not showing?
- Make sure you're in the input section
- Check browser console for errors
- Refresh the page

### Test case doesn't fill form?
- Check browser console
- Verify testData.js is loaded
- Try refreshing

### Results don't appear?
- Check backend is running
- Check browser console for API errors
- Check Network tab for API calls

## 📊 Performance

- **First Request:** 10-30 seconds (model loading)
- **Subsequent:** 1-5 seconds
- **Page Load:** < 2 seconds

## 🎨 Visual Testing

Test these animations:
1. Hero section fade-in
2. Test cases dropdown slide
3. Loading spinner rotation
4. Results cards slide-up
5. Progress bars fill animation
6. Hover effects on buttons

## 📱 Responsive Testing

Test on different sizes:
- Mobile: 375px width
- Tablet: 768px width  
- Desktop: 1920px width

Check:
- Hamburger menu works
- Cards stack properly
- Text is readable
- Buttons are clickable

## 🎉 Success Criteria

Everything works if:
- ✅ Can select test cases
- ✅ Form fills automatically
- ✅ Analysis completes
- ✅ Results display correctly
- ✅ Animations are smooth
- ✅ Mobile responsive

## 📝 Next Steps

After testing:
1. Try your own news articles
2. Test with images
3. Test edge cases
4. Check all modules work
5. Verify XAI explanations

---

**Ready to test?** Start both servers and click "Test Examples"!


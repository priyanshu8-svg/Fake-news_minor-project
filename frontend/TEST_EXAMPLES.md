# Frontend Testing Examples

## Real Test Cases for Fake News Detection

### Test Case 1: Obviously Fake News ⚠️

**Headline:**
```
Doctors HATE This One Simple Trick!
```

**Body Text:**
```
You won't believe what happens next! Click here now to discover the amazing secret that doctors don't want you to know! This guaranteed method will change your life forever! Act now before it's too late! Limited time offer! Don't miss out on this incredible opportunity!
```

**Source URL:**
```
https://suspicious-site.com/articleSHOCKING: 
```

**Expected Result:** Should detect as **FAKE** with high confidence

---

### Test Case 2: Real News Article ✅

**Headline:**
```
New Study Shows Benefits of Regular Exercise for Cardiovascular Health
```

**Body Text:**
```
A recent study published in the Journal of Health Sciences found that regular exercise has significant benefits for cardiovascular health. The research, conducted by scientists from leading medical institutions, involved 10,000 participants over five years. According to the study, participants who engaged in moderate exercise for at least 30 minutes daily showed a 25% reduction in cardiovascular disease risk. Experts say these findings support existing recommendations for physical activity.
```

**Source URL:**
```
https://bbc.com/news/health
```

**Expected Result:** Should detect as **REAL** with high confidence

---

### Test Case 3: Sensationalist Headline (Borderline) ⚠️

**Headline:**
```
BREAKING: Major Discovery Announced!
```

**Body Text:**
```
Scientists have made an incredible breakthrough in renewable energy technology. The research, published in Nature, shows promising results for sustainable energy solutions. According to researchers, this could revolutionize how we generate electricity. The study involved collaboration between multiple universities and was peer-reviewed before publication.
```

**Source URL:**
```
https://reuters.com/technology
```

**Expected Result:** Should detect as **REAL** (despite sensational headline, body is credible)

---

### Test Case 4: Clickbait Article (Fake) ⚠️

**Headline:**
```
You'll Never Guess What This Celebrity Did!
```

**Body Text:**
```
What happens next will shock you! This one simple trick changed everything! You won't believe your eyes when you see this! Click here to find out the secret that everyone is talking about! Don't wait - this amazing opportunity won't last long!
```

**Source URL:**
```
https://clickbait-site.wordpress.com/article
```

**Expected Result:** Should detect as **FAKE** with high confidence

---

### Test Case 5: Scientific Article (Real) ✅

**Headline:**
```
Research Indicates Climate Change Impact on Ocean Currents
```

**Body Text:**
```
A comprehensive study published in the journal Science indicates significant changes in ocean current patterns due to climate change. The research, conducted by an international team of oceanographers, analyzed data from over 50 monitoring stations worldwide. According to the study's lead author, Dr. Jane Smith from the University of Cambridge, these changes could have far-reaching implications for global weather patterns. The findings were peer-reviewed and published after rigorous scientific validation.
```

**Source URL:**
```
https://nature.com/articles/climate
```

**Expected Result:** Should detect as **REAL** with high confidence

---

### Test Case 6: Conspiracy Theory (Fake) ⚠️

**Headline:**
```
The Hidden Truth They Don't Want You to Know
```

**Body Text:**
```
The cover-up is finally exposed! What they've been hiding from you will shock you to your core. The truth has been suppressed for decades, but now it's coming out. This secret information will change everything you thought you knew. Don't let them silence the truth!
```

**Source URL:**
```
https://conspiracy-site.com/truth
```

**Expected Result:** Should detect as **FAKE** with high confidence

---

### Test Case 7: News with Image (Real) ✅

**Headline:**
```
NASA Announces New Mars Mission Details
```

**Body Text:**
```
NASA has released new details about its upcoming Mars exploration mission. The mission, scheduled for 2025, will include advanced scientific instruments designed to search for signs of past life. According to NASA officials, this represents a significant step forward in planetary exploration. The mission has been in development for over five years and involves collaboration with international space agencies.
```

**Source URL:**
```
https://nasa.gov/news/mars-mission
```

**Image Description:**
```
Mars rover on red planet surface with Earth in background
```

**Expected Result:** Should detect as **REAL**, image-text consistency should be high

---

## Testing Checklist

- [ ] Test Case 1: Obviously Fake News
- [ ] Test Case 2: Real News Article
- [ ] Test Case 3: Sensationalist Headline
- [ ] Test Case 4: Clickbait Article
- [ ] Test Case 5: Scientific Article
- [ ] Test Case 6: Conspiracy Theory
- [ ] Test Case 7: News with Image

## What to Look For

### For Fake News:
- Red color scheme in results
- High fake score
- Low credibility score
- Suspicious source domain
- Warning messages

### For Real News:
- Green color scheme in results
- High real score
- High credibility score
- Trusted source domain
- Positive indicators

### UI Elements to Test:
- [ ] Animations work smoothly
- [ ] Progress bars animate correctly
- [ ] Cards appear with transitions
- [ ] Loading spinner shows during analysis
- [ ] Error messages display properly
- [ ] Mobile responsive design works
- [ ] All tabs function correctly

## Performance Testing

1. **First Request:** May take 10-30 seconds (model loading)
2. **Subsequent Requests:** Should be faster (1-5 seconds)
3. **Large Text:** Test with very long articles (1000+ words)
4. **Image Upload:** Test with different image sizes
5. **Multiple Requests:** Test rapid successive requests

## Browser Testing

Test in:
- [ ] Chrome/Edge
- [ ] Firefox
- [ ] Safari (if on Mac)
- [ ] Mobile browser

## Responsive Testing

Test at different screen sizes:
- [ ] Mobile (375px)
- [ ] Tablet (768px)
- [ ] Desktop (1920px)
- [ ] Large Desktop (2560px)


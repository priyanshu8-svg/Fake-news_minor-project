# Frontend Setup Guide

## ✅ Backend Improvements Completed

1. **Enhanced Source Credibility Database**
   - Added 40+ trusted domains (BBC, Reuters, NYTimes, etc.)
   - Added 15+ suspicious domains
   - Better pattern matching

2. **Improved Text Detection**
   - Enhanced heuristics with 30+ fake news indicators
   - Added real news indicators
   - Better punctuation analysis
   - Improved confidence scoring

## 🚀 Frontend Setup

### Step 1: Install Dependencies

```powershell
cd frontend
npm install
```

This will install:
- React 18
- Tailwind CSS
- Framer Motion (animations)
- Axios (API calls)
- Lucide React (icons)

### Step 2: Start the Frontend

```powershell
npm start
```

The frontend will run on http://localhost:3000

### Step 3: Make Sure Backend is Running

In a separate terminal:
```powershell
cd ..
uvicorn main:app --reload
```

Backend should be on http://127.0.0.1:8000

## 🎨 Frontend Features

### ✅ Implemented Features

1. **Responsive Design**
   - Mobile-first approach
   - Hamburger menu for mobile
   - Flexible grid layouts
   - Breakpoints for all devices

2. **Landing Page**
   - Eye-catching hero section with gradient
   - Animated headline and subheading
   - CTA buttons with hover effects
   - Background animations
   - Technology badges

3. **Input Section**
   - Text input for headline and body
   - URL input for source
   - Image upload support
   - Tab-based interface
   - Form validation

4. **Results Display**
   - Animated result cards
   - Confidence score progress bars
   - Color-coded verdicts (Real/Fake/Uncertain)
   - Module-by-module breakdown
   - XAI explanations

5. **Animations**
   - Framer Motion throughout
   - Smooth transitions
   - Loading spinners
   - Hover effects
   - Page transitions

6. **UI Elements**
   - Clean typography
   - Error messages with animations
   - Footer with project info
   - Accessible design

## 📁 Project Structure

```
frontend/
├── public/
│   └── index.html
├── src/
│   ├── components/
│   │   ├── Navbar.js          # Responsive navigation
│   │   ├── Hero.js             # Landing hero section
│   │   ├── InputSection.js     # Input form
│   │   ├── ResultsDisplay.js   # Results cards
│   │   ├── LoadingSpinner.js   # Loading animation
│   │   └── Footer.js           # Footer component
│   ├── App.js                  # Main app component
│   ├── index.js                # Entry point
│   └── index.css               # Tailwind styles
├── package.json
├── tailwind.config.js
└── postcss.config.js
```

## 🎯 Usage

1. **Start both servers:**
   - Backend: `uvicorn main:app --reload`
   - Frontend: `cd frontend && npm start`

2. **Open browser:** http://localhost:3000

3. **Test the app:**
   - Enter headline and body text
   - Optionally add source URL
   - Optionally upload image
   - Click "Analyze Content"
   - View animated results

## 🎨 Customization

### Colors
Edit `tailwind.config.js` to change the color scheme:
```js
colors: {
  primary: {
    // Your colors here
  }
}
```

### Animations
All animations use Framer Motion. Edit component files to adjust:
- Duration
- Easing
- Delay
- Effects

## 🐛 Troubleshooting

### Frontend won't start
```powershell
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
```

### API connection issues
- Check backend is running on port 8000
- Check CORS settings in FastAPI (should be enabled)
- Check browser console for errors

### Build errors
```powershell
# Clear build cache
npm run build -- --clean
```

## 📦 Production Build

```powershell
npm run build
```

This creates an optimized build in the `build/` folder.

## 🔗 API Integration

The frontend connects to:
- `/api/detect/full` - Full analysis endpoint
- Proxy configured in `package.json` to `http://127.0.0.1:8000`

## ✨ Next Steps

1. Test the frontend with real examples
2. Customize colors and branding
3. Add more animations if desired
4. Deploy to production (Vercel, Netlify, etc.)


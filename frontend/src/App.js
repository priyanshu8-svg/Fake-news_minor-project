import React, { useState } from 'react';
import { motion } from 'framer-motion';
import Navbar from './components/Navbar';
import Hero from './components/Hero';
import InputSection from './components/InputSection';
import ResultsDisplay from './components/ResultsDisplay';
import Footer from './components/Footer';
import LoadingSpinner from './components/LoadingSpinner';

function App() {
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [elapsedTime, setElapsedTime] = useState(0);

  const handleAnalysis = async (data) => {
    setLoading(true);
    setError(null);
    setResults(null);
    setElapsedTime(0);

    // Start timer
    const startTime = Date.now();
    const timerInterval = setInterval(() => {
      setElapsedTime(Math.floor((Date.now() - startTime) / 1000));
    }, 1000);

    try {
      const formData = new FormData();
      formData.append('headline', data.headline);
      formData.append('body_text', data.bodyText);
      
      if (data.sourceUrl) {
        formData.append('source_url', data.sourceUrl);
      }

      if (data.image) {
        formData.append('image', data.image);
      }

      if (data.imageUrl) {
        formData.append('image_url', data.imageUrl);
      }

      if (data.textDescription) {
        formData.append('text_description', data.textDescription);
      }

      // Increased timeout for first request (model loading)
      const controller = new AbortController();
      const timeoutId = setTimeout(() => controller.abort(), 120000); // 2 minutes timeout

      const response = await fetch('/api/detect/full', {
        method: 'POST',
        body: formData,
        signal: controller.signal,
      });

      clearTimeout(timeoutId);

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        const errorMessage = errorData.error || errorData.message || `HTTP error! status: ${response.status}`;
        throw new Error(errorMessage);
      }

      const result = await response.json();
      
      // Check if result has errors
      if (result.error) {
        throw new Error(result.error);
      }
      
      setResults(result);
    } catch (err) {
      let errorMessage = 'An error occurred while analyzing the content.';
      
      if (err.name === 'AbortError') {
        errorMessage = 'Request timed out. The model may still be loading. Please try again in a moment.';
      } else if (err.message) {
        errorMessage = err.message;
      }
      
      setError(errorMessage);
      console.error('Error:', err);
      
      // Log full error for debugging
      if (err.response) {
        console.error('Response error:', err.response);
      }
    } finally {
      clearInterval(timerInterval);
      setLoading(false);
      setElapsedTime(0);
    }
  };

  return (
    <div className="min-h-screen flex flex-col">
      <Navbar />
      <main className="flex-grow">
        <Hero />
        <InputSection onAnalyze={handleAnalysis} />
        {loading && <LoadingSpinner elapsedTime={elapsedTime} />}
        {error && (
          <motion.div
            initial={{ opacity: 0, y: -20 }}
            animate={{ opacity: 1, y: 0 }}
            className="max-w-4xl mx-auto px-4 py-8"
          >
            <div className="bg-red-50 border border-red-200 text-red-800 px-6 py-4 rounded-lg shadow-lg">
              <h3 className="font-bold text-lg mb-2">Error</h3>
              <p>{error}</p>
            </div>
          </motion.div>
        )}
        {results && <ResultsDisplay results={results} />}
      </main>
      <Footer />
    </div>
  );
}

export default App;


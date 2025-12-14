import React, { useState } from 'react';
import { motion } from 'framer-motion';
import InputSection from '../components/InputSection';
import ResultsDisplay from '../components/ResultsDisplay';
import LoadingSpinner from '../components/LoadingSpinner';

const DetectPage = () => {
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [elapsedTime, setElapsedTime] = useState(0);

  const handleAnalysis = async (data) => {
    setLoading(true);
    setError(null);
    setResults(null);
    setElapsedTime(0);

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

      const controller = new AbortController();
      const timeoutId = setTimeout(() => controller.abort(), 120000);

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
    } finally {
      clearInterval(timerInterval);
      setLoading(false);
      setElapsedTime(0);
    }
  };

  return (
    <div className="py-6">
      <section className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="mb-8 text-center">
          <p className="text-purple-600 font-semibold uppercase tracking-wide">Detect</p>
          <h1 className="text-4xl font-bold text-slate-900 mb-3">Analyze news with AI</h1>
          <p className="text-slate-600">
            Upload content and let our text, image, source, and deepfake modules collaborate on a verdict.
          </p>
        </div>
      </section>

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
    </div>
  );
};

export default DetectPage;


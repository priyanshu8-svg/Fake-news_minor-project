import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Loader2, Download, Brain } from 'lucide-react';

const LoadingSpinner = ({ elapsedTime = 0 }) => {
  const [stage, setStage] = useState('initializing');
  const [tips, setTips] = useState([
    'Loading AI models...',
    'Analyzing text patterns...',
    'Checking source credibility...',
    'Processing results...'
  ]);
  const [currentTip, setCurrentTip] = useState(0);

  useEffect(() => {
    // Update stage based on elapsed time
    if (elapsedTime < 5) {
      setStage('loading_models');
    } else if (elapsedTime < 15) {
      setStage('analyzing');
    } else {
      setStage('processing');
    }

    // Rotate tips every 3 seconds
    const tipInterval = setInterval(() => {
      setCurrentTip((prev) => (prev + 1) % tips.length);
    }, 3000);

    return () => clearInterval(tipInterval);
  }, [elapsedTime, tips.length]);

  const getStageMessage = () => {
    if (elapsedTime < 5) {
      return 'Loading AI models (first time may take 10-30 seconds)...';
    } else if (elapsedTime < 15) {
      return 'Analyzing content with AI...';
    } else {
      return 'Processing results...';
    }
  };

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0 }}
      className="fixed inset-0 bg-black/30 backdrop-blur-sm z-50 flex items-center justify-center"
    >
      <motion.div
        initial={{ scale: 0.8, opacity: 0 }}
        animate={{ scale: 1, opacity: 1 }}
        className="bg-white rounded-2xl shadow-2xl p-8 flex flex-col items-center space-y-6 max-w-md mx-4"
      >
        <motion.div
          animate={{ rotate: 360 }}
          transition={{
            duration: 1,
            repeat: Infinity,
            ease: 'linear',
          }}
        >
          <Loader2 className="h-16 w-16 text-primary-600" />
        </motion.div>
        
        <div className="text-center space-y-2">
          <h3 className="text-xl font-bold text-gray-900">
            Analyzing Content...
          </h3>
          <p className="text-sm text-gray-600">
            {getStageMessage()}
          </p>
          {elapsedTime > 5 && (
            <p className="text-xs text-gray-500 mt-2">
              ⏱️ {Math.floor(elapsedTime)} seconds elapsed
            </p>
          )}
        </div>

        {/* Progress bar */}
        <div className="w-full bg-gray-200 rounded-full h-3 overflow-hidden">
          <motion.div
            className="bg-gradient-to-r from-primary-500 to-primary-600 h-3 rounded-full"
            initial={{ width: '0%' }}
            animate={{ 
              width: elapsedTime < 30 ? `${(elapsedTime / 30) * 100}%` : '90%'
            }}
            transition={{ duration: 0.5 }}
          />
        </div>

        {/* Tips */}
        <motion.div
          key={currentTip}
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          className="text-center"
        >
          <div className="flex items-center justify-center space-x-2 text-sm text-gray-500">
            {elapsedTime < 5 ? (
              <>
                <Download className="h-4 w-4" />
                <span>Downloading AI models (one-time setup)</span>
              </>
            ) : (
              <>
                <Brain className="h-4 w-4" />
                <span>{tips[currentTip]}</span>
              </>
            )}
          </div>
        </motion.div>

        {elapsedTime > 30 && (
          <div className="text-center">
            <p className="text-xs text-yellow-600 bg-yellow-50 px-3 py-2 rounded-lg">
              ⚠️ This is taking longer than usual. The model may still be loading.
            </p>
          </div>
        )}
      </motion.div>
    </motion.div>
  );
};

export default LoadingSpinner;


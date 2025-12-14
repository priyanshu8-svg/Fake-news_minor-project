import React from 'react';
import { motion } from 'framer-motion';
import { CheckCircle, XCircle, AlertCircle, TrendingUp, Shield, Eye, FileText } from 'lucide-react';

const ResultsDisplay = ({ results }) => {
  const getVerdictColor = (verdict) => {
    if (verdict === 'Real') return 'text-green-600 bg-green-50 border-green-200';
    if (verdict === 'Fake') return 'text-red-600 bg-red-50 border-red-200';
    return 'text-yellow-600 bg-yellow-50 border-yellow-200';
  };

  const getVerdictIcon = (verdict) => {
    if (verdict === 'Real') return CheckCircle;
    if (verdict === 'Fake') return XCircle;
    return AlertCircle;
  };

  const finalDecision = results.final_decision || {};
  const verdict = finalDecision.verdict || 'Unknown';
  const credibilityScore = finalDecision.overall_credibility_score || 0.5;
  const VerdictIcon = getVerdictIcon(verdict);

  const cardVariants = {
    hidden: { opacity: 0, y: 20 },
    visible: { opacity: 1, y: 0 },
  };

  return (
    <motion.section
      initial="hidden"
      animate="visible"
      variants={cardVariants}
      className="py-16 px-4 sm:px-6 lg:px-8"
    >
      <div className="max-w-6xl mx-auto space-y-8">
        {/* Final Verdict Card */}
        <motion.div
          variants={cardVariants}
          className={`bg-white/95 backdrop-blur-md rounded-2xl shadow-2xl p-8 border-4 ${getVerdictColor(verdict)}`}
        >
          <div className="flex items-center justify-between mb-6">
            <div className="flex items-center space-x-4">
              <VerdictIcon className="h-12 w-12" />
              <div>
                <h2 className="text-3xl font-bold">Final Verdict</h2>
                <p className="text-lg opacity-80">Overall Analysis Result</p>
              </div>
            </div>
            <div className="text-right">
              <div className="text-4xl font-bold">{verdict}</div>
              <div className="text-sm opacity-70">
                Confidence: {(finalDecision.confidence * 100).toFixed(0)}%
              </div>
            </div>
          </div>

          {/* Credibility Score Bar */}
          <div className="mt-6">
            <div className="flex justify-between mb-2">
              <span className="text-sm font-medium">Credibility Score</span>
              <span className="text-sm font-bold">
                {(credibilityScore * 100).toFixed(1)}%
              </span>
            </div>
            <div className="w-full bg-gray-200 rounded-full h-4 overflow-hidden">
              <motion.div
                initial={{ width: 0 }}
                animate={{ width: `${credibilityScore * 100}%` }}
                transition={{ duration: 1, ease: 'easeOut' }}
                className={`h-full ${
                  credibilityScore > 0.6
                    ? 'bg-green-500'
                    : credibilityScore < 0.4
                    ? 'bg-red-500'
                    : 'bg-yellow-500'
                }`}
              />
            </div>
          </div>
        </motion.div>

        {/* Module Results */}
        <div className="grid md:grid-cols-2 gap-6">
          {/* Text Detection */}
          {results.text_detection && (
            <motion.div
              variants={cardVariants}
              className="bg-gradient-to-br from-white to-blue-50 rounded-xl shadow-xl p-6 border-2 border-blue-100 hover:border-blue-300 transition-all"
            >
              <div className="flex items-center space-x-2 mb-4">
                <FileText className="h-6 w-6 text-blue-600" />
                <h3 className="text-xl font-bold">Text Analysis</h3>
              </div>
              <div className="space-y-3">
                <div>
                  <span className="text-sm text-gray-600">Prediction: </span>
                  <span
                    className={`font-bold ${
                      results.text_detection.prediction === 'Real'
                        ? 'text-green-600'
                        : 'text-red-600'
                    }`}
                  >
                    {results.text_detection.prediction}
                  </span>
                </div>
                <div>
                  <span className="text-sm text-gray-600">Confidence: </span>
                  <span className="font-semibold">
                    {(results.text_detection.confidence * 100).toFixed(1)}%
                  </span>
                </div>
                <div className="flex space-x-4">
                  <div className="flex-1">
                    <div className="text-xs text-gray-600 mb-1">Fake Score</div>
                    <div className="w-full bg-gray-200 rounded-full h-2">
                      <div
                        className="bg-red-500 h-2 rounded-full"
                        style={{
                          width: `${results.text_detection.fake_score * 100}%`,
                        }}
                      />
                    </div>
                  </div>
                  <div className="flex-1">
                    <div className="text-xs text-gray-600 mb-1">Real Score</div>
                    <div className="w-full bg-gray-200 rounded-full h-2">
                      <div
                        className="bg-green-500 h-2 rounded-full"
                        style={{
                          width: `${results.text_detection.real_score * 100}%`,
                        }}
                      />
                    </div>
                  </div>
                </div>
                {results.text_detection.signals && results.text_detection.signals.length > 0 && (
                  <div className="mt-3">
                    <div className="text-xs font-semibold text-gray-700 mb-1">Signals considered</div>
                    <ul className="space-y-1 text-xs text-gray-600 max-h-28 overflow-auto">
                      {results.text_detection.signals.map((signal, idx) => (
                        <li key={`${signal.label}-${idx}`} className="flex items-start space-x-2">
                          <span className="mt-1 h-1.5 w-1.5 rounded-full bg-blue-500" />
                          <span>
                            <span className="font-semibold">{signal.label}</span>
                            {signal.detail ? ` — ${signal.detail}` : ''}
                          </span>
                        </li>
                      ))}
                    </ul>
                  </div>
                )}
              </div>
            </motion.div>
          )}

          {/* Source Credibility */}
          {results.source_credibility && (
            <motion.div
              variants={cardVariants}
              className="bg-gradient-to-br from-white to-green-50 rounded-xl shadow-xl p-6 border-2 border-green-100 hover:border-green-300 transition-all"
            >
              <div className="flex items-center space-x-2 mb-4">
                <Shield className="h-6 w-6 text-green-600" />
                <h3 className="text-xl font-bold">Source Credibility</h3>
              </div>
              <div className="space-y-3">
                <div>
                  <span className="text-sm text-gray-600">Domain: </span>
                  <span className="font-semibold">
                    {results.source_credibility.domain || 'Unknown'}
                  </span>
                </div>
                <div>
                  <span className="text-sm text-gray-600">Level: </span>
                  <span className="font-semibold capitalize">
                    {results.source_credibility.level || 'Unknown'}
                  </span>
                </div>
                <div>
                  <div className="flex justify-between mb-1">
                    <span className="text-sm text-gray-600">Credibility</span>
                    <span className="text-sm font-bold">
                      {(results.source_credibility.score * 100).toFixed(0)}%
                    </span>
                  </div>
                  <div className="w-full bg-gray-200 rounded-full h-3">
                    <motion.div
                      initial={{ width: 0 }}
                      animate={{
                        width: `${results.source_credibility.score * 100}%`,
                      }}
                      transition={{ duration: 1, delay: 0.2 }}
                      className={`h-3 rounded-full ${
                        results.source_credibility.score > 0.7
                          ? 'bg-green-500'
                          : results.source_credibility.score < 0.4
                          ? 'bg-red-500'
                          : 'bg-yellow-500'
                      }`}
                    />
                  </div>
                </div>
                <p className="text-sm text-gray-600 mt-2">
                  {results.source_credibility.message}
                </p>
              </div>
            </motion.div>
          )}

          {/* Image-Text Consistency */}
          {results.image_text_consistency && (
            <motion.div
              variants={cardVariants}
              className="bg-gradient-to-br from-white to-purple-50 rounded-xl shadow-xl p-6 border-2 border-purple-100 hover:border-purple-300 transition-all"
            >
              <div className="flex items-center space-x-2 mb-4">
                <Eye className="h-6 w-6 text-purple-600" />
                <h3 className="text-xl font-bold">Image-Text Consistency</h3>
              </div>
              <div className="space-y-3">
                <div>
                  <div className="flex justify-between mb-1">
                    <span className="text-sm text-gray-600">Similarity</span>
                    <span className="text-sm font-bold">
                      {(results.image_text_consistency.similarity_score * 100).toFixed(0)}%
                    </span>
                  </div>
                  <div className="w-full bg-gray-200 rounded-full h-3">
                    <motion.div
                      initial={{ width: 0 }}
                      animate={{
                        width: `${
                          results.image_text_consistency.similarity_score * 100
                        }%`,
                      }}
                      transition={{ duration: 1, delay: 0.4 }}
                      className={`h-3 rounded-full ${
                        results.image_text_consistency.similarity_score > 0.7
                          ? 'bg-green-500'
                          : results.image_text_consistency.similarity_score < 0.5
                          ? 'bg-red-500'
                          : 'bg-yellow-500'
                      }`}
                    />
                  </div>
                </div>
                <div
                  className={`inline-block px-3 py-1 rounded-full text-sm font-medium ${
                    results.image_text_consistency.is_consistent
                      ? 'bg-green-100 text-green-800'
                      : 'bg-red-100 text-red-800'
                  }`}
                >
                  {results.image_text_consistency.is_consistent
                    ? 'Consistent'
                    : 'Inconsistent'}
                </div>
              </div>
            </motion.div>
          )}

          {/* Deepfake Detection */}
          {results.deepfake_detection && (
            <motion.div
              variants={cardVariants}
              className="bg-gradient-to-br from-white to-red-50 rounded-xl shadow-xl p-6 border-2 border-red-100 hover:border-red-300 transition-all"
            >
              <div className="flex items-center space-x-2 mb-4">
                <TrendingUp className="h-6 w-6 text-red-600" />
                <h3 className="text-xl font-bold">Deepfake Detection</h3>
              </div>
              <div className="space-y-3">
                <div>
                  <div className="flex justify-between mb-1">
                    <span className="text-sm text-gray-600">Deepfake Score</span>
                    <span className="text-sm font-bold">
                      {(results.deepfake_detection.deepfake_score * 100).toFixed(0)}%
                    </span>
                  </div>
                  <div className="w-full bg-gray-200 rounded-full h-3">
                    <motion.div
                      initial={{ width: 0 }}
                      animate={{
                        width: `${
                          results.deepfake_detection.deepfake_score * 100
                        }%`,
                      }}
                      transition={{ duration: 1, delay: 0.6 }}
                      className="bg-red-500 h-3 rounded-full"
                    />
                  </div>
                </div>
                <div
                  className={`inline-block px-3 py-1 rounded-full text-sm font-medium ${
                    results.deepfake_detection.is_deepfake
                      ? 'bg-red-100 text-red-800'
                      : 'bg-green-100 text-green-800'
                  }`}
                >
                  {results.deepfake_detection.is_deepfake
                    ? 'Deepfake Detected'
                    : 'Authentic'}
                </div>
              </div>
            </motion.div>
          )}
        </div>

        {/* XAI Explanation */}
        {results.xai_explanation && (
          <motion.div
            variants={cardVariants}
            className="bg-gradient-to-r from-purple-100 via-pink-100 to-cyan-100 rounded-xl shadow-xl p-6 border-2 border-purple-300"
          >
            <h3 className="text-xl font-bold mb-4 flex items-center">
              <Eye className="h-6 w-6 mr-2 text-primary-600" />
              Explainable AI Analysis
            </h3>
            <div className="space-y-4">
              <div>
                <h4 className="font-semibold mb-2">Summary</h4>
                <p className="text-gray-700">
                  {results.xai_explanation.summary}
                </p>
              </div>
              {results.xai_explanation.decision_factors && (
                <div>
                  <h4 className="font-semibold mb-2">Key Factors</h4>
                  <ul className="list-disc list-inside space-y-1 text-gray-700">
                    {results.xai_explanation.decision_factors.map(
                      (factor, index) => (
                        <li key={index}>{factor}</li>
                      )
                    )}
                  </ul>
                </div>
              )}
            </div>
          </motion.div>
        )}
      </div>
    </motion.section>
  );
};

export default ResultsDisplay;


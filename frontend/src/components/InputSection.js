import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { FileText, Link, Image as ImageIcon, Upload, Zap } from 'lucide-react';
import { getAllTestCases } from '../utils/testData';

const InputSection = ({ onAnalyze }) => {
  const [headline, setHeadline] = useState('');
  const [bodyText, setBodyText] = useState('');
  const [sourceUrl, setSourceUrl] = useState('');
  const [image, setImage] = useState(null);
  const [imageUrl, setImageUrl] = useState('');
  const [textDescription, setTextDescription] = useState('');
  const [activeTab, setActiveTab] = useState('text');
  const [showTestCases, setShowTestCases] = useState(false);

  const handleSubmit = (e) => {
    e.preventDefault();
    
    if (!headline.trim() || !bodyText.trim()) {
      alert('Please fill in headline and body text');
      return;
    }

    onAnalyze({
      headline,
      bodyText,
      sourceUrl,
      image,
      imageUrl,
      textDescription,
    });
  };

  const handleImageChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      setImage(e.target.files[0]);
    }
  };

  return (
    <section id="input-section" className="py-16 px-4 sm:px-6 lg:px-8">
      <div className="max-w-4xl mx-auto">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="bg-white/95 backdrop-blur-md rounded-2xl shadow-2xl p-8 border-2 border-white/50"
        >
          <div className="flex items-center justify-between mb-6">
            <h2 className="text-3xl font-bold text-gray-900">
              Analyze News Content
            </h2>
            <motion.button
              type="button"
              whileHover={{ 
                scale: 1.1,
                boxShadow: "0 10px 20px rgba(251, 191, 36, 0.4)",
                rotate: [0, -5, 5, 0]
              }}
              whileTap={{ scale: 0.9 }}
              onClick={() => setShowTestCases(!showTestCases)}
              className="relative flex items-center space-x-2 px-6 py-3 bg-gradient-to-r from-yellow-400 to-orange-500 text-white rounded-xl hover:from-orange-500 hover:to-yellow-400 transition-all text-sm font-bold shadow-lg overflow-hidden group"
            >
              <motion.div
                animate={{ rotate: [0, 360] }}
                transition={{ duration: 2, repeat: Infinity, ease: "linear" }}
              >
                <Zap className="h-5 w-5" />
              </motion.div>
              <span className="relative z-10">Test Examples</span>
              <motion.div
                className="absolute inset-0 bg-gradient-to-r from-orange-500 to-yellow-400 opacity-0 group-hover:opacity-100"
                transition={{ duration: 0.3 }}
              />
            </motion.button>
          </div>

          {/* Test Cases Dropdown */}
          {showTestCases && (
            <motion.div
              initial={{ opacity: 0, height: 0 }}
              animate={{ opacity: 1, height: 'auto' }}
              exit={{ opacity: 0, height: 0 }}
              className="mb-6 bg-gray-50 rounded-lg p-4 border border-gray-200"
            >
              <h3 className="font-semibold text-gray-900 mb-3">Quick Test Examples:</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-2">
                {getAllTestCases().map((testCase) => (
                  <motion.button
                    key={testCase.key}
                    whileHover={{ 
                      scale: 1.05,
                      y: -5,
                      boxShadow: "0 10px 25px rgba(139, 92, 246, 0.3)"
                    }}
                    whileTap={{ scale: 0.95 }}
                    onClick={() => {
                      setHeadline(testCase.headline);
                      setBodyText(testCase.bodyText);
                      setSourceUrl(testCase.sourceUrl || '');
                      setShowTestCases(false);
                    }}
                    className="text-left p-4 bg-gradient-to-br from-purple-50 via-pink-50 to-blue-50 rounded-xl border-2 border-purple-200 hover:border-purple-400 hover:shadow-lg transition-all"
                  >
                    <div className="font-medium text-sm text-gray-900 mb-1">
                      {testCase.headline.substring(0, 50)}...
                    </div>
                    <div className="text-xs text-gray-500 capitalize">
                      {testCase.key.replace(/([A-Z])/g, ' $1').trim()}
                    </div>
                  </motion.button>
                ))}
              </div>
            </motion.div>
          )}

          {/* Tabs */}
          <div className="flex space-x-2 mb-6 border-b">
            <button
              onClick={() => setActiveTab('text')}
              className={`px-4 py-2 font-medium transition-colors ${
                activeTab === 'text'
                  ? 'text-primary-600 border-b-2 border-primary-600'
                  : 'text-gray-500 hover:text-gray-700'
              }`}
            >
              <FileText className="inline h-4 w-4 mr-2" />
              Text Analysis
            </button>
            <button
              onClick={() => setActiveTab('url')}
              className={`px-4 py-2 font-medium transition-colors ${
                activeTab === 'url'
                  ? 'text-primary-600 border-b-2 border-primary-600'
                  : 'text-gray-500 hover:text-gray-700'
              }`}
            >
              <Link className="inline h-4 w-4 mr-2" />
              URL Analysis
            </button>
            <button
              onClick={() => setActiveTab('image')}
              className={`px-4 py-2 font-medium transition-colors ${
                activeTab === 'image'
                  ? 'text-primary-600 border-b-2 border-primary-600'
                  : 'text-gray-500 hover:text-gray-700'
              }`}
            >
              <ImageIcon className="inline h-4 w-4 mr-2" />
              Image Analysis
            </button>
          </div>

          <form onSubmit={handleSubmit} className="space-y-6">
            {/* Headline */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Headline *
              </label>
              <input
                type="text"
                value={headline}
                onChange={(e) => setHeadline(e.target.value)}
                placeholder="Enter news headline..."
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all"
                required
              />
            </div>

            {/* Body Text */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Article Body Text *
              </label>
              <textarea
                value={bodyText}
                onChange={(e) => setBodyText(e.target.value)}
                placeholder="Paste the full article text here..."
                rows="6"
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all resize-none"
                required
              />
            </div>

            {/* Source URL */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Source URL (Optional)
              </label>
              <input
                type="url"
                value={sourceUrl}
                onChange={(e) => setSourceUrl(e.target.value)}
                placeholder="https://example.com/article"
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all"
              />
            </div>

            {/* Image Upload */}
            {(activeTab === 'image' || image) && (
              <motion.div
                initial={{ opacity: 0, height: 0 }}
                animate={{ opacity: 1, height: 'auto' }}
                className="space-y-4"
              >
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Upload Image
                  </label>
                  <div className="flex items-center space-x-4">
                    <label className="flex-1 cursor-pointer">
                      <div className="border-2 border-dashed border-gray-300 rounded-lg p-6 text-center hover:border-primary-500 transition-colors">
                        <Upload className="h-8 w-8 mx-auto text-gray-400 mb-2" />
                        <p className="text-sm text-gray-600">
                          {image ? image.name : 'Click to upload image'}
                        </p>
                      </div>
                      <input
                        type="file"
                        accept="image/*"
                        onChange={handleImageChange}
                        className="hidden"
                      />
                    </label>
                  </div>
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Or Image URL
                  </label>
                  <input
                    type="url"
                    value={imageUrl}
                    onChange={(e) => setImageUrl(e.target.value)}
                    placeholder="https://example.com/image.jpg"
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all"
                  />
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Image Description (Optional)
                  </label>
                  <input
                    type="text"
                    value={textDescription}
                    onChange={(e) => setTextDescription(e.target.value)}
                    placeholder="Describe what's in the image..."
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all"
                  />
                </div>
              </motion.div>
            )}

            {/* Submit Button */}
            <motion.button
              type="submit"
              whileHover={{ 
                scale: 1.05,
                boxShadow: "0 20px 40px rgba(59, 130, 246, 0.5)",
                y: -3
              }}
              whileTap={{ scale: 0.95 }}
              className="relative w-full bg-gradient-to-r from-blue-500 via-purple-500 to-pink-500 text-white py-4 rounded-xl font-bold text-lg shadow-2xl overflow-hidden group"
            >
              <span className="relative z-10 flex items-center justify-center space-x-2">
                <motion.span
                  animate={{ rotate: [0, 360] }}
                  transition={{ duration: 2, repeat: Infinity, ease: "linear" }}
                  className="text-xl"
                >
                  🔍
                </motion.span>
                <span>Analyze Content</span>
              </span>
              <motion.div
                className="absolute inset-0 bg-gradient-to-r from-pink-500 via-purple-500 to-blue-500 opacity-0 group-hover:opacity-100"
                transition={{ duration: 0.3 }}
              />
              <motion.div
                className="absolute inset-0 bg-white/20"
                animate={{ x: ['-100%', '100%'] }}
                transition={{ duration: 2, repeat: Infinity, ease: "linear" }}
              />
            </motion.button>
          </form>
        </motion.div>
      </div>
    </section>
  );
};

export default InputSection;


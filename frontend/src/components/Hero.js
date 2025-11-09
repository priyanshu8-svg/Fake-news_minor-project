import React from 'react';
import { motion } from 'framer-motion';
import { Shield, Zap, Brain, TrendingUp } from 'lucide-react';

const Hero = () => {
  const features = [
    { icon: Brain, text: 'AI-Powered Analysis' },
    { icon: Shield, text: 'Multi-Module Detection' },
    { icon: Zap, text: 'Real-Time Results' },
    { icon: TrendingUp, text: 'High Accuracy' },
  ];

  return (
    <section id="home" className="relative overflow-hidden bg-gradient-to-br from-primary-600 via-primary-700 to-primary-800 text-white">
      {/* Animated Background */}
      <div className="absolute inset-0">
        <div className="absolute inset-0 bg-[url('data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iNjAiIGhlaWdodD0iNjAiIHZpZXdCb3g9IjAgMCA2MCA2MCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48ZyBmaWxsPSJub25lIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiPjxnIGZpbGw9IiNmZmYiIGZpbGwtb3BhY2l0eT0iMC4xIj48Y2lyY2xlIGN4PSIzMCIgY3k9IjMwIiByPSIyIi8+PC9nPjwvZz48L3N2Zz4=')] opacity-20"></div>
      </div>

      <div className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 md:py-32">
        <div className="text-center">
          {/* Main Headline */}
          <motion.h1
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8 }}
            className="text-4xl md:text-6xl lg:text-7xl font-bold mb-6"
          >
            Detect Fake News with
            <br />
            <span className="text-yellow-300">AI Technology</span>
          </motion.h1>

          {/* Subheading */}
          <motion.p
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.2 }}
            className="text-xl md:text-2xl mb-8 text-primary-100 max-w-3xl mx-auto"
          >
            Advanced machine learning algorithms analyze text, images, and sources
            to identify fake news with high accuracy
          </motion.p>

          {/* Features */}
          <motion.div
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.4 }}
            className="flex flex-wrap justify-center gap-6 mb-12"
          >
            {features.map((feature, index) => {
              const Icon = feature.icon;
              return (
                <motion.div
                  key={index}
                  whileHover={{ scale: 1.1, y: -5 }}
                  className="flex items-center space-x-2 bg-white/10 backdrop-blur-sm px-4 py-2 rounded-full"
                >
                  <Icon className="h-5 w-5" />
                  <span className="text-sm font-medium">{feature.text}</span>
                </motion.div>
              );
            })}
          </motion.div>

          {/* CTA Buttons */}
          <motion.div
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.6 }}
            className="flex flex-col sm:flex-row gap-4 justify-center"
          >
            <motion.a
              href="#input-section"
              whileHover={{ 
                scale: 1.1,
                boxShadow: "0 20px 40px rgba(251, 191, 36, 0.4)",
                y: -5
              }}
              whileTap={{ scale: 0.95 }}
              className="relative bg-gradient-to-r from-yellow-400 via-orange-400 to-pink-500 text-white px-8 py-4 rounded-xl font-bold text-lg shadow-2xl overflow-hidden group"
            >
              <span className="relative z-10 flex items-center space-x-2">
                <span>Start Detection</span>
                <motion.span
                  animate={{ x: [0, 5, 0] }}
                  transition={{ duration: 1.5, repeat: Infinity }}
                >
                  →
                </motion.span>
              </span>
              <motion.div
                className="absolute inset-0 bg-gradient-to-r from-pink-500 via-orange-400 to-yellow-400 opacity-0 group-hover:opacity-100"
                transition={{ duration: 0.3 }}
              />
            </motion.a>
            <motion.a
              href="#how-it-works"
              whileHover={{ 
                scale: 1.1,
                boxShadow: "0 20px 40px rgba(139, 92, 246, 0.4)",
                y: -5
              }}
              whileTap={{ scale: 0.95 }}
              className="relative bg-gradient-to-r from-purple-500 via-pink-500 to-cyan-500 text-white px-8 py-4 rounded-xl font-bold text-lg shadow-2xl overflow-hidden group border-2 border-white/30"
            >
              <span className="relative z-10">Learn More</span>
              <motion.div
                className="absolute inset-0 bg-gradient-to-r from-cyan-500 via-pink-500 to-purple-500 opacity-0 group-hover:opacity-100"
                transition={{ duration: 0.3 }}
              />
            </motion.a>
          </motion.div>
        </div>
      </div>

      {/* Trusted Technology Badges */}
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 1 }}
        className="relative bg-white/5 backdrop-blur-sm py-6"
      >
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <p className="text-center text-primary-200 text-sm mb-4">
            Powered by Advanced AI Technologies
          </p>
          <div className="flex flex-wrap justify-center items-center gap-8 opacity-80">
            <span className="text-sm font-semibold">BERT</span>
            <span className="text-sm font-semibold">CLIP</span>
            <span className="text-sm font-semibold">XceptionNet</span>
            <span className="text-sm font-semibold">DeepFace</span>
            <span className="text-sm font-semibold">FastAPI</span>
          </div>
        </div>
      </motion.div>
    </section>
  );
};

export default Hero;


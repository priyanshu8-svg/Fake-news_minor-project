import React from 'react';
import { motion } from 'framer-motion';
import Hero from '../components/Hero';

const highlights = [
  {
    title: 'Multi-modal AI Stack',
    detail: 'Text, source, image-text consistency, and deepfake checks blended for a holistic credibility score.',
  },
  {
    title: 'Explainable Decisions',
    detail: 'Every verdict is paired with human-friendly signals so you can defend the result.',
  },
  {
    title: 'Presentation Ready',
    detail: 'Crafted layout, animations, and guided steps to showcase as a major project.',
  },
];

const steps = [
  'Paste the headline and article body (add source URL if available).',
  'Attach an image or link to one to run CLIP-style consistency checks.',
  'Our ensemble scores text, media, source credibility, and spread signals.',
  'Review the final verdict, confidence, and XAI explanation.',
];

const HomePage = () => {
  return (
    <>
      <Hero />
      <section className="bg-white py-16 px-4 sm:px-6 lg:px-8">
        <div className="max-w-6xl mx-auto grid lg:grid-cols-3 gap-6">
          {highlights.map((item, idx) => (
            <motion.div
              key={item.title}
              initial={{ opacity: 0, y: 10 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: idx * 0.1 }}
              className="bg-gradient-to-br from-slate-50 to-purple-50 border border-purple-100 rounded-2xl p-6 shadow-lg"
            >
              <h3 className="text-xl font-bold text-purple-700 mb-2">{item.title}</h3>
              <p className="text-slate-700">{item.detail}</p>
            </motion.div>
          ))}
        </div>
      </section>

      <section id="how-it-works" className="py-16 bg-slate-50 px-4 sm:px-6 lg:px-8">
        <div className="max-w-5xl mx-auto">
          <div className="text-center mb-10">
            <p className="text-purple-600 font-semibold uppercase tracking-wide">Pipeline</p>
            <h2 className="text-3xl font-bold text-slate-900">How detection works</h2>
            <p className="text-slate-600 mt-3">Layered checks reduce false positives and make results defensible.</p>
          </div>
          <div className="grid md:grid-cols-2 gap-6">
            {steps.map((step, idx) => (
              <motion.div
                key={step}
                initial={{ opacity: 0, x: idx % 2 === 0 ? -10 : 10 }}
                whileInView={{ opacity: 1, x: 0 }}
                viewport={{ once: true }}
                className="bg-white border border-slate-200 rounded-xl p-5 shadow-sm"
              >
                <div className="flex items-start space-x-4">
                  <div className="h-10 w-10 rounded-full bg-purple-600 text-white flex items-center justify-center font-bold">
                    {idx + 1}
                  </div>
                  <p className="text-slate-800">{step}</p>
                </div>
              </motion.div>
            ))}
          </div>
        </div>
      </section>
    </>
  );
};

export default HomePage;


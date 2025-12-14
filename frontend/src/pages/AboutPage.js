import React from 'react';
import { motion } from 'framer-motion';
import { Brain, ShieldCheck, Layers } from 'lucide-react';

const AboutPage = () => {
  const pillars = [
    {
      title: 'Layered Defense',
      icon: ShieldCheck,
      detail: 'Text, source credibility, image-text alignment, deepfake detection, and social spread signals are combined for a resilient verdict.',
    },
    {
      title: 'Explainable AI',
      icon: Brain,
      detail: 'Every decision is paired with rationale and signal breakdowns so reviewers can understand why content was flagged.',
    },
    {
      title: 'Presentation Ready',
      icon: Layers,
      detail: 'Modern UI with dedicated pages, polished animations, and a seamless user experience.',
    },
  ];

  return (
    <section className="py-16 px-4 sm:px-6 lg:px-8 bg-gradient-to-b from-white via-slate-50 to-white">
      <div className="max-w-5xl mx-auto">
        <div className="text-center mb-12">
          <p className="text-purple-600 font-semibold uppercase tracking-wide">About</p>
          <h1 className="text-4xl font-bold text-slate-900 mb-3">A full-stack fake news defense</h1>
          <p className="text-slate-600">
            Built for a major project showcase: FastAPI backend, multi-modal AI modules, and a polished React experience.
          </p>
        </div>

        <div className="grid md:grid-cols-3 gap-6 mb-12">
          {pillars.map(({ title, icon: Icon, detail }) => (
            <motion.div
              key={title}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              className="bg-white rounded-2xl shadow-lg border border-slate-200 p-6"
            >
              <div className="h-12 w-12 rounded-xl bg-purple-100 text-purple-700 flex items-center justify-center mb-4">
                <Icon className="h-6 w-6" />
              </div>
              <h3 className="text-xl font-bold text-slate-900 mb-2">{title}</h3>
              <p className="text-slate-700">{detail}</p>
            </motion.div>
          ))}
        </div>

        <div className="bg-white rounded-2xl shadow-xl border border-slate-200 p-8">
          <h2 className="text-2xl font-bold text-slate-900 mb-3">What sets this build apart</h2>
          <ul className="space-y-3 text-slate-700">
            <li>• Streamlined detection flow with instant analysis capabilities.</li>
            <li>• Stronger heuristic ensemble for text scoring and clear signal breakdowns.</li>
            <li>• Dedicated pages (Home, Detect, About) with a cohesive visual identity.</li>
            <li>• Detailed results view with module-level insights and XAI summary.</li>
          </ul>
        </div>
      </div>
    </section>
  );
};

export default AboutPage;


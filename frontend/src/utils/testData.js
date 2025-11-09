// Test data for quick testing
export const testCases = {
  fake1: {
    headline: "SHOCKING: Doctors HATE This One Simple Trick!",
    bodyText: "You won't believe what happens next! Click here now to discover the amazing secret that doctors don't want you to know! This guaranteed method will change your life forever! Act now before it's too late! Limited time offer! Don't miss out on this incredible opportunity!",
    sourceUrl: "https://suspicious-site.com/article"
  },
  real1: {
    headline: "New Study Shows Benefits of Regular Exercise for Cardiovascular Health",
    bodyText: "A recent study published in the Journal of Health Sciences found that regular exercise has significant benefits for cardiovascular health. The research, conducted by scientists from leading medical institutions, involved 10,000 participants over five years. According to the study, participants who engaged in moderate exercise for at least 30 minutes daily showed a 25% reduction in cardiovascular disease risk. Experts say these findings support existing recommendations for physical activity.",
    sourceUrl: "https://bbc.com/news/health"
  },
  borderline: {
    headline: "BREAKING: Major Discovery Announced!",
    bodyText: "Scientists have made an incredible breakthrough in renewable energy technology. The research, published in Nature, shows promising results for sustainable energy solutions. According to researchers, this could revolutionize how we generate electricity. The study involved collaboration between multiple universities and was peer-reviewed before publication.",
    sourceUrl: "https://reuters.com/technology"
  },
  clickbait: {
    headline: "You'll Never Guess What This Celebrity Did!",
    bodyText: "What happens next will shock you! This one simple trick changed everything! You won't believe your eyes when you see this! Click here to find out the secret that everyone is talking about! Don't wait - this amazing opportunity won't last long!",
    sourceUrl: "https://clickbait-site.wordpress.com/article"
  },
  scientific: {
    headline: "Research Indicates Climate Change Impact on Ocean Currents",
    bodyText: "A comprehensive study published in the journal Science indicates significant changes in ocean current patterns due to climate change. The research, conducted by an international team of oceanographers, analyzed data from over 50 monitoring stations worldwide. According to the study's lead author, Dr. Jane Smith from the University of Cambridge, these changes could have far-reaching implications for global weather patterns. The findings were peer-reviewed and published after rigorous scientific validation.",
    sourceUrl: "https://nature.com/articles/climate"
  },
  conspiracy: {
    headline: "The Hidden Truth They Don't Want You to Know",
    bodyText: "The cover-up is finally exposed! What they've been hiding from you will shock you to your core. The truth has been suppressed for decades, but now it's coming out. This secret information will change everything you thought you knew. Don't let them silence the truth!",
    sourceUrl: "https://conspiracy-site.com/truth"
  }
};

export const getTestCase = (key) => {
  return testCases[key] || null;
};

export const getAllTestCases = () => {
  return Object.keys(testCases).map(key => ({
    key,
    ...testCases[key]
  }));
};


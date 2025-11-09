"""
Source Credibility Score Module
Checks domain trust level from static dataset
"""
import re
from typing import Dict, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SourceCredibilityScorer:
    def __init__(self):
        """Initialize source credibility scorer with trust database"""
        # Trusted domains (high credibility) - Expanded list
        self.trusted_domains = {
            # Major News Organizations
            'bbc.com', 'bbc.co.uk', 'reuters.com', 'ap.org', 'apnews.com',
            'nytimes.com', 'washingtonpost.com', 'wsj.com', 'theguardian.com',
            'economist.com', 'ft.com', 'bloomberg.com', 'wsj.com',
            # US Broadcast News
            'abcnews.go.com', 'abcnews.com', 'cbsnews.com', 'nbcnews.com',
            'cnn.com', 'foxnews.com', 'msnbc.com',
            # Public Broadcasting
            'npr.org', 'pbs.org', 'pbs.org/newshour',
            # International News
            'aljazeera.com', 'dw.com', 'france24.com', 'bbc.com/news',
            # Science & Health
            'nature.com', 'science.org', 'scientificamerican.com',
            'nih.gov', 'cdc.gov', 'who.int',
            # Business & Finance
            'bloomberg.com', 'forbes.com', 'fortune.com', 'cnbc.com',
            # Technology
            'techcrunch.com', 'theverge.com', 'wired.com', 'arstechnica.com',
            # Other Trusted Sources
            'time.com', 'newsweek.com', 'usatoday.com', 'latimes.com',
            'chicagotribune.com', 'bostonglobe.com', 'propublica.org'
        }
        
        # Suspicious domains (low credibility) - Expanded list
        self.suspicious_domains = {
            # Known Fake News Sites
            'infowars.com', 'naturalnews.com', 'beforeitsnews.com',
            'worldtruth.tv', 'yournewswire.com', 'newsmax.com',
            'breitbart.com', 'theblaze.com',
            # Satire (marked as suspicious for detection)
            'theonion.com', 'babylonbee.com', 'duffelblog.com',
            # Conspiracy Sites
            'rense.com', 'whatreallyhappened.com', 'prisonplanet.com',
            # Clickbait/Fake News
            'endingthefed.com', 'freedomoutpost.com', 'conservativetribune.com'
        }
        
        # Domain patterns that might indicate low credibility
        self.suspicious_patterns = [
            r'\.wordpress\.com',
            r'\.blogspot\.',
            r'\.tumblr\.',
            r'\.weebly\.',
            r'\.wixsite\.',
        ]
    
    def score(self, source_url: str) -> Dict:
        """
        Score source credibility based on domain
        
        Args:
            source_url: URL of the news source
            
        Returns:
            Dictionary with credibility score and details
        """
        try:
            # Extract domain
            domain = self._extract_domain(source_url)
            
            if not domain:
                return {
                    "score": 0.5,
                    "domain": "unknown",
                    "message": "Could not extract domain from URL",
                    "level": "unknown"
                }
            
            # Check trusted domains
            if domain in self.trusted_domains:
                return {
                    "score": 0.9,
                    "domain": domain,
                    "message": "Source is from a trusted news organization",
                    "level": "high",
                    "trusted": True
                }
            
            # Check suspicious domains
            if domain in self.suspicious_domains:
                return {
                    "score": 0.2,
                    "domain": domain,
                    "message": "Source is from a known unreliable or satirical source",
                    "level": "low",
                    "trusted": False
                }
            
            # Check suspicious patterns
            for pattern in self.suspicious_patterns:
                if re.search(pattern, domain, re.IGNORECASE):
                    return {
                        "score": 0.4,
                        "domain": domain,
                        "message": "Source domain matches suspicious patterns",
                        "level": "medium-low",
                        "trusted": False,
                        "pattern_matched": pattern
                    }
            
            # Check for HTTPS
            has_https = source_url.startswith('https://')
            base_score = 0.6 if has_https else 0.5
            
            # Check domain age indicators (simplified)
            # In production, would check actual domain registration
            
            return {
                "score": base_score,
                "domain": domain,
                "message": "Source credibility is neutral. Domain not in known databases.",
                "level": "medium",
                "trusted": None,
                "https": has_https
            }
        except Exception as e:
            logger.error(f"Error scoring source credibility: {e}")
            return {
                "score": 0.5,
                "domain": "unknown",
                "error": str(e)
            }
    
    def _extract_domain(self, url: str) -> Optional[str]:
        """Extract domain from URL"""
        try:
            # Remove protocol
            url = url.replace('http://', '').replace('https://', '')
            # Remove www.
            url = url.replace('www.', '')
            # Get domain (before first /)
            domain = url.split('/')[0]
            # Remove port if present
            domain = domain.split(':')[0]
            return domain.lower()
        except Exception as e:
            logger.warning(f"Could not extract domain from {url}: {e}")
            return None
    
    def add_trusted_domain(self, domain: str):
        """Add a domain to trusted list"""
        self.trusted_domains.add(domain.lower())
    
    def add_suspicious_domain(self, domain: str):
        """Add a domain to suspicious list"""
        self.suspicious_domains.add(domain.lower())


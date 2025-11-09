"""
Social Spread Analysis Module
Flags content spread by new or suspicious accounts
"""
import re
from typing import Dict, Optional, List
import logging
from datetime import datetime, timedelta

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SocialSpreadAnalyzer:
    def __init__(self):
        """Initialize social spread analyzer"""
        # Simulated dataset of suspicious accounts
        # In production, this would connect to social media APIs
        self.suspicious_accounts = {
            'bot_account_1', 'spam_user_123', 'fake_news_bot',
            'suspicious_user', 'automated_tweet'
        }
        
        # Simulated spread data
        self.spread_patterns = {}
    
    def analyze(self, source_url: str, spread_data: Optional[Dict] = None) -> Dict:
        """
        Analyze social spread patterns
        
        Args:
            source_url: URL of the content
            spread_data: Optional spread data (in production, from API)
            
        Returns:
            Dictionary with spread analysis
        """
        try:
            # In production, this would fetch real data from social media APIs
            # For now, simulate based on URL patterns
            
            if spread_data:
                return self._analyze_spread_data(spread_data)
            
            # Simulated analysis
            # Check if URL looks like it's been shared widely
            url_indicators = self._check_url_indicators(source_url)
            
            # Simulate account analysis
            simulated_accounts = self._simulate_account_analysis(source_url)
            
            # Calculate credibility score
            credibility_score = self._calculate_credibility_score(
                url_indicators, simulated_accounts
            )
            
            return {
                "credibility_score": credibility_score,
                "suspicious_accounts_ratio": simulated_accounts.get("suspicious_ratio", 0.0),
                "total_shares": simulated_accounts.get("total_shares", 0),
                "new_accounts_ratio": simulated_accounts.get("new_accounts_ratio", 0.0),
                "is_suspicious": credibility_score < 0.4,
                "analysis": self._generate_analysis_text(credibility_score, simulated_accounts),
                "note": "Using simulated data. Connect to social media APIs for real analysis."
            }
        except Exception as e:
            logger.error(f"Error in social spread analysis: {e}")
            return {
                "credibility_score": 0.5,
                "error": str(e)
            }
    
    def _check_url_indicators(self, url: str) -> Dict:
        """Check URL for indicators of social spread"""
        indicators = {
            "has_tracking_params": bool(re.search(r'[?&](utm_|ref=|source=)', url)),
            "is_shortened": any(domain in url for domain in ['bit.ly', 'tinyurl.com', 't.co', 'goo.gl']),
            "has_social_params": bool(re.search(r'[?&](fbclid=|gclid=)', url))
        }
        return indicators
    
    def _simulate_account_analysis(self, url: str) -> Dict:
        """Simulate account analysis (placeholder for real API)"""
        import random
        
        # Simulate some metrics
        total_shares = random.randint(10, 1000)
        suspicious_count = int(total_shares * random.uniform(0.1, 0.4))
        new_accounts = int(total_shares * random.uniform(0.2, 0.6))
        
        return {
            "total_shares": total_shares,
            "suspicious_accounts": suspicious_count,
            "suspicious_ratio": suspicious_count / total_shares if total_shares > 0 else 0,
            "new_accounts": new_accounts,
            "new_accounts_ratio": new_accounts / total_shares if total_shares > 0 else 0,
            "verified_accounts": int(total_shares * 0.1)
        }
    
    def _analyze_spread_data(self, spread_data: Dict) -> Dict:
        """Analyze real spread data from API"""
        total_shares = spread_data.get("total_shares", 0)
        suspicious_accounts = spread_data.get("suspicious_accounts", [])
        new_accounts = spread_data.get("new_accounts", [])
        
        suspicious_ratio = len(suspicious_accounts) / total_shares if total_shares > 0 else 0
        new_ratio = len(new_accounts) / total_shares if total_shares > 0 else 0
        
        credibility_score = self._calculate_credibility_score(
            {}, {"suspicious_ratio": suspicious_ratio, "new_accounts_ratio": new_ratio}
        )
        
        return {
            "credibility_score": credibility_score,
            "suspicious_accounts_ratio": suspicious_ratio,
            "total_shares": total_shares,
            "new_accounts_ratio": new_ratio,
            "is_suspicious": credibility_score < 0.4
        }
    
    def _calculate_credibility_score(self, url_indicators: Dict, account_data: Dict) -> float:
        """Calculate overall credibility score from indicators"""
        score = 0.5  # Base score
        
        # Adjust based on suspicious accounts
        suspicious_ratio = account_data.get("suspicious_ratio", 0.0)
        if suspicious_ratio > 0.3:
            score -= 0.3
        elif suspicious_ratio > 0.2:
            score -= 0.2
        elif suspicious_ratio > 0.1:
            score -= 0.1
        
        # Adjust based on new accounts
        new_ratio = account_data.get("new_accounts_ratio", 0.0)
        if new_ratio > 0.5:
            score -= 0.2
        elif new_ratio > 0.3:
            score -= 0.1
        
        # Adjust based on URL indicators
        if url_indicators.get("is_shortened"):
            score -= 0.05
        
        # Ensure score is between 0 and 1
        return max(0.0, min(1.0, score))
    
    def _generate_analysis_text(self, score: float, account_data: Dict) -> str:
        """Generate human-readable analysis"""
        if score < 0.4:
            return f"High proportion of suspicious accounts ({account_data.get('suspicious_ratio', 0)*100:.1f}%) and new accounts ({account_data.get('new_accounts_ratio', 0)*100:.1f}%) sharing this content. Strong indication of coordinated spread."
        elif score < 0.6:
            return f"Moderate levels of suspicious activity detected. {account_data.get('suspicious_ratio', 0)*100:.1f}% suspicious accounts, {account_data.get('new_accounts_ratio', 0)*100:.1f}% new accounts."
        else:
            return f"Content spread appears organic. Low levels of suspicious accounts ({account_data.get('suspicious_ratio', 0)*100:.1f}%)."


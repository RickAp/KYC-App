from typing import Dict

RISKY_EMAIL_DOMAINS = [
    'tempmail.com',
    'guerrillamail.com',
    'mailinator.com',
    '10minutemail.com',
    'throwaway.email'
]

RESTRICTED_COUNTRIES = [
    'North Korea',
    'Iran',
    'Syria',
    'Cuba'
]

MIN_DOCUMENT_LENGTH = 8

class RiskEngine:
    @staticmethod
    def calculate_risk_score(data: Dict) -> float:
        score = 0.0
        
        email_domain = data['email'].split('@')[1].lower()
        if email_domain in RISKY_EMAIL_DOMAINS:
            score += 30.0
        
        if data['country'] in RESTRICTED_COUNTRIES:
            score += 40.0
        
        if len(data['document_number']) < MIN_DOCUMENT_LENGTH:
            score += 20.0
        
        if not data.get('document_url') or not data.get('selfie_url'):
            score += 10.0
        
        return min(score, 100.0)
    
    @staticmethod
    def get_risk_level(score: float) -> str:
        if score >= 50:
            return 'alto'
        elif score >= 25:
            return 'medio'
        else:
            return 'bajo'


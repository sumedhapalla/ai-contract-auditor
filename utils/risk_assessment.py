"""Risk Assessment Engine - Score and identify risky clauses"""

import re
from typing import Dict, List, Tuple


class RiskAssessmentEngine:
    """Assess legal and compliance risks in contracts"""
    
    def __init__(self):
        self.risk_factors = {
            "indemnity_clauses": {
                "keywords": ["indemnify", "indemnification", "hold harmless", "defend at"],
                "base_score": 0.8,
                "severity": "high",
            },
            "unlimited_liability": {
                "keywords": ["unlimited liability", "without limitation", "notwithstanding"],
                "base_score": 0.85,
                "severity": "high",
            },
            "unilateral_termination": {
                "keywords": ["terminate at will", "terminate without cause", "immediate termination"],
                "base_score": 0.7,
                "severity": "high",
            },
            "arbitration": {
                "keywords": ["arbitration", "arbitrator", "arbitral"],
                "base_score": 0.6,
                "severity": "medium",
            },
            "auto_renewal": {
                "keywords": ["automatic renewal", "auto renew", "renews automatically", "automatically renewed"],
                "base_score": 0.75,
                "severity": "high",
            },
            "non_compete": {
                "keywords": ["non-compete", "non compete", "covenant not to compete", "non-solicitation"],
                "base_score": 0.65,
                "severity": "medium",
            },
            "ip_transfer": {
                "keywords": ["intellectual property", "IP rights", "transfer of rights", "assignment of rights"],
                "base_score": 0.7,
                "severity": "high",
            },
            "penalty_clauses": {
                "keywords": ["liquidated damages", "penalty", "forfeiture", "breach penalty"],
                "base_score": 0.75,
                "severity": "high",
            },
            "jurisdiction": {
                "keywords": ["jurisdiction", "governing law", "forum", "courts of"],
                "base_score": 0.5,
                "severity": "medium",
            },
            "nda_breach": {
                "keywords": ["confidential", "non-disclosure", "proprietary", "trade secret"],
                "base_score": 0.6,
                "severity": "medium",
            },
        }
    
    def calculate_clause_risk_score(self, clause_text: str) -> Tuple[float, str]:
        """
        Calculate risk score for a single clause
        Returns: (score 0-1, severity level)
        """
        clause_lower = clause_text.lower()
        scores = []
        
        for risk_type, config in self.risk_factors.items():
            for keyword in config["keywords"]:
                if keyword in clause_lower:
                    scores.append(config["base_score"])
        
        if not scores:
            return 0.2, "low"
        
        avg_score = sum(scores) / len(scores)
        
        # Adjust score based on sentence structure
        if "not" in clause_lower and "shall not" not in clause_lower:
            avg_score *= 0.8
        
        if "may" in clause_lower and "shall" not in clause_lower:
            avg_score *= 0.7
        
        # Determine severity
        if avg_score >= 0.7:
            severity = "high"
        elif avg_score >= 0.4:
            severity = "medium"
        else:
            severity = "low"
        
        return min(avg_score, 1.0), severity
    
    def calculate_contract_risk_score(self, clauses: List[str]) -> Dict:
        """Calculate overall contract risk score"""
        if not clauses:
            return {
                "overall_score": 0.0,
                "severity": "low",
                "high_risk_count": 0,
                "medium_risk_count": 0,
                "low_risk_count": 0,
            }
        
        scores = []
        risk_counts = {"high": 0, "medium": 0, "low": 0}
        
        for clause in clauses:
            score, severity = self.calculate_clause_risk_score(clause)
            scores.append(score)
            if severity == "high":
                risk_counts["high"] += 1
            elif severity == "medium":
                risk_counts["medium"] += 1
            else:
                risk_counts["low"] += 1
        
        overall_score = sum(scores) / len(scores) if scores else 0
        
        # Adjust based on high-risk clause concentration
        if risk_counts["high"] > len(clauses) * 0.3:
            overall_score = min(overall_score * 1.1, 1.0)
        
        if overall_score >= 0.7:
            severity = "high"
        elif overall_score >= 0.4:
            severity = "medium"
        else:
            severity = "low"
        
        return {
            "overall_score": round(overall_score, 2),
            "severity": severity,
            "high_risk_count": risk_counts["high"],
            "medium_risk_count": risk_counts["medium"],
            "low_risk_count": risk_counts["low"],
        }
    
    def identify_unfavorable_terms(self, text: str) -> List[Dict]:
        """Identify unfavorable terms for the customer"""
        unfavorable_terms = []
        
        unfavorable_patterns = [
            {
                "pattern": r"vendor shall not be liable for any.*(?:indirect|consequential|special).*damages",
                "term": "Limitation of Liability",
                "issue": "Vendor has no liability for indirect/consequential damages",
            },
            {
                "pattern": r"automatic renewal.*(?:annual|yearly)",
                "term": "Auto-Renewal Clause",
                "issue": "Contract auto-renews without explicit confirmation",
            },
            {
                "pattern": r"sole\s+discretion|sole\s+authority",
                "term": "Unilateral Authority",
                "issue": "Other party has unilateral decision-making power",
            },
            {
                "pattern": r"indemnify.*vendor|hold\s+harmless.*vendor",
                "term": "Indemnification Clause",
                "issue": "You must defend and indemnify the other party",
            },
            {
                "pattern": r"perpetual|in perpetuity|forever",
                "term": "Perpetual Rights",
                "issue": "Rights granted are perpetual with no end date",
            },
            {
                "pattern": r"all rights.*retained|rights.*reserved",
                "term": "Rights Reserved",
                "issue": "Other party retains all rights",
            },
            {
                "pattern": r"non-compete.*\d+\s+(?:years?|months?)",
                "term": "Non-Compete Clause",
                "issue": "You're restricted from competing for specified period",
            },
        ]
        
        for item in unfavorable_patterns:
            matches = re.finditer(item["pattern"], text, re.IGNORECASE)
            for match in matches:
                unfavorable_terms.append({
                    "term": item["term"],
                    "issue": item["issue"],
                    "excerpt": match.group(0)[:100],
                })
        
        return unfavorable_terms
    
    def suggest_alternatives(self, clause_text: str, risk_level: str) -> List[str]:
        """Suggest alternative clauses for high-risk terms"""
        alternatives = {
            "high": [
                "Add 'except in cases of gross negligence or willful misconduct'",
                "Include a cap on liability (e.g., limited to fees paid)",
                "Add mutual indemnification clause instead of unilateral",
                "Specify a termination notice period (e.g., 30/60/90 days)",
                "Add termination for cause only, not at-will",
                "Include a renewal opt-out mechanism (e.g., 30 days before expiry)",
            ],
            "medium": [
                "Clarify definitions of terms used",
                "Add specific performance metrics",
                "Include dispute resolution steps before litigation",
                "Add a severability clause for invalid provisions",
                "Include a limitation of time for claims",
            ],
            "low": [
                "Review for clarity and consistency",
                "Ensure all defined terms are used correctly",
                "Consider adding examples or clarifications",
            ],
        }
        
        return alternatives.get(risk_level, [])
    
    def check_compliance(self, text: str) -> Dict:
        """Check compliance with Indian law standards"""
        compliance_issues = []
        compliance_score = 1.0
        
        # Check for required clauses
        required_clauses = [
            ("Force Majeure", r"force\s+majeure|act\s+of\s+god"),
            ("Governing Law", r"governed\s+by|law\s+of|jurisdiction\s+of"),
            ("Dispute Resolution", r"arbitration|mediation|dispute resolution"),
            ("Confidentiality", r"confidential|non-disclosure|nda"),
            ("Termination Clause", r"termination|shall\s+terminate|may\s+terminate"),
            ("Amendment", r"amendment|modification|no\s+waiver"),
        ]
        
        for clause_name, pattern in required_clauses:
            if not re.search(pattern, text, re.IGNORECASE):
                compliance_issues.append(f"Missing: {clause_name}")
                compliance_score -= 0.1
        
        # Check for Indian legal compliance
        indian_compliance = [
            ("GST Mention", r"GST|goods\s+and\s+services\s+tax"),
            ("Currency", r"(?:Rs|INR|₹)"),
            ("Indian Jurisdiction", r"(?:India|Delhi|Mumbai|Bangalore|jurisdiction\s+of\s+\w+\s+courts)"),
        ]
        
        for item, pattern in indian_compliance:
            if not re.search(pattern, text, re.IGNORECASE):
                compliance_issues.append(f"Consider: {item} for Indian contracts")
                compliance_score -= 0.05
        
        compliance_score = max(compliance_score, 0.0)
        
        return {
            "compliance_score": round(compliance_score, 2),
            "issues": compliance_issues,
            "recommendations": self._get_compliance_recommendations(compliance_issues),
        }
    
    def _get_compliance_recommendations(self, issues: List[str]) -> List[str]:
        """Get recommendations based on compliance issues"""
        recommendations = []
        
        if "Missing: Force Majeure" in issues:
            recommendations.append("Add a force majeure clause covering unforeseen circumstances")
        
        if "Missing: Dispute Resolution" in issues:
            recommendations.append("Include arbitration or mediation clause for Indian courts")
        
        if "Missing: Confidentiality" in issues:
            recommendations.append("Add NDA/confidentiality provisions")
        
        if "Consider: Indian Jurisdiction" in issues:
            recommendations.append("Specify Indian courts jurisdiction if applicable")
        
        return recommendations
    
    def generate_risk_matrix(self, clauses: List[Dict]) -> Dict:
        """Generate a risk matrix for visualization"""
        matrix = {
            "high": [],
            "medium": [],
            "low": [],
        }
        
        for clause in clauses:
            score, severity = self.calculate_clause_risk_score(clause.get("content", ""))
            clause_info = {
                "id": clause.get("id"),
                "title": clause.get("title", ""),
                "score": score,
                "severity": severity,
            }
            matrix[severity].append(clause_info)
        
        return matrix

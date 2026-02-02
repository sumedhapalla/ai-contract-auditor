"""LLM Integration - Claude/GPT-4 for legal reasoning and explanations"""

import re
from typing import Optional, Dict, List


class LLMIntegration:
    """Handle LLM calls for legal analysis"""
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize LLM integration
        
        Note: For production, integrate with actual Claude or GPT-4 API
        This version provides template responses for demonstration
        """
        self.api_key = api_key
        self.model = "Claude-3.5"
    
    def generate_plain_language_explanation(self, clause_text: str) -> str:
        """Convert legal clause to plain business language"""
        
        # Pattern matching for common clause types
        explanations = self._get_clause_templates()
        
        clause_lower = clause_text.lower()
        
        # Match clause type
        for clause_type, patterns in [
            ("indemnity", ["indemnify", "indemnification", "hold harmless"]),
            ("liability_cap", ["limitation of liability", "liable for", "not liable"]),
            ("termination", ["terminate", "termination", "end of"]),
            ("confidentiality", ["confidential", "non-disclosure", "secret"]),
            ("payment", ["payment", "invoice", "consideration", "price"]),
            ("warranty", ["warrant", "guarantee", "represent"]),
            ("ip_rights", ["intellectual property", "copyright", "patent", "ownership"]),
            ("non_compete", ["non-compete", "competing", "similar business"]),
        ]:
            if any(pattern in clause_lower for pattern in patterns):
                return explanations.get(clause_type, self._generic_explanation(clause_text))
        
        return self._generic_explanation(clause_text)
    
    def _get_clause_templates(self) -> Dict[str, str]:
        """Get template explanations for common clauses"""
        return {
            "indemnity": """
WHAT IT MEANS IN PLAIN LANGUAGE:
This clause requires you to protect the other party from legal claims and costs. If someone sues them because of something you did, you have to pay for their legal defense and any damages awarded.

WHAT TO WATCH OUT FOR:
- Unlimited indemnity (you could pay for very large claims)
- Indemnity for their own negligence (unfair - they should be responsible)
- No time limit on indemnity claims

SUGGESTED ALTERNATIVE:
"Each party will protect the other from claims caused by their own negligence. Protection will be limited to direct damages and will expire 2 years after the contract ends."
            """,
            
            "liability_cap": """
WHAT IT MEANS IN PLAIN LANGUAGE:
This limits how much money you have to pay if something goes wrong. For example, "We won't pay more than the fees you paid us this year."

WHAT TO WATCH OUT FOR:
- If the cap is too low (e.g., capped at $1 but the real cost could be $100,000)
- If some damages are excluded from the cap (like your confidentiality breach)
- If they have no liability cap but yours is strict

SUGGESTED ALTERNATIVE:
"Each party's total liability will be capped at the fees paid in the past 12 months, except for confidentiality breaches where liability is unlimited."
            """,
            
            "termination": """
WHAT IT MEANS IN PLAIN LANGUAGE:
This describes how the contract can be ended.

WHAT TO WATCH OUT FOR:
- "Terminate at will" (they can end it anytime without reason)
- No notice period (immediate termination)
- Penalties for early termination

SUGGESTED ALTERNATIVE:
"Either party can end this contract with 30 days written notice. If terminated without cause, the ending party must pay for 60 days of services."
            """,
            
            "confidentiality": """
WHAT IT MEANS IN PLAIN LANGUAGE:
You cannot share confidential information with others. This protects trade secrets and proprietary information.

WHAT TO WATCH OUT FOR:
- Overly broad definition of "confidential" 
- Confidentiality lasting forever (perpetual)
- Obligations on you but not the other party

SUGGESTED ALTERNATIVE:
"Confidential information must be kept secret for 3 years after the relationship ends. Both parties have equal obligations."
            """,
            
            "payment": """
WHAT IT MEANS IN PLAIN LANGUAGE:
This describes the price, payment schedule, and payment terms.

WHAT TO WATCH OUT FOR:
- Payment terms heavily favoring the other party (e.g., pay 90 days in advance)
- Automatic price increases without your approval
- Penalties for late payment

SUGGESTED ALTERNATIVE:
"Payment of [amount] is due within 30 days of invoice. Price remains fixed for [period]."
            """,
            
            "warranty": """
WHAT IT MEANS IN PLAIN LANGUAGE:
The other party promises that what they're providing will meet certain standards or work in a certain way.

WHAT TO WATCH OUT FOR:
- Warranty covering only obvious defects
- Very short warranty period (e.g., 7 days)
- "AS-IS" warranties with no guarantees

SUGGESTED ALTERNATIVE:
"We warrant that services will be performed in a professional manner. If they don't meet standards, we will re-perform free of charge within 30 days of notice."
            """,
            
            "ip_rights": """
WHAT IT MEANS IN PLAIN LANGUAGE:
This describes who owns intellectual property like software, designs, or content created.

WHAT TO WATCH OUT FOR:
- You create it, but they own it (unfavorable transfer)
- Transfer of existing IP you created before this contract
- Perpetual (forever) ownership

SUGGESTED ALTERNATIVE:
"We retain ownership of our pre-existing IP. New work created under this contract is jointly owned, with each party free to use it independently."
            """,
            
            "non_compete": """
WHAT IT MEANS IN PLAIN LANGUAGE:
You promise not to compete with the other party for a certain time period and geographic area.

WHAT TO WATCH OUT FOR:
- Very long restriction period (e.g., 5+ years)
- Very broad geographic area (worldwide)
- Overly broad definition of "competing"

SUGGESTED ALTERNATIVE:
"Non-compete applies for 1 year after termination, limited to [specific geographic region], and only for [specific services]."
            """,
        }
    
    def _generic_explanation(self, clause_text: str) -> str:
        """Provide generic plain-language explanation"""
        summary = clause_text[:200] + "..." if len(clause_text) > 200 else clause_text
        
        return f"""
PLAIN LANGUAGE SUMMARY:
{summary}

KEY POINTS:
- This clause addresses specific terms and conditions
- Review carefully to understand your obligations and rights
- Consider whether the terms are fair and balanced
- Look for any indefinite or unlimited obligations on your side

RECOMMENDATION:
Consult with a legal expert if this clause significantly impacts your business operations.
        """
    
    def generate_renegotiation_suggestions(self, high_risk_clauses: List[str]) -> List[str]:
        """Generate suggestions for renegotiating clauses"""
        suggestions = []
        
        for clause in high_risk_clauses[:3]:
            clause_lower = clause.lower()
            
            if "unlimited" in clause_lower and "liability" in clause_lower:
                suggestions.append("Propose: 'Cap liability at [specific amount] or [multiple of annual fees]'")
            
            elif "automatic renewal" in clause_lower or "auto renew" in clause_lower:
                suggestions.append("Propose: 'Either party must opt-in to renewal 30 days before expiry'")
            
            elif "sole discretion" in clause_lower:
                suggestions.append("Propose: 'Replace with objective criteria: [specific metrics]'")
            
            elif "no liability" in clause_lower:
                suggestions.append("Propose: 'Add exception: Except for gross negligence or willful misconduct'")
            
            elif "terminate at will" in clause_lower or "immediate termination" in clause_lower:
                suggestions.append("Propose: '30/60/90 days written notice required'")
            
            elif "perpetual" in clause_lower or "in perpetuity" in clause_lower:
                suggestions.append("Propose: 'Add expiration date: [X years from termination]'")
        
        return suggestions
    
    def generate_summary_report(self, analysis_data: Dict) -> str:
        """Generate executive summary"""
        
        contract_type = analysis_data.get("contract_type", "Unknown")
        entities = analysis_data.get("entities", {})
        risk_score = analysis_data.get("risk_score", {}).get("overall_score", 0)
        high_risks = analysis_data.get("risk_score", {}).get("high_risk_count", 0)
        
        summary = f"""
╔══════════════════════════════════════════════════════════════╗
║              CONTRACT ANALYSIS REPORT                        ║
╚══════════════════════════════════════════════════════════════╝

CONTRACT TYPE: {contract_type}

PARTIES INVOLVED:
{self._format_list(entities.get("parties", []))}

KEY DATES:
{self._format_list(entities.get("dates", []))}

FINANCIAL AMOUNTS:
{self._format_amounts(entities.get("amounts", []))}

RISK ASSESSMENT:
- Overall Risk Level: {"🔴 HIGH" if risk_score >= 0.7 else "🟡 MEDIUM" if risk_score >= 0.4 else "🟢 LOW"}
- Risk Score: {risk_score}/1.0
- High-Risk Clauses: {high_risks}

JURISDICTION: {entities.get("jurisdiction", "Not specified")}

KEY RECOMMENDATIONS:
1. Review all high-risk clauses carefully
2. Consider consulting with legal expert before signing
3. Propose amendments for unfavorable terms
4. Ensure all parties sign final agreement

NEXT STEPS:
- Review detailed clause analysis below
- Prepare renegotiation points if needed
- Schedule legal consultation if risk level is high
        """
        
        return summary
    
    def _format_list(self, items: list) -> str:
        """Format list items"""
        if not items:
            return "  • Not specified"
        return "\n".join(f"  • {item}" for item in items[:5])
    
    def _format_amounts(self, amounts: list) -> str:
        """Format monetary amounts"""
        if not amounts:
            return "  • Not found"
        
        formatted = []
        for amount in amounts[:5]:
            if isinstance(amount, tuple):
                formatted.append(f"  • {amount[0]} {amount[1] if len(amount) > 1 else ''}")
            else:
                formatted.append(f"  • {amount}")
        
        return "\n".join(formatted)
    
    def evaluate_fairness(self, clauses: List[str]) -> Dict:
        """Evaluate fairness of contract terms"""
        fairness_score = 1.0
        concerns = []
        
        for clause in clauses[:10]:
            clause_lower = clause.lower()
            
            # Check for one-sided terms
            if "only you" in clause_lower or "solely your" in clause_lower:
                fairness_score -= 0.1
                concerns.append("One-sided obligation detected")
            
            if "we have no liability" in clause_lower and "they have no liability" not in clause_lower:
                fairness_score -= 0.15
                concerns.append("Asymmetric liability protection")
            
            if "unlimited" in clause_lower:
                fairness_score -= 0.1
                concerns.append("Unlimited obligation may be unfair")
        
        fairness_score = max(fairness_score, 0.0)
        
        return {
            "fairness_score": round(fairness_score, 2),
            "assessment": "Fair" if fairness_score >= 0.7 else "Moderate concerns" if fairness_score >= 0.4 else "Many concerns",
            "issues": concerns,
        }

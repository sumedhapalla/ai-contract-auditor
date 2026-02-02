"""NLP Analysis Module - Extract entities, clauses, and obligations"""

import re
from typing import List, Dict, Tuple
from collections import Counter


class ContractAnalyzer:
    """Analyze contracts using NLP techniques"""
    
    def __init__(self):
        self.risk_keywords = {
            "high_risk": [
                "indemnify", "indemnification", "hold harmless", "unlimited liability",
                "sole discretion", "without limitation", "unilateral termination",
                "automatic renewal", "perpetual", "irrevocable", "non-compete",
                "liquidated damages", "force majeure", "arbitration", "waiver"
            ],
            "medium_risk": [
                "liability", "breach", "default", "penalty", "termination",
                "confidential", "intellectual property", "warranty", "amendment"
            ],
            "low_risk": [
                "agreement", "effective date", "term", "condition", "right",
                "obligation", "notice", "severability"
            ]
        }
        
        self.obligation_keywords = [
            "shall", "must", "required", "obligated", "responsible", "liable",
            "promise", "covenant", "undertake", "will", "may not", "cannot"
        ]
        
        self.contract_types = {
            "Employment Agreement": ["employment", "employee", "employer", "salary", "position"],
            "Vendor Contract": ["vendor", "supplier", "goods", "delivery", "purchase"],
            "Lease Agreement": ["lease", "lessor", "lessee", "rent", "property"],
            "Partnership Deed": ["partnership", "partner", "profit", "share", "joint"],
            "Service Contract": ["service", "provider", "client", "deliverable", "term"],
            "NDA": ["confidential", "non-disclosure", "proprietary", "secret", "disclosure"],
        }
    
    def classify_contract_type(self, text: str) -> str:
        """Classify the type of contract"""
        text_lower = text.lower()
        scores = {}
        
        for contract_type, keywords in self.contract_types.items():
            score = sum(text_lower.count(keyword) for keyword in keywords)
            scores[contract_type] = score
        
        return max(scores, key=scores.get) if max(scores.values()) > 0 else "General Contract"
    
    def extract_named_entities(self, text: str) -> Dict:
        """Extract Named Entities from contract"""
        entities = {
            "parties": self._extract_parties(text),
            "dates": self._extract_dates(text),
            "amounts": self._extract_amounts(text),
            "organizations": self._extract_organizations(text),
            "locations": self._extract_locations(text),
        }
        return entities
    
    def _extract_parties(self, text: str) -> List[str]:
        """Extract party names"""
        parties = []
        patterns = [
            r'(?:between\s+|among\s+)([A-Z][^,\n]+?)(?:\s+and\s+|,\s*)',
            r'(?:party|parties)[:\s]+([A-Z][^,\n\.]+)',
            r'"([A-Z][^"]+)"(?:\s+\((?:hereinafter|hereafter)\s+called)',
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, text, re.MULTILINE)
            parties.extend([m.strip() for m in matches if m.strip()])
        
        return list(set(parties))[:5]
    
    def _extract_dates(self, text: str) -> List[str]:
        """Extract dates from contract"""
        date_patterns = [
            r'\d{1,2}[-/]\d{1,2}[-/]\d{2,4}',
            r'\d{1,2}\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4}',
            r'(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+\d{4}',
        ]
        
        dates = []
        for pattern in date_patterns:
            dates.extend(re.findall(pattern, text, re.IGNORECASE))
        
        return list(set(dates))[:10]
    
    def _extract_amounts(self, text: str) -> List[Tuple[str, str]]:
        """Extract monetary amounts"""
        amount_pattern = r'(?:Rs\.?|INR|₹|USD|\$|€|GBP|£)\s*([0-9,]+(?:\.[0-9]{2})?)\s*(?:per\s+(\w+))?'
        amounts = re.findall(amount_pattern, text, re.IGNORECASE)
        return amounts[:10]
    
    def _extract_organizations(self, text: str) -> List[str]:
        """Extract organization names"""
        org_patterns = [
            r'\b(?:Ltd|Ltd\.|Limited|Inc|Inc\.|Inc\.|Corp|Corp\.|Corporation|LLC|LLP|Company|Co\.|Co)\b[^\n]*',
        ]
        
        orgs = []
        for pattern in org_patterns:
            matches = re.findall(pattern, text)
            orgs.extend(matches)
        
        return list(set(orgs))[:5]
    
    def _extract_locations(self, text: str) -> List[str]:
        """Extract location references"""
        location_pattern = r'\b(?:in|of|located\s+in|jurisdiction\s+of)\s+([A-Z][^,\n\.]+)(?:\,|\.)'
        locations = re.findall(location_pattern, text)
        return list(set(locations))[:5]
    
    def identify_obligations(self, text: str) -> List[str]:
        """Identify obligations and responsibilities"""
        obligations = []
        sentences = re.split(r'[.!?]\s+', text)
        
        for sentence in sentences:
            if any(keyword in sentence.lower() for keyword in self.obligation_keywords):
                obligations.append(sentence.strip())
        
        return obligations[:10]
    
    def identify_rights(self, text: str) -> List[str]:
        """Identify rights granted"""
        rights = []
        right_keywords = ["right to", "entitled to", "may", "can", "has the right", "permitted to"]
        sentences = re.split(r'[.!?]\s+', text)
        
        for sentence in sentences:
            if any(keyword in sentence.lower() for keyword in right_keywords):
                rights.append(sentence.strip())
        
        return rights[:10]
    
    def identify_prohibitions(self, text: str) -> List[str]:
        """Identify restrictions and prohibitions"""
        prohibitions = []
        prohibition_keywords = ["may not", "cannot", "shall not", "prohibited", "restricted", "forbidden", "not permitted"]
        sentences = re.split(r'[.!?]\s+', text)
        
        for sentence in sentences:
            if any(keyword in sentence.lower() for keyword in prohibition_keywords):
                prohibitions.append(sentence.strip())
        
        return prohibitions[:10]
    
    def detect_ambiguities(self, text: str) -> List[str]:
        """Detect potentially ambiguous clauses"""
        ambiguities = []
        ambiguous_patterns = [
            r'\b(?:may|might|should|could|appear|seem)\b.*\b(?:may|might|should|could)\b',
            r'\b(?:reasonable|appropriate|suitable|necessary)\b',
            r'\b(?:as\s+needed|as\s+required|from\s+time\s+to\s+time|as\s+deemed)\b',
            r'\b(?:including\s+but\s+not\s+limited\s+to)\b',
        ]
        
        for pattern in ambiguous_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            ambiguities.extend(matches)
        
        return list(set(ambiguities))[:5]
    
    def segment_clauses(self, text: str) -> List[Dict]:
        """Segment and identify clauses"""
        clauses = []
        
        # Split by clause markers
        clause_pattern = r'(?:^|\n)(?:\d+\.\s+|[A-Z][A-Z\s]+:)\s*(.+?)(?=\n\d+\.|[A-Z][A-Z\s]+:|$)'
        matches = re.finditer(clause_pattern, text, re.MULTILINE | re.IGNORECASE)
        
        for i, match in enumerate(matches, 1):
            clause_text = match.group(1).strip()
            if len(clause_text) > 10:  # Filter out very short segments
                clauses.append({
                    "id": i,
                    "title": clause_text[:50] + "..." if len(clause_text) > 50 else clause_text,
                    "content": clause_text,
                })
        
        if not clauses:
            # Fallback: split by paragraph
            paragraphs = text.split('\n\n')
            for i, para in enumerate(paragraphs, 1):
                if len(para.strip()) > 10:
                    clauses.append({
                        "id": i,
                        "title": para.strip()[:50] + "...",
                        "content": para.strip(),
                    })
        
        return clauses
    
    def find_risky_clauses(self, text: str) -> Dict:
        """Identify risky clauses and terms"""
        risky_clauses = {
            "high_risk": [],
            "medium_risk": [],
            "low_risk": [],
        }
        
        sentences = re.split(r'[.!?]\s+', text)
        
        for sentence in sentences:
            sentence_lower = sentence.lower()
            
            # Check risk levels
            if any(keyword in sentence_lower for keyword in self.risk_keywords["high_risk"]):
                risky_clauses["high_risk"].append(sentence.strip())
            elif any(keyword in sentence_lower for keyword in self.risk_keywords["medium_risk"]):
                risky_clauses["medium_risk"].append(sentence.strip())
            elif any(keyword in sentence_lower for keyword in self.risk_keywords["low_risk"]):
                risky_clauses["low_risk"].append(sentence.strip())
        
        # Limit results
        for risk_level in risky_clauses:
            risky_clauses[risk_level] = risky_clauses[risk_level][:3]
        
        return risky_clauses
    
    def analyze_full_contract(self, text: str) -> Dict:
        """Comprehensive contract analysis"""
        return {
            "contract_type": self.classify_contract_type(text),
            "entities": self.extract_named_entities(text),
            "clauses": self.segment_clauses(text),
            "obligations": self.identify_obligations(text),
            "rights": self.identify_rights(text),
            "prohibitions": self.identify_prohibitions(text),
            "ambiguities": self.detect_ambiguities(text),
            "risky_clauses": self.find_risky_clauses(text),
        }

"""Test script to demonstrate the Contract Analysis Bot capabilities"""

from utils.nlp_analyzer import ContractAnalyzer
from utils.risk_assessment import RiskAssessmentEngine
from utils.llm_integration import LLMIntegration
from utils.pdf_export import PDFReportGenerator
import json


# Sample contract text for testing
SAMPLE_CONTRACT = """
SERVICE AGREEMENT

This Service Agreement ("Agreement") is entered into on January 1, 2024, between:

SERVICE PROVIDER: TechCorp Solutions Ltd., a company registered in Delhi, India.
("Vendor")

CLIENT: BusinessLogic Private Ltd., a company registered in Mumbai, India.
("Client")

WHEREAS, the Vendor agrees to provide software development services to the Client;

NOW THEREFORE, the parties agree as follows:

1. SERVICES
1.1 The Vendor shall provide custom software development services as detailed in Appendix A.
1.2 Services include: requirements analysis, design, development, testing, and deployment.
1.3 The Vendor shall use industry best practices in delivering these services.

2. TERM AND TERMINATION
2.1 This Agreement shall commence on January 1, 2024, and continue for a period of 12 months.
2.2 Either party may terminate this Agreement with 30 days written notice.
2.3 Termination for cause requires written notice of breach and 15 days to cure.
2.4 Upon termination, the Client shall pay for all services rendered up to the termination date.

3. FEES AND PAYMENT
3.1 The monthly fee for services is Rs. 2,50,000 (Two Lakh Fifty Thousand Rupees only).
3.2 Invoices shall be issued monthly within 5 days of month-end.
3.3 Payment shall be due within 30 days of invoice date.
3.4 Late payment shall incur interest at 1.5% per month or the maximum legal rate, whichever is lower.
3.5 All fees are in Indian Rupees (INR) and are inclusive of GST.

4. LIABILITY AND INDEMNIFICATION
4.1 Each party's total liability under this Agreement shall not exceed the fees paid by Client in the immediately preceding 12 months.
4.2 This liability cap shall not apply to: (a) confidentiality breaches, or (b) gross negligence or willful misconduct.
4.3 Neither party shall be liable for indirect, incidental, consequential, or punitive damages.
4.4 The Vendor shall indemnify the Client from third-party claims arising from the Vendor's services, except where caused by Client's own actions.

5. CONFIDENTIALITY
5.1 Both parties acknowledge that they may receive confidential information from the other party.
5.2 Each party shall maintain the confidentiality of the other's proprietary information.
5.3 Confidentiality obligations shall survive termination of this Agreement for a period of 3 years.
5.4 Confidential information may be disclosed to employees and contractors with a need-to-know basis.
5.5 Each party's confidentiality obligations are identical and mutual.

6. INTELLECTUAL PROPERTY RIGHTS
6.1 The Vendor retains all intellectual property rights in its pre-existing materials and methodologies.
6.2 Work product created specifically for the Client under this Agreement shall be jointly owned.
6.3 Both parties have the right to use jointly-owned work product independently.
6.4 The Client shall not reverse-engineer or disassemble the software without written consent.

7. REPRESENTATIONS AND WARRANTIES
7.1 The Vendor warrants that it has the legal authority to enter into this Agreement.
7.2 The Vendor warrants that services will be performed in a professional and workmanlike manner.
7.3 The Vendor warrants that the software shall be free from malware and viruses.
7.4 If services do not meet these warranties, the Vendor shall re-perform at no additional charge within 30 days.

8. COMPLIANCE AND GOVERNANCE
8.1 This Agreement shall be governed by the laws of India, without regard to conflict of law principles.
8.2 The jurisdiction for any disputes shall be the courts of Delhi, India.
8.3 In case of disputes, both parties agree to attempt resolution through mutual discussion.
8.4 If disputes cannot be resolved within 30 days, either party may initiate arbitration.
8.5 Arbitration shall be conducted in accordance with the Arbitration and Conciliation Act, 1996.

9. FORCE MAJEURE
9.1 Neither party shall be liable for non-performance due to force majeure events.
9.2 Force majeure includes: acts of nature, war, terrorism, government actions, or pandemics.
9.3 The affected party must provide written notice within 5 days of the force majeure event.
9.4 If force majeure prevents performance for more than 60 days, either party may terminate.

10. AMENDMENT AND SEVERABILITY
10.1 No amendment to this Agreement is valid unless made in writing and signed by both parties.
10.2 If any provision of this Agreement is found invalid, it shall be severed but remaining provisions shall remain in effect.
10.3 The headings are for convenience only and do not affect the interpretation of this Agreement.

11. ENTIRE AGREEMENT
11.1 This Agreement, including all exhibits and appendices, constitutes the entire agreement between the parties.
11.2 This Agreement supersedes all prior negotiations, representations, and agreements.
"""


def test_contract_analyzer():
    """Test the ContractAnalyzer module"""
    print("\n" + "="*70)
    print("TESTING CONTRACT ANALYZER")
    print("="*70)
    
    analyzer = ContractAnalyzer()
    
    # Test 1: Contract Type Classification
    print("\n1. CONTRACT TYPE CLASSIFICATION")
    contract_type = analyzer.classify_contract_type(SAMPLE_CONTRACT)
    print(f"   Identified Type: {contract_type}")
    
    # Test 2: Named Entity Extraction
    print("\n2. NAMED ENTITY EXTRACTION")
    entities = analyzer.extract_named_entities(SAMPLE_CONTRACT)
    print(f"   Parties: {entities['parties']}")
    print(f"   Dates: {entities['dates'][:3]}")
    print(f"   Amounts: {entities['amounts'][:3]}")
    print(f"   Jurisdiction: {entities['locations']}")
    
    # Test 3: Clause Identification
    print("\n3. CLAUSE IDENTIFICATION")
    clauses = analyzer.segment_clauses(SAMPLE_CONTRACT)
    print(f"   Total Clauses Found: {len(clauses)}")
    for i, clause in enumerate(clauses[:3], 1):
        print(f"   Clause {i}: {clause['title'][:50]}...")
    
    # Test 4: Obligation Identification
    print("\n4. OBLIGATION IDENTIFICATION")
    obligations = analyzer.identify_obligations(SAMPLE_CONTRACT)
    print(f"   Total Obligations: {len(obligations)}")
    for i, obligation in enumerate(obligations[:2], 1):
        print(f"   {i}. {obligation[:60]}...")
    
    # Test 5: Risk Clause Detection
    print("\n5. RISKY CLAUSE DETECTION")
    risky = analyzer.find_risky_clauses(SAMPLE_CONTRACT)
    print(f"   High-Risk Clauses: {len(risky['high_risk'])}")
    print(f"   Medium-Risk Clauses: {len(risky['medium_risk'])}")
    print(f"   Low-Risk Clauses: {len(risky['low_risk'])}")
    
    # Test 6: Ambiguity Detection
    print("\n6. AMBIGUITY DETECTION")
    ambiguities = analyzer.detect_ambiguities(SAMPLE_CONTRACT)
    print(f"   Ambiguous Terms Found: {len(ambiguities)}")
    for amb in ambiguities[:3]:
        print(f"   • {amb}")


def test_risk_assessment():
    """Test the RiskAssessmentEngine module"""
    print("\n" + "="*70)
    print("TESTING RISK ASSESSMENT ENGINE")
    print("="*70)
    
    analyzer = ContractAnalyzer()
    risk_engine = RiskAssessmentEngine()
    
    clauses = analyzer.segment_clauses(SAMPLE_CONTRACT)
    clause_contents = [c['content'] for c in clauses]
    
    # Test 1: Clause Risk Scoring
    print("\n1. CLAUSE-LEVEL RISK SCORING")
    for i, clause in enumerate(clause_contents[:3], 1):
        score, severity = risk_engine.calculate_clause_risk_score(clause)
        print(f"   Clause {i}: Score={score:.2f}, Severity={severity}")
    
    # Test 2: Contract Risk Score
    print("\n2. CONTRACT-LEVEL RISK SCORE")
    risk_score = risk_engine.calculate_contract_risk_score(clause_contents)
    print(f"   Overall Score: {risk_score['overall_score']}/1.0")
    print(f"   Severity: {risk_score['severity']}")
    print(f"   High-Risk Clauses: {risk_score['high_risk_count']}")
    print(f"   Medium-Risk Clauses: {risk_score['medium_risk_count']}")
    
    # Test 3: Unfavorable Terms
    print("\n3. UNFAVORABLE TERMS DETECTION")
    unfavorable = risk_engine.identify_unfavorable_terms(SAMPLE_CONTRACT)
    print(f"   Terms Found: {len(unfavorable)}")
    for term in unfavorable[:3]:
        print(f"   • {term['term']}: {term['issue']}")
    
    # Test 4: Compliance Check
    print("\n4. COMPLIANCE CHECK")
    compliance = risk_engine.check_compliance(SAMPLE_CONTRACT)
    print(f"   Compliance Score: {compliance['compliance_score']:.0%}")
    print(f"   Issues Found: {len(compliance['issues'])}")
    for issue in compliance['issues'][:3]:
        print(f"   • {issue}")
    
    # Test 5: Alternative Suggestions
    print("\n5. ALTERNATIVE CLAUSE SUGGESTIONS")
    alternatives = risk_engine.suggest_alternatives(SAMPLE_CONTRACT, "medium")
    for i, alt in enumerate(alternatives[:3], 1):
        print(f"   {i}. {alt}")


def test_llm_integration():
    """Test the LLMIntegration module"""
    print("\n" + "="*70)
    print("TESTING LLM INTEGRATION")
    print("="*70)
    
    llm = LLMIntegration()
    
    # Test 1: Plain Language Explanation
    print("\n1. PLAIN LANGUAGE CLAUSE EXPLANATION")
    sample_clause = "The Vendor shall indemnify the Client from all third-party claims arising from the Vendor's services."
    explanation = llm.generate_plain_language_explanation(sample_clause)
    print(explanation[:200] + "...")
    
    # Test 2: Fairness Evaluation
    print("\n2. CONTRACT FAIRNESS EVALUATION")
    analyzer = ContractAnalyzer()
    clauses = analyzer.segment_clauses(SAMPLE_CONTRACT)
    clause_contents = [c['content'] for c in clauses]
    
    fairness = llm.evaluate_fairness(clause_contents)
    print(f"   Fairness Score: {fairness['fairness_score']}")
    print(f"   Assessment: {fairness['assessment']}")
    for issue in fairness['issues'][:2]:
        print(f"   • {issue}")


def test_export():
    """Test the PDFReportGenerator module"""
    print("\n" + "="*70)
    print("TESTING REPORT EXPORT")
    print("="*70)
    
    analyzer = ContractAnalyzer()
    risk_engine = RiskAssessmentEngine()
    pdf_gen = PDFReportGenerator()
    
    clauses = analyzer.segment_clauses(SAMPLE_CONTRACT)
    clause_contents = [c['content'] for c in clauses]
    
    # Prepare analysis data
    analysis_data = {
        "contract_type": analyzer.classify_contract_type(SAMPLE_CONTRACT),
        "entities": analyzer.extract_named_entities(SAMPLE_CONTRACT),
        "clauses": clauses,
        "obligations": analyzer.identify_obligations(SAMPLE_CONTRACT),
        "rights": analyzer.identify_rights(SAMPLE_CONTRACT),
        "risk_score": risk_engine.calculate_contract_risk_score(clause_contents),
        "unfavorable_terms": risk_engine.identify_unfavorable_terms(SAMPLE_CONTRACT),
        "compliance": risk_engine.check_compliance(SAMPLE_CONTRACT),
    }
    
    # Test 1: Text Report
    print("\n1. TEXT REPORT GENERATION")
    text_report = pdf_gen.generate_text_report(analysis_data)
    print(text_report[:300] + "...")
    
    # Test 2: JSON Report
    print("\n2. JSON REPORT GENERATION")
    json_report = pdf_gen.generate_json_report(analysis_data)
    print(f"   JSON Report Size: {len(json_report)} characters")
    
    # Test 3: HTML Report
    print("\n3. HTML REPORT GENERATION")
    html_report = pdf_gen.generate_html_report(analysis_data)
    print(f"   HTML Report Size: {len(html_report)} characters")


def run_all_tests():
    """Run all tests"""
    print("\n" + "="*70)
    print("CONTRACT ANALYSIS BOT - COMPREHENSIVE TEST SUITE")
    print("="*70)
    
    try:
        test_contract_analyzer()
        test_risk_assessment()
        test_llm_integration()
        test_export()
        
        print("\n" + "="*70)
        print("ALL TESTS COMPLETED SUCCESSFULLY ✓")
        print("="*70)
        print("\nThe Contract Analysis Bot is ready to use!")
        print("Run: streamlit run app.py")
        
    except Exception as e:
        print(f"\n❌ ERROR DURING TESTING: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    run_all_tests()

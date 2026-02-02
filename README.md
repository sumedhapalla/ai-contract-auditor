# Contract Analysis & Risk Assessment Bot

An AI-powered legal assistant designed specifically for Indian SMEs to understand complex contracts, identify legal risks, and receive actionable advice in plain business language.

## 🎯 Key Features

### Core Legal NLP Tasks
- **Contract Type Classification**: Automatically identifies contract type (Employment, Vendor, Lease, Partnership, Service, NDA)
- **Clause & Sub-Clause Extraction**: Segments contracts into individual clauses for detailed analysis
- **Named Entity Recognition**: Extracts parties, dates, financial amounts, locations, and organizations
- **Obligation vs. Right vs. Prohibition**: Identifies what parties must do, can do, or cannot do
- **Risk & Compliance Detection**: Flags potentially risky terms and checks compliance with Indian laws
- **Ambiguity Detection**: Identifies vague or ambiguous language that could cause disputes

### Risk Assessment Capabilities
- **Clause-level Risk Scoring**: Rates individual clauses as Low/Medium/High risk
- **Contract-level Composite Risk Score**: Overall contract risk assessment
- **Identification of High-Risk Clauses**:
  - Penalty Clauses
  - Indemnity Clauses
  - Unilateral Termination
  - Arbitration & Jurisdiction Terms
  - Auto-Renewal & Lock-in Periods
  - Non-compete & IP transfer clauses

### User-Facing Outputs
- Simplified contract summary in plain language
- Clause-by-clause plain-language explanation
- Highlights of unfavorable clauses
- Suggested renegotiation alternatives
- Standardized SME-friendly contract templates
- Export options (HTML, Text, JSON)

## 📋 Data Extraction Capabilities

### Input File Formats
- PDF (text-based)
- DOC/DOCX
- Plain Text (.txt)

### Data Dimensions Extracted
- Parties involved
- Financial amounts and payment terms
- Obligations & liabilities
- Deliverables & performance metrics
- Timeline/duration
- Termination conditions
- Jurisdiction & governing law
- Rights & ownership (especially IP)
- Confidentiality & NDAs

### Multilingual Support
- English contract parsing and analysis
- Output summaries in plain business English
- Hindi contract support (framework ready for integration)

## 🏗️ Project Structure

```
ai-contract-auditor/
├── app.py                    # Main Streamlit application
├── utils/
│   ├── __init__.py
│   ├── file_parser.py        # Extract text from various formats
│   ├── nlp_analyzer.py       # NLP pipeline for contract analysis
│   ├── risk_assessment.py    # Risk scoring and detection engine
│   ├── llm_integration.py    # LLM integration for explanations
│   ├── audit_logger.py       # JSON-based audit trails
│   └── pdf_export.py         # Report generation (HTML, Text, JSON)
├── templates/
│   └── contract_templates.json # SME-friendly templates
├── logs/
│   └── audit_log.json        # Audit trail records
└── README.md                 # This file
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- pip or conda

### Step 1: Install Dependencies
```bash
pip install streamlit pdfplumber python-docx
```

### Step 2: Run the Application
```bash
streamlit run app.py
```

The application will be accessible at `http://localhost:8501`

## 📖 How to Use

### 1. Upload a Contract
- Click on the file uploader in the main interface
- Select a PDF, DOCX, or TXT file containing your contract
- Click "Analyze" button

### 2. Review Analysis Results
The application provides six tabs:

#### 📋 Metadata
- Parties involved
- Key dates found
- Financial amounts
- Jurisdiction

#### ⚠️ Risk Analysis
- Risk distribution (High/Medium/Low)
- Specific risky clauses identified
- Risk scores

#### 📜 Clauses
- Full text of each clause
- Expandable sections for detailed review

#### 💡 Recommendations
- Unfavorable terms highlighted
- Suggested renegotiation points
- Alternative clause language

#### ✅ Compliance
- Indian law compliance check
- Compliance score
- Missing clause recommendations

#### 📥 Export
- Download as HTML (styled report)
- Download as Text (plain format)
- Download as JSON (structured data)

### 3. Review Templates
- Access SME-friendly contract templates
- Download templates for use
- Customize for your needs

### 4. Check Audit Logs
- View all analysis activities
- Track who analyzed what and when
- Maintain compliance records

## 🔍 Risk Scoring Methodology

### High-Risk Indicators (Score 0.7-1.0)
- Unlimited liability clauses
- Unilateral termination rights
- Indemnification obligations on you alone
- Perpetual terms
- Non-compete lasting >2 years
- IP transfer to other party

### Medium-Risk Indicators (Score 0.4-0.7)
- Auto-renewal clauses
- Arbitration requirements
- Non-compete clauses
- Broad confidentiality terms
- Amendment restrictions

### Low-Risk Indicators (Score 0.0-0.4)
- Standard agreements
- Mutual obligations
- Clear terms and conditions
- Fair liability caps
- Reasonable notice periods

## 📊 Compliance Checking

The tool checks for compliance with:
- Presence of force majeure clauses
- Governing law specification (preferably Indian)
- Dispute resolution mechanisms
- Confidentiality provisions
- Clear termination clauses
- Amendment procedures

### Indian-Specific Checks
- GST compliance mentions
- Currency specification (INR/Rs)
- Jurisdiction in Indian courts
- Indian legal requirements

## 💼 Contract Templates Included

1. **Service Agreement - SME Friendly**
   - Standard service delivery terms
   - Fair liability caps
   - Clear payment terms

2. **Employment Agreement - SME Template**
   - Standard HR terms
   - Leave entitlements
   - Non-compete provisions

3. **Vendor Agreement - SME Edition**
   - Supply terms
   - Quality standards
   - Payment schedules

4. **NDA - Non-Disclosure Agreement**
   - Confidentiality terms
   - Information protection
   - Permitted disclosures

## 🔒 Data Security & Confidentiality

- **Local Processing**: All contracts are processed locally on your machine
- **Audit Trails**: JSON-based audit logs track all activities
- **No Cloud Storage**: Contracts are not uploaded to external servers
- **Confidentiality**: All analysis is kept confidential on your system

## 📝 Audit & Compliance Logging

The tool maintains comprehensive audit logs including:
- File upload timestamps and details
- Analysis start and completion times
- Risk scores and findings
- Export activities
- Errors and troubleshooting

Access audit logs through the "Audit Logs" tab.

## 🤖 AI Model Integration

### Current Implementation
- Pattern-matching based analysis for immediate functionality
- Template-based legal reasoning

### Future Integration Options
- Claude 3 API for advanced legal reasoning
- GPT-4 API for complex contract analysis
- Custom fine-tuned models for Indian law compliance

### Using Claude API (Optional)
```python
from anthropic import Anthropic

client = Anthropic()
message = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Explain this clause in plain language..."}
    ]
)
```

## 📚 What Each Module Does

### file_parser.py
- Extracts text from PDF, DOCX, TXT files
- Preprocesses text (removes artifacts, normalizes whitespace)
- Segments content into clauses
- Extracts metadata (parties, dates, amounts, jurisdiction)

### nlp_analyzer.py
- Classifies contract type
- Performs Named Entity Recognition
- Identifies obligations, rights, prohibitions
- Detects ambiguous language
- Segments contracts into clauses
- Finds risky clause patterns

### risk_assessment.py
- Calculates risk scores for clauses
- Computes overall contract risk
- Identifies unfavorable terms
- Suggests alternative clauses
- Checks compliance with laws
- Generates risk matrices

### llm_integration.py
- Converts legal clauses to plain language
- Provides clause-specific explanations
- Suggests renegotiation points
- Evaluates contract fairness
- Generates executive summaries

### audit_logger.py
- Logs all file uploads
- Tracks analysis activities
- Records exports and exports
- Maintains error logs
- Generates audit reports

### pdf_export.py
- Generates HTML reports with styling
- Creates plain text reports
- Exports JSON structured data
- Formats data for easy reading

## 🐛 Troubleshooting

### Issue: "streamlit: command not found"
**Solution**: Activate the virtual environment first
```bash
.\.venv\Scripts\Activate.ps1
streamlit run app.py
```

### Issue: "ModuleNotFoundError: No module named 'pdfplumber'"
**Solution**: Install missing packages
```bash
pip install pdfplumber python-docx
```

### Issue: App won't analyze PDF
**Solution**: Ensure PDF is text-based (not scanned image). OCR may be needed for scanned documents.

## 📊 Example Output

When you analyze a contract, you'll get:

```
EXECUTIVE SUMMARY
Contract Type: Service Agreement
Risk Level: 🟡 MEDIUM (0.62/1.0)

RISK DISTRIBUTION
🔴 High Risk: 2 clauses
🟡 Medium Risk: 3 clauses
🟢 Low Risk: 5 clauses

KEY PARTIES
• ABC Corporation
• XYZ Services Ltd

RECOMMENDATIONS
1. Renegotiate unlimited liability clause
2. Add 30-day notice period for termination
3. Cap liability at 12 months of fees
4. Specify renewal opt-out mechanism
```

## 📞 Support & Documentation

- **Issue Tracking**: Report bugs and request features
- **Documentation**: Comprehensive guides in-app
- **Templates**: Pre-built contract templates for reference

## ⚖️ Legal Disclaimer

**IMPORTANT**: This tool is designed to assist with contract analysis and is powered by AI. 

The analysis should **NOT** be considered legal advice. This tool:
- Is not a substitute for professional legal consultation
- Should not be the sole basis for contract decisions
- Cannot account for all legal jurisdictions
- May not catch all contract issues

**Always consult with a qualified legal professional before signing any contract or making important business decisions.**

## 📄 License & Usage

This tool is provided as-is for educational and business purposes.

## 🎓 Technology Stack

- **UI Framework**: Streamlit
- **NLP Processing**: Regular expressions, pattern matching
- **PDF Processing**: pdfplumber
- **Document Processing**: python-docx
- **Data Storage**: JSON (audit logs)
- **Report Generation**: HTML, Text, JSON

## 🔄 Version History

### Version 1.0 (Current)
- Contract upload and text extraction
- NLP-based contract analysis
- Risk scoring and assessment
- Clause identification and explanation
- Audit logging
- Report generation
- SME-friendly templates

## 🚀 Future Enhancements

- [ ] Clause similarity matching to standard templates
- [ ] Multi-language support (Hindi)
- [ ] Direct Claude API integration
- [ ] Advanced OCR for scanned documents
- [ ] Contract comparison tool
- [ ] Bulk analysis capability
- [ ] Cloud storage integration (optional)
- [ ] Email report delivery
- [ ] Industry-specific templates
- [ ] Custom risk criteria

## 📧 Contact & Support

For questions, feedback, or support:
- Review the in-app Help section
- Check the Audit Logs for detailed activity
- Consult the templates for examples

---

**Contract Analysis & Risk Assessment Bot v1.0**
*AI-Powered Legal Assistant for Indian SMEs*

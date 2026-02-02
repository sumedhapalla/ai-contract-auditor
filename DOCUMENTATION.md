# 📚 Complete Documentation - Contract Analysis & Risk Assessment Bot

## 📖 Table of Contents
1. [Overview](#overview)
2. [Installation](#installation)
3. [Features](#features)
4. [Usage Guide](#usage-guide)
5. [Architecture](#architecture)
6. [API Reference](#api-reference)
7. [Configuration](#configuration)
8. [Troubleshooting](#troubleshooting)

---

## Overview

### What is This?
The Contract Analysis & Risk Assessment Bot is an AI-powered legal assistant specifically designed for Indian Small and Medium Enterprises (SMEs). It helps you:

- **Understand** complex contracts in plain business language
- **Identify** legal risks and unfavorable clauses
- **Receive** actionable recommendations for negotiations
- **Comply** with Indian law requirements
- **Make** informed decisions before signing

### Key Benefits
✅ **Time-Saving**: Analyze contracts in minutes instead of hours
✅ **Risk-Aware**: Identify high-risk clauses automatically
✅ **Affordable**: No expensive legal consultation for initial review
✅ **Confidential**: All processing done locally on your computer
✅ **Audit Trail**: Complete record of all analysis activities

### Who Should Use This?
- Business owners negotiating contracts
- Managers reviewing vendor/employment agreements
- Startups on limited budgets
- Anyone wanting to understand contract terms better

---

## Installation

### System Requirements
- Python 3.8 or higher
- 2GB RAM minimum
- 100MB disk space
- Windows, Mac, or Linux

### Step 1: Clone or Download
```bash
# Download the project files
git clone [repository-url] ai-contract-auditor
cd ai-contract-auditor
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Mac/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

**Requirements:**
- streamlit==1.28.1 (Web interface)
- pdfplumber==0.10.3 (PDF processing)
- python-docx==0.8.11 (DOCX processing)

### Step 4: Run Application
```bash
streamlit run app.py
```

The app will open at: `http://localhost:8501`

---

## Features

### 1. Contract Analysis
**What it does:**
- Extracts text from PDF, DOCX, and TXT files
- Identifies contract type (Employment, Service, Vendor, etc.)
- Segments contract into clauses
- Extracts key information (parties, dates, amounts)

**Input:** Contract document
**Output:** Structured contract data

### 2. Risk Assessment
**What it does:**
- Scores each clause on risk level (High/Medium/Low)
- Calculates overall contract risk score
- Identifies specific high-risk patterns
- Suggests safer alternatives

**Risk Categories:**
- 🔴 **High Risk** (0.7-1.0): Critical issues
- 🟡 **Medium Risk** (0.4-0.7): Important concerns
- 🟢 **Low Risk** (0.0-0.4): Standard terms

### 3. Natural Language Processing
**What it does:**
- Extracts Named Entities (parties, dates, locations)
- Identifies obligations and rights
- Detects prohibitions and restrictions
- Finds ambiguous language

**Extracted Entities:**
- Parties (company names, individuals)
- Dates (contract dates, deadlines)
- Financial amounts (fees, penalties)
- Organizations and locations
- Jurisdiction and governing law

### 4. Compliance Checking
**What it does:**
- Checks for required clauses
- Verifies Indian legal compliance
- Identifies missing provisions
- Provides compliance recommendations

**Checked Against:**
- Force majeure clauses
- Dispute resolution mechanisms
- Confidentiality provisions
- Termination conditions
- Amendment procedures
- Indian law requirements (GST, jurisdiction)

### 5. Plain Language Explanations
**What it does:**
- Converts legal jargon to simple business language
- Provides clause-by-clause explanations
- Highlights what each party must do
- Explains potential impacts

### 6. Report Generation
**Formats Available:**
- **HTML**: Styled, printable format
- **Text**: Plain text, universal compatibility
- **JSON**: Structured data for further processing

**Report Includes:**
- Executive summary
- Risk assessment
- Clause analysis
- Recommendations
- Compliance report
- Audit trail

### 7. Audit Logging
**What it tracks:**
- All file uploads
- Analysis activities
- Export actions
- Errors encountered
- Timestamps and details

**Access:** Via "Audit Logs" tab

### 8. Contract Templates
**Includes:**
- Service Agreement (SME-friendly)
- Employment Agreement
- Vendor Agreement
- NDA Template

**Use:** Reference for good contract structure

---

## Usage Guide

### Analyze a Contract

#### Step 1: Upload
1. Go to "Analyze Contract" tab
2. Click "Choose a file"
3. Select your contract file
4. File can be: PDF, DOCX, DOC, or TXT

#### Step 2: Click Analyze
1. Press "🔍 Analyze" button
2. Wait for processing (usually 5-30 seconds)
3. System will display results

#### Step 3: Review Results

**📋 Metadata Tab:**
- View parties involved
- See important dates
- Check financial amounts
- Verify jurisdiction

**⚠️ Risk Analysis Tab:**
- See risk distribution
- Review risky clauses
- Understand severity

**📜 Clauses Tab:**
- Read full clause text
- Click to expand sections
- Review each provision

**💡 Recommendations Tab:**
- Find unfavorable terms
- Get renegotiation suggestions
- Understand alternatives

**✅ Compliance Tab:**
- Check compliance score
- See identified issues
- Get recommendations

**📥 Export Tab:**
- Download as HTML, Text, or JSON
- Keep for records
- Share with lawyers

### Use Templates

1. Go to "Templates" tab
2. Click template to expand
3. Review content
4. Click "Download [Template Name]"
5. Customize for your use

### Review Audit Logs

1. Go to "Audit Logs" tab
2. View all activities
3. See timestamps
4. Track analysis history

---

## Architecture

### System Components

```
┌──────────────────────────────────────────────────┐
│         STREAMLIT WEB INTERFACE (app.py)         │
│  - File upload    - Display results              │
│  - Tab navigation - Export options               │
└────────────────────┬─────────────────────────────┘
                     │
        ┌────────────┼────────────┐
        │            │            │
┌───────▼──────┐ ┌──▼──────────┐ ┌──▼──────────────┐
│FILE PARSER   │ │NLP ANALYZER │ │RISK ASSESSMENT │
│file_parser.py│ │nlp_analyzer │ │risk_assessment │
├──────────────┤ ├─────────────┤ ├────────────────┤
│• Extract text│ │• Classify   │ │• Score clauses │
│• Parse PDF   │ │• Extract    │ │• Calc risk     │
│• Parse DOCX  │ │  entities   │ │• Find unfavor- │
│• Preprocess  │ │• Identify   │ │  able terms    │
│• Segment     │ │  obligations│ │• Check law     │
└───────┬──────┘ └──┬──────────┘ └────┬───────────┘
        │           │                  │
        └─────────┬─────────────────────┘
                  │
        ┌─────────▼──────────────┐
        │   LLM INTEGRATION      │
        │  llm_integration.py    │
        ├───────────────────────┤
        │• Plain language expl  │
        │• Fairness evaluation  │
        │• Summary generation   │
        │• Renegotiation hints  │
        └─────────┬─────────────┘
                  │
        ┌─────────▼────────────────┐
        │   REPORT GENERATION     │
        │   pdf_export.py         │
        ├────────────────────────┤
        │• HTML reports          │
        │• Text reports          │
        │• JSON export           │
        └─────────┬──────────────┘
                  │
        ┌─────────▼────────────────┐
        │   AUDIT LOGGING         │
        │   audit_logger.py       │
        ├────────────────────────┤
        │• Log activities        │
        │• Track events          │
        │• Generate reports      │
        └────────────────────────┘
```

### Data Flow

```
User Input (File) → Parser → Clean Text → Analyzer
                                          ↓
                                 Risk Engine ← Compliance Check
                                          ↓
                                   LLM Processing
                                          ↓
                                Report Generation
                                          ↓
                                   User Output + Audit Log
```

---

## API Reference

### file_parser.py

```python
from utils.file_parser import extract_text, segment_into_clauses

# Extract text from file
text = extract_text(uploaded_file)

# Segment into clauses
clauses = segment_into_clauses(text)
# Returns: List[str] - Individual clauses

# Extract metadata
metadata = extract_metadata(text)
# Returns: Dict with parties, dates, amounts, jurisdiction
```

### nlp_analyzer.py

```python
from utils.nlp_analyzer import ContractAnalyzer

analyzer = ContractAnalyzer()

# Classify contract type
contract_type = analyzer.classify_contract_type(text)
# Returns: str - "Service Agreement", "Employment", etc.

# Extract entities
entities = analyzer.extract_named_entities(text)
# Returns: Dict with parties, dates, amounts, organizations

# Identify clauses
clauses = analyzer.segment_clauses(text)
# Returns: List[Dict] - Clause ID, title, content

# Find obligations
obligations = analyzer.identify_obligations(text)
# Returns: List[str] - Sentences with obligations

# Detect ambiguities
ambiguities = analyzer.detect_ambiguities(text)
# Returns: List[str] - Ambiguous terms/phrases
```

### risk_assessment.py

```python
from utils.risk_assessment import RiskAssessmentEngine

risk_engine = RiskAssessmentEngine()

# Calculate clause risk
score, severity = risk_engine.calculate_clause_risk_score(clause)
# Returns: Tuple(float: 0-1, str: "high"/"medium"/"low")

# Calculate contract risk
risk_score = risk_engine.calculate_contract_risk_score(clauses)
# Returns: Dict with overall_score, severity, high/medium/low counts

# Identify unfavorable terms
unfavorable = risk_engine.identify_unfavorable_terms(text)
# Returns: List[Dict] - term, issue, excerpt

# Check compliance
compliance = risk_engine.check_compliance(text)
# Returns: Dict with compliance_score, issues, recommendations
```

### llm_integration.py

```python
from utils.llm_integration import LLMIntegration

llm = LLMIntegration()

# Generate explanation
explanation = llm.generate_plain_language_explanation(clause)
# Returns: str - Plain language explanation

# Evaluate fairness
fairness = llm.evaluate_fairness(clauses)
# Returns: Dict with fairness_score, assessment, issues

# Generate summary
summary = llm.generate_summary_report(analysis_data)
# Returns: str - Executive summary
```

### audit_logger.py

```python
from utils.audit_logger import AuditLogger

audit_log = AuditLogger()

# Log file upload
event_id = audit_log.log_file_upload(filename, file_type, file_size)
# Returns: str - Event ID for tracking

# Log analysis
audit_log.log_analysis_completed(parent_event_id, results)

# Get logs
logs = audit_log.get_logs(event_type="ANALYSIS_COMPLETED")
# Returns: List[Dict] - Log entries
```

### pdf_export.py

```python
from utils.pdf_export import PDFReportGenerator

pdf_gen = PDFReportGenerator()

# Generate HTML report
html = pdf_gen.generate_html_report(analysis_data)
# Returns: str - HTML formatted report

# Generate text report
text = pdf_gen.generate_text_report(analysis_data)
# Returns: str - Plain text report

# Generate JSON
json_str = pdf_gen.generate_json_report(analysis_data)
# Returns: str - JSON formatted data
```

---

## Configuration

### config.py

Key settings you can customize:

```python
# Risk thresholds
RISK_THRESHOLDS = {
    "high": 0.7,      # Change to 0.6 for stricter
    "medium": 0.4,    # Or 0.3
    "low": 0.0
}

# Maximum file size (50 MB)
MAX_FILE_SIZE = 50 * 1024 * 1024

# Minimum clause length for analysis
MIN_CLAUSE_LENGTH = 10

# Maximum clauses to analyze
MAX_CLAUSES = 50

# Required clauses for Indian compliance
INDIAN_LAW_REQUIRED_CLAUSES = [
    "Force Majeure",
    "Governing Law",
    "Dispute Resolution",
    # ... add more
]
```

### Customize Risk Keywords

In `utils/risk_assessment.py`:

```python
self.risk_factors = {
    "custom_risk": {
        "keywords": ["phrase1", "phrase2"],
        "base_score": 0.75,
        "severity": "high"
    }
}
```

---

## Troubleshooting

### Common Issues

#### Issue 1: "ModuleNotFoundError"
**Error:** `ModuleNotFoundError: No module named 'streamlit'`

**Solution:**
```bash
# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

#### Issue 2: "Command Not Found"
**Error:** `streamlit: command not found`

**Solution:**
```bash
# Activate environment first
.\.venv\Scripts\Activate.ps1

# Then run
streamlit run app.py
```

#### Issue 3: Port Already in Use
**Error:** `Address already in use`

**Solution:**
```bash
# Use different port
streamlit run app.py --server.port 8502
```

#### Issue 4: PDF Won't Upload
**Error:** File upload fails or no text extracted

**Cause:** Scanned PDF (image-based)

**Solution:** Convert PDF to text-based or use another format

#### Issue 5: Slow Analysis
**Cause:** Large file (>20 MB) or slow computer

**Solution:** 
- Use smaller contract files
- Close other applications
- Upgrade to better hardware

### Debug Mode

To enable verbose logging:

```python
# In utils/audit_logger.py
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Test the System

Run the test script:
```bash
python test_bot.py
```

This will verify all components are working.

---

## Best Practices

### ✅ Do's
- ✅ Upload clear, readable documents
- ✅ Review AI analysis carefully
- ✅ Consult lawyers for important decisions
- ✅ Export and keep reports
- ✅ Use templates as references
- ✅ Check audit logs for history

### ❌ Don'ts
- ❌ Don't trust AI analysis without legal review
- ❌ Don't upload sensitive info without care
- ❌ Don't sign contracts based on AI alone
- ❌ Don't ignore high-risk warnings
- ❌ Don't assume all red flags are blocking issues
- ❌ Don't skip legal consultation for big deals

---

## FAQ

**Q: Can I use this for any contract?**
A: Yes, though it's optimized for business contracts (employment, service, vendor, lease, partnership, NDA).

**Q: Is my data stored online?**
A: No, everything is processed locally on your computer.

**Q: Can I analyze multiple contracts?**
A: Yes, as many as you want.

**Q: What if I need actual legal advice?**
A: This tool is for understanding, not legal advice. Consult lawyers for important decisions.

**Q: Can I export reports?**
A: Yes, as HTML, Text, or JSON.

**Q: Is this accurate?**
A: It's a helpful tool but not perfect. AI analysis should always be reviewed by professionals.

**Q: Can I modify the tool?**
A: Yes, the code is yours to customize for your needs.

---

## Support

- 📖 Check README.md for general info
- 🚀 See QUICKSTART.md for quick help
- 🧪 Run test_bot.py to verify setup
- 📋 Review config.py to customize
- 💬 Check this documentation

---

## License & Terms

Use this tool responsibly and always consult qualified legal professionals for actual legal decisions.

**DISCLAIMER:** This tool is AI-powered and may contain errors. It is NOT a substitute for professional legal advice. Always consult with qualified legal professionals before signing contracts or making important business decisions.

---

**Version:** 1.0
**Last Updated:** February 2, 2026
**Status:** Production Ready ✅

# 🚀 Quick Start Guide - Contract Analysis Bot

## Installation (5 minutes)

### Option 1: Quick Setup
```bash
# 1. Navigate to project directory
cd ai-contract-auditor

# 2. Activate virtual environment
.\.venv\Scripts\Activate.ps1   # Windows PowerShell
# or
source .venv/bin/activate       # Mac/Linux

# 3. Install dependencies (if not already done)
pip install -r requirements.txt

# 4. Run the application
streamlit run app.py
```

### Option 2: Fresh Setup
```bash
# Create new virtual environment
python -m venv .venv

# Activate it
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run app.py
```

## Usage Steps

### Step 1: Access the Application
- Open your browser to `http://localhost:8501`
- You should see the Contract Analysis Bot interface

### Step 2: Upload Your Contract
1. Click "Choose a file" in the main upload area
2. Select your contract (PDF, DOCX, or TXT)
3. Click the "🔍 Analyze" button

### Step 3: Review the Analysis
The analysis provides 6 views:

| Tab | What You See |
|-----|-------------|
| 📋 Metadata | Parties, dates, amounts, jurisdiction |
| ⚠️ Risk Analysis | Risk scores, high-risk clauses |
| 📜 Clauses | Full clause text for review |
| 💡 Recommendations | Unfavorable terms, renegotiation points |
| ✅ Compliance | Legal compliance assessment |
| 📥 Export | Download reports (HTML, Text, JSON) |

### Step 4: Export Your Report
- Choose format: HTML (best for viewing), Text (plain), or JSON (data)
- Click download button
- File saves to your computer

## Quick Reference

### Risk Levels
- 🔴 **HIGH RISK (0.7-1.0)**: Critical - Needs attention
- 🟡 **MEDIUM RISK (0.4-0.7)**: Important - Review carefully
- 🟢 **LOW RISK (0.0-0.4)**: Standard - Acceptable

### What Gets Analyzed
✅ Contract type classification
✅ Parties and dates
✅ Financial terms
✅ Obligations and rights
✅ Risk indicators
✅ Compliance with Indian law
✅ Unfavorable clauses
✅ Suggested improvements

### File Size Limits
- Maximum: 50 MB
- Formats: PDF (text), DOCX, DOC, TXT
- Scanned PDFs: Not supported (OCR needed)

## Troubleshooting

### Problem: "Streamlit command not found"
**Fix:**
```bash
# Activate virtual environment first
.\.venv\Scripts\Activate.ps1
# Then run
streamlit run app.py
```

### Problem: "ModuleNotFoundError"
**Fix:**
```bash
pip install -r requirements.txt
```

### Problem: PDF won't upload
**Fix:**
- Ensure PDF is text-based, not scanned
- File must be less than 50 MB
- Try converting to DOCX and re-upload

### Problem: App won't start
**Fix:**
```bash
# Check Python version (need 3.8+)
python --version

# Reinstall dependencies
pip install --upgrade streamlit pdfplumber python-docx
```

## Tips for Best Results

1. **Upload Original Documents**: Use the actual contract file, not screenshots
2. **Clear Documents**: Ensure document is readable and not corrupted
3. **Review Carefully**: AI analysis is helpful but consult lawyers for important decisions
4. **Use Templates**: Review provided templates to understand good contract structure
5. **Export Reports**: Keep exported reports for your records and legal review

## What Happens When You Analyze

```
┌─────────────────────────────────────────────────┐
│ 1. FILE UPLOADED                                │
│    ↓                                            │
│ 2. TEXT EXTRACTION                              │
│    Extract text from PDF/DOCX/TXT               │
│    ↓                                            │
│ 3. PREPROCESSING                                │
│    Clean text, remove artifacts                 │
│    ↓                                            │
│ 4. CLAUSE EXTRACTION                            │
│    Segment into clauses                         │
│    ↓                                            │
│ 5. NLP ANALYSIS                                 │
│    Extract entities, identify patterns          │
│    ↓                                            │
│ 6. RISK ASSESSMENT                              │
│    Score each clause, identify risks            │
│    ↓                                            │
│ 7. COMPLIANCE CHECK                             │
│    Check against legal standards                │
│    ↓                                            │
│ 8. REPORT GENERATION                            │
│    Create human-readable report                 │
│    ↓                                            │
│ 9. EXPORT OPTIONS                               │
│    HTML, Text, or JSON format                   │
└─────────────────────────────────────────────────┘
```

## Understanding Risk Scores

### Why This Clause is HIGH RISK
- "The vendor has unlimited liability"
- "Non-compete lasting 10 years"
- "Automatic renewal without opt-out"

**Action**: Request renegotiation

### Why This Clause is MEDIUM RISK
- "Arbitration required"
- "Non-compete lasting 2 years"
- "No liability for indirect damages"

**Action**: Review carefully, consider changes

### Why This Clause is LOW RISK
- "Standard payment terms (30 days)"
- "Mutual confidentiality obligations"
- "Either party can terminate with 30-day notice"

**Action**: Generally acceptable

## Sample Analysis Output

```
📊 EXECUTIVE SUMMARY
Contract Type: Service Agreement
Risk Level: 🟡 MEDIUM (0.62/1.0)
Parties: ABC Corp, XYZ Services

⚠️ RISK DISTRIBUTION
🔴 High-Risk: 2 clauses (Indemnity, Auto-Renewal)
🟡 Medium-Risk: 3 clauses (Liability cap, Arbitration)
🟢 Low-Risk: 5 clauses (Standard terms)

💡 TOP RECOMMENDATIONS
1. Change unlimited indemnity to capped liability
2. Add 30-day notice before auto-renewal
3. Specify dispute resolution timeline

✅ COMPLIANCE CHECK
Score: 80%
Issues: Missing force majeure clause
Recommendation: Add force majeure provision
```

## Need Legal Advice?

This tool helps you understand contracts, but:
- ⚠️ It's NOT a substitute for a lawyer
- ⚠️ Always consult legal professionals for important contracts
- ⚠️ Review AI analysis carefully before making decisions

## Features Available

| Feature | Included |
|---------|----------|
| Contract Upload | ✅ |
| Text Extraction | ✅ |
| Risk Scoring | ✅ |
| Clause Analysis | ✅ |
| Entity Extraction | ✅ |
| Compliance Check | ✅ |
| Report Export | ✅ |
| Audit Logs | ✅ |
| Templates | ✅ |
| Plain Language Explanation | ✅ |
| Fairness Evaluation | ✅ |

## Getting Help

### In-App Help
- Click "Help" tab for documentation
- Review template contracts for examples
- Check Audit Logs for analysis history

### Common Questions

**Q: Is my contract stored anywhere?**
A: No, everything is processed locally on your computer.

**Q: Can I analyze multiple contracts?**
A: Yes, upload and analyze as many as you need.

**Q: What contract types are supported?**
A: Employment, Vendor, Lease, Partnership, Service agreements, and NDAs.

**Q: Can I export reports?**
A: Yes, as HTML, Text, or JSON formats.

**Q: Is this legal advice?**
A: No, always consult with qualified legal professionals.

## Next Steps

1. ✅ Run the app: `streamlit run app.py`
2. 📤 Upload a test contract
3. 📊 Review the analysis
4. 📥 Download the report
5. 🔄 Share feedback or insights

---

**Happy Contracting! 🎉**

For issues or questions, refer to the README.md for comprehensive documentation.

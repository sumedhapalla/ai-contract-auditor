"""PDF Export - Generate professional reports"""

from typing import Dict, List, Any
import json


class PDFReportGenerator:
    """Generate professional PDF reports"""
    
    def __init__(self):
        self.report_title = "Contract Analysis & Risk Assessment Report"
    
    def generate_html_report(self, analysis_data: Dict) -> str:
        """Generate HTML report (can be converted to PDF)"""
        
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Contract Analysis Report</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 20px;
            color: #333;
            background-color: #f5f5f5;
        }}
        .header {{
            background-color: #1f77b4;
            color: white;
            padding: 20px;
            border-radius: 5px;
            margin-bottom: 20px;
        }}
        .section {{
            background-color: white;
            padding: 15px;
            margin: 10px 0;
            border-left: 4px solid #1f77b4;
            border-radius: 3px;
        }}
        .high-risk {{
            background-color: #ffcccc;
            border-left: 4px solid #d32f2f;
        }}
        .medium-risk {{
            background-color: #ffe0b2;
            border-left: 4px solid #f57c00;
        }}
        .low-risk {{
            background-color: #c8e6c9;
            border-left: 4px solid #388e3c;
        }}
        .risk-score {{
            font-size: 24px;
            font-weight: bold;
            padding: 10px;
            background-color: #f0f0f0;
            border-radius: 5px;
            margin: 10px 0;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 10px 0;
        }}
        th {{
            background-color: #1f77b4;
            color: white;
            padding: 10px;
            text-align: left;
        }}
        td {{
            padding: 8px;
            border-bottom: 1px solid #ddd;
        }}
        tr:hover {{
            background-color: #f5f5f5;
        }}
        .recommendation {{
            background-color: #e3f2fd;
            padding: 10px;
            margin: 5px 0;
            border-left: 4px solid #2196f3;
            border-radius: 3px;
        }}
        .footer {{
            margin-top: 30px;
            padding-top: 20px;
            border-top: 2px solid #ddd;
            font-size: 12px;
            color: #666;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>{self.report_title}</h1>
        <p>Generated: {self._get_timestamp()}</p>
    </div>
    
    {self._generate_executive_summary(analysis_data)}
    {self._generate_metadata_section(analysis_data)}
    {self._generate_risk_assessment(analysis_data)}
    {self._generate_clauses_section(analysis_data)}
    {self._generate_recommendations_section(analysis_data)}
    {self._generate_footer()}
</body>
</html>
        """
        
        return html
    
    def _generate_executive_summary(self, data: Dict) -> str:
        """Generate executive summary section"""
        risk_score = data.get("risk_score", {}).get("overall_score", 0)
        severity = data.get("risk_score", {}).get("severity", "low")
        
        color_map = {"high": "#d32f2f", "medium": "#f57c00", "low": "#388e3c"}
        
        return f"""
    <div class="section">
        <h2>Executive Summary</h2>
        <p><strong>Contract Type:</strong> {data.get('contract_type', 'Unknown')}</p>
        <div class="risk-score" style="background-color: {color_map.get(severity, '#999')}; color: white;">
            Risk Level: {severity.upper()} ({risk_score}/1.0)
        </div>
        <p><strong>Key Finding:</strong> This contract contains {data.get('risk_score', {}).get('high_risk_count', 0)} high-risk clauses 
        and {data.get('risk_score', {}).get('medium_risk_count', 0)} medium-risk clauses that require attention.</p>
    </div>
        """
    
    def _generate_metadata_section(self, data: Dict) -> str:
        """Generate metadata section"""
        entities = data.get("entities", {})
        
        parties_html = self._list_to_html(entities.get("parties", []))
        dates_html = self._list_to_html(entities.get("dates", []))
        
        return f"""
    <div class="section">
        <h2>Contract Details</h2>
        <table>
            <tr>
                <th>Parties</th>
                <th>Important Dates</th>
                <th>Jurisdiction</th>
            </tr>
            <tr>
                <td>{parties_html}</td>
                <td>{dates_html}</td>
                <td>{entities.get('jurisdiction', 'Not specified')}</td>
            </tr>
        </table>
    </div>
        """
    
    def _generate_risk_assessment(self, data: Dict) -> str:
        """Generate risk assessment section"""
        risk_score = data.get("risk_score", {})
        
        html = """
    <div class="section">
        <h2>Risk Assessment Summary</h2>
        <table>
            <tr>
                <th>Risk Category</th>
                <th>Count</th>
            </tr>
        """
        
        html += f"""
            <tr class="high-risk">
                <td>High Risk</td>
                <td>{risk_score.get('high_risk_count', 0)}</td>
            </tr>
            <tr class="medium-risk">
                <td>Medium Risk</td>
                <td>{risk_score.get('medium_risk_count', 0)}</td>
            </tr>
            <tr class="low-risk">
                <td>Low Risk</td>
                <td>{risk_score.get('low_risk_count', 0)}</td>
            </tr>
        </table>
    </div>
        """
        
        return html
    
    def _generate_clauses_section(self, data: Dict) -> str:
        """Generate clauses analysis section"""
        clauses = data.get("clauses", [])[:5]
        
        html = """
    <div class="section">
        <h2>Key Clauses Analyzed</h2>
        """
        
        for i, clause in enumerate(clauses, 1):
            title = clause.get("title", f"Clause {i}")
            content = clause.get("content", "")[:150]
            
            html += f"""
        <div style="background-color: #f9f9f9; padding: 10px; margin: 10px 0; border-radius: 3px;">
            <h4>{title}...</h4>
            <p>{content}...</p>
        </div>
            """
        
        html += """
    </div>
        """
        
        return html
    
    def _generate_recommendations_section(self, data: Dict) -> str:
        """Generate recommendations section"""
        unfavorable = data.get("unfavorable_terms", [])
        alternatives = data.get("suggested_alternatives", [])
        
        html = """
    <div class="section">
        <h2>Recommendations</h2>
        """
        
        if unfavorable:
            html += "<h3>Unfavorable Terms Found:</h3>"
            for term in unfavorable[:5]:
                html += f"""
        <div class="recommendation">
            <strong>{term.get('term', 'Unknown')}:</strong> {term.get('issue', '')}
        </div>
                """
        
        if alternatives:
            html += "<h3>Suggested Renegotiation Points:</h3>"
            for alt in alternatives[:5]:
                html += f"""
        <div class="recommendation">
            {alt}
        </div>
                """
        
        html += """
    </div>
        """
        
        return html
    
    def _generate_footer(self) -> str:
        """Generate footer"""
        return """
    <div class="footer">
        <p><strong>Disclaimer:</strong> This report is generated by AI and should not be considered legal advice. 
        Please consult with a qualified legal professional for actual legal guidance.</p>
        <p><strong>Confidentiality Notice:</strong> This document contains confidential information and is intended 
        only for authorized use.</p>
    </div>
        """
    
    def _list_to_html(self, items: List[Any]) -> str:
        """Convert list to HTML"""
        if not items:
            return "Not specified"
        
        html = "<ul style='margin: 0; padding-left: 20px;'>"
        for item in items[:3]:
            html += f"<li>{item}</li>"
        html += "</ul>"
        
        return html
    
    def _get_timestamp(self) -> str:
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def generate_json_report(self, analysis_data: Dict) -> str:
        """Generate JSON report"""
        return json.dumps(analysis_data, indent=2, default=str)
    
    def generate_text_report(self, analysis_data: Dict) -> str:
        """Generate plain text report"""
        
        report = f"""
{'='*70}
CONTRACT ANALYSIS & RISK ASSESSMENT REPORT
{'='*70}

EXECUTIVE SUMMARY
{'-'*70}
Contract Type: {analysis_data.get('contract_type', 'Unknown')}
Risk Level: {analysis_data.get('risk_score', {}).get('severity', 'Unknown')}
Overall Risk Score: {analysis_data.get('risk_score', {}).get('overall_score', 0)}/1.0

HIGH-RISK CLAUSES: {analysis_data.get('risk_score', {}).get('high_risk_count', 0)}
MEDIUM-RISK CLAUSES: {analysis_data.get('risk_score', {}).get('medium_risk_count', 0)}
LOW-RISK CLAUSES: {analysis_data.get('risk_score', {}).get('low_risk_count', 0)}

CONTRACT DETAILS
{'-'*70}
Parties:
{self._items_to_text(analysis_data.get('entities', {}).get('parties', []))}

Important Dates:
{self._items_to_text(analysis_data.get('entities', {}).get('dates', []))}

Jurisdiction: {analysis_data.get('entities', {}).get('jurisdiction', 'Not specified')}

KEY FINDINGS
{'-'*70}
Total Clauses Analyzed: {len(analysis_data.get('clauses', []))}
Obligations Identified: {len(analysis_data.get('obligations', []))}
Rights Identified: {len(analysis_data.get('rights', []))}
Prohibitions Identified: {len(analysis_data.get('prohibitions', []))}

RECOMMENDATIONS
{'-'*70}
1. Review all high-risk clauses immediately
2. Consider requesting amendments for unfavorable terms
3. Consult with legal expert before signing
4. Compare with industry-standard templates

{'='*70}
Generated: {self._get_timestamp()}
Disclaimer: This report is AI-generated and not legal advice.
{'='*70}
        """
        
        return report
    
    def _items_to_text(self, items: List[Any]) -> str:
        """Convert items to text"""
        if not items:
            return "  • Not specified"
        
        return "\n".join(f"  • {item}" for item in items[:5])

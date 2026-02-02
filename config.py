"""Configuration settings for Contract Analysis Bot"""

# Application Settings
APP_NAME = "Contract Analysis & Risk Assessment Bot"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "AI-powered legal assistant for Indian SMEs"

# Risk Assessment Settings
RISK_THRESHOLDS = {
    "high": 0.7,
    "medium": 0.4,
    "low": 0.0,
}

# Supported File Types
SUPPORTED_FORMATS = ["pdf", "docx", "doc", "txt"]
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50 MB

# Audit Settings
AUDIT_LOG_DIR = "logs"
AUDIT_LOG_FILE = "audit_log.json"

# NLP Settings
MIN_CLAUSE_LENGTH = 10  # Minimum characters for a clause
MAX_CLAUSES = 50  # Maximum clauses to analyze

# Compliance Settings
INDIAN_LAW_REQUIRED_CLAUSES = [
    "Force Majeure",
    "Governing Law",
    "Dispute Resolution",
    "Confidentiality",
    "Termination Clause",
    "Amendment",
]

# Risk Keywords Configuration
CRITICAL_RISK_KEYWORDS = [
    "unlimited liability",
    "perpetual",
    "irrevocable",
    "sole discretion",
    "indemnify",
    "without limitation",
]

# Template Settings
TEMPLATES_DIR = "templates"
TEMPLATES_FILE = "contract_templates.json"

# Export Settings
EXPORT_FORMATS = ["html", "text", "json"]
EXPORT_DIR = "exports"

# Analysis Settings
ENABLE_AMBIGUITY_DETECTION = True
ENABLE_COMPLIANCE_CHECK = True
ENABLE_RISK_SCORING = True

# Logging Settings
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

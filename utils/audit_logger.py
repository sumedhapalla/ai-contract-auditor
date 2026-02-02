"""Audit Logger - Track all contract analysis activities"""

import json
import os
from datetime import datetime
from typing import Dict, Any, Optional


class AuditLogger:
    """Log all contract analysis activities for compliance and audit trails"""
    
    def __init__(self, log_dir: str = "logs"):
        self.log_dir = log_dir
        os.makedirs(log_dir, exist_ok=True)
        self.log_file = os.path.join(log_dir, "audit_log.json")
        self._initialize_log()
    
    def _initialize_log(self):
        """Initialize log file if it doesn't exist"""
        if not os.path.exists(self.log_file):
            with open(self.log_file, 'w') as f:
                json.dump({"logs": []}, f, indent=2)
    
    def log_file_upload(self, filename: str, file_type: str, file_size: int) -> str:
        """Log file upload activity"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "event_type": "FILE_UPLOAD",
            "filename": filename,
            "file_type": file_type,
            "file_size": file_size,
            "event_id": self._generate_event_id(),
        }
        
        self._write_log(log_entry)
        return log_entry["event_id"]
    
    def log_analysis_started(self, event_id: str, contract_type: str) -> None:
        """Log when analysis starts"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "event_type": "ANALYSIS_STARTED",
            "parent_event_id": event_id,
            "contract_type": contract_type,
            "event_id": self._generate_event_id(),
        }
        
        self._write_log(log_entry)
    
    def log_analysis_completed(self, parent_event_id: str, results: Dict[str, Any]) -> None:
        """Log completed analysis"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "event_type": "ANALYSIS_COMPLETED",
            "parent_event_id": parent_event_id,
            "risk_score": results.get("risk_score", {}),
            "contract_type": results.get("contract_type"),
            "clauses_analyzed": len(results.get("clauses", [])),
            "high_risk_items": results.get("risk_score", {}).get("high_risk_count", 0),
            "event_id": self._generate_event_id(),
        }
        
        self._write_log(log_entry)
    
    def log_export_action(self, parent_event_id: str, export_format: str, filename: str) -> None:
        """Log export action"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "event_type": "EXPORT",
            "parent_event_id": parent_event_id,
            "export_format": export_format,
            "filename": filename,
            "event_id": self._generate_event_id(),
        }
        
        self._write_log(log_entry)
    
    def log_error(self, event_type: str, error_message: str, details: Optional[Dict] = None) -> None:
        """Log error occurred"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "event_type": "ERROR",
            "error_source": event_type,
            "error_message": error_message,
            "details": details or {},
            "event_id": self._generate_event_id(),
        }
        
        self._write_log(log_entry)
    
    def log_comparison(self, doc1: str, doc2: str, similarity_score: float) -> None:
        """Log clause comparison activity"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "event_type": "CLAUSE_COMPARISON",
            "document1": doc1[:50],
            "document2": doc2[:50],
            "similarity_score": similarity_score,
            "event_id": self._generate_event_id(),
        }
        
        self._write_log(log_entry)
    
    def _write_log(self, log_entry: Dict) -> None:
        """Write log entry to file"""
        try:
            with open(self.log_file, 'r') as f:
                data = json.load(f)
            
            data["logs"].append(log_entry)
            
            with open(self.log_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error writing to audit log: {e}")
    
    def _generate_event_id(self) -> str:
        """Generate unique event ID"""
        import uuid
        return str(uuid.uuid4())[:12]
    
    def get_logs(self, event_type: Optional[str] = None, limit: int = 100) -> list:
        """Retrieve audit logs"""
        try:
            with open(self.log_file, 'r') as f:
                data = json.load(f)
            
            logs = data.get("logs", [])
            
            if event_type:
                logs = [log for log in logs if log.get("event_type") == event_type]
            
            return logs[-limit:]  # Return most recent
        except Exception as e:
            print(f"Error reading audit logs: {e}")
            return []
    
    def generate_audit_report(self) -> Dict:
        """Generate audit report"""
        logs = self.get_logs()
        
        if not logs:
            return {"total_events": 0, "summary": "No audit logs found"}
        
        event_counts = {}
        for log in logs:
            event_type = log.get("event_type", "UNKNOWN")
            event_counts[event_type] = event_counts.get(event_type, 0) + 1
        
        first_event = logs[0].get("timestamp", "Unknown")
        last_event = logs[-1].get("timestamp", "Unknown")
        
        return {
            "total_events": len(logs),
            "event_summary": event_counts,
            "first_event_time": first_event,
            "last_event_time": last_event,
            "audit_trail": self._get_recent_trail(logs, 10),
        }
    
    def _get_recent_trail(self, logs: list, count: int) -> list:
        """Get recent audit trail"""
        trail = []
        for log in logs[-count:]:
            trail.append({
                "timestamp": log.get("timestamp"),
                "event": log.get("event_type"),
                "details": self._summarize_log(log),
            })
        return trail
    
    def _summarize_log(self, log: Dict) -> str:
        """Summarize log entry"""
        event_type = log.get("event_type", "")
        
        if event_type == "FILE_UPLOAD":
            return f"Uploaded {log.get('filename')} ({log.get('file_size')} bytes)"
        elif event_type == "ANALYSIS_COMPLETED":
            return f"Analysis completed - Risk: {log.get('risk_score')}"
        elif event_type == "EXPORT":
            return f"Exported as {log.get('export_format')}"
        elif event_type == "ERROR":
            return f"Error: {log.get('error_message')}"
        else:
            return event_type

from datetime import datetime
from typing import Dict, Any

def log_audit_event(collection, event_type: str, request_id: int, data: Dict[str, Any], user: str = "system"):
    audit_entry = {
        "event_type": event_type,
        "request_id": request_id,
        "data": data,
        "user": user,
        "timestamp": datetime.utcnow()
    }
    collection.insert_one(audit_entry)


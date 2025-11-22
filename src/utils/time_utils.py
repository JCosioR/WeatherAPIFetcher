from datetime import datetime

def current_timestamp_iso():
    return datetime.now().isoformat()

def current_timestamp_filename():
    return datetime.now().strftime('%Y%m%d_%H%M%S')

from datetime import datetime

def parse_datetime(value):
    if isinstance(value, datetime):
        return value
    return datetime.fromisoformat(value)

def format_datetime(dt: datetime) -> str:
    return dt.strftime("%Y-%m-%d %H:%M")

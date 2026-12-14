from datetime import datetime


def datetime_now():
    """datetime (вбудована): поточна дата й час."""
    return datetime.now().strftime("%d.%m.%Y %H:%M:%S")

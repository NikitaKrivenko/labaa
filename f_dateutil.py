from dateutil.relativedelta import relativedelta
from dateutil.parser import parse


def dateutil_add_months(date_str, months=3):
    """python-dateutil: розбирає дату з рядка й додає місяці."""
    return parse(date_str) + relativedelta(months=months)

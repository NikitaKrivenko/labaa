from functools import wraps


def join_with_comma(func):
    """Об'єднує повернутий функцією список рядків у один рядок через ', '."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if isinstance(result, list):
            return ", ".join(str(item) for item in result)
        return result

    return wrapper

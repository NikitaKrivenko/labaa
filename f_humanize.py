import humanize


def humanize_size(num_bytes):
    """humanize: розмір файлу в читабельному вигляді."""
    return humanize.naturalsize(num_bytes)

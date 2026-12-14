import emoji


def emoji_convert(text):
    """emoji: замінює :коди: на емодзі."""
    return emoji.emojize(text, language="alias")

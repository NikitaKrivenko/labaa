from decorator import join_with_comma


@join_with_comma
def get_items():
    return ["apple", "banana", "cherry"]


@join_with_comma
def combine_words(first, second):
    return [first, second]


if __name__ == "__main__":
    print(get_items())
    print(combine_words("hello", "world"))
    

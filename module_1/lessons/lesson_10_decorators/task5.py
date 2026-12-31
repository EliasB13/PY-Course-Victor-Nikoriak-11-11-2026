# AI log: asked how type annotations work in python

# if we check length first create_slogan(12345) would raise TypeError: len(12345) is undefined. 
# By checking the type first we can reject incorrect argument type without an error

from functools import wraps


def arg_rules(type_: type, max_length: int, contains: list):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for position, value in enumerate(args, start=1):
                if not isinstance(value, type_):
                    print(f"Argument {position} must be of type {type_.__name__}.")
                    return False

                if len(value) > max_length:
                    print(f"Argument {position} must have at most {max_length} characters.")
                    return False

                for required in contains:
                    if required not in value:
                        print(f"Argument {position} must contain {required!r}.")
                        return False

            return func(*args, **kwargs)
        return wrapper
    return decorator


@arg_rules(type_=str, max_length=15, contains=["05", "@"])
def create_slogan(name: str) -> str:
    return f"{name} drinks pepsi in his brand new BMW!"


@arg_rules(type_=str, max_length=30, contains=[])
def is_palindrome(word):
    return word == word[::-1]


assert create_slogan("johndoe05@gmail.com") is False
assert create_slogan("S@SH05") == "S@SH05 drinks pepsi in his brand new BMW!"
assert create_slogan(12345) is False
assert create_slogan("SASH05") is False

assert is_palindrome("level") is True
assert is_palindrome("python") is False
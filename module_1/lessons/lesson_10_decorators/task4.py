# AI log: asked to explain parametrized decorators in details

from functools import wraps


def stop_words(words: list):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)

            for word in words:
                result = result.replace(word, "*")

            return result
        return wrapper
    return decorator


@stop_words(["pepsi", "BMW"])
def create_slogan(name: str) -> str:
    return f"{name} drinks pepsi in his brand new BMW!"

assert create_slogan("Steve") == "Steve drinks * in his brand new *!"
assert create_slogan("BMW") == "* drinks * in his brand new *!"
assert create_slogan("Pepsi") == "Pepsi drinks * in his brand new *!"

# prediction: create_slogan("BMW") returns "* drinks * in his brand new *!"
# prediction: create_slogan("Pepsi") returns "Pepsi drinks * in his brand new *!", since str.replace case-sensitive
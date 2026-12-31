# AI log: asked to explain functools.wraps

from functools import wraps


def logger_without_wraps(func):
    def wrapper(*args, **kwargs):
        arguments = []

        for value in args:
            arguments.append(f"{value!r}")

        for name, value in kwargs.items():
            arguments.append(f"{name}={value!r}")

        formatted_arguments = ", ".join(arguments)
        
        print(f"{func.__name__} called with {formatted_arguments}")

        return func(*args, **kwargs)

    return wrapper


def logger(func):
    wrapper = logger_without_wraps(func)
    return wraps(func)(wrapper)

@logger
def add(x, y):
    return x + y

@logger_without_wraps
def add_without_wraps(x, y):
    return x + y

@logger
def square_all(*args):
    return [arg ** 2 for arg in args]


@logger
def test_some2(a, b, c):
    return a


# prediction first line: add called with 4, 5
# prediction second line: 9 (printed by the outer print)
print(add(4, 5))

print(add_without_wraps.__name__)
print(add.__name__)

square_all(2, 3, 4)
test_some2(2, b="y", c="e")

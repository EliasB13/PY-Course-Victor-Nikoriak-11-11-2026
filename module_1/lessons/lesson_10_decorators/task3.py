# AI log: none

def _add(a, b):
    return a + b

def _subtract(a, b):
    return a - b

def _divide(a, b):
    return a / b

def _multiply(a, b):
    return a * b

def _power(a, b):
    return a ** b

def operation_mapper(operation):
    operations = {
        "+": _add,
        "-": _subtract,
        "/": _divide,
        "*": _multiply,
        "**": _power,
    }

    return operations[operation]


print(operation_mapper("+")(1, 2))  # prediction: 3
print(operation_mapper("/")(7, 2))  # prediction: 3.5
print(operation_mapper("**")(2, 10))  # prediction: 1024

# I don't think operation_mapper is a decorator, since it accepts a string, while decorators accept a func and return a func
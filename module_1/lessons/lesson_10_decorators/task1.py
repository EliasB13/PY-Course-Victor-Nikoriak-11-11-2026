# AI log: asked to explain the difference between reference to a function and a function object

def get_greeter():
    def greet(name):
        return f"Hello, {name}!"

    return greet


# prediction: since get_greeter() return another function, I expect inner function object to be printed (its text representation)
print(get_greeter())

# prediction: Hello, Olena!
print(get_greeter()("Olena"))
# AI log: none

def favorite_movie(name):
    return f'My favorite movie is named {name}'

movie = "Home alone"
print(favorite_movie(movie)) # will print 'My favorite movie is named Home alone'
favorite_movie("Dune") # returned result is not used, won't print anything

def print_favorite_movie(name):
    print(favorite_movie(name))

print_favorite_movie(movie) # will print 'My favorite movie is named Home alone'


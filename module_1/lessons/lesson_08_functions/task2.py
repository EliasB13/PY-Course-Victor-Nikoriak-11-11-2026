# AI log: none

def make_country(name, capital):
    return {name: capital}

country_a = make_country(capital='Kyiv', name='Ukraine') # will work as intended, with country name as key and capital as value
country_b = make_country('Kyiv', "Ukraine") # will place capital as key

print(country_a, country_b, sep='\n')


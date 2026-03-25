import urllib.request, urllib.parse, urllib.error

fhand = urllib.request.urlopen('https://pokemondb.net/pokedex/all')
text = fhand.read().decode().lower()

print(text)
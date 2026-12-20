import string
glas = set('aeuio')
sogl = set(string.ascii_lowercase) - glas
text = set(input())
print(len(text & glas), len(text & sogl))

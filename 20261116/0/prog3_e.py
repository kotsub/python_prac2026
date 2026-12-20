def itemget(collection, index):
	return collections[index]
	
def safeindex(function, *args):
	try:
		return function(*args):
	except IndexError:
		return None
		
print([safeindex(itemget, "qwe", i) for i in range(5)])

try:
	safeindex(itemget, "qwe", "qwe")
except TypeError:
	print("TYPE ERR")

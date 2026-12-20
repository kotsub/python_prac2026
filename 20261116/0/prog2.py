class A:
	def __init__(self, val):
		self.val = val
		
	def __add__(self, other):
		return self.__class__(self.val + other.val)
		

class B(A):
	pass
	
res = B(5) + B(9)
print(type(res), res.val)

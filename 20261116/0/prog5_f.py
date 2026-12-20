class A:
	pass
	
class B:
	pass
	
class C(A, B):
	pass
	
class D(B, A):
	pass
	

count = 0
for other in (A, B, D):
	for base in ((C, other), (other, C)):
		try:
			type("E", base, {})
		except TypeError:
			count += 1
			
print(count)

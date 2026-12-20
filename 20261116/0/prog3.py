def init(self, value):
	setattr(self, "Q-Q!", value)
	
	
def as_string(self):
	return str(getattr(self, "Q-Q!"))
	
A = type("A", (), {"Q-Q!": 0, "__init__": init, "__str__" : as_string})
B = type("B", (A,), {})

print(B(42))

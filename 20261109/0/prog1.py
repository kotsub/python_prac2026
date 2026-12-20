class Rectangle:
	rectcnt = 0
	last_num = 0
	def __init__(self, x1, y1, x2, y2):
		self.x1, self.y1, self.x2, self.y2 = x1, y1, x2, y2 
		self.__class__.rectcnt += 1
		self.__class__.last_num +=1
		k = self.__class__.last_num
		self._counted = True
		setattr(self, f"rect_{k}", k)
		
	def __str__(self):
		return f"({self.x1},{self.y1})({self.x1},{self.y2})({self.x2},{self.y2})({self.x2},{self.y1}), {self.rectcnt}"
		
	def __abs__(self):
		return abs((self.x1-self.x2)*(self.y1-self.y2))
		
	def __lt__(self, other):
		return abs(self) < abs(other)
		
	def __eq__(self, other):
		return abs(self) == abs(other)

	def __mul__(self, mul):
		x1,y1 = self.x1*mul, self.y1*mul
		x2,y2 = self.x2*mul, self.y2*mul
		return Rectangle(x1, x2, y1, y2)
		
	def __rmul__(self,  mul):
		return self.__mul__(mul)

	def __getitem__(self, index):
		return ((self.x1, self.y1), (self.x1, self.y2), (self.x2, self.y1)(self.x2, self.y2))[index]
	
	def __iter__(self):
		return iter(self[:])
	
	def __bool__(self):
		return bool(self.abs())
		
	def __del__(self):
		if getattr(self, "_counted", False):
			Rectangle.rectcnt -= 1
			print(Rectangle.rectcnt)
	

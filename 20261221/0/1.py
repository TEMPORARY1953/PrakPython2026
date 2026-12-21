class Square:
	__match_args__ = ('x', 'y', 'w')
	def __init__(self, x, y, w):
		self.x = x
		self.y = y
		self.w = w
	@property #возврат ширины
	def h(self):
		return self.w
	@h.setter #изменение ширины
	def h(self, value):
		self.w = value
	@property #возврат площади
	def s(self):
		return self.w * self.w
	@s.setter #игнор изменения площади
	def s(self, value):
		pass
	@property #кортеж с коордами центра
	def center(self):
		return (self.x + (self.w / 2), self.y + (self.w / 2))
	@center.setter #
	def center(self, value):
		if len(value) == 4:
			_, _, dx, dy = value
			self.x += dx
			self.y += dy
		else:
			new_cx, new_cy = value
			self.x = new_cx - self.w / 2
			self.y = new_cy - self.w / 2

s = Square(1, 2, 3)
print(s.h, s,w)

for x, y, w in (1, 2, 0), (1, 1, 7), (3, 4, 10), (5, 3, 6):
    Sq = Square(x, y, w)
    Sq.center += -1, -1
    match Sq:
        case Square(_, _, 0):
            print("Zero square")
        case Square(0, 0, _):
            print("Started from 0")
        case Square(s=100):
            print("10x10 square")
        case Square(center=c) if c[0] == round(c[0]) and c[1] == round(c[1]):
            print("Even-sized square")

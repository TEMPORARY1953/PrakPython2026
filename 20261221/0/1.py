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
	@center.setter #центр тот же, меняются x и y
	def center(self, value):
		if len(value) == 4:
			cx, cy, dx, dy = value
			self.x += dx
			self.y += dy
		else:
			new_cx, new_cy = value
			self.x = new_cx - self.w / 2
			self.y = new_cy - self.w / 2

import sys
exec(sys.stdin.read())

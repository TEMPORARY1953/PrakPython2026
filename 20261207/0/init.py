class Checked:
	a: int
	def __init__(self, val):
		ann = self.__class__.__annotations__.get('a')
		if ann is not None and not isinstance(val, ann):
			raise TypeError(f"a must be {ann.__name__}, got {type(val).__name__}")
		self.a = val

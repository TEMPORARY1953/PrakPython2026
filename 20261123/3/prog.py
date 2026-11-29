class Vowel:
	__slots__ = ("a", "e", "i", "o", "u", "y")
	def __init__(self, **kwargs):
		for name in kwargs:
			setattr(self, name, kwargs[name])
	def __str__(self):
		parts = []
		for name in "aeiouy":
			if hasattr(self, name):
				parts.append(name + ": " + str(getattr(self, name)))
		return ", ".join(parts)
	@property
	def answer(self):
		return 42
	@property
	def full(self):
		for name in "aeiouy":
			if not hasattr(self, name):
				return False
		return True
	@full.setter
	def full(self, value):
		pass

import sys
exec(sys.stdin.read())

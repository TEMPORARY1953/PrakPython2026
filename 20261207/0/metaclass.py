class sole(type):
	def __new__(mcs, name, parents, ns):
		if len(parents) > 1:
			raise TypeError("Cannot have more tan one parent")
		return super().__new__(mcs, name, parents, ns)

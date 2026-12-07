import inspect

class A:
	x: int
	name: str = "hello"
	def method(self, arg: int) -> str:
		return str(arg)

print(A.__annotations__)
print(inspect.get_annotations(A))
print(inspect.get_annotations(A.method))

import ast

value = eval(input())
match value:
	case (int() as first, *_):
		print(first)
	case (*_, str() as last):
		print(last)

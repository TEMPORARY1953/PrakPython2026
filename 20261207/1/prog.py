def wrap(edt_func):
	def edt_wrapper(self, *args, **kwargs):
		print(f"{edt_func.__name__}: {args}, {kwargs}")
		return edt_func(self, *args, **kwargs)
	return edt_wrapper

class dump(type):
	def __new__(edt_cls, name, bases, namespace):
		for edt_name in namespace:
			if callable(namespace[edt_name]):
				namespace[edt_name] = wrap(namespace[edt_name])
		return super().__new__(edt_cls, name, bases, namespace)

import sys
exec(sys.stdin.read())

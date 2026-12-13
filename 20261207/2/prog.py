import sys
import math

t = sys.stdin.read()
c = []
l = {}
for r in t.splitlines():
	p = r.split()
	if len(p) == 0:
		continue
	if p[0].endswith(":"):
		n = p[0][:-1]
		l[n] = len(c)
		p = p[1:]
	if len(p) == 0:
		continue
	o = p[0]
	a = p[1:]
	if o == "stop" and len(a) == 0:
		c.append((o, a))
	elif o == "store" and len(a) == 2:
		c.append((o, a))
	elif o in ("add", "sub", "div", "mul") and len(a) == 3:
		c.append((o, a))
	elif o in ("ifeq", "ifne", "ifgt", "ifge", "iflt", "ifle") and len(a) == 3:
		c.append((o, a))
	elif o == "out" and len(a) == 1:
		c.append((o, a))
b = False
for x in c:
	if x[0] in ("ifeq", "ifne", "ifgt", "ifge", "iflt", "ifle"):
		if x[1][2] not in l:
			b = True
if not b:
	v = {}
	i = 0
	while i < len(c):
		o, a = c[i]
		if o == "stop":
			break
		elif o == "store":
			try:
				x = float(a[0])
			except (ValueError, OverflowError):
				x = 0
			v[a[1]] = x
			i += 1
		elif o in ("add", "sub", "div", "mul"):
			x = v.get(a[0], 0)
			y = v.get(a[1], 0)
			try:
				if o == "add":
					z = x + y
				elif o == "sub":
					z = x - y
				elif o == "mul":
					z = x * y
				else:
					z = x / y
			except Exception:
				z = math.inf
			v[a[2]] = z
			i += 1
		elif o in ("ifeq", "ifne", "ifgt", "ifge", "iflt", "ifle"):
			x = v.get(a[0], 0)
			y = v.get(a[1], 0)
			z = False
			if o == "ifeq":
				z = x == y
			elif o == "ifne":
				z = x != y
			elif o == "ifgt":
				z = x > y
			elif o == "ifge":
				z = x >= y
			elif o == "iflt":
				z = x < y
			elif o == "ifle":
				z = x <= y
			if z:
				i = l[a[2]]
			else:
				i += 1
		elif o == "out":
			print(v.get(a[0], 0))
			i += 1

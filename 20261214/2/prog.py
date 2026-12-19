import asyncio
import random
import sys
async def merge(A1, A2, start, middle, finish, event_in1, event_in2, event_out):
	await event_in1.wait()
	await event_in2.wait()
	i = start
	j = middle
	for k in range(start, finish):
		if i < middle and (j >= finish or A1[i] <= A1[j]):
			A2[k] = A1[i]
			i += 1
		else:
			A2[k] = A1[j]
			j += 1
	event_out.set()
async def mtasks(A):
	a = A[:]
	b = [0] * len(A)
	n = len(A)
	e = []
	for i in range(n):
		x = asyncio.Event()
		x.set()
		e.append(x)
	t = []
	w = 1
	while w < n:
		f = []
		for i in range(0, n, 2 * w):
			x = e[i // w]
			if i + w < n:
				y = e[i // w + 1]
			else:
				y = x
			z = asyncio.Event()
			f.append(z)
			t.append(asyncio.create_task(merge(a, b, i, min(i + w, n), min(i + 2 * w, n), x, y, z)))
		a, b = b, a
		e = f
		w *= 2
	return t, a
exec(sys.stdin.read())

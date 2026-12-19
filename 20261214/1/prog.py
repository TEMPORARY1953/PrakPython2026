import asyncio
e = asyncio.Event()
async def writer(q, d):
	i = 0
	while not e.is_set():
		await asyncio.sleep(d)
		if e.is_set():
			break
		await q.put(f"{i}_{d:g}")
		i += 1
async def stacker(q, s):
	while not e.is_set():
		x = await q.get()
		if not e.is_set():
			s.append(x)
async def reader(s, n, d):
	i = 0
	while i < n:
		await asyncio.sleep(d)
		if s:
			print(s.pop())
			i += 1
	e.set()
async def main():
	a, b, c, n = input().split(",")
	a = float(a)
	b = float(b)
	c = float(c)
	n = int(n)
	q = asyncio.Queue()
	s = []
	x = asyncio.create_task(writer(q, a))
	y = asyncio.create_task(writer(q, b))
	z = asyncio.create_task(stacker(q, s))
	await reader(s, n, c)
	await q.put(None)
	await asyncio.gather(x, y, z)
asyncio.run(main())

import sys

data = sys.stdin.buffer.read()
if len(data) > 0:
	n = data[0]
	tail = data[1:]
	if n == 0:
		sys.stdout.buffer.write(data)
	else:
		parts = []
		l = len(tail)
		for i in range(n):
			left = round(i * l / n)
			right = round((i + 1) * l / n)
			parts.append(tail[left:right])
		parts.sort()
		sys.stdout.buffer.write(data[0:1])
		for i in range(len(parts)):
			sys.stdout.buffer.write(parts[i])

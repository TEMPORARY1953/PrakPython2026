w1, w2, w3 = input().split()
while True:
	try:
		s = input()
	except EOFError:
		break
	words = s.split()
	match words:
		case [first, *rest] if first == w1 and "yes" in rest:
			print("case 1")
		case [only] if only == w2:
			print("case 2")
		case [first, *middle, last] if first == w3 and last == w2:
			print("case 3")
		case _:
			print("no match")

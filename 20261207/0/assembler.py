cmd = input()
match cmd.split():
	case ["mov", r1, r2]:
		print(f"moving {r2} to {r1}")
	case [("push" | "pop") as c, *regs] if regs:
		print(f"{c}ing {' '.join(regs)}")
	case [c, r1]:
		print(f"making {c} with {r1}")
	case _:
		print("Parse error")

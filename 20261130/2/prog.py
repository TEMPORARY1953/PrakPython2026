import sys

s = sys.stdin.read()
s = s.encode("latin1", errors="replace")
s = s.decode("cp1251", errors="replace")
s = s.replace("\ufffd", "?")
sys.stdout.write(s)

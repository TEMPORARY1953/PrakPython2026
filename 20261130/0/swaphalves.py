import sys

with open(sys.argv[1], "rb") as f:
    data = f.read()

n = len(data) // 2

with open(sys.argv[1], "wb") as f:
    f.write(data[n:] + data[:n])

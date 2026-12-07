import random
import struct

with open("data.bin", "wb") as f:
    for i in range(10):
        a = random.random()
        b = bytes(random.sample(range(5), 3))
        c = random.randrange(10000)
        f.write(struct.pack("f3si", a, b, c))

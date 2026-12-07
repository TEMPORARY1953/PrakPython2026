import struct

n = struct.calcsize("f3si")
with open("data.bin", "rb") as f:
    with open("network.bin", "wb") as g:
        while data := f.read(n):
            a, b, c = struct.unpack("f3si", data)
            g.write(struct.pack("!f3si", a, b, c))

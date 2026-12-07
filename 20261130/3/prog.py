name = input().strip()
try:
	with open(name, "rb") as f:
		h = f.read(44)
except OSError:
	h = b""
if (len(h) < 44 or h[0:4] != b"RIFF" or h[8:12] != b"WAVE" or h[12:16] != b"fmt " or h[36:40] != b"data"):
	print("NO")
else:
	size = int.from_bytes(h[4:8], "little")
	typ = int.from_bytes(h[20:22], "little")
	channels = int.from_bytes(h[22:24], "little")
	rate = int.from_bytes(h[24:28], "little")
	bits = int.from_bytes(h[34:36], "little")
	data_size = int.from_bytes(h[40:44], "little")
	print(f"Size={size}, Type={typ}, Channels={channels}, Rate={rate}, "f"Bits={bits}, Data size={data_size}")

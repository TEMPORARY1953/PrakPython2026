import sys
import binascii
from pathlib import Path

data = Path(sys.argv[1]).read_bytes()
for i in range(0, len(data), 16):
    print(binascii.hexlify(data[i:i+16], " ").decode())

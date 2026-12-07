import sys
import binascii
from pathlib import Path
from io import BytesIO

if len(sys.argv) > 1:
    p = Path(sys.argv[1])
    if p.exists():
        f = p.open("rb")
    else:
        f = BytesIO(sys.argv[1].encode())
else:
    f = sys.stdin.buffer
while data := f.read(16):
    print(binascii.hexlify(data, " ").decode())
f.close()

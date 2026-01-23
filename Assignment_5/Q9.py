import struct

num = 1025

little_endian = struct.pack('<H', num)
big_endian = struct.pack('>H', num)

print(f"Little Endian: {little_endian}")
print(f"Big Endian: {big_endian}")

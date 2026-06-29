from pathlib import Path
import struct
import zlib

out = Path('assets/images/profile.png')
out.parent.mkdir(parents=True, exist_ok=True)

w, h = 480, 480
pixels = bytearray()
for y in range(h):
    pixels.append(0)
    for x in range(w):
        r = 25 + int((x / w) * 25)
        g = 30 + int((y / h) * 35)
        b = 55 + int(((x + y) / (w + h)) * 45)

        if 140 < x < 340 and 120 < y < 380:
            r = int(240 - (abs(x - 240) / 240) * 40)
            g = int(214 - (abs(y - 240) / 240) * 35)
            b = int(190 - (abs(x - 240) / 240) * 25)

        if 180 < x < 300 and 150 < y < 240:
            r = int(30 + (x - 180) * 0.5)
            g = int(15 + (y - 150) * 0.35)
            b = int(10 + (x - 180) * 0.3)

        if 155 < x < 325 and 250 < y < 330:
            r = int(80 + (x - 155) * 0.15)
            g = int(55 + (y - 250) * 0.25)
            b = int(45 + (x - 155) * 0.1)

        if 140 < x < 340 and 90 < y < 190 and abs(x - 240) < 100 and y < 150 + (abs(x - 240) * 0.5):
            r = int(32 + (x / w) * 18)
            g = int(22 + (y / h) * 10)
            b = int(10 + (x / w) * 8)

        pixels.extend((r, g, b))


def chunk(tag, data):
    return struct.pack('!I', len(data)) + tag + data + struct.pack('!I', zlib.crc32(tag + data) & 0xffffffff)

png = bytearray(b'\x89PNG\r\n\x1a\n')
png.extend(chunk(b'IHDR', struct.pack('!IIBBBBB', w, h, 8, 2, 0, 0, 0)))
png.extend(chunk(b'IDAT', zlib.compress(bytes(pixels), 9)))
png.extend(chunk(b'IEND', b''))
out.write_bytes(png)
print(out.resolve())

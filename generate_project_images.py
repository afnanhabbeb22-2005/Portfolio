from pathlib import Path
import struct
import zlib

def create_png(width, height, color_bg, gradient=None):
    """Create a simple PNG image with optional gradient"""
    pixels = bytearray()
    
    for y in range(height):
        pixels.append(0)  # Filter byte
        for x in range(width):
            if gradient:
                # Apply gradient effect
                r = int(color_bg[0] + (gradient[0][0] - color_bg[0]) * (y / height))
                g = int(color_bg[1] + (gradient[0][1] - color_bg[1]) * (y / height))
                b = int(color_bg[2] + (gradient[0][2] - color_bg[2]) * (y / height))
            else:
                r, g, b = color_bg
            pixels.extend((r, g, b))
    
    def chunk(tag, data):
        return struct.pack('!I', len(data)) + tag + data + struct.pack('!I', zlib.crc32(tag + data) & 0xffffffff)
    
    png = bytearray(b'\x89PNG\r\n\x1a\n')
    png.extend(chunk(b'IHDR', struct.pack('!IIBBBBB', width, height, 8, 2, 0, 0, 0)))
    png.extend(chunk(b'IDAT', zlib.compress(bytes(pixels), 9)))
    png.extend(chunk(b'IEND', b''))
    return png

# Define project colors and gradients
projects = {
    'electoral.jpg': {
        'bg': (20, 100, 200),      # Blue-ish
        'gradient': [(100, 150, 255), (20, 100, 200)]
    },
    'homeinventory.jpg': {
        'bg': (200, 100, 50),      # Orange-ish
        'gradient': [(255, 150, 100), (200, 100, 50)]
    },
    'aiventory.jpg': {
        'bg': (100, 200, 100),     # Green-ish
        'gradient': [(150, 255, 150), (100, 200, 100)]
    },
    'career.jpg': {
        'bg': (200, 50, 150),      # Purple-ish
        'gradient': [(255, 100, 200), (200, 50, 150)]
    }
}

img_dir = Path('assets/images')
img_dir.mkdir(parents=True, exist_ok=True)

for filename, colors in projects.items():
    png_data = create_png(800, 250, colors['bg'], colors['gradient'])
    (img_dir / filename).write_bytes(png_data)
    print(f"Created {img_dir / filename}")

print("All project images created successfully!")

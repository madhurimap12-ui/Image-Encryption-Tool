from PIL import Image

def encrypt_image(input_path, output_path, key):
    # Convert to RGBA to handle images with transparency safely
    img = Image.open(input_path).convert("RGBA")
    pixels = img.load()
    width, height = img.size

    for x in range(width):
        for y in range(height):
            r, g, b, a = pixels[x, y]
            # XOR only RGB channels, keep alpha unchanged
            pixels[x, y] = (r ^ key, g ^ key, b ^ key, a)

    img.save(output_path)

def decrypt_image(input_path, output_path, key):
    # XOR again with the same key restores original
    encrypt_image(input_path, output_path, key)

# Example usage
encrypt_image("input.png", "encrypted.png", 123)
decrypt_image("encrypted.png", "decrypted.png", 123)

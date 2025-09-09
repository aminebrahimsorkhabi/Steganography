from PIL import Image

def encrypt(text, key=3):
    return ''.join([chr((ord(c) + key) % 256) for c in text])

def decrypt(text, key=3):
    return ''.join([chr((ord(c) - key) % 256) for c in text])

def coder(message, image_path):
    img = Image.open(image_path).convert("RGB")
    pixels = img.load()
    width, height = img.size

    message = encrypt(message)
    length = len(message)
    data = [length] + [ord(c) for c in message]

    idx = 0
    for i in range(width):
        for j in range(height):
            if idx < len(data):
                r, g, b = pixels[i, j]
                pixels[i, j] = (data[idx], g, b)
                idx += 1

    img.save("pics/encoded.png", format="PNG")
    return "pics/encoded.png"

def decoder(image_path):
    img = Image.open(image_path).convert("RGB")
    pixels = img.load()
    width, height = img.size

    data = []
    for i in range(width):
        for j in range(height):
            r, g, b = pixels[i, j]
            data.append(r)

    length = data[0]
    message = ''.join([chr(c) for c in data[1:length+1]])
    return decrypt(message)
    
message = "jadi is very cool."
image_path = "pics/amin.jpg"
image_path = coder(message, image_path)
print(decoder(image_path))


from PIL import Image

def coder(ramz, adrs):
    fixed = Image.open(adrs).convert("RGB")  # Ensure RGB mode
    k = 0

    for i in range(0, fixed.size[0], 10):
        for j in range(0, fixed.size[1], 10):
            if k < len(ramz):
                r, g, b = fixed.getpixel((i, j))
                r = ord(ramz[k])
                fixed.putpixel((i, j), (r, g, b))
                k += 1

    adrs = 'pics/fixed.png'  # Save as PNG instead of JPG
    fixed.save(adrs, format='PNG')

    return adrs
    
def decoder(adrs):
    
    fixed = Image.open(adrs)
    msg2 = []

    for i in range(0, fixed.size[0], 10):
        for j in range(0, fixed.size[1], 10):
            r, g, b = fixed.getpixel((i, j))
            msg2.append(chr(r))
            if chr(r) == '$':
                break;
        break;
    
    msg = ''.join(map(str, msg2))
    return msg
    

ramz = "jadi is cool.$"
sadrs  = "pics/amin.jpg"

radrs = coder(ramz, sadrs)
msg = decoder(radrs)
print(msg)

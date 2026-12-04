import base64

K1 = ""  # Lay tu pho am thanh Spectrogram
PAYLOAD = ""  # Lay tai dia diem trong anh khoi phuc

if not K1:
    print("[ERROR] Thieu khoa K1.")
elif not PAYLOAD:
    data = open("drop.enc", "rb").read()
    key = K1.encode()
    with open("drop_scene.jpg", "wb") as f:
        f.write(bytes(data[i] ^ key[i % len(key)] for i in range(len(data))))
    print("[OK] Da khoi phuc anh drop_scene.jpg!")
else:
    raw = base64.b64decode(PAYLOAD)
    print("URL:", "".join(chr(raw[i] ^ ord(K1[i % len(K1)])) for i in range(len(raw))))

# ===== SPX-16 Cipher =====

SBOX = [(i * 7) % 256 for i in range(256)]
INV_SBOX = [SBOX.index(i) for i in range(256)]

PERM = [0, 5, 10, 15, 4, 9, 14, 3, 8, 13, 2, 7, 12, 1, 6, 11]
INV_PERM = [PERM.index(i) for i in range(16)]


def Anahtar_Uret(parola):
    key = [ord(c) for c in parola]
    return (key * (8 // len(key) + 1))[:8]


def xor_block(block, key):
    return [(block[i] ^ key[i % 8]) for i in range(16)]


def sifrele(duz_metin, anahtar):
    block = [ord(c) for c in duz_metin.ljust(16)]
    for _ in range(4):
        block = xor_block(block, anahtar)
        block = [SBOX[b] for b in block]
        block = [block[PERM[i]] for i in range(16)]
    return block


def desifrele(sifreli, anahtar):
    block = sifreli[:]
    for _ in range(4):
        block = [block[INV_PERM[i]] for i in range(16)]
        block = [INV_SBOX[b] for b in block]
        block = xor_block(block, anahtar)
    return ''.join(chr(b) for b in block).strip()

# ===== TEST KODU (ÇIKTI BURADA) =====

anahtar = Anahtar_Uret("abc123")
duz_metin = "MERHABA"

sifreli = sifrele(duz_metin, anahtar)
cozulmus = desifrele(sifreli, anahtar)

print("Düz Metin   :", duz_metin)
print("Şifreli Metin:", sifreli)
print("Çözülmüş Metin:", cozulmus)

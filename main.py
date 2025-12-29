# XORShift-8 Block Cipher
# Blok boyutu: 8 byte (64 bit)
# Anahtar boyutu: 8 byte (64 bit)

def Anahtar_Uret(parola):
    if len(parola) != 8:
        raise ValueError("Anahtar 8 karakter olmalıdır.")
    return [ord(c) for c in parola]

def string_to_bytes(text):
    if len(text) != 8:
        raise ValueError("Metin 8 karakter olmalıdır.")
    return [ord(c) for c in text]

def bytes_to_string(byte_list):
    return ''.join(chr(b) for b in byte_list)

def reverse_bytes(data):
    return data[::-1]

def left_circular_shift(data):
    return data[1:] + [data[0]]

def right_circular_shift(data):
    return [data[-1]] + data[:-1]

def xor_bytes(data, key):
    return [d ^ k for d, k in zip(data, key)]

def Sifrele(duz_metin, anahtar):
    P = string_to_bytes(duz_metin)
    K = Anahtar_Uret(anahtar)

    A = xor_bytes(P, K)             # 1. Tur XOR
    B = reverse_bytes(A)            # Ters çevirme
    C = left_circular_shift(B)      # 1 bayt sola kaydırma
    S = xor_bytes(C, K)             # 2. Tur XOR

    return S

def Desifrele(sifreli_metin, anahtar):
    K = Anahtar_Uret(anahtar)

    C = xor_bytes(sifreli_metin, K) # 2. Tur XOR (ters)
    B = right_circular_shift(C)     # Sağa kaydırma
    A = reverse_bytes(B)            # Ters çevirme
    P = xor_bytes(A, K)             # 1. Tur XOR (ters)

    return bytes_to_string(P)

# ==========================
# TEST 1 - BASİT DOĞRULAMA
# ==========================
print("TEST 1 - BASİT DOĞRULAMA")

duz_metin = "MERHABAA"
anahtar = "KODLARIM"

sifreli = Sifrele(duz_metin, anahtar)
cozulmus = Desifrele(sifreli, anahtar)

print("Düz Metin      :", duz_metin)
print("Anahtar        :", anahtar)
print("Şifreli Metin  :", sifreli)
print("Çözülen Metin  :", cozulmus)

if duz_metin == cozulmus:
    print("SONUÇ: Test 1 BAŞARILI ✅\n")
else:
    print("SONUÇ: Test 1 BAŞARISIZ ❌\n")

# ==========================
# TEST 2 - ANAHTAR HASSASİYETİ (ÇIĞ ETKİSİ)
# ==========================
print("TEST 2 - ANAHTAR HASSASİYETİ (ÇIĞ ETKİSİ)")

# Anahtarın tek bir bitini değiştirmek için 1 karakteri değiştiriyoruz
degisik_anahtar = "KODLARIN" # Son harf M -> N (tek bit farkı)

yanlis_cozum = Desifrele(sifreli, degisik_anahtar)

print("Orijinal Anahtar      :", anahtar)
print("Değiştirilmiş Anahtar :", degisik_anahtar)
print("Yanlış Anahtarla Çözüm:", yanlis_cozum)

if duz_metin != yanlis_cozum:
    print("SONUÇ: Test 2 BAŞARILI (Çığ etkisi gözlemlendi) ✅")
else:
    print("SONUÇ: Test 2 BAŞARISIZ ❌")

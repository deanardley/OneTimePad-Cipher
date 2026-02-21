CHARSET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*()-_=+[]{};:,.<>?/ "
N = len(CHARSET)

def generate_key(text):
    key = ""

    seed = 0
    for ch in text:
        seed = (seed + CHARSET.index(ch)) % N

    s1 = seed + 11
    s2 = seed * 3 + 7
    prev = 0 

    for i in range(len(text)):
 
        s1 = (s1 * 31 + s2 + i) % N
        s2 = (s2 * 17 + s1 + i * i) % N

        index = (s1 ^ s2 ^ prev) % N
        prev = index

        key += CHARSET[index]

    return key

def stringEncryption(text, key):
    cipherText = ""

    for i in range(len(text)):
        p_index = CHARSET.index(text[i])
        k_index = CHARSET.index(key[i])

        c_index = (p_index + k_index) % N
        cipherText += CHARSET[c_index]

    return cipherText

def stringDecryption(cipherText, key):
    plainText = ""

    for i in range(len(cipherText)):
        c_index = CHARSET.index(cipherText[i])
        k_index = CHARSET.index(key[i])

        p_index = (c_index - k_index) % N
        plainText += CHARSET[p_index]

    return plainText

plainText = input("Enter Plain Text: ")

if any(ch not in CHARSET for ch in plainText):
    print("Error: Unsupported characters detected.")
else:
    key = generate_key(plainText)
    encryptedText = stringEncryption(plainText, key)
    decryptedText = stringDecryption(encryptedText, key)

    print("\nGenerated Key  :", key)
    print("Cipher Text   :", encryptedText)
    print("Decrypted Text:", decryptedText)
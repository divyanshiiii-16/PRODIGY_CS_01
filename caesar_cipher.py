
# Caesar Cipher Implementation in Python
def caesar_cipher(text, shift, mode='encrypt'):
    if mode == 'decrypt':
        shift = -shift
    out = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            out.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            out.append(ch)
    return ''.join(out)

if __name__ == "__main__":
    msg = input("Enter your message: ")
    shift = int(input("Enter shift value (e.g., 3): "))
    enc = caesar_cipher(msg, shift, 'encrypt')
    print("\n🔒 Encrypted:", enc)
    dec = caesar_cipher(enc, shift, 'decrypt')
    print("🔓 Decrypted:", dec)

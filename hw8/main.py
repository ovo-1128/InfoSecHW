import math


def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def modinv(a, m):
    m0, x0, x1 = m, 0, 1
    if m == 1:
        return 0
    while a > 1:
        q = a // m
        m, a = a % m, m
        x0, x1 = x1 - q * x0, x0
    if x1 < 0:
        x1 += m0
    return x1


def encrypt(plaintext, n, e):
    return pow(plaintext, e, n)


def decrypt(ciphertext, n, d):
    return pow(ciphertext, d, n)


def find_prime_factors(n):
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return i, n // i
    raise ValueError("No prime factors found")


def main():
    n = int(input("Enter n: "))
    e = int(input("Enter e: "))

    try:
        p, q = find_prime_factors(n)
    except ValueError as ve:
        print(ve)
        return

    print(f"Prime factors found: p={p}, q={q}")

    # 計算 φ(n)
    phi_n = (p - 1) * (q - 1)

    # 檢查 e 和 φ(n) 是否互質
    if gcd(e, phi_n) != 1:
        print("e and φ(n) are not coprime. Please enter valid values.")
        return

    # 計算私鑰 d
    d = modinv(e, phi_n)
    print(f"The smallest private key d is: {d}")

    while True:
        choice = input("Do you want to encrypt or decrypt a message? (e/d): ").lower()
        if choice == 'e':
            plaintext = int(input("Enter the plaintext: "))
            ciphertext = encrypt(plaintext, n, e)
            print(f"Ciphertext: {ciphertext}")
        elif choice == 'd':
            ciphertext = int(input("Enter the ciphertext: "))
            plaintext = decrypt(ciphertext, n, d)
            print(f"Plaintext: {plaintext}")
        else:
            print("Invalid choice. Please enter 'e' to encrypt or 'd' to decrypt.")

        another = input("Do you want to process another message? (yes/no): ").lower()
        if another != 'yes':
            break


if __name__ == "__main__":
    main()

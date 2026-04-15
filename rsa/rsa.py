import random
import math

# modular exponentiation
def modexp(base, exp, mod):
    result = 1
    base = base % mod

    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod

        exp = exp // 2
        base = (base * base) % mod

    return result


# check prime
def isprime(n):

    if n < 2:
        return False

    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False

    return True


# generate prime
def genPrime():

    while True:

        num = random.randint(100, 300)

        if isprime(num):
            return num


# modular inverse
def modinv(e, phi):

    def extgcd(a, b):

        if a == 0:
            return b, 0, 1

        gcd, x1, y1 = extgcd(b % a, a)

        x = y1 - (b // a) * x1
        y = x1

        return gcd, x, y

    gcd, x, y = extgcd(e, phi)

    if gcd != 1:
        return None

    return x % phi


# generate RSA keys
def genKeys():

    p = genPrime()
    q = genPrime()

    while p == q:
        q = genPrime()

    n = p * q
    phi = (p - 1) * (q - 1)

    e = 3

    while math.gcd(e, phi) != 1:
        e += 2

    d = modinv(e, phi)

    return p, q, n, phi, e, d


# encryption with steps
def encrypt(msg, e, n):

    cipher = []
    steps = []

    for char in msg:

        m = ord(char)

        c = modexp(m, e, n)

        cipher.append(c)

        step = f"{m}^{e} mod {n} = {c}"

        steps.append(step)

    return cipher, steps


# decryption with steps
def decrypt(cipher, d, n):

    plain = ""
    steps = []

    for c in cipher:

        m = modexp(c, d, n)

        plain += chr(m)

        step = f"{c}^{d} mod {n} = {m}"

        steps.append(step)

    return plain, steps
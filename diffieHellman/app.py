from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# ---------- PRIME GENERATION ----------
def generate_prime(n=10):
    def is_prime(num):
        if num < 2:
            return False
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                return False
        return True

    while True:
        prime = random.randint(2**(n-1), 2**n - 1)
        if is_prime(prime):
            return prime


# ---------- PRIMITIVE ROOT ----------
def generate_primitive_root(p):

    def gcd(a, b):
        while b:
            a, b = b, a % b
        return a

    def is_primitive_root(g, p):
        if gcd(g, p) != 1:
            return False

        phi = p - 1
        factors = set()

        for i in range(2, int(phi**0.5) + 1):
            if phi % i == 0:
                factors.add(i)
                factors.add(phi // i)

        for factor in factors:
            if pow(g, phi // factor, p) == 1:
                return False

        return True

    for g in range(2, p):
        if is_primitive_root(g, p):
            return g

    return 2


# ---------- DIFFIE HELLMAN WITH STEPS ----------
def diffie_hellman_key_exchange(p, g, private_key_a, private_key_b):

    steps = ""

    # Step 1: Public Keys
    public_key_a = pow(g, private_key_a, p)
    public_key_b = pow(g, private_key_b, p)

    steps += "Step 1: Public Key Generation\n"
    steps += f"A = g^a mod p = {g}^{private_key_a} mod {p} = {public_key_a}\n"
    steps += f"B = g^b mod p = {g}^{private_key_b} mod {p} = {public_key_b}\n\n"

    # Step 2: Shared Secret
    shared_secret_a = pow(public_key_b, private_key_a, p)
    shared_secret_b = pow(public_key_a, private_key_b, p)

    steps += "Step 2: Shared Secret Computation\n"
    steps += f"Alice computes: S = B^a mod p = {public_key_b}^{private_key_a} mod {p} = {shared_secret_a}\n"
    steps += f"Bob computes:   S = A^b mod p = {public_key_a}^{private_key_b} mod {p} = {shared_secret_b}\n\n"

    # Step 3: Verification
    steps += "Step 3: Verification\n"
    if shared_secret_a == shared_secret_b:
        steps += "Shared Secret MATCHES \n"
    else:
        steps += "Shared Secret DOES NOT MATCH ❌\n"

    return {
        'public_key_a': public_key_a,
        'public_key_b': public_key_b,
        'shared_secret_a': shared_secret_a,
        'shared_secret_b': shared_secret_b,
        'keys_match': shared_secret_a == shared_secret_b,
        'steps': steps
    }


# ---------- ROUTES ----------
@app.route('/')
def index():
    return render_template('index.html')


# 🔹 Manual Input (Form)
@app.route('/calculate', methods=['POST'])
def calculate():

    p = int(request.form.get('p'))
    g = int(request.form.get('g'))
    a = int(request.form.get('a'))
    b = int(request.form.get('b'))

    result = diffie_hellman_key_exchange(p, g, a, b)

    return render_template('index.html', result=result, p=p, g=g, a=a, b=b)


# 🔹 API: Generate Keys
@app.route('/generate_keys', methods=['POST'])
def generate_keys():

    data = request.json or {}

    p = int(data.get('prime', generate_prime()))
    g = int(data.get('generator', generate_primitive_root(p)))
    private_key_a = int(data.get('private_key_a', random.randint(1, p-1)))
    private_key_b = int(data.get('private_key_b', random.randint(1, p-1)))

    result = diffie_hellman_key_exchange(p, g, private_key_a, private_key_b)

    return jsonify({
        'prime': p,
        'generator': g,
        'private_key_a': private_key_a,
        'private_key_b': private_key_b,
        **result
    })


# 🔹 API: Random p & g
@app.route('/generate_random', methods=['POST'])
def generate_random():

    p = generate_prime()
    g = generate_primitive_root(p)

    return jsonify({
        'prime': p,
        'generator': g
    })


if __name__ == '__main__':
    app.run(debug=True)
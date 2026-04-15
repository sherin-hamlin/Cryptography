from flask import Flask, render_template, request

app = Flask(__name__)

# ================= PLAYFAIR =================
def generate_matrix(key):
    key = key.upper().replace("J", "I")
    matrix = []

    for ch in key:
        if ch.isalpha() and ch not in matrix:
            matrix.append(ch)

    for ch in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if ch not in matrix:
            matrix.append(ch)

    return [matrix[i:i+5] for i in range(0, 25, 5)]

def find_pos(matrix, ch):
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == ch:
                return i, j

def playfair(text, key, mode):
    matrix = generate_matrix(key)
    text = text.upper().replace("J", "I").replace(" ", "")

    if len(text) % 2 != 0:
        text += "X"

    pairs = [text[i:i+2] for i in range(0, len(text), 2)]
    steps = []
    result = ""

    for p in pairs:
        a, b = p
        r1, c1 = find_pos(matrix, a)
        r2, c2 = find_pos(matrix, b)

        if r1 == r2:
            shift = 1 if mode == "encrypt" else -1
            x = matrix[r1][(c1 + shift) % 5]
            y = matrix[r2][(c2 + shift) % 5]
        elif c1 == c2:
            shift = 1 if mode == "encrypt" else -1
            x = matrix[(r1 + shift) % 5][c1]
            y = matrix[(r2 + shift) % 5][c2]
        else:
            x = matrix[r1][c2]
            y = matrix[r2][c1]

        steps.append(f"{a}{b} → {x}{y}")
        result += x + y

    return result, steps

# ================= VIGENERE =================
def vigenere(text, key, mode):
    text = text.upper()
    key = key.upper()
    steps = []
    result = ""
    j = 0

    for ch in text:
        if ch.isalpha():
            k = key[j % len(key)]
            if mode == "encrypt":
                r = chr((ord(ch)-65 + ord(k)-65) % 26 + 65)
            else:
                r = chr((ord(ch)-65 - (ord(k)-65)) % 26 + 65)

            steps.append(f"{ch} → {r}")
            result += r
            j += 1

    return result, steps

# ================= AFFINE =================
def affine(text, a, b, mode):
    text = text.upper()
    steps = []
    result = ""

    if mode == "decrypt":
        a_inv = pow(a, -1, 26)

    for ch in text:
        if ch.isalpha():
            if mode == "encrypt":
                r = chr(((a*(ord(ch)-65) + b) % 26) + 65)
            else:
                r = chr(((a_inv*((ord(ch)-65)-b)) % 26) + 65)

            steps.append(f"{ch} → {r}")
            result += r

    return result, steps

# ================= ROUTE =================
@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    steps = []

    if request.method == "POST":
        cipher = request.form["cipher"]
        mode = request.form["mode"]
        text = request.form["text"]
        key = request.form.get("key", "")
        a = request.form.get("a", type=int)
        b = request.form.get("b", type=int)

        if cipher == "playfair":
            result, steps = playfair(text, key, mode)

        elif cipher == "vigenere":
            result, steps = vigenere(text, key, mode)

        elif cipher == "affine":
            result, steps = affine(text, a, b, mode)

    return render_template("index.html", result=result, steps=steps)

if __name__ == "__main__":
    app.run(debug=True)
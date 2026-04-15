from flask import Flask, render_template, request
import math
import struct

app = Flask(__name__)


def left_rotate(x, c):
    return ((x << c) | (x >> (32 - c))) & 0xFFFFFFFF


def md5(message):

    steps = []

    A = 0x67452301
    B = 0xEFCDAB89
    C = 0x98BADCFE
    D = 0x10325476

    steps.append(f"Initial A={hex(A)} B={hex(B)} C={hex(C)} D={hex(D)}")

    msg = bytearray(message, 'utf-8')
    original_len = (8 * len(msg)) & 0xffffffffffffffff

    msg.append(0x80)

    while (len(msg) * 8) % 512 != 448:
        msg.append(0)

    msg += struct.pack('<Q', original_len)

    K = []
    for i in range(64):
        value = abs(math.sin(i + 1))
        value = value * (2**32)
        value = int(value)
        value = value & 0xFFFFFFFF
        K.append(value)

    s = [
        7,12,17,22,7,12,17,22,7,12,17,22,7,12,17,22,
        5,9,14,20,5,9,14,20,5,9,14,20,5,9,14,20,
        4,11,16,23,4,11,16,23,4,11,16,23,4,11,16,23,
        6,10,15,21,6,10,15,21,6,10,15,21,6,10,15,21
    ]

    for i in range(0, len(msg), 64):

        a, b, c, d = A, B, C, D
        block = msg[i:i+64]
        M = list(struct.unpack('<16I', block))

        for j in range(64):

            if j < 16:
                F = (b & c) | (~b & d)
                g = j
                r = "Round 1"

            elif j < 32:
                F = (d & b) | (~d & c)
                g = (5*j + 1) % 16
                r = "Round 2"

            elif j < 48:
                F = b ^ c ^ d
                g = (3*j + 5) % 16
                r = "Round 3"

            else:
                F = c ^ (b | ~d)
                g = (7*j) % 16
                r = "Round 4"

            F = (F + a + K[j] + M[g]) & 0xFFFFFFFF

            a = d
            d = c
            c = b
            b = (b + left_rotate(F, s[j])) & 0xFFFFFFFF

            steps.append(
                f"Step {j+1} ({r}) → A={hex(a)} B={hex(b)} C={hex(c)} D={hex(d)}"
            )

        A = (A + a) & 0xFFFFFFFF
        B = (B + b) & 0xFFFFFFFF
        C = (C + c) & 0xFFFFFFFF
        D = (D + d) & 0xFFFFFFFF

    result = struct.pack('<4I', A, B, C, D)
    hash_value = ''.join(format(x, '02x') for x in result)

    return hash_value, steps


@app.route("/", methods=["GET", "POST"])
def index():

    hash_value = None
    steps = []

    if request.method == "POST":
        text = request.form["message"]
        hash_value, steps = md5(text)

    return render_template("index.html", hash=hash_value, steps=steps)


if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, render_template, request
from rsa import *

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        msg = request.form["message"]

        p, q, n, phi, e, d = genKeys()

        cipher, enc_steps = encrypt(msg, e, n)

        decrypted, dec_steps = decrypt(cipher, d, n)

        result = {
            "p": p,
            "q": q,
            "n": n,
            "phi": phi,
            "e": e,
            "d": d,
            "cipher": cipher,
            "enc_steps": enc_steps,
            "dec_steps": dec_steps,
            "decrypted": decrypted
        }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
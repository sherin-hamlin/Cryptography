from flask import Flask, render_template, request
import math

app = Flask(__name__)

# ---------- Primitive Root ----------
def primitive_root_steps(p):
    steps = []

    if p < 2:
        return [], ["Invalid number"]

    phi = p - 1
    steps.append(f"φ({p}) = {phi}\n")

    primitive_roots = []

    for g in range(2, p):
        steps.append(f"Check g = {g}")
        values = []

        for power in range(1, phi + 1):
            value = pow(g, power, p)
            steps.append(f"{g}^{power} mod {p} = {value}")
            values.append(value)

        if len(set(values)) == phi:
            steps.append("→ All numbers covered → Primitive root\n")
            primitive_roots.append(g)
        else:
            steps.append("→ Repeat found → Not primitive\n")

    return primitive_roots, steps


# ---------- Euler Totient ----------
def euler_steps(n):
    steps = []
    original = n
    result = n

    steps.append(f"n = {n}\n")
    steps.append("Prime factorization:")

    p = 2
    factors = []

    while p * p <= n:
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
        p += 1

    if n > 1:
        factors.append(n)

    steps.append(f"{original} = " + " × ".join(map(str, factors)))

    steps.append("\nFormula:")
    steps.append("φ(n) = n(1 − 1/p)\n")

    for f in set(factors):
        steps.append(f"φ = {result}(1 − 1/{f})")
        result = result * (f - 1) // f
        steps.append(f"   = {result}")

    return result, steps


# ---------- Fermat Factorization ----------
def fermat_steps(n):
    steps = []

    if n % 2 == 0:
        return (2, n // 2), ["Even number → direct factorization"]

    steps.append(f"n = {n}\n")

    a = math.ceil(math.sqrt(n))
    steps.append(f"a = ceil(√{n}) = {a}\n")

    while True:
        b2 = a * a - n
        steps.append(f"a = {a}")
        steps.append(f"b² = {a}² − {n} = {b2}")

        if int(math.sqrt(b2))**2 == b2:
            b = int(math.sqrt(b2))
            steps.append(f"b = √{b2} = {b}\n")
            break
        else:
            steps.append("Not perfect square → increase a\n")
            a += 1

    steps.append(f"n = (a − b)(a + b)")
    steps.append(f"  = ({a} − {b})({a} + {b})")
    steps.append(f"  = {a-b} × {a+b}\n")

    return (a - b, a + b), steps


# ---------- Flask ----------
@app.route("/", methods=["GET", "POST"])
def index():
    primitive = None
    primitive_steps = []

    factors = None
    fermat_steps_list = []

    euler = None
    euler_steps_list = []

    if request.method == "POST":
        number = int(request.form["number"])
        operation = request.form["operation"]

        if operation == "primitive":
            primitive, primitive_steps = primitive_root_steps(number)

        elif operation == "fermat":
            factors, fermat_steps_list = fermat_steps(number)

        elif operation == "euler":
            euler, euler_steps_list = euler_steps(number)

    return render_template("index.html",
                           primitive=primitive,
                           primitive_steps=primitive_steps,
                           factors=factors,
                           fermat_steps=fermat_steps_list,
                           euler=euler,
                           euler_steps=euler_steps_list)


if __name__ == "__main__":
    app.run(debug=True)

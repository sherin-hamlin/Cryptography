from flask import Flask, render_template, request
from des_full import des_encrypt, des_decrypt
from aes_full import aes_encrypt, aes_decrypt

app = Flask(__name__)

@app.route("/",methods=["GET","POST"])
def home():
    result=""
    steps=""
    if request.method=="POST":
        algo=request.form["algorithm"]
        text=request.form["text"]
        key=request.form["key"]
        action=request.form["action"]

        if algo=="DES":
            if action=="Encrypt":
                result,steps=des_encrypt(text,key)
            else:
                result,steps=des_decrypt(text,key)

        elif algo=="AES":
            if action=="Encrypt":
                result,steps=aes_encrypt(text,key)
            else:
                result,steps=aes_decrypt(text,key)

    return render_template("index.html",result=result,steps=steps)

if __name__=="__main__":
    app.run(debug=True)
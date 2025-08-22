from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

posts = []  # Store posts in memory

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        username = request.form.get("username")
        message = request.form.get("message")
        posts.append({"username": username, "message": message})
        return redirect(url_for("index"))
    return render_template("index.html", posts=posts)

if __name__ == "__main__":
    app.run(debug=True, port=5001)


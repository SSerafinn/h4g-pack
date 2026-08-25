from flask import Flask, request, render_template_string
import sqlite3
app = Flask(__name__)
FLAG = "H4G{sql_1nj3ct10n_1s_st1ll_number_1}"

def db():
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE officials (username TEXT, password TEXT)")
    con.execute("INSERT INTO officials VALUES ('mayor','S3cur3P4ss!2026')")
    con.execute("INSERT INTO officials VALUES ('clerk','clerkpass99')")
    return con

PAGE = """<!doctype html><html><head><title>Council Login</title></head>
<body style="font-family:sans-serif;max-width:420px;margin:60px auto">
<h2>Luntiang Lungsod Council — Official Login</h2>
<form method="post">
  <p>Username:<br><input name="username" style="width:100%"></p>
  <p>Password:<br><input name="password" type="password" style="width:100%"></p>
  <button type="submit">Log in</button>
</form>
<p style="color:#a00">{{ msg }}</p>
</body></html>"""

@app.route("/", methods=["GET","POST"])
def login():
    msg = ""
    if request.method == "POST":
        u = request.form.get("username",""); p = request.form.get("password","")
        # VULNERABLE ON PURPOSE: string-built query
        q = "SELECT * FROM officials WHERE username = '%s' AND password = '%s'" % (u, p)
        try:
            row = db().execute(q).fetchone()
        except Exception as e:
            row = None; msg = "Query error: " + str(e)
        if row:
            return "<h3>Access granted, official.</h3><p>Council key: %s</p>" % FLAG
        elif not msg:
            msg = "Invalid credentials."
    return render_template_string(PAGE, msg=msg)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8002)

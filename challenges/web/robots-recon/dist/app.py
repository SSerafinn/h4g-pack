from flask import Flask, Response
app = Flask(__name__)
FLAG = "H4G{r0b0ts_kn0w_the_h1dden_p4ths}"

HOME = """<!doctype html><html><head><title>Luntiang Lungsod City Portal</title></head>
<body style="font-family:sans-serif;max-width:640px;margin:40px auto">
<h1>Luntiang Lungsod City Portal</h1>
<p>Welcome to the official city services portal. Public services, permits, and announcements.</p>
<p><a href="/services">Services</a> | <a href="/about">About</a></p>
</body></html>"""

@app.route("/")
def home(): return HOME
@app.route("/services")
def services(): return "<p>Permits, business registration, community programs. (placeholder)</p>"
@app.route("/about")
def about(): return "<p>Office of the City Information Officer.</p>"

@app.route("/robots.txt")
def robots():
    return Response("User-agent: *\nDisallow: /admin-internal-note-8842\n", mimetype="text/plain")

@app.route("/admin-internal-note-8842")
def secret():
    return f"<pre>INTERNAL NOTE (do not index)\n\nReminder: rotate the portal key.\nCurrent: {FLAG}</pre>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8001)

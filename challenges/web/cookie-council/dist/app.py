from flask import Flask, request, make_response
app = Flask(__name__)
FLAG = "H4G{tr4v3l1ng_c00k13s_gr4nt_4dm1n}"

@app.route("/")
def home():
    role = request.cookies.get("role")
    if role is None:
        resp = make_response(
            "<h2>Bakery Portal</h2><p>You have been issued a guest pass. "
            "<a href='/'>Refresh</a> to see your dashboard.</p>")
        resp.set_cookie("role", "guest")
        return resp
    if role == "admin":
        return f"<h2>Admin Dashboard</h2><p>Welcome, administrator.</p><p>Secret: {FLAG}</p>"
    return (f"<h2>Guest Dashboard</h2><p>Your role is: <b>{role}</b></p>"
            "<p>Only administrators can view the secret.</p>")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8003)

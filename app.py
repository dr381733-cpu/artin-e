from flask import Flask, request, send_from_directory
import os

app = Flask(__name__)
os.makedirs("uploads", exist_ok=True)

NAV = """
<div style='background:#1e0026;padding:12px;border-radius:20px;margin:10px'>
<a href='/' style='color:white;text-decoration:none;margin:8px;font-weight:bold'>🏠 Home</a>
<a href='/games' style='color:white;text-decoration:none;margin:8px;font-weight:bold'>🎮 Games</a>
<a href='/music' style='color:white;text-decoration:none;margin:8px;font-weight:bold'>🎵 Music</a>
<a href='/convertor' style='color:white;text-decoration:none;margin:8px;font-weight:bold'>🔄 Convertor</a>
<a href='/apks' style='color:white;text-decoration:none;margin:8px;font-weight:bold'>📱 APKs</a>
</div>
"""

HEADER = """
<div style='font-size:45px'>▶️</div>
<h1 style='font-size:40px;margin:5px;background:linear-gradient(90deg,#a100ff,#ff0080,#00c3ff);-webkit-background-clip:text;-webkit-text-fill-color:transparent'>ARTIN E.</h1>
<p style='color:#ff2e88;letter-spacing:2px'>VIDEOS - MUSIC - GAMES - APKS - WORLDWIDE</p>
"""

STYLE = "background:#0a0014;color:white;text-align:center;font-family:Arial;margin:0;padding:15px"
CARD = "background:#1e0026;padding:20px;border-radius:16px;margin:10px;width:220px"
BTN = "background:linear-gradient(90deg,#a100ff,#ff0080);color:white;border:none;padding:10px 22px;border-radius:20px;cursor:pointer"

@app.route("/")
def home():
    videos = os.listdir("uploads")
    cards = ""
    for v in videos:
        cards += f"<div style='background:#1e0026;border-radius:16px;padding:12px;margin:10px;width:90%;max-width:400px'><h3>{v}</h3><video controls style='width:100%;border-radius:12px' src='/uploads/{v}'></video></div>"
    return f"<body style='{STYLE}'>{HEADER}{NAV}<form action='/upload' method='post' enctype='multipart/form-data' style='background:#1e0026;padding:20px;border-radius:16px;display:inline-block'><input type='file' name='video'><br><br><button style='{BTN}'>UPLOAD NOW</button></form><div style='display:flex;flex-wrap:wrap;justify-content:center'>{cards}</div><p style='color:#888'>© 2026 ARTIN E.</p></body>"

@app.route("/games")
def games():
    return f"<body style='{STYLE}'>{HEADER}{NAV}<h2>🎮 Games</h2><div style='display:flex;flex-wrap:wrap;justify-content:center'><div style='{CARD}'><h3>⭐ Star Trek</h3><p>Space Adventure</p><button style='{BTN}'>PLAY</button></div><div style='{CARD}'><h3>🏎️ Racing</h3><p>Fast & Fun</p><button style='{BTN}'>PLAY</button></div><div style='{CARD}'><h3>🧩 Puzzle</h3><p>Brain Game</p><button style='{BTN}'>PLAY</button></div></div></body>"

@app.route("/music")
def music():
    return f"<body style='{STYLE}'>{HEADER}{NAV}<h2>🎵 Music</h2><p>Your music videos will show on Home.</p></body>"

@app.route("/convertor")
def convertor():
    return f"<body style='{STYLE}'>{HEADER}{NAV}<h2>🔄 Convertor</h2><div style='background:#1e0026;padding:20px;border-radius:16px;display:inline-block'><p>MP4 ↔ MP3 • Video to Audio</p><input type='file'><br><br><button style='{BTN}'>CONVERT</button><p style='color:#888;font-size:13px'>Convert feature coming next</p></div></body>"

@app.route("/apks")
def apks():
    return f"<body style='{STYLE}'>{HEADER}{NAV}<h2>📱 APKs</h2><div style='display:flex;flex-wrap:wrap;justify-content:center'><div style='{CARD}'><h3>📱 ARTIN E App</h3><p>Version 1.0 • Free</p><button style='{BTN}'>DOWNLOAD</button></div><div style='{CARD}'><h3>🎮 ARTIN Games</h3><p>Games Pack • Free</p><button style='{BTN}'>DOWNLOAD</button></div><div style='{CARD}'><h3>🎵 ARTIN Music</h3><p>Music App • Free</p><button style='{BTN}'>DOWNLOAD</button></div></div><p style='color:#888;font-size:13px'>Upload your real APK files next and I will link them here</p></body>"

@app.route("/upload", methods=["POST"])
def upload():
    f = request.files["video"]
    f.save("uploads/" + f.filename)
    return "Uploaded! <a href='/'>Go Back</a>"

@app.route("/uploads/<name>")
def show(name):
    return send_from_directory("uploads", name)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

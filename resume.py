from flask import Flask

app = Flask(__name__)

# ------------------ HOME PAGE ------------------

home_page = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>tech-nanha | Framed View</title>

  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&display=swap" rel="stylesheet">

  <style>
    :root{
      --bg: #0f1724;
      --card: rgba(255,255,255,0.04);
      --accent1: #7c3aed;
      --accent2: #06b6d4;
      --text: #e6eef6;
    }
    body{
      margin:0; min-height:100vh;
      font-family:Inter,Arial;
      background: radial-gradient(1200px 600px at 10% 10%, rgba(124,58,237,0.12), transparent),
                  radial-gradient(1000px 500px at 90% 90%, rgba(6,182,212,0.08), transparent),
                  var(--bg);
      color:var(--text);
      display:flex; align-items:center; justify-content:center; padding:32px;
    }

    .wrap{
      width:1100px; max-width:100%;
      display:flex; flex-direction:column; gap:18px;
    }

    .top{
      display:flex; justify-content:space-between;
      align-items:center;
    }

    .brand{
      display:flex; align-items:center; gap:14px;
    }

    .logo{
      width:56px; height:56px; border-radius:12px;
      background:linear-gradient(135deg,var(--accent1),var(--accent2));
      display:flex; align-items:center; justify-content:center;
      font-weight:800; color:white; font-size:20px;
      box-shadow:0 6px 20px rgba(0,0,0,0.4);
    }

    .btn{
      padding:8px 14px;
      background:rgba(255,255,255,0.08);
      border-radius:10px;
      color:white; text-decoration:none;
      font-weight:600;
      border:1px solid rgba(255,255,255,0.2);
      margin-left:10px;
    }

    .frame{
      width:100%;
      background:rgba(255,255,255,0.03);
      padding:12px;
      border-radius:20px;
      border:1px solid rgba(255,255,255,0.1);
      box-shadow:0 10px 40px rgba(0,0,0,0.5);
      position:relative;
    }

    .frame:before{
      content:""; position:absolute; inset:0; border-radius:20px;
      padding:1px;
      background: linear-gradient(90deg, rgba(124,58,237,0.5), rgba(6,182,212,0.5));
      -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);
      mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);
      -webkit-mask-composite:xor; mask-composite:exclude;
      animation:hue 6s infinite linear;
    }

    @keyframes hue {
      0% { filter: hue-rotate(0deg); }
      50% { filter: hue-rotate(60deg); }
      100% { filter: hue-rotate(0deg); }
    }

    iframe{
      width:100%; height:75vh;
      border:0; border-radius:12px;
      background:white;
    }

  </style>
</head>
<body>

  <div class="wrap">
    <div class="top">
      <div class="brand">
        <div class="logo">TN</div>
        <div>
          <h2 style="margin:0;">tech-nanha</h2>
          <p style="margin:0; opacity:0.7;">Attractive Flask Frame</p>
        </div>
      </div>

      <div>
        <a class="btn" href="/resume">My Resume</a>
        <a class="btn" href="https://tech-nanha.vercel.app/" target="_blank">Open Full Site</a>
      </div>
    </div>

    <div class="frame">
      <iframe src="https://tech-nanha.vercel.app/"></iframe>
    </div>

  </div>

</body>
</html>
"""

# ------------------ UPDATED RESUME PAGE ------------------

resume_page = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Abhinash Kumar | Resume</title>

  <style>
    body {
      background:#0f1724;
      font-family:Inter,Arial;
      color:white;
      padding:40px;
      display:flex;
      justify-content:center;
    }
    .resume-card {
      width:60%;
      background:rgba(255,255,255,0.06);
      padding:30px;
      border-radius:18px;
      box-shadow:0px 0px 40px rgba(0,0,0,0.5);
      border:1px solid rgba(255,255,255,0.2);
    }
    h1, h2 {
      margin:0;
      color:#06b6d4;
    }
    .section {
      margin-top:20px;
      padding-top:10px;
      border-top:1px solid rgba(255,255,255,0.1);
    }
    p { opacity:0.9; }
    .btn {
      padding:10px 16px;
      background:#7c3aed;
      border-radius:10px;
      color:white;
      text-decoration:none;
      font-weight:600;
      display:inline-block;
      margin-bottom:20px;
    }
    ul {
      margin:0;
      padding-left:20px;
      opacity:0.9;
    }
    .portfolio-btn {
      padding:10px 16px;
      background:#06b6d4;
      color:white;
      border-radius:10px;
      text-decoration:none;
      font-weight:700;
      display:inline-block;
      margin-top:10px;
    }
  </style>

</head>
<body>

  <div class="resume-card">

    <a class="btn" href="/">⬅ Back to Home</a>

    <h1>Abhinash Kumar</h1>
    <p>Email: xyx123@gmail.com</p>
    <p>Degree: B.Tech in Computer Science Engineering (CSE)</p>

    <!-- Portfolio Section -->
    <div class="section">
      <h2>🌐 Portfolio</h2>
      <p>Click below to visit my personal portfolio website:</p>

      <a class="portfolio-btn" href="https://tech-nanha.vercel.app/" target="_blank">
        Visit My Portfolio 🚀
      </a>

      <p style="margin-top:10px; opacity:0.7;">
        Or open manually: <br>
        <a href="https://tech-nanha.vercel.app/" style="color:#06b6d4;" target="_blank">
          https://tech-nanha.vercel.app/
        </a>
      </p>
    </div>

    <div class="section">
      <h2>🎓 Education</h2>
      <p>B.Tech — Computer Science Engineering (CSE)</p>
    </div>

    <div class="section">
      <h2>💼 Skills</h2>
      <ul>
        <li>C</li>
        <li>C++</li>
        <li>Python</li>
        <li>Java</li>
        <li>JavaScript</li>
        <li>MERN Stack</li>
        <li>HTML / CSS / Bootstrap</li>
        <li>Git & GitHub</li>
        <li>SQL / MySQL / MongoDB</li>
        <li>API Development</li>
        <li>Problem Solving</li>
      </ul>
    </div>

    <div class="section">
      <h2>🧑‍💻 Projects</h2>
      <ul>
        <li>AI Voice Assistant (Jarvis)</li>
        <li>Flask Based Modern Website</li>
        <li>MERN Login System</li>
        <li>WhatsApp Automation Bot</li>
        <li>Portfolio Website</li>
      </ul>
    </div>

    <div class="section">
      <h2>🏆 Achievements</h2>
      <ul>
        <li>Hackathon Participant</li>
        <li>Bug Fixing Competition</li>
        <li>Coding Contest Top Performer</li>
      </ul>
    </div>

  </div>

</body>
</html>
"""

# ---------------- ROUTES ----------------

@app.route("/")
def home():
    return home_page

@app.route("/resume")
def resume():
    return resume_page

# ---------------- RUN ----------------

if __name__ == "__main__":
    app.run(debug=True)

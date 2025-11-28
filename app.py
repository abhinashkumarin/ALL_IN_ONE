from flask import Flask

app = Flask(__name__)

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
      --glass-border: rgba(255,255,255,0.08);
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
      content:\"\"; position:absolute; inset:0; border-radius:20px;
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

    .btn{
      padding:8px 14px;
      background:rgba(255,255,255,0.08);
      border-radius:10px;
      color:white; text-decoration:none;
      font-weight:600;
      border:1px solid rgba(255,255,255,0.2);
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

      <a class="btn" href="https://tech-nanha.vercel.app/" target="_blank">Open Full Site</a>
    </div>

    <div class="frame">
      <iframe src="https://tech-nanha.vercel.app/"></iframe>
    </div>

  </div>

</body>
</html>
"""


@app.route("/")
def home():
    return home_page


if __name__ == "__main__":
    app.run(debug=True)

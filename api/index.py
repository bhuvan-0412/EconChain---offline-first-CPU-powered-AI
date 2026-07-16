import os
from flask import Flask, redirect, render_template_string

app = Flask(__name__)

@app.route("/")
def index():
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>EconChain AI Platform</title>
        <style>
            body {
                font-family: 'Outfit', sans-serif;
                background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
                color: #f8fafc;
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                height: 100vh;
                margin: 0;
                text-align: center;
            }
            .container {
                max-width: 600px;
                padding: 2.5rem;
                background: rgba(255, 255, 255, 0.05);
                backdrop-filter: blur(10px);
                border-radius: 16px;
                border: 1px rgba(255, 255, 255, 0.1) solid;
                box-shadow: 0 10px 30px rgba(0,0,0,0.5);
            }
            h1 {
                font-size: 2.5rem;
                margin-top: 0;
                margin-bottom: 1rem;
                background: linear-gradient(to right, #38bdf8, #818cf8);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }
            p {
                font-size: 1.1rem;
                line-height: 1.6;
                color: #cbd5e1;
                margin-bottom: 2rem;
            }
            .btn {
                display: inline-block;
                padding: 0.75rem 1.5rem;
                background: #4f46e5;
                color: white;
                text-decoration: none;
                font-weight: bold;
                border-radius: 8px;
                transition: background 0.3s;
            }
            .btn:hover {
                background: #4338ca;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🌐 EconChain AI Gateway</h1>
            <p>
                EconChain AI is an offline-first, CPU-powered economic and supply chain intelligence platform.
                Because Streamlit requires persistent WebSocket connections, the interactive dashboard is hosted on a dedicated application node.
            </p>
            <a class="btn" href="/dashboard">Launch Interactive Dashboard</a>
        </div>
    </body>
    </html>
    """)

@app.route("/dashboard")
def dashboard():
    # Redirect to the Streamlit app URL in production or Community Cloud
    target = os.getenv("STREAMLIT_APP_URL", "https://share.streamlit.io/")
    return redirect(target)


# For local testing or non-serverless runner
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

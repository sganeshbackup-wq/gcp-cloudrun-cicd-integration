import os
from flask import Flask

app = Flask(__name__)

# Change these values during your live demo!
APP_VERSION = "v1.0"
BANNER_COLOR = "#1a73e8"  # Blue for v1, change to "#0f9d58" (Green) for v2

@app.route("/")
def hello():
    revision = os.environ.get("K_REVISION", "local-dev")
    return f"""
    <html>
        <body style="font-family: Arial, sans-serif; text-align: center; padding-top: 50px;">
            <div style="background-color: {BANNER_COLOR}; color: white; padding: 20px; border-radius: 8px; display: inline-block;">
                <h1>Cloud Run CI/CD Demo</h1>
                <h2>App Version: {APP_VERSION}</h2>
                <p>Active Cloud Run Revision: <strong>{revision}</strong></p>
            </div>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))

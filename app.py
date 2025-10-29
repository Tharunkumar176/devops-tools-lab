from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """<!doctype html>
<html>
  <head>
    <meta charset="utf-8">
    <title>DevOps Tools Lab</title>
  </head>
  <body>
    <h1>DevOps Tools Lab</h1>
    <p>This is a simple Flask web app running inside Docker.</p>
  </body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(HTML)


if __name__ == "__main__":
    # Use a simple builtin server for this demo. In production, use gunicorn/uvicorn.
    app.run(host="0.0.0.0", port=5000)

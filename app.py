from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!doctype html>
<html lang='en'>
  <head>
    <meta charset='utf-8'>
    <title>Flask App</title>
  </head>
  <body>
    <h1>Hello from Flask!</h1>
    <p>This app was added on the Tutedude branch.</p>
  </body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML)


if __name__ == "__main__":
    app.run(debug=True)

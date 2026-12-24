from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
  return "<h1>नमस्कार! माझा पहिला Python प्रोजेक्ट लाइव झाला आहे!</h1>"


if __name__ == "__main__":
  app.run(debug=True)

from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>DevOps CI/CD Project</title>
            <style>
                body {
                    background-color: #0f172a;
                    color: white;
                    font-family: Arial;
                    text-align: center;
                    padding-top: 100px;
                }
                h1 {
                    color: #38bdf8;
                }
                p {
                    font-size: 20px;
                }
            </style>
        </head>
        <body>
            <h1>Welcome to My DevOps Project</h1>
            <p>CI/CD Pipeline with GitHub Actions</p>
            <p>Docker and Docker Hub Integration</p>
            <p>Application Deployed Successfully!</p>
        </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
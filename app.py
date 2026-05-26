from flask import Flask
import psutil
import socket
import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>AI DevOps Monitoring Dashboard</h1>
    <p>Application is running successfully</p>
    """

@app.route("/health")
def health():
    return {
        "status": "healthy",
        "time": str(datetime.datetime.now())
    }

@app.route("/metrics")
def metrics():
    cpu = psutil.cpu_percent()
    memory = psutil.virtual_memory().percent
    hostname = socket.gethostname()

    return {
        "server": hostname,
        "cpu_usage": f"{cpu}%",
        "memory_usage": f"{memory}%"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

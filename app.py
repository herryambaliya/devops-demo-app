import socket
import redis
from flask import Flask

app = Flask(__name__)
cache = redis.Redis(host="redis", port=6379)

@app.route("/")
def home():
    visits = cache.incr("hits")
    hostname = socket.gethostname()
    return f"<h1>Hello from DevOps App!</h1><p>Container: <b>{hostname}</b></p><p>Total Visits: <b>{visits}</b></p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

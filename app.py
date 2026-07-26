from flask import Flask, render_template
from flask_socketio import SocketIO
import threading
import time
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'siem-secret'
socketio = SocketIO(app, cors_allowed_origins="*")

AUTH_LOG = "auth.log"
ALERT_LOG = "alerts.log"

def tail_and_emit(filepath, event_name):
    # Wait until the file exists (in case generator/detector hasn't made it yet)
    while not os.path.exists(filepath):
        time.sleep(1)

    with open(filepath, "r") as f:
        f.seek(0, 2)  # go to the end of file
        while True:
            line = f.readline()
            if not line:
                time.sleep(0.5)
                continue
            socketio.emit(event_name, {"data": line.strip()})

@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    threading.Thread(target=tail_and_emit, args=(AUTH_LOG, "new_log"), daemon=True).start()
    threading.Thread(target=tail_and_emit, args=(ALERT_LOG, "new_alert"), daemon=True).start()
    socketio.run(app, debug=True, port=5000)
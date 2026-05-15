from flask import Flask, render_template
import threading
from main import run_eye_detection, stop_detection
app = Flask(__name__)
@app.route('/')
def home():
    return render_template('index.html')
@app.route('/start')
def start_detection():
    thread = threading.Thread(target=run_eye_detection)
    thread.start()
    return "Detection started!"
@app.route('/stop')
def stop_detection_route():
    stop_detection()
    return "Detection stopped!"
if __name__== "__main__":
    app.run(debug=True)
from flask import Flask, render_template
import time
from datetime import datetime

app = Flask(__name__) #mini-serwer WWW z pythona
start_time = time.time() #zapisuje czas startu programu 

@app.route("/") #root URL
def home(): #Flask wywołuje tę funkcje, logika backendu 
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S") #pobiera akuralny czas na zmiena now
    uptime = round(time.time() - start_time, 2) #aktualny czas w sekundach
    return render_template("index.html", time=now, uptime=uptime)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
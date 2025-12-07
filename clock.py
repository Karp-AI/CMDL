import os
import time ## działamy na czasie
from datetime import datetime ##importujemy datetime z data time

os.makedirs("logs", exist_ok=True)   # Dodaje folder w DOCKERZE

start_time = time.time() #

with open("logs/history.log", "a") as f: 
    f.write(f"Clock started at {datetime.now()}\n")    #PROGRAM STARUTJE

while True: #pętla nie skonoczna :O
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S") #strftime zamineia ją na tekst w poprawnym formacie
    uptime = round(time.time() - start_time, 2) #zaokrągla czas do 2 miesc po przecinku

    print(f"[{now}] Uptime: {uptime}s") 
    

    with open("logs/ticks.log", "a") as f: #otwiera i dopisuje, NIE NADPSIUJE NIE KASUJE
        f.write(f"{now} | uptime: {uptime}s\n")
    
    time.sleep(1) #robi tik tak co 1 sek 
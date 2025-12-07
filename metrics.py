import time #importuje moduł time

#sekcja zmienych globalnych

start_time = time.time() #zapsiuje start programu (liczy od 1970r sekundy)
ticks = 0 # kazde tykniecie zwieksza intercje clock.py o 1
restart_count = 1 #ile razy program został uruchominony (start liczmyy od = 1)
last_tick_time = start_time # zapisat ostantiego tykniecia
lags = [] #lista lagów 

#Funkcja metryk

def get_uptime(): #zwraca czas działania programu (uptime) w sekundkach
    return round(time.time() - start_time, 3) # aktualny czas - start = uptime

def add_tick(): #funkcja liczy tik + oblicza lag + zapiusuje lag do listy

    global ticks, last_tick_time #uzywamy zmiennej globalnej bo zmienne są globalne

    ticks  += 1 #zwiększa licnzik tików o 1

    now = time.time() # pobiera aktualny czas
    lag = now = last_tick_time # liczymy, ile czasu minelo od poprzeniedgo tiku
    lags.append(lag) # dodajemy lag do listy lagów

    last_tick_time = now # zapisujemy nowy czas jako ostatni tik

def get_ticks(): #zwraca ile tiknięć wykonał zegar
    return ticks  

def add_restart(): #zwiększa licznik restartów o 1
    global restart_count
    restart_count += 1

def get_restart_count(): #zwraca ile razy program został uruchiomiony
    return restart_count

def get_lag_stats(): #zwraca statystkli lagów: min, max & avg jak nie ma lagów daje ZERA!
    if not lags:
        return 0, 0, 0,
    lag_min = round(min(lags), 6)
    lag_max = round(max(lags), 6)
    lag_avg = round(sum(lags) / len(lags), 6)

    return lag_min, lag_max, lag_avg
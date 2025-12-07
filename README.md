# CMDL – systemowy zegar z monitoringiem (Python + Docker)
04.12.2024

- **clock.py** — zapisuje uptime i zdarzenia do logów (`history.log`, `ticks.log`)
- **dashboard.py** — prosty panel WWW (Flask) wyświetlający aktualny czas i uptime

## Podstawy automatyzacji:
- Python (logika, logowanie, monitoring)
- Dashboard webowy (Flask)
- Docker (uruchamianie jako kontener)
- Logi i metryki działania

## Uruchamianie w Dockerze (zostanie dodane w wersji 0.02)
docker build -t smartclock .
docker run -p 5000:5000 smartclock

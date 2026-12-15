# Outside Temperature API

## Om projektet

Detta är min individuella uppgift i Python och FastAPI. Mitt ansvarsområde i gruppuppgiften var utomhustemperatur

API:et tar emot mätdata och kontrollerar att informationen är rätt. Den senaste giltiga mätningen sparas i minnet och kan hämtas med GET. Negativa temperaturer accepteras

## Installation

Installera paketen med följande kommando:

`pip install -r requirements.txt`

## Starta projektet

Starta applikationen med:

`uvicorn main:app --reload`

API:et körs på http://127.0.0.1:8000

## Endpoints

- POST `/api/temperature/outside` – Tar emot mätdata
- GET `/api/temperature/outside/latest` – Hämtar den senaste giltiga mätningen

## Projektets struktur

- `main.py` – Innehåller API:et och dess endpoints
- `validation.py` – Kontrollerar att inkommande mätdata är giltig
- `requirements.txt` – Innehåller de paket som behövs
- `TESTS.md` – Innehåller mina testfall och testresultat
- `.gitignore` – Innehåller filer och mappar som Git ska ignorera

## Testning

Jag använder Postman för att testa API:et med både giltiga och felaktiga mätningar

Testfall och resultat finns i [TESTS.md](TESTS.md)

## Användning av AI

Jag har använt ChatGPT som stöd för att förstå uppgiften
och hur koden kan skrivas
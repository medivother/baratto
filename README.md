# Baratto
Marketplace C2C di usato sportivo: palestra personale per lo stack Django + GCP.
Marketplace C2C per la compravendita di attrezzatura sportiva usata.

## Setup
Requisiti: Python 3.14 e PostgreSQL in esecuzione in locale.

1. Crea e attiva l'ambiente virtuale:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Installa le dipendenze:
   ```bash
   pip install -r requirements.txt
   ```
3. Copia `.env.example` in `.env` e inserisci i valori reali. Per generare una `SECRET_KEY`:
   ```bash
   python -c "from django.core.management.utils import get_random_secret_key as k; print(k())"
   ```
4. Applica le migrazioni al database:
   ```bash
   python manage.py migrate
   ```
5. Avvia il server e verifica che risponda:
   ```bash
   python manage.py runserver
   curl http://localhost:8000/api/health/   # {"status":"ok"}
   ```
6. Esegui i test:
   ```bash
   pytest
   ```

> ⚠️ Non committare mai il file `.env`: contiene i segreti ed è escluso dal `.gitignore`.

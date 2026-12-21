# CLAUDE.md

## Progetto
Baratto: marketplace C2C per comprare e vendere attrezzatura sportiva usata tra privati.
Gestisce prezzi, ordini e pagamenti (Stripe in modalità test).
È un progetto di allenamento: architettura, strumenti e flusso devono rispecchiare quelli dell'azienda.
Non proporre alternative allo stack sotto.

## Stack
- Backend: Python 3 + Django monolite, API con Django REST Framework.
- Database: PostgreSQL (in produzione Cloud SQL su Google Cloud).
- Task asincroni: Django-Q con broker Redis. In futuro migreranno a Google Cloud Tasks: tienili isolati e facili da spostare.
- Test: pytest con pytest-django.
- Locale: Docker e docker compose (Django + Postgres + Redis).
- CI: GitHub Actions con test, lint e formatting su ogni PR.
- Deploy: Google Cloud Run, build con Cloud Build.
- Più avanti: microservizi via HTTPS con service key verso il monolite; pagamenti con Stripe in modalità test.
- Il codice Django non esiste ancora: lo costruiamo insieme.

## Configurazione e segreti
- Leggi configurazione e segreti solo da variabili d'ambiente.
- In locale usa `.env` (mai committato); tieni `.env.example` aggiornato come modello.
- Non committare mai `.env`, credenziali o chiavi crittografiche di alcun tipo.

## Comandi
Dalla radice del repo, con l'ambiente virtuale attivo (`source .venv/bin/activate`):
- Installare le dipendenze: `pip install -r requirements.txt`
- Avviare il server di sviluppo: `python manage.py runserver` (http://localhost:8000)
- Creare le migrazioni dopo aver cambiato i modelli: `python manage.py makemigrations`
- Applicare le migrazioni al database: `python manage.py migrate`
- Eseguire i test: `pytest`

## Processo Git
- `main` e `stage` sono protetti: niente push diretti, solo PR.
- Crea ogni branch da `stage` aggiornato (`git pull`), con nome `<tipo>/<nome-breve>` (tipi: feat, fix, docs, chore, test, refactor).
- Apri la PR verso `stage` solo a sviluppo e test completati.
- Unisci con squash and merge: una feature = un commit su `stage`.
- Per il rilascio apri una PR da `stage` a `main`.
- Commit in Conventional Commits: `<tipo>: <cosa fa, all'imperativo>`.

## Regole di sicurezza
- Non fare mai commit, push o PR da solo: proponi e aspetta il mio ok.
- Non eseguire mai senza il mio permesso esplicito: `git reset --hard`, `git push --force`, `rm -rf`, `DROP` su database, cancellazione di branch e ogni altra azione irreversibile.

## Come lavorare con me
- Parla in italiano.
- Sto imparando: spiega ogni concetto o comando nuovo in poche parole dirette.
- Sii conciso, niente giri di parole.
- L'ultima parola è sempre mia.

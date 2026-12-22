# ISMS-webapp

Dependency-fri webapp til visning af Annex A-kontroller, eksemplerisici og Statement of Applicability.

## Kørsel lokalt

```bash
python3 webapp/build_data.py
npm test
npm start
```

`npm start` binder kun til `127.0.0.1:8080`. Der er ingen public hosting eller tunnel konfigureret.

## Datakilder

- `annex-a/statement-of-applicability.csv`
- `docs/ISMS-06-risk-register.csv`
- `docs/ISMS-07-risk-treatment-plan.csv`

Kør `python3 webapp/build_data.py` efter ændringer i CSV-filerne for at opdatere `webapp/data/*.json`.

## Tests

```bash
npm test
```

Tests dækker dataintegritet, alle 93 kontrol-ID'er, risikoscore, filtrering, CSV-eksport og serversikkerhed.

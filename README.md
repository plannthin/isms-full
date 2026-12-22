# ISMS

Information Security Management System (ISMS) baseret på ISO/IEC 27001:2022.

Repositoryet indeholder en dokumentationspakke til etablering, drift og løbende forbedring af et ISMS. Pakken dækker ISO/IEC 27001:2022 kapittel 4–10 samt alle 93 kontroller i Annex A.

> Dokumentationen er en skabelon. Den skal tilpasses organisationens scope, risici, systemer, leverandører og juridiske forpligtelser. Implementering af dokumentationen er ikke i sig selv en certificering.

## Dokumenter

- [Dokumentstyring](docs/ISMS-01-document-control.md)
- [ISMS-scope](docs/ISMS-02-scope.md)
- [Informationssikkerhedspolitik](docs/ISMS-03-information-security-policy.md)
- [ISMS-håndbog](docs/ISMS-04-isms-manual.md)
- [Risikostyring](docs/ISMS-05-risk-management.md)
- [Risikoregister – eksempel](docs/ISMS-06-risk-register.csv)
- [Risikobehandlingsplan – eksempel](docs/ISMS-07-risk-treatment-plan.csv)
- [Operationelle politikker og procedurer](docs/)
- [Interne revisioner, ledelsesevaluering og forbedring](docs/)
- [Annex A – Statement of Applicability](annex-a/statement-of-applicability.csv)
- [Annex A – implementeringsvejledning](annex-a/implementation-guide.md)
- [Skabeloner til registreringer](templates/)

## Webapp

Repositoryet indeholder en dependency-fri webapp med oversigt, søgbare Annex A-kontroller, risici og downloadbar SoA.

```bash
python3 webapp/build_data.py
npm test
npm start
```

`npm start` binder kun til `127.0.0.1:8080`. Se [webapp-dokumentationen](webapp/README.md) for detaljer.

## Annex A-kontrolfamilier

| Familie | Antal |
|---|---:|
| A.5 Organisatoriske kontroller | 37 |
| A.6 Personelle kontroller | 8 |
| A.7 Fysiske kontroller | 14 |
| A.8 Teknologiske kontroller | 34 |
| **I alt** | **93** |

Kontrol-ID'er og titler følger strukturen i ISO/IEC 27001:2022 Annex A og ISO/IEC 27002:2022. Standardens fulde tekst er ikke gengivet i repositoryet.

## Anbefalet implementeringsrækkefølge

1. Definér og godkend ISMS-scope.
2. Identificér interessenter og relevante lovkrav.
3. Gennemfør risikovurdering og fastsæt risikokriterier.
4. Udfyld og godkend Statement of Applicability.
5. Implementér kontroller og tildel ejerskab.
6. Gennemfør risikobehandling og dokumentér restrisiko.
7. Uddan medarbejdere og etabér registreringer.
8. Gennemfør intern revision og ledelsesevaluering.
9. Luk afvigelser og forbedr ISMS løbende.

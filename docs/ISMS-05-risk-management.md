# ISMS-05 Risikostyring

## Formål

Dette dokument fastsætter metoder til identifikation, analyse, evaluering, behandling og accept af informationssikkerhedsrisici.

## Risikoejer

Hver risiko har en navngivet risikoejer med beføjelse til at beslutte behandling og indhente accept af restrisiko. Risikoejeren må ikke være den eneste person, der vurderer og godkender samme risiko.

## Risikokriterier

Risici vurderes ud fra sandsynlighed og konsekvens for fortrolighed, integritet og tilgængelighed.

### Sandsynlighed

| Score | Beskrivelse |
|---:|---|
| 1 | Sjælden |
| 2 | Usandsynlig |
| 3 | Mulig |
| 4 | Sandsynlig |
| 5 | Meget sandsynlig |

### Konsekvens

| Score | Beskrivelse |
|---:|---|
| 1 | Ubetydelig |
| 2 | Mindre |
| 3 | Moderat |
| 4 | Alvorlig |
| 5 | Katastrofal |

### Risikoscore

`Risikoscore = sandsynlighed × konsekvens`

| Score | Niveau | Handling |
|---:|---|---|
| 1–4 | Lav | Accepteres efter risikoejers vurdering |
| 5–9 | Medium | Behandling overvejes; accept kan godkendes |
| 10–15 | Høj | Behandling kræves, medmindre særlig accept gives |
| 16–25 | Kritisk | Øjeblikkelig behandling og ledelsesaccept kræves |

Organisationen kan justere kriterierne, men ændringer skal begrundes og godkendes.

## Risikovurderingsproces

1. Definér scope og aktiver.
2. Identificér trusler og sårbarheder.
3. Vurder eksisterende kontroller.
4. Analysér sandsynlighed og konsekvens.
5. Evaluer risikoen mod kriterierne.
6. Registrér risikoen og risikoejeren.
7. Vælg behandlingsmulighed.
8. Godkend restrisiko.
9. Revurder ved væsentlige ændringer og mindst årligt.

## Behandlingsmuligheder

- undgå risikoen
- reducere sandsynlighed eller konsekvens
- overføre risikoen helt eller delvist
- acceptere risikoen bevidst

## Risikobehandling

Behandlingsaktiviteter registreres i behandlingsplanen med kontrol-ID'er, ansvarlig, frist, afhængigheder og verifikationsmetode. Risikobehandling må ikke forårsage nye uacceptable risici uden godkendelse.

## Accept af restrisiko

Restrisiko godkendes af risikoejeren og, ved høj eller kritisk restrisiko, af relevant ledelsesrepræsentant. Accepten dokumenteres med begrundelse og udløbsdato.

## Eksempler

`ISMS-06-risk-register.csv` og `ISMS-07-risk-treatment-plan.csv` indeholder eksempler. Eksempeldata skal erstattes med organisationens egne vurderinger.

## Ændringshistorik

| Version | Dato | Ændring | Godkender |
|---|---|---|---|
| 1.0 | [DD-MM-ÅÅÅÅ] | Første godkendte version | [Navn/rolle] |

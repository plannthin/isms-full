from pathlib import Path
import csv
from collections import Counter

CONTROLS = [
    ("A.5.1", "Policies for information security", "Godkend en informationssikkerhedspolitik, der er tilpasset scope, risici og krav, og kommuniker den til relevante parter.", "Godkendt politik, kommunikationsplan og versionshistorik."),
    ("A.5.2", "Information security roles and responsibilities", "Tildel roller og ansvar for informationssikkerhed, herunder ISMS-ansvarlig, kontrol-ejere og risikoejere.", "Organisationsmatrix, rollebeskrivelser og godkendelser."),
    ("A.5.3", "Segregation of duties", "Adskil kritiske opgaver og privilegier, så én person ikke kan udføre og godkende hele processen alene.", "SoD-matrix, adgangsmodel og stikprøver."),
    ("A.5.4", "Management responsibility", "Definér ledelsens ansvar for ressourcer, mål, evaluering og forbedring af ISMS.", "Ledelsesreferater, budget og mål."),
    ("A.5.5", "Contact with authorities", "Etablér kontakt med relevante myndigheder og definér eskalation ved hændelser.", "Kontaktliste og hændelsesprocedure."),
    ("A.5.6", "Contact with special interest groups", "Deltag i relevante sikkerhedsnetværk og del relevant viden.", "Deltagelsesoversigt og vidensdeling."),
    ("A.5.7", "Threat intelligence", "Indsaml og vurder trusselsinformation for relevante aktiver og teknologier.", "Trusselsrapporter og vurderingsnoter."),
    ("A.5.8", "Information security in project management", "Inddrag informationssikkerhed i projektledelse og godkendelsesprocesser.", "Projektskabeloner, risikovurderinger og godkendelser."),
    ("A.5.9", "Inventory of information and other associated assets", "Opret og vedligehold inventar over information og relaterede aktiver med navngivne ejere.", "Aktivinventar og gennemgangsregistreringer."),
    ("A.5.10", "Acceptable use of information and other associated assets", "Definér acceptabel anvendelse af information og aktiver og kommuniker reglerne.", "Acceptabel brugspolitik og brugeraftaler."),
    ("A.5.11", "Return of assets", "Sikr tilbagelevering af aktiver ved ophør eller rolleændring.", "Tilbageleveringsregistrering og adgangslukning."),
    ("A.5.12", "Classification of information", "Klassificér information efter fortrolighed, integritet og tilgængelighed.", "Klassifikationspolitik og mærkede data."),
    ("A.5.13", "Labelling of information", "Mærk information i overensstemmelse med klassifikationen.", "Mærkningsstandard og stikprøver."),
    ("A.5.14", "Information transfer", "Beskyt information under overførsel med godkendte kanaler og kontroller.", "Overførselsprocedure, kryptering og logs."),
    ("A.5.15", "Access control", "Implementér adgangskontrol baseret på identitet, rolle og mindste privilege.", "Adgangsmodel og tekniske konfigurationer."),
    ("A.5.16", "Identity management", "Administrér identiteter gennem hele livscyklussen.", "Identitetsproces og joiner-, mover- og leaver-registreringer."),
    ("A.5.17", "Authentication information", "Beskyt autentifikationsoplysninger mod tyveri, deling og misbrug.", "Krav til MFA, secrets management og gennemgange."),
    ("A.5.18", "Access rights", "Tildel, gennemgå og fjern adgangsrettigheder kontrolleret.", "Adgangsgennemgange og godkendelser."),
    ("A.5.19", "Information security in supplier relationships", "Inddrag informationssikkerhed i leverandørrelationer og due diligence.", "Leverandørvurderinger og aftaler."),
    ("A.5.20", "Information security within supplier agreements", "Inkludér sikkerhedskrav i leverandøraftaler.", "Underskrevne aftaler med sikkerhedsbilag."),
    ("A.5.21", "Managing information security in the ICT supply chain", "Administrér sikkerhed i ICT-forsyningskæden, herunder underleverandører.", "Forsyningskædeinventar og vurderinger."),
    ("A.5.22", "Monitoring, review and change management of supplier services", "Overvåg, gennemgå og kontrollér ændringer i leverandørservices.", "Leverandørgennemgange og ændringsregistreringer."),
    ("A.5.23", "Information security for use of cloud services", "Anvend sikkerhedskrav ved brug af cloud-tjenester.", "Cloud-vurdering, konfiguration og exit-plan."),
    ("A.5.24", "Information security incident management planning and preparation", "Planlæg forberedelse til informationssikkerhedshændelser.", "Hændelsesplan, kontakter og øvelser."),
    ("A.5.25", "Assessment and decision on information security events", "Vurder sikkerhedshændelser og træf dokumenterede beslutninger.", "Hændelsesvurderinger og beslutningslogs."),
    ("A.5.26", "Response to information security incidents", "Respons på informationssikkerhedshændelser efter fastsat proces.", "Hændelsesrapporter og responslogs."),
    ("A.5.27", "Learning from information security incidents", "Lær af informationssikkerhedshændelser og omsæt læring til forbedringer.", "Evalueringer og korrigerende handlinger."),
    ("A.5.28", "Collection of evidence", "Indsaml beviser under hændelseshåndtering.", "Bevislog og beskyttede artefakter."),
    ("A.5.29", "Information security during interruption", "Sikr informationssikkerhed under afbrydelser.", "Kontinuitetsplaner og testresultater."),
    ("A.5.30", "ICT readiness for business continuity", "Sikr ICT-beredskab for forretningskontinuitet.", "ICT-beredskabsplan og tests."),
    ("A.5.31", "Legal, statutory, regulatory and contractual requirements", "Identificér og overhold lov-, regulatoriske og kontraktuelle krav.", "Kravregister og compliance-vurderinger."),
    ("A.5.32", "Intellectual property rights", "Beskyt immaterielle rettigheder.", "Licensregister og adgangskontroller."),
    ("A.5.33", "Protection of records", "Beskyt registreringer mod tab og manipulation.", "Opbevaringsregler og beskyttede arkiver."),
    ("A.5.34", "Privacy and protection of PII", "Beskyt privatliv og personoplysninger.", "Privatlivsvurderinger, databehandleraftaler og sletterutiner."),
    ("A.5.35", "Independent review of information security", "Gennemfør uafhængige reviews af informationssikkerhed.", "Review-rapporter og opfølgning."),
    ("A.5.36", "Compliance with policies, rules and standards for information security", "Kontrollér overholdelse af politikker, regler og standarder.", "Compliance-målinger og revisionsresultater."),
    ("A.5.37", "Documented operating procedures", "Dokumentér driftsprocedurer.", "Godkendte runbooks og proceduredokumenter."),
    ("A.6.1", "Screening", "Screen kandidater efter lovgivning og stillingens risiko.", "Screeningregistreringer og samtykker."),
    ("A.6.2", "Terms and conditions of employment", "Inkludér informationssikkerhedsansvar i ansættelsesvilkår.", "Kontrakter og politikker."),
    ("A.6.3", "Information security awareness, education and training", "Gennemfør regelmæssig bevidsthed, uddannelse og træning.", "Træningsregistreringer og testresultater."),
    ("A.6.4", "Information security responsibilities in the event of termination or change of employment", "Definér sikkerhedsansvar ved ophør eller rolleændring.", "Offboarding-checklister."),
    ("A.6.5", "Responsibilities after termination or change of employment", "Oprethold ansvar efter ophør, herunder fortrolighed og tilbagelevering.", "Offboarding- og tilbageleveringsregistreringer."),
    ("A.6.6", "Confidentiality or non-disclosure agreements", "Brug fortroligheds- eller hemmeligholdelsesaftaler ved behov.", "Underskrevne aftaler."),
    ("A.6.7", "Remote working", "Sikr sikkerhed ved fjernarbejde med godkendte enheder og netværk.", "Fjernarbejdspolitik og tekniske kontroller."),
    ("A.6.8", "Information security event reporting", "Gør det nemt at rapportere sikkerhedshændelser og beskyt ærlig rapportering.", "Rapporteringskanal og hændelsesstatistik."),
    ("A.7.1", "Physical security perimeters", "Beskyt fysiske sikkerhedsgrænser efter risiko.", "Lokalinventar og adgangskontroller."),
    ("A.7.2", "Physical entry", "Kontrollér fysisk adgang med autorisering og registrering.", "Adgangslogs og gennemgange."),
    ("A.7.3", "Securing offices, rooms and facilities", "Lås og sikr kontorer, rum og faciliteter.", "Ronderings- og låseprocedurer."),
    ("A.7.4", "Physical security monitoring", "Overvåg relevante fysiske områder.", "Overvågningslogs og alarmer."),
    ("A.7.5", "Protecting against physical and environmental threats", "Beskyt mod fysiske og miljømæssige trusler.", "Risikovurdering og beskyttelsesforanstaltninger."),
    ("A.7.6", "Delivery and loading areas", "Kontrollér leverings- og læsseområder.", "Leveranceprocedurer og adskillelse."),
    ("A.7.7", "Clear desk and clear screen", "Anvend clear desk og clear screen.", "Politik og observationsresultater."),
    ("A.7.8", "Equipment siting and protection", "Placér og beskyt udstyr sikkert.", "Udstyrsinventar og placeringsoversigt."),
    ("A.7.9", "Security of assets off-premises", "Sikr aktiver uden for lokalerne.", "Regler for mobile enheder og fjernarbejde."),
    ("A.7.10", "Storage media", "Beskyt lagringsmedier under opbevaring og transport.", "Medieinventar og opbevaringsregler."),
    ("A.7.11", "Supporting utilities", "Beskyt understøttende forsyninger.", "UPS-, køle- og strømtests."),
    ("A.7.12", "Cabling security", "Beskyt kabler mod afbrydelse og aflytning.", "Kableringsgennemgang."),
    ("A.7.13", "Equipment maintenance", "Vedligehold udstyr sikkert.", "Vedligeholdelseslog og serviceaftaler."),
    ("A.7.14", "Secure disposal or re-use of equipment", "Sikr sikker bortskaffelse eller genbrug af udstyr.", "Sletnings- og destruktionsregistreringer."),
    ("A.8.1", "User endpoint devices", "Beskyt brugerens endepunktsenheder med sikker konfiguration og opdatering.", "Endpoint management og compliance-rapporter."),
    ("A.8.2", "Privileged access rights", "Begræns og overvåg privilegerede adgangsrettigheder.", "PAM-konfiguration og sessionlogs."),
    ("A.8.3", "Information access restriction", "Begræns adgang til information teknisk.", "Adgangsmatriser og testresultater."),
    ("A.8.4", "Access to source code", "Beskyt kildekode mod uautoriseret adgang.", "Repository-adgang og revisionslogs."),
    ("A.8.5", "Secure authentication", "Anvend sikker autentifikation, herunder MFA ved risiko.", "Autentifikationskonfiguration og test."),
    ("A.8.6", "Capacity management", "Overvåg og planlæg kapacitet.", "Kapacitetsrapporter og alarmer."),
    ("A.8.7", "Protection against malware", "Implementér beskyttelse mod malware.", "Endpoint- og serverbeskyttelse samt detektionslogs."),
    ("A.8.8", "Management of technical vulnerabilities", "Administrér tekniske sårbarheder og patches.", "Scans, patchrapporter og undtagelser."),
    ("A.8.9", "Configuration management", "Implementér sikker konfiguration og versionsstyring.", "Baseline og konfigurationsændringer."),
    ("A.8.10", "Information deletion", "Slet information sikkert, når den ikke længere er nødvendig.", "Sletteregistreringer og verifikation."),
    ("A.8.11", "Data masking", "Anvend datamaskering, hvor det er relevant.", "Maskeringsregler og testdata."),
    ("A.8.12", "Data leakage prevention", "Forhindr datalækage med tekniske kontroller.", "DLP-regler og alarmer."),
    ("A.8.13", "Information backup", "Sikr backup af information.", "Backuppolitik og gendanningstests."),
    ("A.8.14", "Redundancy of information processing facilities", "Implementér redundans for informationsbehandlingsfaciliteter.", "Redundansdesign og failover-tests."),
    ("A.8.15", "Logging", "Log sikkerhedsrelevante hændelser.", "Logkilder, konfiguration og opbevaring."),
    ("A.8.16", "Monitoring activities", "Overvåg aktiviteter og alarmer.", "Overvågningsregler og incidentlogs."),
    ("A.8.17", "Clock synchronization", "Synkronisér systemur.", "Tidskildekonfiguration og afvigelsesrapporter."),
    ("A.8.18", "Privileged utility programs", "Begræns og kontrollér privilegerede værktøjer.", "Værktøjsinventar og adgangskontrol."),
    ("A.8.19", "Installation of software on operational systems", "Kontrollér installation af software på driftssystemer.", "Softwarekatalog og installationslogs."),
    ("A.8.20", "Networks security", "Beskyt netværk.", "Netværksarkitektur og firewallregler."),
    ("A.8.21", "Security of network services", "Sikr netværkstjenester.", "Tjenesteinventar og konfiguration."),
    ("A.8.22", "Segregation of networks", "Adskil netværk efter risiko.", "Segmenteringsdesign og test."),
    ("A.8.23", "Web filtering", "Anvend web-filtrering, hvor relevant.", "Filtreringspolitik og blokeringslogs."),
    ("A.8.24", "Use of cryptography", "Anvend kryptering efter politik.", "Krypteringskonfiguration og nøglehåndtering."),
    ("A.8.25", "Security engineering principles", "Anvend sikkerhedsprincipper i engineering.", "Arkitekturstandarder og designreviews."),
    ("A.8.26", "Application security requirements", "Definér sikkerhedskrav til applikationer.", "Kravspecifikationer og acceptkriterier."),
    ("A.8.27", "Secure system architecture and engineering principles", "Anvend sikre arkitektur- og engineering-principper.", "Arkitekturreviews og diagrammer."),
    ("A.8.28", "Secure coding", "Anvend secure coding.", "Kodestandarder, reviews og SAST-resultater."),
    ("A.8.29", "Security testing in development and acceptance", "Gennemfør sikkerhedstest i udvikling og accept.", "Testplaner og resultater."),
    ("A.8.30", "Outsourced development", "Sikr ekstern udvikling.", "Udviklingsaftaler og kode-reviews."),
    ("A.8.31", "Separation of development, test and production environments", "Adskil udvikling, test og produktion, hvor relevant.", "Miljøarkitektur og adskillelsestest."),
    ("A.8.32", "Change management", "Administrer ændringer kontrolleret.", "Change records og godkendelser."),
    ("A.8.33", "Test information", "Beskyt testinformation.", "Testdatapolitik og maskering."),
    ("A.8.34", "Protection of information systems during audit testing", "Beskyt informationssystemer under revisionsaktiviteter.", "Revisionsplan og risikovurdering."),
]

EXPECTED_IDS = (
    [f"A.5.{i}" for i in range(1, 38)]
    + [f"A.6.{i}" for i in range(1, 9)]
    + [f"A.7.{i}" for i in range(1, 15)]
    + [f"A.8.{i}" for i in range(1, 35)]
)

CONDITIONAL = {
    "A.5.23",
    "A.6.7",
    "A.7.9",
    "A.8.4",
    "A.8.11",
    "A.8.23",
    "A.8.30",
    "A.8.31",
    "A.8.33",
    "A.8.34",
}

RISK_LINKS = {
    "A.5.14": "EX-004",
    "A.5.15": "EX-001",
    "A.5.16": "EX-001",
    "A.5.19": "EX-003",
    "A.5.21": "EX-003",
    "A.5.23": "EX-003",
    "A.5.30": "EX-003",
    "A.5.11": "EX-008",
    "A.7.10": "EX-008",
    "A.7.11": "EX-005",
    "A.8.2": "EX-001",
    "A.8.5": "EX-001",
    "A.8.7": "EX-002",
    "A.8.8": "EX-006",
    "A.8.12": "EX-004",
    "A.8.13": "EX-002",
    "A.8.14": "EX-002;EX-005",
    "A.8.20": "EX-002;EX-006",
    "A.8.24": "EX-008",
    "A.8.25": "EX-007",
    "A.8.28": "EX-007",
    "A.8.32": "EX-006;EX-007",
}

CATEGORY_NAMES = {
    "5": "Organisatoriske kontroller",
    "6": "Personelle kontroller",
    "7": "Fysiske kontroller",
    "8": "Teknologiske kontroller",
}


def category(control_id):
    return control_id.split(".")[1]


def owner_for(control_id):
    special = {
        "A.5.1": "Øverste ledelse",
        "A.5.4": "Øverste ledelse",
        "A.5.9": "Aktivejer",
        "A.5.15": "IAM-ansvarlig",
        "A.5.16": "IAM-ansvarlig",
        "A.5.17": "IAM-ansvarlig",
        "A.5.18": "IAM-ansvarlig",
        "A.5.19": "Leverandøransvarlig",
        "A.5.20": "Leverandøransvarlig",
        "A.5.21": "Leverandøransvarlig",
        "A.5.22": "Leverandøransvarlig",
        "A.5.23": "Leverandøransvarlig",
        "A.5.24": "Hændelsesrespons",
        "A.5.25": "Hændelsesrespons",
        "A.5.26": "Hændelsesrespons",
        "A.5.27": "Hændelsesrespons",
        "A.5.28": "Hændelsesrespons",
        "A.5.29": "Kontinuitetsansvarlig",
        "A.5.30": "Kontinuitetsansvarlig",
        "A.5.31": "Compliance-ansvarlig",
        "A.5.34": "Privatlivsansvarlig",
        "A.5.35": "Intern revision",
        "A.5.36": "Intern revision",
        "A.6.1": "HR",
        "A.6.2": "HR",
        "A.6.3": "ISMS-ansvarlig",
        "A.6.4": "HR",
        "A.6.5": "HR",
        "A.6.6": "HR",
        "A.6.7": "IT-drift",
        "A.6.8": "Hændelsesrespons",
        "A.8.2": "IAM-ansvarlig",
        "A.8.4": "Udviklingsleder",
        "A.8.8": "Sårbarhedsansvarlig",
        "A.8.15": "SOC/IT-drift",
        "A.8.16": "SOC/IT-drift",
        "A.8.17": "SOC/IT-drift",
        "A.8.24": "Sikkerhedsansvarlig",
        "A.8.25": "Udviklingsleder",
        "A.8.26": "Udviklingsleder",
        "A.8.27": "Udviklingsleder",
        "A.8.28": "Udviklingsleder",
        "A.8.29": "Udviklingsleder",
        "A.8.30": "Udviklingsleder",
        "A.8.31": "Udviklingsleder",
        "A.8.32": "Udviklingsleder",
        "A.8.33": "Udviklingsleder",
        "A.8.34": "Udviklingsleder",
    }
    if control_id in special:
        return special[control_id]
    if control_id.startswith("A.7."):
        return "Facilitetsansvarlig"
    if control_id.startswith("A.8."):
        return "IT-drift"
    return "ISMS-ansvarlig"


def applicability_for(control_id):
    return "Conditional" if control_id in CONDITIONAL else "Applicable"


def rationale_for(control_id):
    if control_id in CONDITIONAL:
        return "Anvendeligheden afhænger af scope; dokumentér enten anvendelse eller begrundet udeladelse."
    return "Foreslået anvendelig; endelig beslutning afhænger af scope og risikovurdering."


def main():
    assert [row[0] for row in CONTROLS] == EXPECTED_IDS
    assert len(CONTROLS) == 93
    assert len({row[0] for row in CONTROLS}) == 93
    assert Counter(category(row[0]) for row in CONTROLS) == {"5": 37, "6": 8, "7": 14, "8": 34}

    base = Path(__file__).resolve().parent
    fieldnames = [
        "control_id",
        "control_title",
        "category",
        "proposed_applicability",
        "decision_status",
        "rationale",
        "implementation_requirements",
        "owner_role",
        "implementation_status",
        "target_date",
        "linked_risks",
        "evidence_required",
    ]

    with (base / "statement-of-applicability.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        for control_id, title, implementation, evidence in CONTROLS:
            writer.writerow({
                "control_id": control_id,
                "control_title": title,
                "category": f"A.{category(control_id)} {CATEGORY_NAMES[category(control_id)]}",
                "proposed_applicability": applicability_for(control_id),
                "decision_status": "Afventer ledelsesgodkendelse",
                "rationale": rationale_for(control_id),
                "implementation_requirements": implementation,
                "owner_role": owner_for(control_id),
                "implementation_status": "Ikke implementeret",
                "target_date": "",
                "linked_risks": RISK_LINKS.get(control_id, ""),
                "evidence_required": evidence,
            })

    lines = [
        "# Annex A – implementeringsvejledning",
        "",
        "Denne vejledning dækker alle 93 kontroller i ISO/IEC 27001:2022 Annex A. Kontrol-ID'er og titler følger ISO/IEC 27002:2022-strukturen. Implementeringsteksten er en original skabelon og skal tilpasses organisationen.",
        "",
        "Statement of Applicability er et udkast. Hver kontrol skal have en endelig anvendelighedsbeslutning, ejer, frist og dokumentation, før den godkendes.",
        "",
    ]

    current_category = None
    for control_id, title, implementation, evidence in CONTROLS:
        cat = category(control_id)
        if cat != current_category:
            count = Counter(category(row[0]) for row in CONTROLS)[cat]
            lines.extend([f"## A.{cat} {CATEGORY_NAMES[cat]} ({count})", ""])
            current_category = cat
        lines.extend([
            f"### {control_id} {title}",
            "",
            f"- **Foreslået anvendelighed:** {applicability_for(control_id)}",
            f"- **Ejer:** {owner_for(control_id)}",
            f"- **Begrundelse:** {rationale_for(control_id)}",
            f"- **Implementering:** {implementation}",
            f"- **Påkrævet bevis:** {evidence}",
            f"- **Knyttede eksemplerisici:** {RISK_LINKS.get(control_id, 'Ingen')}",
            "",
        ])

    (base / "implementation-guide.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated {len(CONTROLS)} controls")


if __name__ == "__main__":
    main()

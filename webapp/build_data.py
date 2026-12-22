from pathlib import Path
import csv
import json

ROOT = Path(__file__).resolve().parents[1]
WEBAPP = ROOT / 'webapp'
DATA = WEBAPP / 'data'


def read_csv(relative_path):
    with (ROOT / relative_path).open(encoding='utf-8', newline='') as handle:
        return list(csv.DictReader(handle))


def main():
    controls = read_csv('annex-a/statement-of-applicability.csv')
    risks = read_csv('docs/ISMS-06-risk-register.csv')
    actions = read_csv('docs/ISMS-07-risk-treatment-plan.csv')

    for risk in risks:
        risk['actions'] = [action for action in actions if action['risk_id'] == risk['risk_id']]

    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / 'controls.json').write_text(
        json.dumps({'controls': controls}, ensure_ascii=False, indent=2) + '\n',
        encoding='utf-8',
    )
    (DATA / 'risks.json').write_text(
        json.dumps({'risks': risks}, ensure_ascii=False, indent=2) + '\n',
        encoding='utf-8',
    )
    print(f'Wrote {len(controls)} controls and {len(risks)} risks')


if __name__ == '__main__':
    main()

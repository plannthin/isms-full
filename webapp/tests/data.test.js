import test from 'node:test';
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';

const controls = JSON.parse(await readFile(new URL('../data/controls.json', import.meta.url), 'utf8')).controls;
const risks = JSON.parse(await readFile(new URL('../data/risks.json', import.meta.url), 'utf8')).risks;

const expectedIds = [
  ...Array.from({ length: 37 }, (_, index) => `A.5.${index + 1}`),
  ...Array.from({ length: 8 }, (_, index) => `A.6.${index + 1}`),
  ...Array.from({ length: 14 }, (_, index) => `A.7.${index + 1}`),
  ...Array.from({ length: 34 }, (_, index) => `A.8.${index + 1}`),
];

function rating(score) {
  if (score <= 4) return 'Lav';
  if (score <= 9) return 'Medium';
  if (score <= 15) return 'Høj';
  return 'Kritisk';
}

test('data indeholder alle 93 kontroller i korrekt rækkefølge', () => {
  assert.deepEqual(controls.map((control) => control.control_id), expectedIds);
  assert.equal(new Set(controls.map((control) => control.control_id)).size, 93);
});

test('kategorifordelingen er 37, 8, 14 og 34', () => {
  const counts = controls.reduce((accumulator, control) => {
    const category = control.control_id.split('.')[1];
    accumulator[category] = (accumulator[category] || 0) + 1;
    return accumulator;
  }, {});
  assert.deepEqual(counts, { 5: 37, 6: 8, 7: 14, 8: 34 });
});

test('risikoscore og ratings er konsistente', () => {
  for (const risk of risks) {
    assert.equal(Number(risk.inherent_score), Number(risk.likelihood) * Number(risk.impact), risk.risk_id);
    assert.equal(risk.inherent_rating, rating(Number(risk.inherent_score)), risk.risk_id);
    assert.equal(Number(risk.target_score), Number(risk.target_likelihood) * Number(risk.target_impact), risk.risk_id);
    assert.equal(risk.target_rating, rating(Number(risk.target_score)), risk.risk_id);
  }
});

test('knyttede kontroller og handlinger refererer til gyldige data', () => {
  const controlIds = new Set(controls.map((control) => control.control_id));
  for (const risk of risks) {
    for (const controlId of risk.linked_controls.split(';')) {
      assert.ok(controlIds.has(controlId), `${risk.risk_id}: ${controlId}`);
    }
    assert.ok(risk.actions.length > 0, risk.risk_id);
    for (const action of risk.actions) {
      assert.equal(action.risk_id, risk.risk_id);
      for (const controlId of action.control_ids.split(';')) {
        assert.ok(controlIds.has(controlId), `${action.action_id}: ${controlId}`);
      }
    }
  }
});

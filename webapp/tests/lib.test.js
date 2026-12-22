import test from 'node:test';
import assert from 'node:assert/strict';
import { controlsToCsv, filterControls, getRiskSummary, getSummary } from '../lib.js';

const controls = [
  {
    control_id: 'A.5.1',
    control_title: 'Policies for information security',
    category: 'A.5 Organisatoriske kontroller',
    proposed_applicability: 'Applicable',
    implementation_status: 'Ikke implementeret',
    owner_role: 'Øverste ledelse',
    implementation_requirements: 'Godkend politik',
    evidence_required: 'Godkendt politik',
  },
  {
    control_id: 'A.8.5',
    control_title: 'Secure authentication',
    category: 'A.8 Teknologiske kontroller',
    proposed_applicability: 'Conditional',
    implementation_status: 'Ikke implementeret',
    owner_role: 'IT-drift',
    implementation_requirements: 'Anvend MFA',
    evidence_required: 'MFA-test',
  },
];

const risks = [
  { risk_id: 'EX-001', inherent_score: 20, inherent_rating: 'Kritisk' },
  { risk_id: 'EX-003', inherent_score: 12, inherent_rating: 'Høj' },
  { risk_id: 'EX-009', inherent_score: 4, inherent_rating: 'Lav' },
];

test('getSummary tæller kontroller og risici', () => {
  const summary = getSummary(controls, risks);
  assert.equal(summary.totalControls, 2);
  assert.equal(summary.totalRisks, 3);
  assert.equal(summary.byCategory['A.5 Organisatoriske kontroller'], 1);
  assert.equal(summary.byApplicability.Conditional, 1);
  assert.equal(summary.riskByRating.Kritisk, 1);
  assert.deepEqual(summary.highRisks.map((risk) => risk.risk_id), ['EX-001', 'EX-003']);
});

test('filterControls finder på tekst', () => {
  const result = filterControls(controls, { query: 'mfa' });
  assert.deepEqual(result.map((control) => control.control_id), ['A.8.5']);
});

test('filterControls kombinerer filtre', () => {
  const result = filterControls(controls, {
    category: 'A.8 Teknologiske kontroller',
    applicability: 'Conditional',
    status: 'Ikke implementeret',
  });
  assert.deepEqual(result.map((control) => control.control_id), ['A.8.5']);
});

test('getRiskSummary sorterer efter score', () => {
  const summary = getRiskSummary(risks);
  assert.equal(summary.total, 3);
  assert.equal(summary.byRating.Høj, 1);
  assert.deepEqual(summary.highest.map((risk) => risk.inherent_score), [20, 12, 4]);
});

test('controlsToCsv escaper kommaer, citationstegn og linjeskift', () => {
  const csv = controlsToCsv([{
    ...controls[0],
    control_title: 'Politik, "version 1"',
    implementation_requirements: 'Første linje\nAnden linje',
  }]);
  assert.match(csv, /"Politik, ""version 1"""/);
  assert.match(csv, /"Første linje\nAnden linje"/);
});

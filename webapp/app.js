import { controlsToCsv, filterControls, getRiskSummary, getSummary } from './lib.js';

const state = { controls: [], risks: [] };
const byId = (id) => document.getElementById(id);

function escapeHtml(value) {
  return String(value ?? '')
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;')
    .replaceAll("'", '&#039;');
}

function ratingClass(rating) {
  return `rating-${escapeHtml(rating)}`;
}

function showView(view) {
  document.querySelectorAll('.view').forEach((section) => {
    section.hidden = section.id !== `view-${view}`;
  });
  document.querySelectorAll('.tab').forEach((tab) => {
    tab.classList.toggle('active', tab.dataset.view === view);
  });
}

function renderSummary() {
  const summary = getSummary(state.controls, state.risks);
  const cards = [
    ['Kontroller', summary.totalControls],
    ['Eksemplerisici', summary.totalRisks],
    ['Kritiske risici', summary.riskByRating.Kritisk || 0],
    ['Betingede kontroller', summary.byApplicability.Conditional || 0],
  ];
  byId('summary-cards').innerHTML = cards.map(([label, value]) => `
    <div class="card"><span class="value">${value}</span><span class="label">${escapeHtml(label)}</span></div>
  `).join('');

  byId('high-risk-list').innerHTML = summary.highRisks.length
    ? `<div class="table-wrap"><table><thead><tr><th>ID</th><th>Risiko</th><th>Score</th><th>Niveau</th></tr></thead><tbody>${summary.highRisks.map((risk) => `
        <tr>
          <td>${escapeHtml(risk.risk_id)}</td>
          <td>${escapeHtml(risk.risk_title)}</td>
          <td>${risk.inherent_score}</td>
          <td class="${ratingClass(risk.inherent_rating)}">${escapeHtml(risk.inherent_rating)}</td>
        </tr>`).join('')}</tbody></table></div>`
    : '<p class="muted">Ingen eksemplerisici.</p>';
}

function populateFilters() {
  const categories = [...new Set(state.controls.map((control) => control.category))].sort();
  byId('filter-category').innerHTML = '<option value="">Alle</option>' + categories.map((category) => `
    <option value="${escapeHtml(category)}">${escapeHtml(category)}</option>
  `).join('');
}

function renderControls() {
  const filters = {
    query: byId('control-search').value,
    category: byId('filter-category').value,
    applicability: byId('filter-applicability').value,
    status: byId('filter-status').value,
  };
  const controls = filterControls(state.controls, filters);
  byId('control-count').textContent = `${controls.length} af ${state.controls.length} kontroller`;
  byId('controls-body').innerHTML = controls.map((control) => `
    <tr data-id="${escapeHtml(control.control_id)}">
      <td>${escapeHtml(control.control_id)}</td>
      <td>${escapeHtml(control.control_title)}</td>
      <td>${escapeHtml(control.category)}</td>
      <td>${escapeHtml(control.proposed_applicability)}</td>
      <td>${escapeHtml(control.implementation_status)}</td>
      <td>${escapeHtml(control.owner_role)}</td>
    </tr>
  `).join('');
}

function showControlDetail(controlId) {
  const control = state.controls.find((item) => item.control_id === controlId);
  if (!control) return;
  const detail = byId('control-detail');
  detail.innerHTML = `
    <h3>${escapeHtml(control.control_id)} ${escapeHtml(control.control_title)}</h3>
    <dl>
      <dt>Kategori</dt><dd>${escapeHtml(control.category)}</dd>
      <dt>Ejer</dt><dd>${escapeHtml(control.owner_role)}</dd>
      <dt>Anvendelighed</dt><dd>${escapeHtml(control.proposed_applicability)}</dd>
      <dt>Beslutning</dt><dd>${escapeHtml(control.decision_status)}</dd>
      <dt>Begrundelse</dt><dd>${escapeHtml(control.rationale)}</dd>
      <dt>Implementering</dt><dd>${escapeHtml(control.implementation_requirements)}</dd>
      <dt>Påkrævet bevis</dt><dd>${escapeHtml(control.evidence_required)}</dd>
      <dt>Knyttede risici</dt><dd>${escapeHtml(control.linked_risks || 'Ingen')}</dd>
    </dl>
  `;
  detail.hidden = false;
}

function renderRisks() {
  const summary = getRiskSummary(state.risks);
  const cards = [
    ['Eksemplerisici', summary.total],
    ['Kritiske', summary.byRating.Kritisk || 0],
    ['Høje', summary.byRating.Høj || 0],
    ['Medium', summary.byRating.Medium || 0],
  ];
  byId('risk-summary').innerHTML = cards.map(([label, value]) => `
    <div class="card"><span class="value">${value}</span><span class="label">${escapeHtml(label)}</span></div>
  `).join('');

  byId('risks-body').innerHTML = state.risks.map((risk) => `
    <tr data-id="${escapeHtml(risk.risk_id)}">
      <td>${escapeHtml(risk.risk_id)}</td>
      <td>${escapeHtml(risk.risk_title)}</td>
      <td>${risk.inherent_score}</td>
      <td class="${ratingClass(risk.inherent_rating)}">${escapeHtml(risk.inherent_rating)}</td>
      <td>${risk.target_score}</td>
      <td>${escapeHtml(risk.risk_owner)}</td>
    </tr>
  `).join('');
}

function showRiskDetail(riskId) {
  const risk = state.risks.find((item) => item.risk_id === riskId);
  if (!risk) return;
  const detail = byId('risk-detail');
  const actions = risk.actions?.length
    ? `<table><thead><tr><th>Handling</th><th>Ansvarlig</th><th>Verifikation</th></tr></thead><tbody>${risk.actions.map((action) => `
        <tr><td>${escapeHtml(action.action)}</td><td>${escapeHtml(action.owner_role)}</td><td>${escapeHtml(action.verification_method)}</td></tr>
      `).join('')}</tbody></table>`
    : '<p class="muted">Ingen handlinger registreret.</p>';
  detail.innerHTML = `
    <h3>${escapeHtml(risk.risk_id)} ${escapeHtml(risk.risk_title)}</h3>
    <p>${escapeHtml(risk.description)}</p>
    <dl>
      <dt>Aktiver</dt><dd>${escapeHtml(risk.assets)}</dd>
      <dt>Trusler</dt><dd>${escapeHtml(risk.threats)}</dd>
      <dt>Sårbarheder</dt><dd>${escapeHtml(risk.vulnerabilities)}</dd>
      <dt>Eksisterende kontroller</dt><dd>${escapeHtml(risk.existing_controls)}</dd>
      <dt>Iboende risiko</dt><dd>${risk.inherent_score} (${escapeHtml(risk.inherent_rating)})</dd>
      <dt>Mål for restrisiko</dt><dd>${risk.target_score} (${escapeHtml(risk.target_rating)})</dd>
      <dt>Kontroller</dt><dd>${escapeHtml(risk.linked_controls)}</dd>
    </dl>
    <h4>Behandlingsplan</h4>
    ${actions}
  `;
  detail.hidden = false;
}

function renderSoA() {
  byId('soa-body').innerHTML = state.controls.map((control) => `
    <tr>
      <td>${escapeHtml(control.control_id)}</td>
      <td>${escapeHtml(control.proposed_applicability)}</td>
      <td>${escapeHtml(control.decision_status)}</td>
      <td>${escapeHtml(control.implementation_status)}</td>
      <td>${escapeHtml(control.target_date || '—')}</td>
      <td>${escapeHtml(control.linked_risks || '—')}</td>
    </tr>
  `).join('');
}

function downloadSoA() {
  const blob = new Blob([controlsToCsv(state.controls)], { type: 'text/csv;charset=utf-8' });
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = 'statement-of-applicability.csv';
  link.click();
  URL.revokeObjectURL(url);
}

async function init() {
  try {
    const [controlsResponse, risksResponse] = await Promise.all([
      fetch('./data/controls.json'),
      fetch('./data/risks.json'),
    ]);
    if (!controlsResponse.ok || !risksResponse.ok) throw new Error('Data kunne ikke indlæses');
    const controlsData = await controlsResponse.json();
    const risksData = await risksResponse.json();
    state.controls = controlsData.controls;
    state.risks = risksData.risks;

    populateFilters();
    renderSummary();
    renderControls();
    renderRisks();
    renderSoA();
  } catch (error) {
    byId('summary-cards').innerHTML = `<p class="muted">${escapeHtml(error.message)}</p>`;
  }
}

document.querySelectorAll('.tab').forEach((tab) => {
  tab.addEventListener('click', () => showView(tab.dataset.view));
});

for (const id of ['control-search', 'filter-category', 'filter-applicability', 'filter-status']) {
  byId(id).addEventListener(id === 'control-search' ? 'input' : 'change', renderControls);
}

byId('controls-body').addEventListener('click', (event) => {
  const row = event.target.closest('tr[data-id]');
  if (row) showControlDetail(row.dataset.id);
});

byId('risks-body').addEventListener('click', (event) => {
  const row = event.target.closest('tr[data-id]');
  if (row) showRiskDetail(row.dataset.id);
});

byId('download-soa').addEventListener('click', downloadSoA);
byId('print-soa').addEventListener('click', () => window.print());

init();

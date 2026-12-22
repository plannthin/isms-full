export function getSummary(controls, risks) {
  const byCategory = {};
  const byApplicability = {};
  const byStatus = {};
  const riskByRating = { Lav: 0, Medium: 0, Høj: 0, Kritisk: 0 };

  for (const control of controls) {
    byCategory[control.category] = (byCategory[control.category] || 0) + 1;
    byApplicability[control.proposed_applicability] = (byApplicability[control.proposed_applicability] || 0) + 1;
    byStatus[control.implementation_status] = (byStatus[control.implementation_status] || 0) + 1;
  }

  for (const risk of risks) {
    riskByRating[risk.inherent_rating] = (riskByRating[risk.inherent_rating] || 0) + 1;
  }

  return {
    totalControls: controls.length,
    totalRisks: risks.length,
    byCategory,
    byApplicability,
    byStatus,
    riskByRating,
    highRisks: risks
      .filter((risk) => risk.inherent_score >= 10)
      .sort((a, b) => b.inherent_score - a.inherent_score),
  };
}

export function filterControls(controls, filters = {}) {
  const query = (filters.query || '').trim().toLowerCase();

  return controls.filter((control) => {
    if (filters.category && control.category !== filters.category) return false;
    if (filters.applicability && control.proposed_applicability !== filters.applicability) return false;
    if (filters.status && control.implementation_status !== filters.status) return false;

    if (query) {
      const haystack = [
        control.control_id,
        control.control_title,
        control.owner_role,
        control.implementation_requirements,
        control.evidence_required,
      ].join(' ').toLowerCase();
      if (!haystack.includes(query)) return false;
    }

    return true;
  });
}

export function getRiskSummary(risks) {
  const byRating = { Lav: 0, Medium: 0, Høj: 0, Kritisk: 0 };
  for (const risk of risks) {
    byRating[risk.inherent_rating] = (byRating[risk.inherent_rating] || 0) + 1;
  }
  return {
    total: risks.length,
    byRating,
    highest: [...risks].sort((a, b) => b.inherent_score - a.inherent_score),
  };
}

function escapeCsv(value) {
  const text = String(value ?? '');
  if (/[",\n\r]/.test(text)) {
    return `"${text.replaceAll('"', '""')}"`;
  }
  return text;
}

export function controlsToCsv(controls) {
  const columns = [
    'control_id',
    'control_title',
    'category',
    'proposed_applicability',
    'decision_status',
    'rationale',
    'implementation_requirements',
    'owner_role',
    'implementation_status',
    'target_date',
    'linked_risks',
    'evidence_required',
  ];
  const header = columns.join(',');
  const rows = controls.map((control) => columns.map((column) => escapeCsv(control[column])).join(','));
  return [header, ...rows].join('\n');
}

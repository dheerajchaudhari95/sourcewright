const fs = require('fs');

function verdictBadge(type) {
  const map = {
    Make: {
      cls: 'doc-verdict-badge--make',
      svg: '<svg width="10" height="10" viewBox="0 0 12 12" aria-hidden="true"><polygon points="6,1 11,10 1,10" fill="currentColor"/></svg>'
    },
    Buy: {
      cls: 'doc-verdict-badge--buy',
      svg: '<svg width="10" height="10" viewBox="0 0 12 12" aria-hidden="true"><circle cx="6" cy="6" r="4.5" fill="currentColor"/></svg>'
    },
    Hybrid: {
      cls: 'doc-verdict-badge--hybrid',
      svg: '<svg width="10" height="10" viewBox="0 0 12 12" aria-hidden="true"><polygon points="6,1 11,6 6,11 1,6" fill="currentColor"/></svg>'
    }
  };
  const v = map[type];
  return `<span class="doc-verdict-badge ${v.cls}">${v.svg}<span>${type}</span></span>`;
}

function confidenceMeter(level) {
  const count = level === 'High' ? 3 : level === 'Medium' ? 2 : 1;
  const bars = [1, 2, 3].map(i => `<span class="doc-confidence__bar ${i <= count ? 'doc-confidence__bar--on' : ''}"></span>`).join('');
  return `<span class="doc-confidence"><span class="doc-confidence__bars" aria-hidden="true">${bars}</span><span>${level} confidence</span></span>`;
}

function runningHeader() {
  return `
    <div class="doc-running-header">
      <span class="doc-running-header__title">Sourcing Blueprint</span>
      <span>Kalyan Woodcraft Pvt. Ltd.</span>
    </div>`;
}

function runningFooter(pageNum) {
  return `
    <div class="doc-running-footer">
      <div class="doc-running-footer__top">
        <span>Sourcewright Advisory | Confidential, prepared for the named client only</span>
        <span>Page ${pageNum} of 12</span>
      </div>
      <div class="doc-running-footer__disclosure">Sample for a fictional client, Kalyan Woodcraft Pvt. Ltd. Figures are illustrative.</div>
    </div>`;
}

function rangeChartSvg(stageTitle, unit, axisMin, axisMax, rows) {
  // SVG viewBox 660 x 118
  const left = 135;
  const right = 545;
  const width = right - left;
  const scale = (val) => left + ((val - axisMin) / (axisMax - axisMin)) * width;

  const ticks = [axisMin, Math.round((axisMin + axisMax) / 2), axisMax];
  const tickLines = ticks.map(t => {
    const x = scale(t).toFixed(1);
    return `
      <line x1="${x}" y1="14" x2="${x}" y2="92" stroke="#D9D4C9" stroke-width="1"/>
      <text x="${x}" y="108" text-anchor="middle" font-family="Inter, sans-serif" font-size="9" fill="#5B6460">Rs ${t.toLocaleString('en-IN')}</text>`;
  }).join('');

  const bars = rows.map((r, idx) => {
    const y = 26 + idx * 24;
    const x1 = scale(r.min);
    const x2 = scale(r.max);
    const w = Math.max(4, x2 - x1);
    const isMake = r.label.startsWith('Make');
    const isBuy = r.label.startsWith('Buy');
    const fill = isMake ? '#12372F' : (isBuy ? '#2F4A6B' : '#A65A22');
    const textCol = r.recommended ? (isMake ? '#12372F' : (isBuy ? '#2F4A6B' : '#853F12')) : '#14201C';
    const weight = r.recommended ? '700' : '400';
    const labelSuffix = r.recommended ? ' (Recommended)' : '';
    return `
      <text x="0" y="${y + 4}" font-family="Inter, sans-serif" font-size="10" font-weight="${weight}" fill="${textCol}">${r.label}</text>
      <line x1="${left}" y1="${y}" x2="${right}" y2="${y}" stroke="#E9F0ED" stroke-width="2"/>
      <rect x="${x1.toFixed(1)}" y="${y - 5}" width="${w.toFixed(1)}" height="10" rx="2" fill="${fill}"/>
      <text x="${right + 10}" y="${y + 4}" font-family="Inter, sans-serif" font-size="9" font-weight="${weight}" fill="${textCol}">Rs ${r.min.toLocaleString('en-IN')} to ${r.max.toLocaleString('en-IN')}${labelSuffix}</text>`;
  }).join('');

  const ariaSummary = `${stageTitle} cost comparison (${unit}): ` + rows.map(r => `${r.label} Rs ${r.min} to ${r.max}${r.recommended ? ' (recommended)' : ''}`).join('; ') + '.';

  return `
    <div class="doc-chart-wrap">
      <svg viewBox="0 0 660 116" role="img" aria-label="${ariaSummary}">
        ${tickLines}
        ${bars}
      </svg>
    </div>`;
}

function stagePageHtml(cfg) {
  return `
    <section class="doc-page" id="page-${cfg.page}">
      <div class="doc-watermark" aria-hidden="true">SAMPLE</div>
      ${runningHeader()}
      <div class="doc-content">
        <div class="doc-eyebrow">STAGE ${cfg.stageNum} OF 6</div>
        <h2 class="doc-h2">${cfg.title}</h2>

        <div class="doc-verdict-box">
          <div class="doc-verdict-box__meta">
            ${verdictBadge(cfg.verdict)}
            ${confidenceMeter(cfg.confidence)}
          </div>
          <p class="doc-verdict-box__rec">${cfg.recommendation}</p>
        </div>

        <h3 class="doc-h3">Why</h3>
        <div class="doc-cols-3">
          <div class="doc-col-block">
            <h3 class="doc-h3" style="font-size: 10pt; line-height: 14pt;">Strategic fit</h3>
            <p class="doc-p" style="font-size: 9pt; line-height: 13pt;">${cfg.whyFit}</p>
          </div>
          <div class="doc-col-block">
            <h3 class="doc-h3" style="font-size: 10pt; line-height: 14pt;">Total cost of ownership</h3>
            <p class="doc-p" style="font-size: 9pt; line-height: 13pt;">${cfg.whyCost}</p>
          </div>
          <div class="doc-col-block">
            <h3 class="doc-h3" style="font-size: 10pt; line-height: 14pt;">Risk and flexibility</h3>
            <p class="doc-p" style="font-size: 9pt; line-height: 13pt;">${cfg.whyRisk}</p>
          </div>
        </div>

        <h3 class="doc-h3">The numbers (${cfg.unit})</h3>
        ${rangeChartSvg(cfg.title, cfg.unit, cfg.axisMin, cfg.axisMax, cfg.rows)}
        <div class="doc-table-wrap">
          <table class="doc-table doc-table--stack">
            <thead>
              <tr>
                <th scope="col">Model</th>
                <th scope="col" class="num">Cost range</th>
                <th scope="col">Key note</th>
              </tr>
            </thead>
            <tbody>
              ${cfg.rows.map(r => `
                <tr class="${r.recommended ? 'doc-row--recommended' : ''}">
                  <th scope="row">${r.label}${r.recommended ? ' (recommended)' : ''}</th>
                  <td class="num" data-label="Cost range">Rs ${r.min.toLocaleString('en-IN')} to ${r.max.toLocaleString('en-IN')}</td>
                  <td data-label="Key note">${r.note}</td>
                </tr>`).join('')}
            </tbody>
          </table>
        </div>
        <p class="doc-p--small">${cfg.costFootnote}</p>

        <div class="doc-cols-2" style="margin-top: 6px;">
          <div class="doc-col-block">
            <h3 class="doc-h3" style="font-size: 10.5pt; line-height: 14pt;">What to do first</h3>
            <ul class="doc-list" style="font-size: 9pt; line-height: 13pt;">
              ${cfg.firstActions.map(a => `<li>${a}</li>`).join('')}
            </ul>
          </div>
          <div class="doc-col-block">
            <h3 class="doc-h3" style="font-size: 10.5pt; line-height: 14pt;">Revisit when</h3>
            <ul class="doc-list" style="font-size: 9pt; line-height: 13pt;">
              ${cfg.triggers.map(t => `<li>${t}</li>`).join('')}
            </ul>
          </div>
        </div>

        ${cfg.confidenceNote ? `<div class="doc-note"><strong>What would raise our confidence:</strong> ${cfg.confidenceNote}</div>` : ''}
      </div>
      ${runningFooter(cfg.page)}
    </section>`;
}

const stageConfigs = [
  {
    page: 5,
    stageNum: 1,
    title: 'Stage 1: Component production',
    verdict: 'Hybrid',
    confidence: 'High',
    recommendation: 'Recommendation: buy standard turned and machined parts from nearby specialist units, and keep signature carved and high-skill joinery components in-house.',
    whyFit: 'Carved rails, cabriole legs and signature joinery define Kalyan Woodcraft\'s catalogue. Commodity panel cutting and simple turned spindles do not differentiate the brand.',
    whyCost: 'Buying standard parts avoids adding a second CNC router and frees two skilled carpenters for complex work. Freight from nearby Saharanpur units adds minimal cost.',
    whyRisk: 'Standard parts are available from multiple local workshops within 15 km, keeping switching risk low while protecting proprietary designs in-house.',
    unit: 'Rs per furniture set, illustrative',
    axisMin: 3500,
    axisMax: 5600,
    rows: [
      { label: 'Make all', min: 4600, max: 5400, recommended: false, note: 'Requires new CNC capacity and extra timber handling' },
      { label: 'Buy all', min: 4100, max: 5000, recommended: false, note: 'Rework risk on custom carved pieces; slower sampling' },
      { label: 'Hybrid', min: 3850, max: 4550, recommended: true, note: 'Carved parts in-house; turned and panel parts bought locally' }
    ],
    costFootnote: 'Illustrative conversion cost per furniture set, excluding raw timber. A set is one bed, two bedside tables and one wardrobe.',
    firstActions: [
      'Separate the top 30 SKUs into signature carved parts versus standard turned or panel parts.',
      'Qualify two local machining units with fixed tolerance sheets and weekly batch schedules.'
    ],
    triggers: [
      'Carved component lead time exceeds 10 working days for two consecutive months.',
      'Standardised SKU volume rises above 85% of monthly production.'
    ],
    confidenceNote: ''
  },
  {
    page: 6,
    stageNum: 2,
    title: 'Stage 2: Finishing',
    verdict: 'Make',
    confidence: 'High',
    recommendation: 'Recommendation: keep all staining, polishing and topcoat finishing in-house under direct supervisor sign-off.',
    whyFit: 'Finish quality is the brand\'s strongest signal to dealers and online buyers. Shade consistency across multi-piece bedroom and dining sets cannot be delegated.',
    whyCost: 'External finishing quotes appear Rs 150 to 250 lower per set on labour, but transit scuffing and shade-mismatch rework erase the apparent saving.',
    whyRisk: 'Moving unfinished timber between units increases moisture exposure and creates bottlenecks before assembly and dispatch.',
    unit: 'Rs per furniture set, illustrative',
    axisMin: 2200,
    axisMax: 3600,
    rows: [
      { label: 'Make all', min: 2600, max: 3150, recommended: true, note: 'Protects signature polish and colour consistency' },
      { label: 'Buy all', min: 2550, max: 3400, recommended: false, note: 'High rework and touch-up cost after transit' },
      { label: 'Hybrid', min: 2750, max: 3350, recommended: false, note: 'Split batches create shade mismatch across sets' }
    ],
    costFootnote: 'Illustrative conversion cost per furniture set, excluding raw timber. A set is one bed, two bedside tables and one wardrobe.',
    firstActions: [
      'Document standard shade cards and cure-time checks for the top four polish finishes.',
      'Schedule preventive filter maintenance on the main spray booth to avoid dust rework.'
    ],
    triggers: [
      'Monthly output crosses 850 orders and spray booth utilisation exceeds 90%.',
      'Finish-related dealer rejections rise above 2% of dispatched units.'
    ],
    confidenceNote: ''
  },
  {
    page: 7,
    stageNum: 3,
    title: 'Stage 3: Assembly',
    verdict: 'Make',
    confidence: 'Medium',
    recommendation: 'Recommendation: keep assembly in-house and standardise end-of-line dimensional and hardware checks.',
    whyFit: 'With 30% made-to-order pieces, assemblers frequently adjust tenons, hinges and level tolerances. Outsourced assembly struggles with non-standard specifications.',
    whyCost: 'In-house assembly keeps unit cost predictable. External contractors quote lower base rates but charge extra for custom adjustments and pre-dispatch repairs.',
    whyRisk: 'Outsourcing assembly weakens quality feedback to the component and finishing teams, delaying root-cause fixes.',
    unit: 'Rs per furniture set, illustrative',
    axisMin: 1200,
    axisMax: 2200,
    rows: [
      { label: 'Make all', min: 1450, max: 1850, recommended: true, note: 'Handles custom dimensions and hardware fitting cleanly' },
      { label: 'Buy all', min: 1350, max: 2050, recommended: false, note: 'Higher defect rate on made-to-order units' },
      { label: 'Hybrid', min: 1500, max: 1950, recommended: false, note: 'Double supervision and part-kitting overhead' }
    ],
    costFootnote: 'Illustrative conversion cost per furniture set, excluding raw timber. A set is one bed, two bedside tables and one wardrobe.',
    firstActions: [
      'Introduce a 5-point final assembly checklist before pieces move to packing.',
      'Track assembly hours separately for standard versus made-to-order SKUs.'
    ],
    triggers: [
      'Share of made-to-order products falls below 20% of monthly volume.',
      'Assembly floor space blocks finishing outflow for three consecutive weeks.'
    ],
    confidenceNote: 'Recording actual assembly minutes per SKU for 30 days would raise confidence from Medium to High.'
  },
  {
    page: 8,
    stageNum: 4,
    title: 'Stage 4: Warehousing',
    verdict: 'Buy',
    confidence: 'Low',
    recommendation: 'Recommendation: use third-party shared storage near Delhi NCR for finished-goods overflow and online dispatch stock, while keeping only buffer stock in Saharanpur.',
    whyFit: 'Storage does not differentiate Kalyan Woodcraft\'s furniture. Holding finished inventory close to Delhi NCR dealers and online buyers speeds dispatch.',
    whyCost: 'Expanding owned godown space carries fixed rent year-round despite seasonal peaks. Pay-per-bay third-party storage converts fixed overhead into variable cost.',
    whyRisk: 'Shared warehousing avoids multi-year lease lock-in if online order share grows faster than dealer orders.',
    unit: 'Rs per order stored, illustrative',
    axisMin: 600,
    axisMax: 1500,
    rows: [
      { label: 'Make all', min: 950, max: 1350, recommended: false, note: 'Under-used off-peak space and extra handling at Saharanpur' },
      { label: 'Buy all', min: 720, max: 1020, recommended: true, note: 'Variable Delhi NCR 3PL bay rental reduces dead space' },
      { label: 'Hybrid', min: 840, max: 1180, recommended: false, note: 'Splitting small stock increases inter-warehouse transfers' }
    ],
    costFootnote: 'Illustrative storage and handling cost per finished order stored for an average 14-day dwell.',
    firstActions: [
      'Compile a 12-month cost sheet for the Saharanpur godown including rent, security and handling.',
      'Trial one Delhi NCR shared warehouse bay for fast-moving online SKUs.'
    ],
    triggers: [
      'Online share of orders rises above 30% of monthly volume.',
      'Finished-goods dwell time at Saharanpur exceeds 18 days on average.'
    ],
    confidenceNote: 'Current internal storage costs and peak festive stock figures were not provided; sharing them would raise confidence.'
  },
  {
    page: 9,
    stageNum: 5,
    title: 'Stage 5: Delivery and installation',
    verdict: 'Hybrid',
    confidence: 'Medium',
    recommendation: 'Recommendation: keep delivery and installation in-house within about 60 km of Delhi NCR, and use two vetted third-party partners for all other regions. Do not move to a fully outsourced model.',
    whyFit: 'Delivery and installation is where customers judge the brand. Damaged or poorly assembled furniture is the top source of complaints, so control matters near the core market.',
    whyCost: 'Third-party delivery looks cheaper on freight alone (Rs 2,200 to 2,900 vs Rs 2,400 to 3,000 hybrid). Higher damage and rework (Rs 270 to 450) erase most of the gap once counted.',
    whyRisk: 'Outer-region volume is small and uneven. Building own crews there would carry fixed cost with low utilisation, so vetted partners are the safer choice.',
    unit: 'Rs per order, illustrative',
    axisMin: 2000,
    axisMax: 3800,
    rows: [
      { label: 'Make all', min: 2900, max: 3600, recommended: false, note: 'Damage/rework Rs 135 to 225; crews idle in outer regions' },
      { label: 'Buy all', min: 2200, max: 2900, recommended: false, note: 'Damage/rework Rs 270 to 450; cheapest on freight, highest damage' },
      { label: 'Hybrid', min: 2400, max: 3000, recommended: true, note: 'Damage/rework Rs 180 to 300; best total cost and control' }
    ],
    costFootnote: 'Cost ranges are illustrative and based on information supplied by the client and typical rates assumed for this example.',
    firstActions: [
      'Pilot two vetted delivery partners in two outer regions for 60 days.',
      'Track damage rate and on-time delivery weekly before expanding partner coverage.'
    ],
    triggers: [
      'Orders outside own-crew zone rise above 35% of monthly volume.',
      'Damage rate on deliveries exceeds 3% for two consecutive months.'
    ],
    confidenceNote: 'Transport quotes for outer regions were estimates; firm 60-day pilot invoices will raise confidence to High.'
  },
  {
    page: 10,
    stageNum: 6,
    title: 'Stage 6: After-sales service',
    verdict: 'Make',
    confidence: 'High',
    recommendation: 'Recommendation: keep after-sales repairs, warranty visits and spare hardware stock in-house.',
    whyFit: 'Fast, reliable repair visits protect dealer trust and prevent minor hinge or polish issues from turning into full returns.',
    whyCost: 'At 640 orders a month, warranty calls are manageable with two trained technicians who also assist with local installations.',
    whyRisk: 'Third-party service networks lack matching polish materials and brand accountability, lengthening resolution times.',
    unit: 'Rs per order served, illustrative',
    axisMin: 300,
    axisMax: 780,
    rows: [
      { label: 'Make all', min: 380, max: 520, recommended: true, note: 'Fast response protects dealer goodwill and repeat orders' },
      { label: 'Buy all', min: 450, max: 720, recommended: false, note: 'Slow external visits risk dealer complaints and returns' },
      { label: 'Hybrid', min: 430, max: 640, recommended: false, note: 'Shared spare parts inventory adds delay on calls' }
    ],
    costFootnote: 'Illustrative post-delivery service cost averaged across all orders, covering warranty visits and spare hardware.',
    firstActions: [
      'Pre-pack standard touch-up and hardware kits for the two service technicians.',
      'Log every warranty visit by root cause (component, finish, assembly or transit).'
    ],
    triggers: [
      'Active dealer count grows beyond 180 or outside northern India.',
      'Average warranty ticket closure time exceeds 7 working days.'
    ],
    confidenceNote: ''
  }
];

const html = `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Sample Sourcing Blueprint Document | Kalyan Woodcraft Pvt. Ltd. | Sourcewright Advisory</title>
  <meta name="description" content="Complete 12-page sample Sourcing Blueprint for Kalyan Woodcraft Pvt. Ltd., Saharanpur.">
  <link rel="stylesheet" href="css/tokens.css?v=20261201">
  <link rel="stylesheet" href="css/base.css?v=20261201">
  <link rel="stylesheet" href="css/components.css?v=20261201">
  <link rel="stylesheet" href="css/document.css?v=20261201">
  <script>
    (function() {
      var p = new URLSearchParams(window.location.search);
      if (p.get('embed') === '1') {
        document.documentElement.classList.add('is-embed');
        var pg = p.get('page');
        if (pg) {
          document.documentElement.setAttribute('data-embed-page', pg);
        }
      }
    })();
  </script>
</head>
<body>
  <div id="utility-bar-mount"></div>
  <div id="header-mount"></div>

  <div class="doc-web-banner" role="region" aria-label="Sample document notice">
    <div class="doc-web-banner__inner">
      <nav class="breadcrumb doc-web-breadcrumb" aria-label="Breadcrumb">
        <a href="index.html">Home</a>
        <span class="breadcrumb__separator">/</span>
        <a href="sample-blueprint.html">Sample Blueprint</a>
        <span class="breadcrumb__separator">/</span>
        <span class="breadcrumb__current">Document</span>
      </nav>
      <span>Sample for a fictional client, Kalyan Woodcraft Pvt. Ltd. Figures are illustrative.</span>
    </div>
  </div>

  <div class="doc-toolbar" role="region" aria-label="Document navigation toolbar">
    <div class="doc-toolbar__inner">
      <div class="doc-toolbar__left">
        <a href="sample-blueprint.html" class="doc-toolbar__back">&larr; Back to the sample blueprint overview</a>
        <label for="doc-jump-select" class="doc-toolbar__jump-label">Jump to page:</label>
        <select id="doc-jump-select" class="doc-toolbar__select">
          <option value="page-1">1. Cover</option>
          <option value="page-2">2. Contents and how to read</option>
          <option value="page-3">3. Executive summary</option>
          <option value="page-4">4. Client snapshot and method</option>
          <option value="page-5">5. Stage 1: Component production</option>
          <option value="page-6">6. Stage 2: Finishing</option>
          <option value="page-7">7. Stage 3: Assembly</option>
          <option value="page-8">8. Stage 4: Warehousing</option>
          <option value="page-9">9. Stage 5: Delivery and installation</option>
          <option value="page-10">10. Stage 6: After-sales service</option>
          <option value="page-11">11. 90-day roadmap</option>
          <option value="page-12">12. Assumptions, revisit schedule and sign-off</option>
        </select>
      </div>
      <a href="contact.html" class="btn btn--primary" style="min-height: 36px; padding: 6px 14px; font-size: 13px;">Book a free 30-minute call</a>
    </div>
  </div>

  <main id="main-content" class="doc-viewer">
    <h1 class="sr-only">Sample Sourcing Blueprint: Kalyan Woodcraft Pvt. Ltd., Saharanpur</h1>

    <!-- PAGE 1: COVER -->
    <section class="doc-page doc-page--cover" id="page-1">
      <div class="doc-watermark" aria-hidden="true">SAMPLE</div>
      <div class="doc-cover-band">
        <span class="doc-cover-wordmark">Sourcewright</span>
        <span class="doc-cover-tag">Independent Sourcing Advisory</span>
      </div>
      <div class="doc-content">
        <div class="doc-eyebrow">CLIENT DELIVERABLE (SAMPLE)</div>
        <h2 class="doc-cover-title">Sourcing Blueprint</h2>
        <p class="doc-cover-subtitle">A clear position on every stage of your operation</p>

        <div class="doc-cover-stages" aria-label="Six operational stages">
          <div class="doc-cover-stage-item"><span class="doc-cover-stage-num">01</span>Component production</div>
          <div class="doc-cover-stage-item"><span class="doc-cover-stage-num">02</span>Finishing</div>
          <div class="doc-cover-stage-item"><span class="doc-cover-stage-num">03</span>Assembly</div>
          <div class="doc-cover-stage-item"><span class="doc-cover-stage-num">04</span>Warehousing</div>
          <div class="doc-cover-stage-item"><span class="doc-cover-stage-num">05</span>Delivery &amp; installation</div>
          <div class="doc-cover-stage-item"><span class="doc-cover-stage-num">06</span>After-sales service</div>
        </div>

        <h3 class="doc-h3">Document details</h3>
        <div class="doc-table-wrap">
          <table class="doc-table">
            <tbody>
              <tr><th scope="row" style="width: 180px;">Prepared for</th><td>Kalyan Woodcraft Pvt. Ltd., Saharanpur</td></tr>
              <tr><th scope="row">Prepared by</th><td>Sourcewright Advisory Pvt. Ltd.</td></tr>
              <tr><th scope="row">Engagement</th><td>Sourcing Diagnostic</td></tr>
              <tr><th scope="row">Issued</th><td>15 October 2026</td></tr>
              <tr><th scope="row">Reference</th><td>SB-2026-S01</td></tr>
              <tr><th scope="row">Version</th><td>1.0</td></tr>
            </tbody>
          </table>
        </div>
      </div>
      ${runningFooter(1)}
    </section>

    <!-- PAGE 2: CONTENTS AND HOW TO READ -->
    <section class="doc-page" id="page-2">
      <div class="doc-watermark" aria-hidden="true">SAMPLE</div>
      ${runningHeader()}
      <div class="doc-content">
        <div class="doc-eyebrow">GUIDE</div>
        <h2 class="doc-h2">Contents and how to read this document</h2>

        <h3 class="doc-h3">Contents</h3>
        <ol class="doc-toc">
          <li><a href="#page-1"><span>1. Cover and document details</span><span class="doc-toc__page">Page 1</span></a></li>
          <li><a href="#page-2"><span>2. Contents and how to read this document</span><span class="doc-toc__page">Page 2</span></a></li>
          <li><a href="#page-3"><span>3. Executive summary</span><span class="doc-toc__page">Page 3</span></a></li>
          <li><a href="#page-4"><span>4. Client snapshot and method</span><span class="doc-toc__page">Page 4</span></a></li>
          <li><a href="#page-5"><span>5. Stage 1: Component production (Hybrid, High)</span><span class="doc-toc__page">Page 5</span></a></li>
          <li><a href="#page-6"><span>6. Stage 2: Finishing (Make, High)</span><span class="doc-toc__page">Page 6</span></a></li>
          <li><a href="#page-7"><span>7. Stage 3: Assembly (Make, Medium)</span><span class="doc-toc__page">Page 7</span></a></li>
          <li><a href="#page-8"><span>8. Stage 4: Warehousing (Buy, Low)</span><span class="doc-toc__page">Page 8</span></a></li>
          <li><a href="#page-9"><span>9. Stage 5: Delivery and installation (Hybrid, Medium)</span><span class="doc-toc__page">Page 9</span></a></li>
          <li><a href="#page-10"><span>10. Stage 6: After-sales service (Make, High)</span><span class="doc-toc__page">Page 10</span></a></li>
          <li><a href="#page-11"><span>11. First 90 days roadmap</span><span class="doc-toc__page">Page 11</span></a></li>
          <li><a href="#page-12"><span>12. Assumptions, revisit schedule and sign-off</span><span class="doc-toc__page">Page 12</span></a></li>
        </ol>

        <div class="doc-cols-2">
          <div>
            <h3 class="doc-h3">Verdict legend</h3>
            <p class="doc-p" style="font-size: 9pt; line-height: 13pt;">${verdictBadge('Make')} <strong>Make: do it in-house.</strong> Used when the stage is central to your advantage, or when external supply carries unacceptable quality or control risk.</p>
            <p class="doc-p" style="font-size: 9pt; line-height: 13pt;">${verdictBadge('Buy')} <strong>Buy: use an external partner.</strong> Used when specialist partners can do the work at lower total cost without putting brand or customer trust at risk.</p>
            <p class="doc-p" style="font-size: 9pt; line-height: 13pt;">${verdictBadge('Hybrid')} <strong>Hybrid: split by product, region or volume.</strong> Used when one rule for the whole stage is wrong, such as owning delivery near the factory and partnering far away.</p>
          </div>
          <div>
            <h3 class="doc-h3">Confidence legend</h3>
            <p class="doc-p" style="font-size: 9pt; line-height: 13pt;">${confidenceMeter('High')} Based on figures you supplied and checked against our benchmarks. Act with confidence.</p>
            <p class="doc-p" style="font-size: 9pt; line-height: 13pt;">${confidenceMeter('Medium')} Some figures estimated. Act, and plan to confirm key assumptions.</p>
            <p class="doc-p" style="font-size: 9pt; line-height: 13pt;">${confidenceMeter('Low')} Key data missing. Treat as a starting position and gather the data we list.</p>
          </div>
        </div>

        <div class="doc-cols-2">
          <div class="doc-col-block">
            <h3 class="doc-h3" style="font-size: 10pt; line-height: 13pt;">What revisit triggers are</h3>
            <p class="doc-p" style="font-size: 9pt; line-height: 13pt;">Sourcing decisions go stale when volumes, product mix or supplier rates shift. Revisit triggers are concrete thresholds that tell your team when a verdict should be checked again.</p>
          </div>
          <div class="doc-col-block">
            <h3 class="doc-h3" style="font-size: 10pt; line-height: 13pt;">How cost ranges are built</h3>
            <p class="doc-p" style="font-size: 9pt; line-height: 13pt;">All figures are illustrative per-unit ranges (low to high) combining direct labour or freight with indirect rework, damage, handling and supervision cost.</p>
          </div>
        </div>
      </div>
      ${runningFooter(2)}
    </section>

    <!-- PAGE 3: EXECUTIVE SUMMARY -->
    <section class="doc-page" id="page-3">
      <div class="doc-watermark" aria-hidden="true">SAMPLE</div>
      ${runningHeader()}
      <div class="doc-content">
        <div class="doc-eyebrow">SUMMARY</div>
        <h2 class="doc-h2">Executive summary</h2>

        <p class="doc-p">Kalyan Woodcraft's finishing and after-sales are its strengths and should stay in-house. Delivery is the weakest link: it is the largest source of damage and customer complaints. A hybrid model, using its own crews around Delhi NCR and a vetted partner beyond, gives the best balance of cost and quality.</p>
        <p class="doc-p">In component production, buying standard turned and panel parts frees skilled carpenters for signature carved pieces without adding new machinery. Assembly should remain in-house while made-to-order work stands at 30% of volume.</p>
        <p class="doc-p">Warehousing is the least certain verdict because current storage costs were not available. Gather a 12-month cost sheet for the Saharanpur godown before signing a long-term third-party lease in Delhi NCR.</p>

        <h3 class="doc-h3">Verdicts at a glance</h3>
        <div class="doc-table-wrap">
          <table class="doc-table doc-table--stack">
            <thead>
              <tr>
                <th scope="col">Stage</th>
                <th scope="col">Verdict</th>
                <th scope="col">Confidence</th>
                <th scope="col">One-line reason</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <th scope="row">1. Component production</th>
                <td data-label="Verdict">${verdictBadge('Hybrid')}</td>
                <td data-label="Confidence">${confidenceMeter('High')}</td>
                <td data-label="Reason">Buy standard turned and machined parts. Keep signature carved pieces in-house.</td>
              </tr>
              <tr>
                <th scope="row">2. Finishing</th>
                <td data-label="Verdict">${verdictBadge('Make')}</td>
                <td data-label="Confidence">${confidenceMeter('High')}</td>
                <td data-label="Reason">Finish quality is the brand's strongest signal. Keep control.</td>
              </tr>
              <tr>
                <th scope="row">3. Assembly</th>
                <td data-label="Verdict">${verdictBadge('Make')}</td>
                <td data-label="Confidence">${confidenceMeter('Medium')}</td>
                <td data-label="Reason">Made-to-order share makes outside assembly risky. Revisit if range standardises.</td>
              </tr>
              <tr>
                <th scope="row">4. Warehousing</th>
                <td data-label="Verdict">${verdictBadge('Buy')}</td>
                <td data-label="Confidence">${confidenceMeter('Low')}</td>
                <td data-label="Reason">Third-party storage near Delhi likely cheaper, but current costs were not provided.</td>
              </tr>
              <tr>
                <th scope="row">5. Delivery and installation</th>
                <td data-label="Verdict">${verdictBadge('Hybrid')}</td>
                <td data-label="Confidence">${confidenceMeter('Medium')}</td>
                <td data-label="Reason">Own crews within 60 km of Delhi NCR. Vetted partners beyond.</td>
              </tr>
              <tr>
                <th scope="row">6. After-sales service</th>
                <td data-label="Verdict">${verdictBadge('Make')}</td>
                <td data-label="Confidence">${confidenceMeter('High')}</td>
                <td data-label="Reason">Repairs protect dealer trust. Keep the team and spare stock in-house.</td>
              </tr>
            </tbody>
          </table>
        </div>

        <h3 class="doc-h3">Priorities for the next 90 days</h3>
        <ol class="doc-list">
          <li><strong>Restructure delivery and installation:</strong> Keep own crews inside 60 km of Delhi NCR and pilot two vetted partners in outer regions.</li>
          <li><strong>Source costing for outer-region storage:</strong> Compile 12-month Saharanpur storage overheads and trial one Delhi NCR shared bay.</li>
          <li><strong>Standardise assembly checks:</strong> Put a 5-point inspection gate in place before packing to cut downstream damage claims.</li>
        </ol>
      </div>
      ${runningFooter(3)}
    </section>

    <!-- PAGE 4: CLIENT SNAPSHOT AND METHOD -->
    <section class="doc-page" id="page-4">
      <div class="doc-watermark" aria-hidden="true">SAMPLE</div>
      ${runningHeader()}
      <div class="doc-content">
        <div class="doc-eyebrow">CONTEXT AND APPROACH</div>
        <h2 class="doc-h2">Client snapshot and method</h2>

        <h3 class="doc-h3">Client profile</h3>
        <div class="doc-table-wrap">
          <table class="doc-table">
            <tbody>
              <tr><th scope="row" style="width: 210px;">Business</th><td>Residential furniture maker, 62 staff</td></tr>
              <tr><th scope="row">Location</th><td>Saharanpur, Uttar Pradesh</td></tr>
              <tr><th scope="row">Range</th><td>70% standard, 30% made-to-order</td></tr>
              <tr><th scope="row">Channels</th><td>120 dealers, 18% online</td></tr>
              <tr><th scope="row">Volume</th><td>About 640 orders a month</td></tr>
              <tr><th scope="row">Primary markets</th><td>Delhi NCR, Haryana, Punjab and western Uttar Pradesh</td></tr>
            </tbody>
          </table>
        </div>

        <h3 class="doc-h3">How we decided</h3>
        <p class="doc-p" style="font-size: 9.5pt;">Every stage is assessed separately using three checks rather than one blanket policy:</p>
        <div class="doc-cols-3">
          <div class="doc-col-block">
            <h3 class="doc-h3" style="font-size: 10pt; line-height: 14pt;">Strategic fit</h3>
            <p class="doc-p" style="font-size: 9pt; line-height: 13pt;">Does this stage carry the craft, finish or customer relationship that wins orders for Kalyan Woodcraft?</p>
          </div>
          <div class="doc-col-block">
            <h3 class="doc-h3" style="font-size: 10pt; line-height: 14pt;">Total cost of ownership</h3>
            <p class="doc-p" style="font-size: 9pt; line-height: 13pt;">What is the true unit cost once freight, transit damage, rework, idle time and supervision are added?</p>
          </div>
          <div class="doc-col-block">
            <h3 class="doc-h3" style="font-size: 10pt; line-height: 14pt;">Risk and flexibility</h3>
            <p class="doc-p" style="font-size: 9pt; line-height: 13pt;">How exposed is the business if a partner fails, demand dips, or custom order share shifts?</p>
          </div>
        </div>

        <h3 class="doc-h3">What we looked at</h3>
        <ul class="doc-list">
          <li><strong>Site visits:</strong> Two days at the Saharanpur workshop, finishing bays, packing line and dispatch yard.</li>
          <li><strong>Order and delivery data:</strong> Twelve months of dispatch logs, dealer invoices, online order splits and damage claims.</li>
          <li><strong>Stage cost sheets:</strong> Timber, hardware, labour, power and freight records supplied by the accounts team.</li>
          <li><strong>Leadership interviews:</strong> Structured working sessions with the owner, the production head and the dispatch lead.</li>
        </ul>
      </div>
      ${runningFooter(4)}
    </section>

    <!-- PAGES 5 TO 10: SIX STAGES -->
    ${stageConfigs.map(stagePageHtml).join('\n')}

    <!-- PAGE 11: ROADMAP -->
    <section class="doc-page" id="page-11">
      <div class="doc-watermark" aria-hidden="true">SAMPLE</div>
      ${runningHeader()}
      <div class="doc-content">
        <div class="doc-eyebrow">EXECUTION PLAN</div>
        <h2 class="doc-h2">First 90 days roadmap</h2>
        <p class="doc-p">The actions below sequence the three priorities without disrupting current dealer dispatches.</p>

        <div class="doc-cols-3" style="margin-top: 20px; margin-bottom: 20px;">
          <div class="doc-roadmap-col">
            <h3 class="doc-h3" style="margin-top: 0;">Weeks 1 to 4</h3>
            <div class="doc-roadmap-owner">Lead owner: Dispatch lead</div>
            <ul class="doc-list" style="font-size: 9pt; line-height: 14pt;">
              <li style="margin-bottom: 8px;">Map all monthly orders into inside 60 km Delhi NCR versus outer regions.</li>
              <li style="margin-bottom: 8px;">Shortlist two outer-region delivery partners with furniture-handling references.</li>
              <li style="margin-bottom: 8px;">Put the 5-point assembly inspection gate in place before packing.</li>
            </ul>
          </div>
          <div class="doc-roadmap-col">
            <h3 class="doc-h3" style="margin-top: 0;">Weeks 5 to 8</h3>
            <div class="doc-roadmap-owner">Lead owner: Production head</div>
            <ul class="doc-list" style="font-size: 9pt; line-height: 14pt;">
              <li style="margin-bottom: 8px;">Launch 60-day delivery pilot with two outer-region partners and weekly damage tracking.</li>
              <li style="margin-bottom: 8px;">Split top 30 SKUs into in-house carved parts and local vendor turned parts.</li>
              <li style="margin-bottom: 8px;">Document finish shade cards and start logging assembly hours by SKU type.</li>
            </ul>
          </div>
          <div class="doc-roadmap-col">
            <h3 class="doc-h3" style="margin-top: 0;">Weeks 9 to 12</h3>
            <div class="doc-roadmap-owner">Lead owner: Owner</div>
            <ul class="doc-list" style="font-size: 9pt; line-height: 14pt;">
              <li style="margin-bottom: 8px;">Review 60-day delivery pilot damage rate against the 3% threshold.</li>
              <li style="margin-bottom: 8px;">Complete 12-month Saharanpur storage cost sheet and evaluate one Delhi NCR 3PL bay.</li>
              <li style="margin-bottom: 8px;">Confirm annual review dates and assign trigger tracking to weekly ops review.</li>
            </ul>
          </div>
        </div>

        <h3 class="doc-h3">Priority checkpoints</h3>
        <div class="doc-table-wrap">
          <table class="doc-table doc-table--stack">
            <thead>
              <tr>
                <th scope="col">Priority</th>
                <th scope="col">Owner</th>
                <th scope="col">Checkpoint</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <th scope="row">1. Restructure delivery and installation</th>
                <td data-label="Owner">Dispatch lead</td>
                <td data-label="Checkpoint">Week 4 partner start; Week 12 damage rate review</td>
              </tr>
              <tr>
                <th scope="row">2. Source costing for outer-region storage</th>
                <td data-label="Owner">Owner</td>
                <td data-label="Checkpoint">Week 12 Saharanpur cost sheet and Delhi NCR 3PL comparison</td>
              </tr>
              <tr>
                <th scope="row">3. Standardise assembly checks</th>
                <td data-label="Owner">Production head</td>
                <td data-label="Checkpoint">Week 4 checklist live; Week 8 assembly minutes logged</td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="doc-note" style="margin-top: 24px; padding: 12px 16px;">
          <h3 class="doc-h3" style="margin-top: 0; font-size: 11pt;">What we will do with you</h3>
          <p class="doc-p" style="margin-bottom: 0; font-size: 9.5pt;">We walk your leadership team through this blueprint in a 90-minute session to challenge every assumption and assign owners. At Day 90, we hold a 45-minute check-in call to review pilot metrics, update any low-confidence figures and verify whether any revisit trigger has fired.</p>
        </div>
      </div>
      ${runningFooter(11)}
    </section>

    <!-- PAGE 12: ASSUMPTIONS, REVISIT SCHEDULE AND SIGN-OFF -->
    <section class="doc-page" id="page-12">
      <div class="doc-watermark" aria-hidden="true">SAMPLE</div>
      ${runningHeader()}
      <div class="doc-content">
        <div class="doc-eyebrow">GOVERNANCE AND SIGN-OFF</div>
        <h2 class="doc-h2">Assumptions, revisit schedule and sign-off</h2>

        <h3 class="doc-h3">Assumptions and data gaps</h3>
        <ul class="doc-list" style="font-size: 9pt; line-height: 13pt;">
          <li>Current internal storage cost at Saharanpur was not separated from factory overheads (affects Stage 4).</li>
          <li>Outer-region transport quotes are initial partner estimates prior to the 60-day pilot (affects Stage 5).</li>
          <li>Standard versus made-to-order assembly minutes were estimated from supervisor logs (affects Stage 3).</li>
        </ul>

        <h3 class="doc-h3">Revisit schedule</h3>
        <div class="doc-table-wrap">
          <table class="doc-table doc-table--stack">
            <thead>
              <tr>
                <th scope="col">Trigger</th>
                <th scope="col">Stage</th>
                <th scope="col">What to review</th>
                <th scope="col">By when</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <th scope="row">Orders outside own-crew zone above 35% of monthly volume</th>
                <td data-label="Stage">Delivery and installation</td>
                <td data-label="What to review">Check regional density for a dedicated crew</td>
                <td data-label="By when">Quarterly</td>
              </tr>
              <tr>
                <th scope="row">Damage rate on deliveries above 3% for two months</th>
                <td data-label="Stage">Delivery and installation</td>
                <td data-label="What to review">Audit partner handling or retrain crews</td>
                <td data-label="By when">Monthly</td>
              </tr>
              <tr>
                <th scope="row">Online share of orders above 30%</th>
                <td data-label="Stage">Warehousing</td>
                <td data-label="What to review">Expand Delhi NCR 3PL bay allocation</td>
                <td data-label="By when">Quarterly</td>
              </tr>
              <tr>
                <th scope="row">Share of made-to-order products below 20%</th>
                <td data-label="Stage">Assembly</td>
                <td data-label="What to review">Re-test partial assembly outsourcing</td>
                <td data-label="By when">Half-yearly</td>
              </tr>
            </tbody>
          </table>
        </div>

        <h3 class="doc-h3">Partner sign-off</h3>
        <div class="doc-signoff">
          <div>
            <div class="doc-signoff__name">Meera Kapoor</div>
            <div class="doc-signoff__role">Founding Partner, Sourcewright Advisory</div>
          </div>
          <div>
            <div class="doc-signoff__name">Arjun Rao</div>
            <div class="doc-signoff__role">Partner, Supply Chain, Sourcewright Advisory</div>
          </div>
        </div>

        <p class="doc-p--small" style="margin-bottom: 4px;"><strong>Contact:</strong> +91 98100 00000 | hello@sourcewright.in | Sourcewright Advisory Pvt. Ltd., Hindon Business Centre, Ghaziabad, Uttar Pradesh 201002</p>
        <p class="doc-p--small" style="margin-bottom: 0;">Confidential, prepared for the named client only. This sample was prepared for a fictional client. Firm, people, clients and figures are fictional.</p>
      </div>
      ${runningFooter(12)}
    </section>

  </main>

  <div id="footer-mount"></div>

  <script src="js/layout.js?v=20261201"></script>
  <script src="js/main.js?v=20261201"></script>
  <script src="js/pages/blueprint-document.js?v=20261201"></script>
</body>
</html>
`;

fs.writeFileSync('sourcewright-prototype/sample-blueprint-document.html', html, 'utf8');
console.log('sample-blueprint-document.html generated successfully');

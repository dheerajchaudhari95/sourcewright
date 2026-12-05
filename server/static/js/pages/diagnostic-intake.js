// Diagnostic intake wizard multi-step logic & server-backed draft persistence
document.addEventListener('DOMContentLoaded', async () => {
  const cfg = window.SW_CONFIG || {};
  const DRAFT_KEY = 'sw_intake_draft';
  const totalSteps = 6;
  let currentStep = 1;
  let draftId = null;
  let resumeToken = null;
  let draftCreatePromise = null;

  const urlParams = new URLSearchParams(window.location.search);
  let leadRef = urlParams.get('ref') || '';
  let leadToken = urlParams.get('token') || '';
  if (!leadRef || !leadToken) {
    try {
      const conf = JSON.parse(sessionStorage.getItem('sw_booking_conf') || '{}');
      leadRef = leadRef || conf.reference || '';
      leadToken = leadToken || conf.token || '';
    } catch (e) {}
  }

  try {
    const storedDraft = JSON.parse(localStorage.getItem(DRAFT_KEY) || '{}');
    draftId = urlParams.get('draft') || storedDraft.draftId || null;
    resumeToken = urlParams.get('resumeToken') || storedDraft.resumeToken || null;
  } catch (e) {}

  const backBtn = document.getElementById('wizard-back-btn');
  const continueBtn = document.getElementById('wizard-continue-btn');
  const skipCheckbox = document.getElementById('skip-step');
  const form = document.getElementById('wizard-form');

  function clearSubmitError() {
    if (!form) return;
    form.querySelectorAll('.intake-submit-error').forEach(el => el.remove());
  }

  function showSubmitError(msg, includeContactLink) {
    if (!form) return;
    clearSubmitError();
    const errDiv = document.createElement('div');
    errDiv.className = 'intake-submit-error form-error mt-16';
    errDiv.setAttribute('role', 'alert');
    errDiv.style.color = 'var(--color-alert-600, #b91c1c)';
    errDiv.style.fontSize = '14px';
    errDiv.appendChild(document.createTextNode(msg));
    if (includeContactLink && cfg.urls && cfg.urls.contact) {
      errDiv.appendChild(document.createTextNode(' '));
      const a = document.createElement('a');
      a.href = cfg.urls.contact;
      a.textContent = 'Book a scoping call';
      a.className = 'body-link';
      a.style.fontWeight = '600';
      errDiv.appendChild(a);
    }
    const buttons = form.querySelector('.flex-between.mt-24');
    if (buttons) {
      form.insertBefore(errDiv, buttons);
    } else {
      form.appendChild(errDiv);
    }
  }

  function handleSkipState() {
    if (!skipCheckbox) return;
    const isSkipped = skipCheckbox.checked;
    const pane3 = document.getElementById('pane-3');
    if (!pane3) return;
    const fields = pane3.querySelectorAll('input:not(#skip-step), select');
    fields.forEach(f => {
      f.disabled = isSkipped;
      f.style.opacity = isSkipped ? '0.5' : '1';
    });
  }

  function collectStepData(stepNum) {
    const pane = document.getElementById('pane-' + stepNum);
    const inputs = {};
    if (!pane) return { skipStep3: false, inputs };

    const els = pane.querySelectorAll('input, select');
    els.forEach(input => {
      if (input.name === 'website') return;
      if (input.type === 'checkbox') {
        if (input.name === 'inhouse_stages') {
          if (!Array.isArray(inputs.inhouse_stages)) inputs.inhouse_stages = [];
          if (input.checked) inputs.inhouse_stages.push(input.value);
        } else if (input.id) {
          inputs[input.id] = input.checked;
        }
      } else if (input.type === 'radio') {
        if (input.checked && input.name) {
          inputs[input.name] = input.value;
        }
      } else if (input.id) {
        inputs[input.id] = input.value;
      }
    });

    return {
      skipStep3: stepNum === 3 ? !!(skipCheckbox && skipCheckbox.checked) : false,
      inputs
    };
  }

  async function ensureDraft() {
    if (draftId && resumeToken) return { draftId, resumeToken };
    if (!draftCreatePromise) {
      draftCreatePromise = (async () => {
        const created = await window.SW_API.createIntakeDraft({
          leadReference: leadRef,
          confirmationToken: leadToken
        });
        draftId = created.draftId;
        resumeToken = created.resumeToken;
        try {
          localStorage.setItem(DRAFT_KEY, JSON.stringify({ draftId, resumeToken }));
        } catch (e) {}
        return { draftId, resumeToken };
      })();
    }
    try {
      return await draftCreatePromise;
    } catch (e) {
      draftCreatePromise = null;
      throw e;
    }
  }

  async function saveState() {
    if (!form || !window.SW_API) return;
    try {
      await ensureDraft();
      const skippedFlag = currentStep === 3 ? !!(skipCheckbox && skipCheckbox.checked) : false;
      await window.SW_API.saveIntakeDraft(
        draftId,
        resumeToken,
        currentStep,
        collectStepData(currentStep),
        skippedFlag
      );
      clearSubmitError();
    } catch (e) {
      if (e && (e.status === 429 || e.status >= 500 || !e.status)) {
        showSubmitError(window.SW_API.formatError(e), false);
      }
    }
  }

  function applyStepInputs(inputs) {
    if (!inputs || !form) return;
    Object.keys(inputs).forEach(key => {
      if (key === 'inhouse_stages' && Array.isArray(inputs[key])) {
        const checkedSet = new Set(inputs[key]);
        form.querySelectorAll('input[name="inhouse_stages"]').forEach(cb => {
          cb.checked = checkedSet.has(cb.value);
        });
        return;
      }
      const el = document.getElementById(key);
      if (el) {
        if (el.type === 'checkbox') {
          el.checked = !!inputs[key];
        } else {
          el.value = inputs[key];
        }
      } else {
        const radio = form.querySelector(`input[name="${key}"][value="${inputs[key]}"]`);
        if (radio) radio.checked = true;
      }
    });
  }

  async function loadState() {
    if (!window.SW_API || !draftId || !resumeToken) return;
    const draft = await window.SW_API.loadIntakeDraft(draftId, resumeToken);
    if (!draft) {
      draftId = null;
      resumeToken = null;
      try { localStorage.removeItem(DRAFT_KEY); } catch (e) {}
      return;
    }
    if (draft.currentStep && draft.currentStep >= 1 && draft.currentStep <= totalSteps) {
      currentStep = draft.currentStep;
    }
    if (Array.isArray(draft.skippedSteps) && skipCheckbox) {
      skipCheckbox.checked = draft.skippedSteps.includes(3);
    }
    const stepData = draft.data || {};
    Object.keys(stepData).forEach(stepKey => {
      const sObj = stepData[stepKey];
      if (sObj && sObj.skipStep3 !== undefined && skipCheckbox && stepKey === 'step3') {
        skipCheckbox.checked = !!sObj.skipStep3;
      }
      if (sObj && sObj.inputs) {
        applyStepInputs(sObj.inputs);
      }
    });
  }

  function updateUI(shouldSave) {
    for (let i = 1; i <= totalSteps; i++) {
      const pane = document.getElementById('pane-' + i);
      const nav = document.getElementById('step-nav-' + i);
      if (pane) pane.style.display = (i === currentStep) ? 'block' : 'none';
      if (nav) nav.classList.toggle('step-nav--active', i === currentStep);
    }
    if (backBtn) {
      backBtn.style.visibility = (currentStep === 1) ? 'hidden' : 'visible';
    }
    handleSkipState();
    if (shouldSave) {
      saveState();
    }
  }

  if (skipCheckbox) {
    skipCheckbox.addEventListener('change', () => {
      handleSkipState();
      saveState();
    });
  }

  if (form) {
    form.addEventListener('change', () => saveState());
    form.addEventListener('input', () => saveState());
  }

  for (let i = 1; i <= totalSteps; i++) {
    const nav = document.getElementById('step-nav-' + i);
    if (nav) {
      nav.addEventListener('click', () => {
        currentStep = i;
        updateUI(true);
      });
    }
  }

  if (continueBtn) {
    continueBtn.addEventListener('click', async () => {
      clearSubmitError();
      if (currentStep < totalSteps) {
        await saveState();
        currentStep++;
        updateUI(true);
        window.scrollTo({ top: 150, behavior: 'smooth' });
      } else {
        continueBtn.disabled = true;
        try {
          await saveState();
          const bName = document.getElementById('p1-business-name');
          const honeypotEl = form ? form.querySelector('input[name="website"]') : null;
          await ensureDraft();
          const res = await window.SW_API.submitIntake(draftId, resumeToken, {
            leadReference: leadRef,
            confirmationToken: leadToken,
            businessName: bName ? bName.value : '',
            data: collectStepData(currentStep),
            website: honeypotEl ? honeypotEl.value : ''
          });
          try {
            localStorage.removeItem(DRAFT_KEY);
          } catch (e) {}
          const nextRef = res.reference || leadRef;
          const nextTok = res.confirmationToken || leadToken;
          if (nextRef && nextTok) {
            try {
              sessionStorage.setItem('sw_booking_conf', JSON.stringify({ reference: nextRef, token: nextTok }));
            } catch (e) {}
          }
          const confBase = (cfg.urls && cfg.urls.bookingConfirmation) || '';
          if (confBase) {
            window.location.href = nextRef && nextTok
              ? `${confBase}?ref=${encodeURIComponent(nextRef)}&token=${encodeURIComponent(nextTok)}`
              : confBase;
          }
        } catch (err) {
          const msg = window.SW_API.formatError(err);
          const needsContact = err.status === 400;
          showSubmitError(msg, needsContact);
        } finally {
          continueBtn.disabled = false;
        }
      }
    });
  }

  if (backBtn) {
    backBtn.addEventListener('click', () => {
      if (currentStep > 1) {
        currentStep--;
        updateUI(true);
        window.scrollTo({ top: 150, behavior: 'smooth' });
      }
    });
  }

  const stepParam = parseInt(urlParams.get('step'), 10);
  if (draftId && resumeToken) {
    await loadState();
  }
  if (stepParam && stepParam >= 1 && stepParam <= totalSteps) {
    currentStep = stepParam;
  }
  updateUI(false);
});

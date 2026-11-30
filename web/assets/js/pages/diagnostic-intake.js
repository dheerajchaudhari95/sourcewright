// Diagnostic intake wizard multi-step logic & api.js draft persistence
document.addEventListener('DOMContentLoaded', async () => {
  let currentStep = 1;
  const totalSteps = 6;
  const draftId = new URLSearchParams(window.location.search).get('draft') || 'current';

  const backBtn = document.getElementById('wizard-back-btn');
  const continueBtn = document.getElementById('wizard-continue-btn');
  const skipCheckbox = document.getElementById('skip-step');
  const form = document.getElementById('wizard-form');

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

  function collectData() {
    const data = {
      skipStep3: skipCheckbox ? skipCheckbox.checked : false,
      inputs: {}
    };
    if (!form) return data;
    const inputs = form.querySelectorAll('input, select');
    inputs.forEach(input => {
      if (input.id) {
        data.inputs[input.id] = input.type === 'checkbox' ? input.checked : input.value;
      } else if (input.name && input.type === 'radio' && input.checked) {
        data.inputs[input.name] = input.value;
      }
    });
    return data;
  }

  async function saveState() {
    if (!form || !window.SW_API) return;
    await window.SW_API.saveIntakeDraft(draftId, currentStep, collectData());
  }

  async function loadState() {
    if (!window.SW_API) return;
    const data = await window.SW_API.loadIntakeDraft(draftId);
    if (!data) return;
    if (data.step && data.step >= 1 && data.step <= totalSteps) {
      currentStep = data.step;
    }
    if (data.skipStep3 !== undefined && skipCheckbox) {
      skipCheckbox.checked = data.skipStep3;
    }
    if (data.inputs && form) {
      Object.keys(data.inputs).forEach(key => {
        const el = document.getElementById(key);
        if (el) {
          if (el.type === 'checkbox') {
            el.checked = data.inputs[key];
          } else {
            el.value = data.inputs[key];
          }
        } else {
          const radio = form.querySelector(`input[name="${key}"][value="${data.inputs[key]}"]`);
          if (radio) radio.checked = true;
        }
      });
    }
  }

  const updateUI = () => {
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
    saveState();
  };

  if (skipCheckbox) {
    skipCheckbox.addEventListener('change', () => {
      handleSkipState();
      saveState();
    });
  }

  if (form) {
    form.addEventListener('change', saveState);
    form.addEventListener('input', saveState);
  }

  for (let i = 1; i <= totalSteps; i++) {
    const nav = document.getElementById('step-nav-' + i);
    if (nav) {
      nav.addEventListener('click', () => {
        currentStep = i;
        updateUI();
      });
    }
  }

  if (continueBtn) {
    continueBtn.addEventListener('click', async () => {
      if (currentStep < totalSteps) {
        currentStep++;
        updateUI();
        window.scrollTo({ top: 150, behavior: 'smooth' });
      } else {
        await saveState();
        const bName = document.getElementById('p1-business-name');
        if (window.SW_API) {
          await window.SW_API.submitIntake(draftId, {
            businessName: bName ? bName.value : '',
            data: collectData()
          });
        }
        window.location.href = 'booking-confirmation.html';
      }
    });
  }

  if (backBtn) {
    backBtn.addEventListener('click', () => {
      if (currentStep > 1) {
        currentStep--;
        updateUI();
        window.scrollTo({ top: 150, behavior: 'smooth' });
      }
    });
  }

  const urlParams = new URLSearchParams(window.location.search);
  const stepParam = parseInt(urlParams.get('step'), 10);
  if (stepParam && stepParam >= 1 && stepParam <= totalSteps) {
    currentStep = stepParam;
  } else {
    await loadState();
  }
  updateUI();
});

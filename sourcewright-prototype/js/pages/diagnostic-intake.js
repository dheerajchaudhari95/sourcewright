// Diagnostic intake wizard multi-step logic & localStorage persistence
document.addEventListener('DOMContentLoaded', () => {
  let currentStep = 1;
  const totalSteps = 6;
  const STORAGE_KEY = 'sourcewright_diagnostic_intake';

  const backBtn = document.getElementById('wizard-back-btn');
  const continueBtn = document.getElementById('wizard-continue-btn');
  const skipCheckbox = document.getElementById('skip-step');
  const form = document.getElementById('wizard-form');

  const stepTitles = {
    1: 'Business profile',
    2: 'Volume pattern',
    3: 'Capability and capacity',
    4: 'Capital and risk',
    5: 'Quality and brand',
    6: 'Current costs'
  };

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

  function saveState() {
    if (!form) return;
    const data = {
      step: currentStep,
      skipStep3: skipCheckbox ? skipCheckbox.checked : false,
      inputs: {}
    };

    const inputs = form.querySelectorAll('input, select');
    inputs.forEach(input => {
      if (input.id) {
        if (input.type === 'checkbox') {
          data.inputs[input.id] = input.checked;
        } else {
          data.inputs[input.id] = input.value;
        }
      } else if (input.name && input.type === 'radio' && input.checked) {
        data.inputs[input.name] = input.value;
      }
    });

    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(data));
    } catch (e) {
      // Storage error fallback
    }
  }

  function loadState() {
    try {
      const saved = localStorage.getItem(STORAGE_KEY);
      if (!saved) return;
      const data = JSON.parse(saved);
      if (data.step && data.step >= 1 && data.step <= totalSteps) {
        currentStep = data.step;
      }
      if (data.skipStep3 !== undefined && skipCheckbox) {
        skipCheckbox.checked = data.skipStep3;
      }
      if (data.inputs) {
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
    } catch (e) {
      // JSON error fallback
    }
  }

  const updateUI = () => {
    for (let i = 1; i <= totalSteps; i++) {
      const pane = document.getElementById('pane-' + i);
      const nav = document.getElementById('step-nav-' + i);

      if (pane) pane.style.display = (i === currentStep) ? 'block' : 'none';
      if (nav) {
        nav.classList.toggle('step-nav--active', i === currentStep);
      }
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
    continueBtn.addEventListener('click', () => {
      if (currentStep < totalSteps) {
        currentStep++;
        updateUI();
        window.scrollTo({ top: 150, behavior: 'smooth' });
      } else {
        saveState();
        // Pass business name to booking-confirmation if present
        const bName = document.getElementById('p1-business-name');
        if (bName && bName.value) {
          try {
            localStorage.setItem('sourcewright_confirmed_client', bName.value);
          } catch(e) {}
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
    loadState();
  }
  updateUI();
});

// Contact form validation & session storage
document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('contact-form') || document.getElementById('scoping-form');
  if (!form) return;

  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

  function clearErrors() {
    form.querySelectorAll('.form-error').forEach(el => el.remove());
    form.querySelectorAll('.form-field--error, .form-input--error').forEach(el => {
      el.classList.remove('form-field--error', 'form-input--error');
    });
  }

  function showError(inputEl, message) {
    inputEl.classList.add('form-input--error');
    const parent = inputEl.closest('.form-group') || inputEl.parentElement;
    parent.classList.add('form-field--error');

    let errorEl = parent.querySelector('.form-error');
    if (!errorEl) {
      errorEl = document.createElement('div');
      errorEl.className = 'form-error';
      errorEl.style.color = 'var(--color-alert-600, #b91c1c)';
      errorEl.style.fontSize = '13px';
      errorEl.style.marginTop = '4px';
      parent.appendChild(errorEl);
    }
    errorEl.textContent = message;
  }

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    clearErrors();
    let hasError = false;

    // Full name
    const nameEl = document.getElementById('full-name');
    if (nameEl && !nameEl.value.trim()) {
      showError(nameEl, 'This field is required');
      hasError = true;
    }

    // Company name
    const companyEl = document.getElementById('company-name');
    if (companyEl && !companyEl.value.trim()) {
      showError(companyEl, 'This field is required');
      hasError = true;
    }

    // Phone number
    const phoneEl = document.getElementById('phone-number');
    if (phoneEl && !phoneEl.value.trim()) {
      showError(phoneEl, 'This field is required');
      hasError = true;
    }

    // Work email
    const emailEl = document.getElementById('work-email');
    if (emailEl) {
      const emailVal = emailEl.value.trim();
      if (!emailVal) {
        showError(emailEl, 'This field is required');
        hasError = true;
      } else if (!emailRegex.test(emailVal)) {
        showError(emailEl, 'Enter a valid email address');
        hasError = true;
      }
    }

    // Consent checkbox
    const consentEl = document.getElementById('consent-check');
    if (consentEl && !consentEl.checked) {
      showError(consentEl, 'This field is required');
      hasError = true;
    }

    if (hasError) {
      const firstError = form.querySelector('.form-input--error, .form-field--error');
      if (firstError) {
        firstError.scrollIntoView({ behavior: 'smooth', block: 'center' });
      }
      return;
    }

    const roleEl = document.getElementById('your-role');
    const cityEl = document.getElementById('city-state');
    const decisionEl = document.getElementById('decision-desc');

    const payload = {
      fullName: nameEl ? nameEl.value.trim() : '',
      role: roleEl ? roleEl.value.trim() : '',
      company: companyEl ? companyEl.value.trim() : '',
      cityState: cityEl ? cityEl.value.trim() : '',
      phone: phoneEl ? phoneEl.value.trim() : '',
      email: emailEl ? emailEl.value.trim() : '',
      message: decisionEl ? decisionEl.value.trim() : '',
      consent: !!(consentEl && consentEl.checked),
      consentTextVersion: (window.SW_CONFIG && window.SW_CONFIG.CONSENT_TEXT_VERSION) || '2026-10-01'
    };

    try {
      await window.SW_API.submitContact(payload);
      window.location.href = 'booking-confirmation.html';
    } catch (err) {
      showError(emailEl || form, err.message || 'Unable to submit request. Please try again.');
    }
  });
});

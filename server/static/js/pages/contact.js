// Contact form validation & live API submission
document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('contact-form') || document.getElementById('scoping-form');
  if (!form) return;

  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  const cfg = window.SW_CONFIG || {};
  const submitBtn = form.querySelector('button[type="submit"]');

  function clearErrors() {
    form.querySelectorAll('.form-error, .form-status-error').forEach(el => el.remove());
    form.querySelectorAll('.form-field--error, .form-input--error').forEach(el => {
      el.classList.remove('form-field--error', 'form-input--error');
    });
  }

  function showBannerError(message) {
    const banner = document.createElement('div');
    banner.className = 'form-status-error form-error';
    banner.setAttribute('role', 'alert');
    banner.style.color = 'var(--color-alert-600, #b91c1c)';
    banner.style.fontSize = '14px';
    banner.style.marginBottom = '12px';
    banner.textContent = message;
    if (submitBtn && submitBtn.parentElement === form) {
      form.insertBefore(banner, submitBtn);
    } else {
      form.appendChild(banner);
    }
  }

  function showError(inputEl, message) {
    if (!inputEl) return;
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

    const nameEl = document.getElementById('full-name');
    if (nameEl && !nameEl.value.trim()) {
      showError(nameEl, 'This field is required');
      hasError = true;
    }

    const companyEl = document.getElementById('company-name');
    if (companyEl && !companyEl.value.trim()) {
      showError(companyEl, 'This field is required');
      hasError = true;
    }

    const phoneEl = document.getElementById('phone-number');
    if (phoneEl && !phoneEl.value.trim()) {
      showError(phoneEl, 'This field is required');
      hasError = true;
    }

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
    const decisionEl = document.getElementById('decision-facing') || document.getElementById('decision-desc');
    const honeypotEl = form.querySelector('input[name="website"]');
    const turnstileEl = form.querySelector('input[name="cf-turnstile-response"]');

    const payload = {
      fullName: nameEl ? nameEl.value.trim() : '',
      role: roleEl ? roleEl.value.trim() : '',
      company: companyEl ? companyEl.value.trim() : '',
      cityState: cityEl ? cityEl.value.trim() : '',
      phone: phoneEl ? phoneEl.value.trim() : '',
      email: emailEl ? emailEl.value.trim() : '',
      decisionFacing: decisionEl ? decisionEl.value.trim() : '',
      consent: !!(consentEl && consentEl.checked),
      consentTextVersion: cfg.consentTextVersion || '2026-10-01',
      website: honeypotEl ? honeypotEl.value : '',
      formStartedAt: cfg.formStartedAt || '',
      turnstileToken: turnstileEl ? turnstileEl.value : ''
    };

    if (submitBtn) submitBtn.disabled = true;
    try {
      const result = await window.SW_API.submitContact(payload);
      try {
        sessionStorage.setItem(
          'sw_booking_conf',
          JSON.stringify({ reference: result.reference, token: result.confirmationToken })
        );
      } catch (storageErr) {}
      const targetUrl = (cfg.urls && cfg.urls.bookingConfirmation) || '';
      if (targetUrl) {
        window.location.href = targetUrl;
      }
    } catch (err) {
      const fields = (err.details && err.details.fields) || null;
      if (err.status === 400 && fields) {
        const map = {
          fullName: nameEl,
          company: companyEl,
          phone: phoneEl,
          email: emailEl,
          consent: consentEl,
          message: decisionEl,
          decisionFacing: decisionEl
        };
        let mappedAny = false;
        Object.keys(fields).forEach((k) => {
          if (map[k]) {
            showError(map[k], fields[k]);
            mappedAny = true;
          }
        });
        if (!mappedAny) {
          showBannerError(window.SW_API.formatError(err));
        }
      } else {
        showBannerError(window.SW_API.formatError(err));
      }
    } finally {
      if (submitBtn) submitBtn.disabled = false;
    }
  });
});

// Booking confirmation personalization via API, sessionStorage, or query string
document.addEventListener('DOMContentLoaded', async () => {
  const cfg = window.SW_CONFIG || {};
  const urlParams = new URLSearchParams(window.location.search);
  let ref = urlParams.get('ref') || '';
  let token = urlParams.get('token') || '';

  if (!ref || !token) {
    try {
      const raw = sessionStorage.getItem('sw_booking_conf');
      if (raw) {
        const parsed = JSON.parse(raw);
        ref = ref || parsed.reference || '';
        token = token || parsed.token || '';
      }
    } catch (e) {}
  }

  let data = null;
  if (ref && token && window.SW_API && window.SW_API.getConfirmation) {
    data = await window.SW_API.getConfirmation(ref, token);
  }

  const bodyEl = document.getElementById('conf-body');
  const refEl = document.getElementById('conf-ref');
  const emailEl = document.getElementById('conf-email');
  const intakeLink = document.getElementById('booking-intake-link');

  if (data && data.reference) {
    if (bodyEl && data.firstName) {
      bodyEl.textContent = `${data.firstName}, we will call you within one working day to arrange a 30-minute scoping call.`;
    }
    if (refEl) {
      refEl.textContent = data.reference;
    }
    if (emailEl && data.email) {
      emailEl.textContent = `Sent to ${data.email}`;
    }
    if (intakeLink && cfg.urls && cfg.urls.diagnosticIntake) {
      const qs = `?ref=${encodeURIComponent(data.reference)}&token=${encodeURIComponent(token)}`;
      intakeLink.setAttribute('href', cfg.urls.diagnosticIntake + qs);
    }
    return;
  }

  // Fallback when no valid booking reference exists
  if (cfg.demoMode) {
    if (refEl && !refEl.textContent.includes('Example')) {
      refEl.textContent = `${refEl.textContent} (Example)`;
    }
  } else if (cfg.urls && cfg.urls.contact) {
    window.location.replace(cfg.urls.contact);
  }
});

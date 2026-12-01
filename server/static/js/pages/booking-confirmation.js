// Booking confirmation personalization via api.js or URL params
document.addEventListener('DOMContentLoaded', async () => {
  const urlParams = new URLSearchParams(window.location.search);
  const paramName = urlParams.get('name');
  const paramEmail = urlParams.get('email');
  const paramRef = urlParams.get('ref');
  const token = urlParams.get('token');

  const stored = (window.SW_API && window.SW_API.getConfirmation)
    ? await window.SW_API.getConfirmation(paramRef || '', token || '')
    : {};

  const name = paramName || stored.firstName;
  const email = paramEmail || stored.email;
  const ref = paramRef || stored.reference;

  if (name) {
    const bodyEl = document.getElementById('conf-body');
    if (bodyEl) {
      bodyEl.textContent = `${name}, we will call you within one working day to arrange a 30-minute scoping call.`;
    }
  }
  if (ref) {
    const refEl = document.getElementById('conf-ref');
    if (refEl) refEl.textContent = ref;
  }
  if (email) {
    const emailEl = document.getElementById('conf-email');
    if (emailEl) emailEl.textContent = `Sent to ${email}`;
  }
});

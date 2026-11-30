
// Booking confirmation personalization from sessionStorage or URL params
document.addEventListener('DOMContentLoaded', () => {
  const urlParams = new URLSearchParams(window.location.search);
  const name = urlParams.get('name') || sessionStorage.getItem('sw_name');
  const email = urlParams.get('email') || sessionStorage.getItem('sw_email');
  const ref = urlParams.get('ref') || sessionStorage.getItem('sw_reference');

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

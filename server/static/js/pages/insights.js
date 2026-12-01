// Insights hub filtering & newsletter subscription
document.addEventListener('DOMContentLoaded', () => {
  const pills = document.querySelectorAll('.pill, .filter-pill');
  const cards = document.querySelectorAll('.article-card');
  const countEl = document.getElementById('article-count-label') || document.getElementById('article-count');
  const cfg = window.SW_CONFIG || {};

  pills.forEach(pill => {
    pill.addEventListener('click', (e) => {
      e.preventDefault();
      pills.forEach(p => {
        p.classList.remove('pill--active', 'filter-pill--active');
        p.setAttribute('aria-selected', 'false');
      });
      pill.classList.add('pill--active');
      pill.setAttribute('aria-selected', 'true');

      const filterCat = pill.getAttribute('data-filter') || pill.getAttribute('data-category');
      let visible = 0;

      cards.forEach(card => {
        const cardCat = card.getAttribute('data-category');
        if (filterCat === 'all' || cardCat === filterCat) {
          card.style.display = 'flex';
          visible++;
        } else {
          card.style.display = 'none';
        }
      });

      if (countEl) {
        countEl.textContent = visible + (visible === 1 ? ' article' : ' articles');
      }
    });
  });

  // Newsletter Validation & Double Opt-In Submit
  const form = document.getElementById('newsletter-form');
  const emailInput = document.getElementById('newsletter-email');
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

  if (form) {
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      form.querySelectorAll('.form-error, .form-success').forEach(el => el.remove());

      const val = emailInput ? emailInput.value.trim() : '';
      if (!emailRegex.test(val)) {
        const err = document.createElement('div');
        err.className = 'form-error';
        err.style.color = '#FCA5A5';
        err.style.fontSize = '14px';
        err.style.width = '100%';
        err.style.marginTop = '8px';
        err.textContent = 'Enter a valid email address';
        form.appendChild(err);
        return;
      }

      const honeypotEl = form.querySelector('input[name="website"]');
      const turnstileEl = form.querySelector('input[name="cf-turnstile-response"]');

      try {
        await window.SW_API.subscribeNewsletter(val, {
          website: honeypotEl ? honeypotEl.value : '',
          formStartedAt: cfg.formStartedAt || '',
          turnstileToken: turnstileEl ? turnstileEl.value : ''
        });
        const success = document.createElement('div');
        success.className = 'form-success';
        success.style.color = '#A7F3D0';
        success.style.fontSize = '14px';
        success.style.width = '100%';
        success.style.marginTop = '8px';
        success.textContent = 'Check your email to confirm your subscription.';
        form.appendChild(success);
        if (emailInput) emailInput.value = '';
      } catch (errResp) {
        const err = document.createElement('div');
        err.className = 'form-error';
        err.style.color = '#FCA5A5';
        err.style.fontSize = '14px';
        err.style.width = '100%';
        err.style.marginTop = '8px';
        err.textContent = errResp.message || 'Unable to subscribe right now.';
        form.appendChild(err);
      }
    });
  }
});

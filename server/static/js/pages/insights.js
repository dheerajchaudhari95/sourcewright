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
  const submitBtn = form ? form.querySelector('button[type="submit"]') : null;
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

      if (submitBtn) submitBtn.disabled = true;
      try {
        const resp = await window.SW_API.subscribeNewsletter(val, {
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
        if (resp && resp.demoConfirmUrl) {
          success.appendChild(document.createTextNode('Demo mode: no email is sent. Use this link to confirm your subscription. '));
          const confirmLink = document.createElement('a');
          confirmLink.href = resp.demoConfirmUrl;
          confirmLink.textContent = 'Confirm subscription';
          confirmLink.style.color = '#FFFFFF';
          confirmLink.style.textDecoration = 'underline';
          confirmLink.style.fontWeight = '600';
          success.appendChild(confirmLink);
        } else {
          success.textContent = 'Check your email to confirm your subscription.';
        }
        form.appendChild(success);
        if (emailInput) emailInput.value = '';
      } catch (errResp) {
        const err = document.createElement('div');
        err.className = 'form-error';
        err.setAttribute('role', 'alert');
        err.style.color = '#FCA5A5';
        err.style.fontSize = '14px';
        err.style.width = '100%';
        err.style.marginTop = '8px';
        err.textContent = window.SW_API.formatError(errResp);
        form.appendChild(err);
      } finally {
        if (submitBtn) submitBtn.disabled = false;
      }
    });
  }
});

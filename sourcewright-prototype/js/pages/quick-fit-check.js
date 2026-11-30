// Quick fit check dynamic calculation
document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('fit-check-form');
  const resultStatus = document.getElementById('result-status');
  const resultDesc = document.getElementById('result-desc');
  const stagesContainer = document.getElementById('stages-container');
  const resultCtaBtn = document.getElementById('result-cta-btn');

  if (!form) return;

  const stageDescriptions = {
    'Component production': 'Which parts to buy in and which to keep.',
    'Finishing': 'Balancing throughput against surface quality.',
    'Assembly': 'Speed, modularity and craft control.',
    'Warehousing': 'Whether your storage earns its cost.',
    'Delivery and installation': 'Where cost, damage and trust meet.',
    'After-sales service': 'Protecting repeat business without leaking margin.'
  };

  const decisionTriples = {
    'Adding capacity': ['Component production', 'Assembly', 'Finishing'],
    'Reducing cost': ['Component production', 'Warehousing', 'Delivery and installation'],
    'Fixing delivery or quality': ['Delivery and installation', 'Finishing', 'After-sales service'],
    'Entering a new region': ['Delivery and installation', 'Warehousing', 'After-sales service'],
    'Not sure yet': ['Delivery and installation', 'Warehousing', 'Component production']
  };

  function updateResult() {
    const getVal = (name) => {
      const radio = form.querySelector(`input[name="${name}"]:checked`);
      return radio ? radio.value : null;
    };

    const q1 = getVal('q1');
    const q2 = getVal('q2');
    const q3 = getVal('q3');
    const q4 = getVal('q4');
    const q5 = getVal('q5');
    const q6 = getVal('q6');

    // Remove any previous error message
    const prevError = form.querySelector('.form-error-banner');
    if (prevError) prevError.remove();

    if (!q1 || !q2 || !q3 || !q4 || !q5 || !q6) {
      const errorDiv = document.createElement('div');
      errorDiv.className = 'form-error-banner';
      errorDiv.style.color = 'var(--color-error, #b91c1c)';
      errorDiv.style.marginBottom = 'var(--space-16)';
      errorDiv.style.fontSize = '14px';
      errorDiv.style.fontWeight = '500';
      errorDiv.textContent = 'Please answer all six questions to see your result.';
      form.insertBefore(errorDiv, form.querySelector('button[type="submit"]'));
      return false;
    }

    let status = 'A good fit';
    let desc = 'You make residential furniture, you have a real decision ahead, and you want to decide yourself. A diagnostic should help.';
    let btnText = 'Book a free 30-minute call';
    let btnHref = 'contact.html';

    // Exact canonical logic
    if (q1 === 'Something else' || q6 === 'Yes') {
      status = 'Probably not the right fit';
      desc = 'A diagnostic is built for residential furniture makers weighing make, buy or hybrid decisions across their operation. From your answers, we are probably not the right advisors for this decision. Write to us and we will tell you plainly, within one working day.';
      btnText = 'Contact us';
      btnHref = 'contact.html';
    } else if (q1 === 'Office or hospitality furniture') {
      status = 'Possibly a fit, scope first';
      desc = 'A diagnostic could help, but the scope needs a conversation first. Office and hospitality furniture involves different suppliers and project cycles, so we would agree what a diagnostic covers before you commit to anything.';
      btnText = 'Book a free 30-minute call';
      btnHref = 'contact.html';
    } else if (q2 === 'Under 10' && q4 === 'Just exploring') {
      status = 'A conversation first';
      desc = 'You are still exploring, and a full diagnostic may be more than you need right now. A free 30-minute scoping call is a better first step. We will tell you which decisions are worth studying and which can wait.';
      btnText = 'Book a free 30-minute call';
      btnHref = 'contact.html';
    }

    if (resultStatus) resultStatus.textContent = status;
    if (resultDesc) resultDesc.textContent = desc;
    if (resultCtaBtn) {
      resultCtaBtn.textContent = btnText;
      resultCtaBtn.href = btnHref;
    }

    const stages = decisionTriples[q3] || ['Delivery and installation', 'Warehousing', 'Component production'];
    if (stagesContainer) {
      stagesContainer.innerHTML = '';
      stages.forEach((st, idx) => {
        const div = document.createElement('div');
        if (idx < stages.length - 1) {
          div.style.borderBottom = '1px solid var(--color-stone-300)';
          div.style.paddingBottom = '8px';
        }
        div.innerHTML = `<div style="font-weight: 600; color: var(--color-forest-700);">${st}</div><div class="caption-text" style="color: var(--color-stone-600);">${stageDescriptions[st] || ''}</div>`;
        stagesContainer.appendChild(div);
      });
    }

    return true;
  }

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    updateResult();
  });

  // Also update when user changes any radio
  form.addEventListener('change', () => {
    updateResult();
  });
});

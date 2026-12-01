// Quick fit check dynamic calculation & anonymous API persistence
const QUICK_FIT_RULES = {
  stageDescriptions: {
    'Component production': 'Which parts to buy in and which to keep.',
    'Finishing': 'Balancing throughput against surface quality.',
    'Assembly': 'Speed, modularity and craft control.',
    'Warehousing': 'Whether your storage earns its cost.',
    'Delivery and installation': 'Where cost, damage and trust meet.',
    'After-sales service': 'Protecting repeat business without leaking margin.'
  },
  decisionTriples: {
    'Adding capacity': ['Component production', 'Assembly', 'Finishing'],
    'Reducing cost': ['Component production', 'Warehousing', 'Delivery and installation'],
    'Fixing delivery or quality': ['Delivery and installation', 'Finishing', 'After-sales service'],
    'Entering a new region': ['Delivery and installation', 'Warehousing', 'After-sales service'],
    'Not sure yet': ['Delivery and installation', 'Warehousing', 'Component production']
  },
  outcomes: {
    notFit: {
      status: 'Probably not the right fit',
      desc: 'A diagnostic is built for residential furniture makers weighing make, buy or hybrid decisions across their operation. From your answers, we are probably not the right advisors for this decision. Write to us and we will tell you plainly, within one working day.',
      btnText: 'Contact us'
    },
    scopeFirst: {
      status: 'Possibly a fit, scope first',
      desc: 'A diagnostic could help, but the scope needs a conversation first. Office and hospitality furniture involves different suppliers and project cycles, so we would agree what a diagnostic covers before you commit to anything.',
      btnText: 'Book a free 30-minute call'
    },
    conversationFirst: {
      status: 'A conversation first',
      desc: 'You are still exploring, and a full diagnostic may be more than you need right now. A free 30-minute scoping call is a better first step. We will tell you which decisions are worth studying and which can wait.',
      btnText: 'Book a free 30-minute call'
    },
    goodFit: {
      status: 'A good fit',
      desc: 'You make residential furniture, you have a real decision ahead, and you want to decide yourself. A diagnostic should help.',
      btnText: 'Book a free 30-minute call'
    }
  }
};

document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('fit-check-form');
  const resultStatus = document.getElementById('result-status');
  const resultDesc = document.getElementById('result-desc');
  const stagesContainer = document.getElementById('stages-container');
  const resultCtaBtn = document.getElementById('result-cta-btn');
  const cfg = window.SW_CONFIG || {};

  if (!form) return;

  function evaluateOutcome(q1, q2, q4, q6) {
    if (q1 === 'Something else' || q6 === 'Yes') return QUICK_FIT_RULES.outcomes.notFit;
    if (q1 === 'Office or hospitality furniture') return QUICK_FIT_RULES.outcomes.scopeFirst;
    if (q2 === 'Under 10' && q4 === 'Just exploring') return QUICK_FIT_RULES.outcomes.conversationFirst;
    return QUICK_FIT_RULES.outcomes.goodFit;
  }

  function updateResult(sendToApi) {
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

    const outcome = evaluateOutcome(q1, q2, q4, q6);
    const contactHref = (cfg.urls && cfg.urls.contact) || (resultCtaBtn ? resultCtaBtn.getAttribute('href') : '');

    if (resultStatus) resultStatus.textContent = outcome.status;
    if (resultDesc) resultDesc.textContent = outcome.desc;
    if (resultCtaBtn) {
      resultCtaBtn.textContent = outcome.btnText;
      if (contactHref) resultCtaBtn.href = contactHref;
    }

    const stages = QUICK_FIT_RULES.decisionTriples[q3] || ['Delivery and installation', 'Warehousing', 'Component production'];
    if (stagesContainer) {
      stagesContainer.innerHTML = '';
      stages.forEach((st, idx) => {
        const div = document.createElement('div');
        if (idx < stages.length - 1) {
          div.style.borderBottom = '1px solid var(--color-stone-300)';
          div.style.paddingBottom = '8px';
        }
        div.innerHTML = `<div style="font-weight: 600; color: var(--color-forest-700);">${st}</div><div class="caption-text" style="color: var(--color-stone-600);">${QUICK_FIT_RULES.stageDescriptions[st] || ''}</div>`;
        stagesContainer.appendChild(div);
      });
    }

    if (sendToApi && window.SW_API && window.SW_API.submitFitCheck) {
      try {
        window.SW_API.submitFitCheck({
          answers: { q1, q2, q3, q4, q5, q6 },
          result: outcome.status,
          recommendedStages: stages
        }).catch(() => {});
      } catch (err) {}
    }

    return true;
  }

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    updateResult(true);
  });

  form.addEventListener('change', () => {
    updateResult(false);
  });
});

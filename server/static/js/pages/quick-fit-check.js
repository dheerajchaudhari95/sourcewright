// Quick fit check dynamic calculation & anonymous API persistence
const QUICK_FIT_RULES = {
  questions: [
    { name: 'q1', label: 'Question 1 (What do you make?)' },
    { name: 'q2', label: 'Question 2 (How many people work in your business?)' },
    { name: 'q3', label: 'Question 3 (What is the decision on your mind?)' },
    { name: 'q4', label: 'Question 4 (When do you need to decide?)' },
    { name: 'q5', label: 'Question 5 (What data do you have on cost per stage?)' },
    { name: 'q6', label: 'Question 6 (Do you want us to choose suppliers or partners for you?)' }
  ],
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
  const resultPanel = document.getElementById('result-panel');
  const resultHeading = document.getElementById('result-heading');
  const resultStatus = document.getElementById('result-status');
  const resultDesc = document.getElementById('result-desc');
  const stagesContainer = document.getElementById('stages-container');
  const resultCtaBtn = document.getElementById('result-cta-btn');
  const submitBtn = form ? form.querySelector('button[type="submit"]') : null;
  const cfg = (typeof window !== 'undefined' && window.SW_CONFIG) ? window.SW_CONFIG : {};

  if (!form) return;

  function evaluateOutcome(q1, q2, q4, q6) {
    if (q1 === 'Something else' || q6 === 'Yes') return QUICK_FIT_RULES.outcomes.notFit;
    if (q1 === 'Office or hospitality furniture') return QUICK_FIT_RULES.outcomes.scopeFirst;
    if (q2 === 'Under 10' && q4 === 'Just exploring') return QUICK_FIT_RULES.outcomes.conversationFirst;
    return QUICK_FIT_RULES.outcomes.goodFit;
  }

  function renderResultPanel(outcome, stages) {
    const contactHref = (cfg.urls && cfg.urls.contact) || (resultCtaBtn ? resultCtaBtn.getAttribute('href') : '');

    if (resultStatus) resultStatus.textContent = outcome.status;
    if (resultDesc) resultDesc.textContent = outcome.desc;
    if (resultCtaBtn) {
      resultCtaBtn.textContent = outcome.btnText;
      if (contactHref) resultCtaBtn.href = contactHref;
    }

    if (stagesContainer) {
      stagesContainer.innerHTML = '';
      stages.forEach((st, idx) => {
        const div = document.createElement('div');
        if (idx < stages.length - 1) {
          div.style.borderBottom = '1px solid var(--color-stone-300)';
          div.style.paddingBottom = '8px';
        }
        const titleEl = document.createElement('div');
        titleEl.style.fontWeight = '600';
        titleEl.style.color = 'var(--color-forest-700)';
        titleEl.textContent = st;
        const descEl = document.createElement('div');
        descEl.className = 'caption-text';
        descEl.style.color = 'var(--color-stone-600)';
        descEl.textContent = QUICK_FIT_RULES.stageDescriptions[st] || '';
        div.appendChild(titleEl);
        div.appendChild(descEl);
        stagesContainer.appendChild(div);
      });
    }
  }

  function sendAnalyticsFireAndForget(payload) {
    try {
      if (typeof window !== 'undefined' && window.SW_API && typeof window.SW_API.submitFitCheck === 'function') {
        Promise.resolve(window.SW_API.submitFitCheck(payload)).catch(() => {});
      }
    } catch (err) {}
  }

  function updateResult(isSubmit) {
    if (submitBtn) submitBtn.disabled = false;

    const getVal = (name) => {
      const radio = form.querySelector(`input[name="${name}"]:checked`);
      return radio ? radio.value : null;
    };

    const answers = {};
    const missing = [];
    QUICK_FIT_RULES.questions.forEach((q) => {
      const val = getVal(q.name);
      answers[q.name] = val;
      if (!val) missing.push(q);
    });

    const prevError = form.querySelector('.form-error-banner');
    if (prevError) prevError.remove();

    if (missing.length > 0) {
      if (!isSubmit) return false;
      const errorDiv = document.createElement('div');
      errorDiv.className = 'form-error-banner';
      errorDiv.setAttribute('role', 'alert');
      errorDiv.style.color = 'var(--color-error, #b91c1c)';
      errorDiv.style.marginBottom = 'var(--space-16)';
      errorDiv.style.fontSize = '14px';
      errorDiv.style.fontWeight = '500';
      errorDiv.textContent = `Please answer all six questions before viewing your result. Missing: ${missing.map(m => m.label).join(', ')}.`;
      form.insertBefore(errorDiv, submitBtn);

      const firstMissingInput = form.querySelector(`input[name="${missing[0].name}"]`);
      if (firstMissingInput) {
        const group = firstMissingInput.closest('.form-group') || firstMissingInput;
        if (typeof group.scrollIntoView === 'function') {
          group.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
        if (typeof firstMissingInput.focus === 'function') {
          try {
            firstMissingInput.focus({ preventScroll: true });
          } catch (e) {
            firstMissingInput.focus();
          }
        }
      }
      return false;
    }

    const outcome = evaluateOutcome(answers.q1, answers.q2, answers.q4, answers.q6);
    const stages = QUICK_FIT_RULES.decisionTriples[answers.q3] || ['Delivery and installation', 'Warehousing', 'Component production'];

    // Render synchronously before any network attempt so failures never block the result
    renderResultPanel(outcome, stages);

    if (isSubmit) {
      const scrollTarget = resultPanel || resultHeading || resultStatus;
      if (scrollTarget && typeof scrollTarget.scrollIntoView === 'function') {
        scrollTarget.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
      if (resultHeading) {
        if (!resultHeading.hasAttribute('tabindex')) {
          resultHeading.setAttribute('tabindex', '-1');
        }
        try {
          resultHeading.focus({ preventScroll: true });
        } catch (e) {
          resultHeading.focus();
        }
      }

      sendAnalyticsFireAndForget({
        answers: answers,
        result: outcome.status,
        recommendedStages: stages
      });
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

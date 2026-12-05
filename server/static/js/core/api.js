/**
 * Sourcewright Advisory - Backend Seam (Live CSRF API / Mock Fallback)
 * Live mode is active unless window.SW_CONFIG.mode === 'mock'.
 */
(function(global) {
  const STORAGE_KEYS = {
    NAME: 'sw_name',
    EMAIL: 'sw_email',
    COMPANY: 'sw_company',
    REFERENCE: 'sw_reference',
    INTAKE_DRAFT: 'sourcewright_diagnostic_intake',
    CONFIRMED_CLIENT: 'sourcewright_confirmed_client'
  };

  function getConfig() {
    return global.SW_CONFIG || {};
  }

  function isMockMode() {
    return getConfig().mode === 'mock';
  }

  function getApiBase() {
    return getConfig().apiBase || '';
  }

  function getCookie(name) {
    const cookies = document.cookie ? document.cookie.split(';') : [];
    for (let i = 0; i < cookies.length; i++) {
      const part = cookies[i].trim();
      if (part.startsWith(name + '=')) {
        return decodeURIComponent(part.substring(name.length + 1));
      }
    }
    return '';
  }

  function formatError(err) {
    const firmPhone = (getConfig().firm && getConfig().firm.phoneDisplay) || '+91 98100 00000';
    if (!err || !err.status || err.status >= 500) {
      return `Something went wrong on our side. Please try again, or call us on ${firmPhone}.`;
    }
    if (err.status === 429) {
      return 'Too many requests. Please wait a few minutes and try again.';
    }
    if (err.details) {
      if (typeof err.details.error === 'string' && err.details.error !== 'VALIDATION_ERROR' && err.details.error !== 'BAD_REQUEST') {
        return err.details.error;
      }
      if (typeof err.details.message === 'string' && err.details.message) {
        return err.details.message;
      }
    }
    return err.message || 'Request failed';
  }

  async function requestJson(endpointPath, options) {
    const opts = Object.assign({ credentials: 'same-origin' }, options || {});
    const method = (opts.method || 'GET').toUpperCase();
    const headers = Object.assign({ 'Content-Type': 'application/json' }, opts.headers || {});
    if (method !== 'GET' && method !== 'HEAD') {
      const csrf = getCookie('csrftoken');
      if (csrf) {
        headers['X-CSRFToken'] = csrf;
      }
    }
    opts.headers = headers;

    let resp;
    try {
      resp = await fetch(getApiBase() + endpointPath, opts);
    } catch (networkErr) {
      const err = new Error('Network error');
      err.status = 0;
      err.isNetworkError = true;
      throw err;
    }

    const body = await resp.json().catch(() => ({}));
    if (!resp.ok) {
      const err = new Error(body.message || body.error || 'Request failed');
      err.status = resp.status;
      err.details = body;
      throw err;
    }
    return body;
  }

  async function submitContact(payload) {
    if (isMockMode()) {
      const randNum = String(Math.floor(100 + Math.random() * 900)).padStart(4, '0');
      const reference = 'SW-2026-' + randNum;
      const firstName = (payload.fullName || 'Client').trim().split(/\s+/)[0];
      try {
        sessionStorage.setItem(STORAGE_KEYS.NAME, firstName);
        sessionStorage.setItem(STORAGE_KEYS.EMAIL, payload.email || '');
        sessionStorage.setItem(STORAGE_KEYS.COMPANY, payload.company || '');
        sessionStorage.setItem(STORAGE_KEYS.REFERENCE, reference);
      } catch (e) {}
      return { reference, confirmationToken: 'mock-token', firstName, email: payload.email || '' };
    }
    const cfg = getConfig();
    const bodyPayload = Object.assign(
      {
        consentTextVersion: cfg.consentTextVersion || '2026-10-01',
        formStartedAt: cfg.formStartedAt || ''
      },
      payload
    );
    return requestJson('/leads/', {
      method: 'POST',
      body: JSON.stringify(bodyPayload)
    });
  }

  async function getConfirmation(reference, token) {
    if (isMockMode()) {
      try {
        return {
          firstName: sessionStorage.getItem(STORAGE_KEYS.NAME) || '',
          email: sessionStorage.getItem(STORAGE_KEYS.EMAIL) || '',
          reference: reference || sessionStorage.getItem(STORAGE_KEYS.REFERENCE) || ''
        };
      } catch (e) {
        return { firstName: '', email: '', reference: reference || '' };
      }
    }
    if (!reference || !token) {
      return null;
    }
    const qs = `?token=${encodeURIComponent(token)}`;
    try {
      return await requestJson(`/confirmations/${encodeURIComponent(reference)}/${qs}`, {
        method: 'GET'
      });
    } catch (e) {
      return null;
    }
  }

  async function subscribeNewsletter(email, extra) {
    if (isMockMode()) {
      return { accepted: true, email };
    }
    const cfg = getConfig();
    const payload = Object.assign(
      {
        email,
        consent: true,
        consentTextVersion: cfg.newsletterConsentVersion || 'newsletter-2026-12-05',
        formStartedAt: cfg.formStartedAt || ''
      },
      extra || {}
    );
    return requestJson('/newsletter/', {
      method: 'POST',
      body: JSON.stringify(payload)
    });
  }

  async function createIntakeDraft(extra) {
    if (isMockMode()) {
      return { draftId: 'current', resumeToken: 'mock-resume' };
    }
    return requestJson('/intake/', {
      method: 'POST',
      body: JSON.stringify(extra || {})
    });
  }

  async function saveIntakeDraft(draftId, resumeToken, step, data, skipped) {
    if (isMockMode()) {
      try {
        const key = draftId ? `${STORAGE_KEYS.INTAKE_DRAFT}_${draftId}` : STORAGE_KEYS.INTAKE_DRAFT;
        localStorage.setItem(key, JSON.stringify(Object.assign({ step }, data)));
      } catch (e) {}
      return { saved: true, step };
    }
    return requestJson(`/intake/${encodeURIComponent(draftId)}/`, {
      method: 'PUT',
      headers: { 'X-Resume-Token': resumeToken || '' },
      body: JSON.stringify({ step, data, skipped })
    });
  }

  async function loadIntakeDraft(draftId, resumeToken) {
    if (isMockMode()) {
      try {
        const key = draftId ? `${STORAGE_KEYS.INTAKE_DRAFT}_${draftId}` : STORAGE_KEYS.INTAKE_DRAFT;
        const raw = localStorage.getItem(key);
        return raw ? JSON.parse(raw) : null;
      } catch (e) {
        return null;
      }
    }
    if (!draftId || !resumeToken) return null;
    try {
      return await requestJson(`/intake/${encodeURIComponent(draftId)}/`, {
        method: 'GET',
        headers: { 'X-Resume-Token': resumeToken }
      });
    } catch (e) {
      return null;
    }
  }

  async function submitIntake(draftId, resumeToken, payload) {
    if (isMockMode()) {
      try {
        if (payload && payload.businessName) {
          localStorage.setItem(STORAGE_KEYS.CONFIRMED_CLIENT, payload.businessName);
        }
      } catch (e) {}
      const ref = (function() {
        try { return sessionStorage.getItem(STORAGE_KEYS.REFERENCE); } catch (e) { return null; }
      })() || 'SW-2026-0142';
      return { reference: ref };
    }
    return requestJson(`/intake/${encodeURIComponent(draftId)}/submit/`, {
      method: 'POST',
      headers: { 'X-Resume-Token': resumeToken || '' },
      body: JSON.stringify(payload || {})
    });
  }

  async function submitFitCheck(payload) {
    if (isMockMode()) {
      return { saved: true };
    }
    return requestJson('/fit-checks/', {
      method: 'POST',
      body: JSON.stringify(payload || {})
    });
  }

  global.SW_API = {
    formatError,
    submitContact,
    getConfirmation,
    subscribeNewsletter,
    createIntakeDraft,
    saveIntakeDraft,
    loadIntakeDraft,
    submitIntake,
    submitFitCheck
  };
})(window);

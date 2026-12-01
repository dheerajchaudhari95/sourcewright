/**
 * Sourcewright Advisory - Backend Seam (Mock / Live API Client)
 * In mock mode (API_BASE === ''), uses sessionStorage/localStorage to preserve prototype behaviour.
 * In live mode, calls fetch() against API_BASE + /api/v1/... endpoints.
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

  function isMockMode() {
    const cfg = global.SW_CONFIG || {};
    return !cfg.API_BASE || cfg.MODE === 'mock';
  }

  function getApiBase() {
    return (global.SW_CONFIG && global.SW_CONFIG.API_BASE) || '';
  }

  async function requestJson(path, options) {
    const resp = await fetch(getApiBase() + path, Object.assign({
      headers: { 'Content-Type': 'application/json' }
    }, options));
    const body = await resp.json().catch(() => ({}));
    if (!resp.ok) {
      const err = new Error(body.message || 'Request failed');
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
      } catch (e) {
        // Storage fallback
      }
      return { reference, confirmationToken: 'mock-token' };
    }
    return requestJson('/api/v1/leads', {
      method: 'POST',
      body: JSON.stringify(payload)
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
    const qs = token ? `?token=${encodeURIComponent(token)}` : '';
    return requestJson(`/api/v1/confirmations/${encodeURIComponent(reference)}${qs}`, {
      method: 'GET'
    });
  }

  async function subscribeNewsletter(email) {
    if (isMockMode()) {
      return { accepted: true, email };
    }
    return requestJson('/api/v1/newsletter', {
      method: 'POST',
      body: JSON.stringify({ email })
    });
  }

  async function saveIntakeDraft(draftId, step, data) {
    if (isMockMode()) {
      try {
        const key = draftId ? `${STORAGE_KEYS.INTAKE_DRAFT}_${draftId}` : STORAGE_KEYS.INTAKE_DRAFT;
        const payload = Object.assign({ step }, data);
        localStorage.setItem(key, JSON.stringify(payload));
      } catch (e) {
        // Storage fallback
      }
      return { saved: true, step };
    }
    return requestJson(`/api/v1/intake/${encodeURIComponent(draftId || 'current')}`, {
      method: 'PUT',
      body: JSON.stringify({ step, data })
    });
  }

  async function loadIntakeDraft(draftId) {
    if (isMockMode()) {
      try {
        const key = draftId ? `${STORAGE_KEYS.INTAKE_DRAFT}_${draftId}` : STORAGE_KEYS.INTAKE_DRAFT;
        const raw = localStorage.getItem(key);
        return raw ? JSON.parse(raw) : null;
      } catch (e) {
        return null;
      }
    }
    try {
      return await requestJson(`/api/v1/intake/${encodeURIComponent(draftId || 'current')}`, {
        method: 'GET'
      });
    } catch (e) {
      return null;
    }
  }

  async function submitIntake(draftId, payload) {
    if (isMockMode()) {
      try {
        if (payload && payload.businessName) {
          localStorage.setItem(STORAGE_KEYS.CONFIRMED_CLIENT, payload.businessName);
        }
      } catch (e) {
        // Storage fallback
      }
      const ref = (function() {
        try { return sessionStorage.getItem(STORAGE_KEYS.REFERENCE); } catch (e) { return null; }
      })() || 'SW-2026-0142';
      return { reference: ref };
    }
    return requestJson(`/api/v1/intake/${encodeURIComponent(draftId || 'current')}/submit`, {
      method: 'POST',
      body: JSON.stringify(payload || {})
    });
  }

  global.SW_API = {
    submitContact,
    getConfirmation,
    subscribeNewsletter,
    saveIntakeDraft,
    loadIntakeDraft,
    submitIntake
  };
})(window);

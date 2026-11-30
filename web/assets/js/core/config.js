/**
 * Sourcewright Advisory - Runtime Configuration
 * Set API_BASE (e.g. 'https://api.sourcewright.in') and MODE: 'live' when connecting a backend.
 */
(function(global) {
  const apiBase = '';
  global.SW_CONFIG = {
    API_BASE: apiBase,
    MODE: apiBase ? 'live' : 'mock',
    CONSENT_TEXT_VERSION: '2026-10-01'
  };
})(window);

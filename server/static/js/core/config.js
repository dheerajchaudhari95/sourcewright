/**
 * Sourcewright Advisory - Runtime Configuration Fallback
 * Server-rendered base.html populates window.SW_CONFIG directly.
 */
(function(global) {
  if (!global.SW_CONFIG) {
    global.SW_CONFIG = {
      mode: 'live',
      apiBase: '/api/v1',
      demoMode: true,
      consentTextVersion: '2026-10-01',
      urls: {}
    };
  }
})(window);

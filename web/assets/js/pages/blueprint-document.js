/**
 * Sourcewright Sample Blueprint - Document Viewer Controller
 * Handles embed mode (?embed=1, ?page=N) and toolbar contents jump navigation.
 */
(function() {
  const params = new URLSearchParams(window.location.search);
  const isEmbed = params.get('embed') === '1';
  const pageParam = params.get('page');

  if (isEmbed) {
    document.documentElement.classList.add('is-embed');
    document.body.classList.add('is-embed');
    if (pageParam) {
      const targetId = 'page-' + pageParam;
      const pages = document.querySelectorAll('.doc-page');
      pages.forEach((p) => {
        if (p.id !== targetId) {
          p.style.display = 'none';
        }
      });
    }
  }

  document.addEventListener('DOMContentLoaded', () => {
    const jumpSelect = document.getElementById('doc-jump-select');
    if (jumpSelect) {
      jumpSelect.addEventListener('change', (e) => {
        const val = e.target.value;
        if (val) {
          const target = document.getElementById(val);
          if (target) {
            target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            history.replaceState(null, '', '#' + val);
          }
        }
      });
    }
  });
})();

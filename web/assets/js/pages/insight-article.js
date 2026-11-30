
// Table of Contents Scroll-Spy and Copy Link
document.addEventListener('DOMContentLoaded', () => {
  const copyBtn = document.getElementById('copy-link-btn');
  if (copyBtn) {
    copyBtn.addEventListener('click', () => {
      navigator.clipboard.writeText(window.location.href).then(() => {
        copyBtn.textContent = 'Copied!';
        setTimeout(() => {
          copyBtn.textContent = 'Copy link';
        }, 2000);
      }).catch(() => {
        copyBtn.textContent = 'Link copied';
      });
    });
  }

  // Scroll spy for TOC links
  const sections = document.querySelectorAll('.editorial-reading-col h2[id], article h2[id]');
  const tocLinks = document.querySelectorAll('.toc-link');

  window.addEventListener('scroll', () => {
    let current = '';
    sections.forEach(sec => {
      const top = sec.getBoundingClientRect().top;
      if (top <= 120) {
        current = sec.getAttribute('id');
      }
    });

    tocLinks.forEach(link => {
      if (link.getAttribute('href') === '#' + current) {
        link.style.color = 'var(--color-teak-600)';
        link.style.fontWeight = '600';
      } else {
        link.style.color = 'var(--color-ink-900)';
        link.style.fontWeight = 'normal';
      }
    });
  });
});

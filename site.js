(() => {
  'use strict';
  if (document.querySelector('.about-page') && window.location.hash === '#education') {
    window.location.replace('cv.html#education');
    return;
  }
  document.querySelectorAll('.copy-citation').forEach(button => {
    button.addEventListener('click', async () => {
      const source = button.closest('.publication').querySelector('.citation-source');
      const text = source.textContent.trim();
      const status = document.getElementById('citation-status');
      try {
        if (!navigator.clipboard?.writeText) throw new Error('Clipboard unavailable');
        await navigator.clipboard.writeText(text);
        button.textContent = 'Copied';
        button.classList.add('copied');
        if (status) status.textContent = 'Citation copied to clipboard.';
        window.setTimeout(() => { button.textContent = 'Copy citation'; button.classList.remove('copied'); }, 2200);
      } catch {
        source.hidden = false;
        button.textContent = 'Citation shown below';
        if (status) status.textContent = 'Select the citation below to copy it.';
      }
    });
  });
})();

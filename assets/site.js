(() => {
  const toggle = document.querySelector('#theme-toggle');
  const prefersDark = window.matchMedia('(prefers-color-scheme: dark)');
  let preference = null;
  try { preference = localStorage.getItem('theme'); } catch (_) { /* Storage is optional. */ }
  function setTheme(dark) {
    document.documentElement.dataset.theme = dark ? 'dark' : 'light';
    toggle.textContent = dark ? 'Light' : 'Dark';
    toggle.setAttribute('aria-pressed', String(dark));
    toggle.setAttribute('aria-label', `Switch to ${dark ? 'light' : 'dark'} mode`);
  }
  setTheme(preference ? preference === 'dark' : prefersDark.matches);
  toggle.hidden = false;
  toggle.addEventListener('click', () => {
    const dark = document.documentElement.dataset.theme !== 'dark';
    preference = dark ? 'dark' : 'light';
    setTheme(dark);
    try { localStorage.setItem('theme', preference); } catch (_) { /* Keep theme for this page. */ }
  });
  prefersDark.addEventListener('change', event => { if (!preference) setTheme(event.matches); });
  document.querySelectorAll('.copy-citation').forEach(button => {
    button.hidden = false;
    button.addEventListener('click', async () => {
      const citation = button.closest('.citation');
      const code = citation.querySelector('code');
      const status = citation.querySelector('.copy-status');
      try {
        await navigator.clipboard.writeText(code.textContent);
        status.textContent = 'Copied.';
      } catch (_) {
        const range = document.createRange();
        range.selectNodeContents(code);
        const selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
        status.textContent = 'Citation selected. Press Ctrl+C or ⌘C to copy.';
      }
    });
  });
})();

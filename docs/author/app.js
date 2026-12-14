'use strict';
(() => {
  const links = [...document.querySelectorAll('.picker nav a')];
  const panels = [...document.querySelectorAll('.panel')];
  const language = document.querySelector('.locale');
  const en = document.documentElement.lang === 'en';
  const text = (zh, eng) => en ? eng : zh;
  let action = 0;
  let reset;
  const initial = '#home';
  function show(hash) {
    const id = links.some(link => link.hash === hash) ? hash : initial;
    action++;
    clearTimeout(reset);
    for (const link of links) {
      if (link.hash === id) link.setAttribute('aria-current', 'true');
      else link.removeAttribute('aria-current');
    }
    for (const panel of panels) {
      panel.hidden = '#' + panel.id !== id;
      panel.querySelector('.status').textContent = '';
      const button = panel.querySelector('button');
      button.classList.remove('done');
      button.querySelector('span').textContent = text('复制指令', 'Copy prompt');
    }
    language.hash = id;
  }
  function selectCode(code) {
    const selection = window.getSelection();
    const range = document.createRange();
    range.selectNodeContents(code);
    selection.removeAllRanges();
    selection.addRange(range);
  }
  for (const panel of panels) {
    const button = panel.querySelector('button');
    const code = panel.querySelector('code');
    const status = panel.querySelector('.status');
    const label = button.querySelector('span');
    button.addEventListener('click', async () => {
      const serial = ++action;
      const prompt = code.textContent.trim();
      clearTimeout(reset);
      status.textContent = '';
      let ok = false;
      try {
        await navigator.clipboard.writeText(prompt);
        ok = true;
      } catch {
        if (serial !== action) return;
        selectCode(code);
        try { ok = document.execCommand('copy'); } catch { /* The text remains selectable. */ }
        if (ok) window.getSelection().removeAllRanges();
      }
      if (serial !== action) return;
      button.classList.toggle('done', ok);
      label.textContent = ok ? text('已复制', 'Copied') : text('复制指令', 'Copy prompt');
      status.textContent = ok
        ? text('已复制，粘贴到网站项目的 Agent 即可。', 'Copied. Paste into your site agent.')
        : text('已选中文字，请手动复制。', 'Text selected. Copy it manually.');
      reset = setTimeout(() => {
        label.textContent = text('复制指令', 'Copy prompt');
        status.textContent = '';
        button.classList.remove('done');
      }, 4100);
    });
  }
  for (const link of links) {
    link.addEventListener('click', event => {
      if (event.altKey || event.ctrlKey || event.shiftKey || event.metaKey) return;
      event.preventDefault();
      if (location.hash !== link.hash) history.pushState(null, '', link.hash);
      show(link.hash);
    });
  }
  show(location.hash);
  window.addEventListener('hashchange', () => show(location.hash));
  window.addEventListener('popstate', () => show(location.hash));
  document.documentElement.classList.add('js');
})();

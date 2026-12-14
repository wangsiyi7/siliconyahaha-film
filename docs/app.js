'use strict';
(() => {
  const $ = selector => document.querySelector(selector);
  const all = selector => [...document.querySelectorAll(selector)];
  const root = document.documentElement;
  const reel = $('.reel');
  const next = $('.forward');
  const prev = $('.prev');
  const dialog = $('#theater');
  const landscape = $('#landscape');
  const portrait = $('#portrait');
  const hero = $('.hero-still img');
  const score = $('audio');
  const listen = $('#listen');
  const musicPosition = $('#scrub');
  const wipe = $('#wipe');
  const lang = $('#lang');
  const preferStatic = window.matchMedia('(prefers-reduced-motion: reduce)');
  const parseTime = value => String(Math.floor(value / 60)).padStart(2,'0') + ':' + String(Math.floor(value % 60)).padStart(2,'0');
  const params = new URLSearchParams(location.search);
  let english = params.get('lang') === 'en';
  let subtitle = english ? 1 : 0;
  let activeFilm;
  let lastTrigger;
  const translate = (zh, en) => english ? en : zh;
  const pressed = (arr, node) => arr.forEach(button => button.setAttribute('aria-pressed', String(button === node)));
  const captions = all('[data-track]');
  const pictures = {
    coast: ['挎着相机的玉兔坐在海边，自行车靠在身后。','A scarfed rabbit, camera and bicycle by the sea.'],
    station: ['车站里，玉兔提着旅行箱等待列车。','The traveler and a suitcase at Rabbit Hole station.'],
    desk: ['玉兔站在摆满书本的工作台上。','A small rabbit among the books on a workbench.']
  };

  function setPictureDescription() {
    hero.alt = pictures[hero.dataset.scene || 'coast'][Number(english)];
  }
  function setWipe() {
    $('.compare').style.setProperty('--split',wipe.value + '%');
    const mesh = $('.compare').classList.contains('mesh');
    const name = mesh ? translate('网格','Mesh') : translate('白模','Clay');
    wipe.setAttribute('aria-valuetext',name + ' ' + wipe.value + '%');
  }
  function audioLabel() {
    listen.querySelector('use').setAttribute('href',score.paused ? '#play' : '#pause');
    listen.setAttribute('aria-label',score.paused ? translate('播放配乐','Play score') : translate('暂停配乐','Pause score'));
  }
  function changeSubtitle(which) {
    subtitle = which;
    for (const [index,track] of Array.from(landscape.textTracks).entries()) {
      if (index < 2) track.mode = index === which ? 'showing' : 'disabled';
    }
    pressed(captions, captions.find(btn => Number(btn.dataset.track) === which));
  }
  const bilingual = all('[data-en]').map(n => [n, n.textContent, n.dataset.en]);
  const aria = all('[data-aria-en]').map(n => [n, n.getAttribute('aria-label'), n.dataset.ariaEn]);
  function setLanguage(en) {
    english = en;
    root.lang = en ? 'en' : 'zh-CN';
    $('#author-link').href = en ? 'author/en.html' : 'author/';
    document.title = translate('下一站，兔子洞','Next Stop, Rabbit Hole') + ' · SiliconYahaha';
    bilingual.forEach(([el, zh, value]) => {el.textContent = en ? value : zh;});
    aria.forEach(([el, zh, value]) => {el.setAttribute('aria-label', en ? value : zh);});
    const title = all('#film-title span');
    title[0].textContent = translate('下一站，','Next Stop, ');
    title[1].textContent = translate('兔子洞','Rabbit Hole');
    $('#translation').textContent = translate('Next Stop, Rabbit Hole','下一站，兔子洞');
    $('#translation').lang = en ? 'zh-CN' : 'en';
    lang.textContent = en ? '中文' : 'EN';
    lang.setAttribute('aria-label',en ? '切换至中文' : 'Switch to English');
    if (subtitle >= 0) changeSubtitle(en ? 1 : 0);
    setPictureDescription();
    audioLabel();
    setWipe();
  }
  lang.addEventListener('click', () => {
    setLanguage(!english);
    const url = new URL(location.href);
    if (english) url.searchParams.set('lang','en');
    else url.searchParams.delete('lang');
    history.replaceState(null,'',url);
  });

  // Keep the current poster visible until the requested frame is decoded.
  let pending = 0;
  const stillButtons = all('[data-still]');
  stillButtons.forEach(btn => btn.addEventListener('click',async () => {
    const id = ++pending;
    const name = btn.dataset.still;
    const picture = new Image();
    picture.src = 'images/' + name + '.webp';
    try { await picture.decode(); } catch { return; }
    if (id !== pending) return;
    hero.src = picture.src;
    hero.dataset.scene = name;
    setPictureDescription();
    pressed(stillButtons,btn);
    if (!preferStatic.matches) hero.animate([{opacity:.72},{opacity:1}],{duration:200});
  }));

  function updatePaging() {
    const max = reel.scrollWidth - reel.clientWidth;
    prev.disabled = reel.scrollLeft < 2;
    next.disabled = max - reel.scrollLeft < 2;
  }
  function moveReel(dir) {
    const cards = reel.children;
    const step = cards[1].offsetLeft - cards[0].offsetLeft;
    const move = Math.max(1,Math.floor((reel.clientWidth+4) / step));
    reel.scrollBy({left:dir*move*step, behavior:preferStatic.matches ? 'instant' : 'smooth'});
  }
  prev.addEventListener('click',() => moveReel(-1));
  next.addEventListener('click',() => moveReel(1));
  reel.addEventListener('scroll',updatePaging,{passive:true});
  window.addEventListener('resize',updatePaging);
  reel.addEventListener('keydown',evt => {
    const delta = {ArrowLeft:-1, ArrowRight:1}[evt.key];
    if (!delta) return;
    const shots = all('.shot');
    const dest = shots[shots.indexOf(document.activeElement) + delta];
    if (!dest) return;
    evt.preventDefault();
    dest.focus();
    dest.scrollIntoView({block:'nearest',inline:'nearest',behavior:'instant'});
  });
  updatePaging();

  function openFilm(kind,seconds,trigger) {
    if (!dialog.showModal) {
      location.href = kind==='short' ? 'media/vertical.mp4' : 'media/film.mp4#t='+seconds;
      return;
    }
    score.pause();
    const short = kind === 'short';
    if (activeFilm) activeFilm.pause();
    activeFilm = short ? portrait : landscape;
    lastTrigger = trigger;
    portrait.hidden = !short;
    landscape.hidden = short;
    $('.captions').hidden = short;
    $('#play-error').hidden = true;
    $('#playing').textContent = translate('下一站，兔子洞','Next Stop, Rabbit Hole') + (short ? ' · 9:16' : '');
    dialog.classList.toggle('vertical',short);
    if (!short) changeSubtitle(subtitle);
    if (!dialog.open) dialog.showModal();
    activeFilm.currentTime = Math.max(0,Math.min(seconds,short?29:71));
    const source = activeFilm;
    source.play().catch(err => {
      if (err.name === 'NotAllowedError' || err.name === 'AbortError' || source !== activeFilm) return;
      $('#play-error a').href = short ? 'media/vertical.mp4' : 'media/film.mp4';
      $('#play-error').hidden = false;
    });
    if (trigger?.classList.contains('shot')) {
      all('.shot').forEach(node => node.removeAttribute('aria-current'));
      trigger.setAttribute('aria-current','true');
    }
  }
  all('[data-film]').forEach(a => a.addEventListener('click',event => {
    if (event.ctrlKey || event.metaKey || event.altKey || event.shiftKey) return;
    event.preventDefault();
    openFilm(a.dataset.film, Number(a.dataset.start || 0),a);
  }));
  captions.forEach(btn => btn.addEventListener('click',()=>changeSubtitle(Number(btn.dataset.track))));
  landscape.textTracks.addEventListener('change',() => {
    if (activeFilm !== landscape || !dialog.open) return;
    const choice = Array.from(landscape.textTracks).slice(0,2).findIndex(t=>t.mode==='showing');
    subtitle = choice;
    pressed(captions,captions.find(btn=>Number(btn.dataset.track)===choice));
  });
  $('#dismiss').addEventListener('click',()=>dialog.close());
  dialog.addEventListener('click',evt=>{if (evt.target===dialog) dialog.close();});
  dialog.addEventListener('close',()=>{
    landscape.pause();
    portrait.pause();
    activeFilm = null;
    if (location.hash === '#watch' || location.hash === '#short') {
      const url = new URL(location.href);
      url.hash = '';
      url.searchParams.delete('t');
      history.replaceState(null,'',url);
    }
    if (lastTrigger) lastTrigger.focus({preventScroll:true});
  });
  dialog.addEventListener('keydown',evt=>{
    if (evt.target?.tagName === 'VIDEO' || !activeFilm) return;
    if (evt.key==='ArrowLeft' || evt.key==='ArrowRight') {
      evt.preventDefault();
      activeFilm.currentTime = Math.max(0,activeFilm.currentTime + (evt.key==='ArrowLeft'?-5:5));
    }
  });

  const layers = all('[data-layer]');
  let change = 0;
  layers.forEach(btn=>btn.addEventListener('click',async () => {
    const id = ++change;
    const candidate = new Image();
    candidate.src = 'images/' + btn.dataset.layer + '.webp';
    try {await candidate.decode();} catch {return;}
    if (id !== change) return;
    $('.overlay img').src = candidate.src;
    $('.compare').classList.toggle('mesh',btn.dataset.layer==='wireproof');
    pressed(layers,btn);
    if (Number(wipe.value)<15) wipe.value='47';
    setWipe();
  }));
  wipe.addEventListener('input',setWipe);

  const wave = $('#wave');
  let bars = Array.from({length:64},()=>38);
  let count = 0;
  function drawBars() {
    const length = Math.min(bars.length,Math.max(1,Math.floor(wave.clientWidth / 4)));
    if (count===length) return;
    count = length;
    const nodes = document.createDocumentFragment();
    for(let i=0;i<count;i++) {
      const el=document.createElement('i');
      const height = bars[Math.floor(i / count * bars.length)];
      el.style.height=Math.max(6,height)+'%';
      nodes.appendChild(el);
    }
    wave.replaceChildren(nodes);
    audioPosition();
  }
  function audioPosition() {
    const t=score.currentTime;
    musicPosition.value=String(t);
    const stamp = parseTime(t) + ' / 01:12';
    $('#clock').textContent=stamp;
    musicPosition.setAttribute('aria-valuetext',stamp);
    const ix=count*t/72;
    for(let i=0;i<count;i++)wave.children[i].classList.toggle('elapsed',i<ix);
  }
  listen.addEventListener('click',()=>{
    if (!score.paused){score.pause();return;}
    if (activeFilm) activeFilm.pause();
    score.play().catch(()=>{ score.controls=true;score.style.display='block'; });
  });
  for (const event of ['pause','playing','ended'])score.addEventListener(event,audioLabel);
  score.addEventListener('timeupdate', audioPosition);
  musicPosition.addEventListener('input',()=>{
    score.currentTime=Number(musicPosition.value);
    audioPosition();
  });
  drawBars();
  window.addEventListener('resize',drawBars);
  fetch('media/score.json').then(r=>r.json()).then(data=>{
    bars=data;count=0;drawBars();
  }).catch(()=>{ /* The seek control works with its plain fallback. */ });
  setLanguage(english);
  function followLink() {
    const at = Number(new URLSearchParams(location.search).get('t')) || 0;
    if (location.hash === '#watch') openFilm('feature',at,$('.play'));
    else if (location.hash === '#short') openFilm('short',0,$('.short'));
    else if (dialog.open) dialog.close();
  }
  window.addEventListener('hashchange',followLink);
  followLink();
})();

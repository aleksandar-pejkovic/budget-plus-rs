(() => {
  const figure = document.querySelector('.hero-journal');
  const overlay = figure?.querySelector('.hero-demo-overlay');
  const button = figure?.querySelector('.hero-demo-replay');
  if (!overlay || !button || !window.matchMedia) return;
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const zoom = figure.querySelector('.zoom-image');
  let timers = [];
  let frames;
  let automatic = true;

  function stop() {
    timers.forEach(clearTimeout);
    timers = [];
    overlay.hidden = true;
    delete overlay.dataset.phase;
    button.textContent = 'Pogledajte ponovo';
  }

  function loadFrames() {
    frames ??= Promise.all([...overlay.querySelectorAll('img[data-src]')].map(img => {
      img.src = img.dataset.src;
      return img.decode();
    }));
    return frames;
  }

  async function play() {
    if (reducedMotion.matches) return;
    try {
      await loadFrames();
    } catch {
      stop();
      button.hidden = true;
      return;
    }
    if (reducedMotion.matches || document.hidden || zoom?.matches(':focus-visible')) return;
    stop();
    button.hidden = false;
    button.textContent = 'Zaustavite prikaz';
    overlay.dataset.phase = 'izvod';
    overlay.hidden = false;
    timers = [
      setTimeout(() => { overlay.dataset.phase = 'klik'; }, 1150),
      setTimeout(() => { overlay.dataset.phase = 'nalog'; }, 2180),
      setTimeout(stop, 3600),
    ];
  }

  zoom?.addEventListener('focus', stop);
  zoom?.addEventListener('click', stop);
  document.addEventListener('visibilitychange', () => { if (document.hidden) stop(); });
  reducedMotion.addEventListener('change', () => {
    stop();
    button.hidden = reducedMotion.matches || automatic;
  });
  button.addEventListener('click', () => { if (overlay.hidden) void play(); else stop(); });
  if ('IntersectionObserver' in window && !reducedMotion.matches) {
    const observer = new IntersectionObserver(entries => {
      if (!entries.some(entry => entry.isIntersecting)) return;
      observer.disconnect();
      automatic = false;
      void play();
    }, { threshold: .5 });
    observer.observe(overlay.parentElement);
  }
})();

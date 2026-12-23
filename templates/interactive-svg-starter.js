/* Theme-Safe Responsive Inline SVG Starter (works identically in Light & Dark modes)
 * Always reference CSS custom properties (--svg-bg, --svg-ink, --svg-grid, --svg-primary,
 * --svg-secondary, --svg-warn, --svg-ok) instead of hardcoded light canvas hex colours.
 */
window.UTB_SVGS = window.UTB_SVGS || {};
window.UTB_SVGS.demo_svg_1 = function(container){
  const NS = 'http://www.w3.org/2000/svg';
  const wrap = document.createElement('div');
  wrap.className = 'svg-wrap';
  const ctrl = document.createElement('div');
  ctrl.className = 'slider-row';
  ctrl.innerHTML = '<label for="demoParam">Parameter x:</label><input id="demoParam" type="range" min="1" max="10" value="5"><strong id="demoVal">5</strong>';
  const svg = document.createElementNS(NS, 'svg');
  svg.setAttribute('viewBox', '0 0 420 150');
  svg.setAttribute('role', 'img');
  svg.setAttribute('aria-label', 'Interactive parameter scaling diagram');
  wrap.append(svg);
  container.append(ctrl, wrap);

  function draw(val){
    svg.replaceChildren();
    const mk = (tag, attrs, text) => {
      const n = document.createElementNS(NS, tag);
      for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, String(v));
      if (text != null) n.textContent = text;
      svg.append(n);
    };
    mk('rect', { x: 20, y: 55, width: val * 36, height: 34, rx: 6, fill: 'var(--svg-primary)' });
    mk('text', { x: 20, y: 36, fill: 'var(--svg-ink)', 'font-size': 15, 'font-weight': '600' }, `Bar width scales linearly: x = ${val}`);
    mk('text', { x: 20, y: 122, fill: 'var(--svg-secondary)', 'font-size': 13 }, `Area (x²) = ${val * val}`);
  }
  const input = ctrl.querySelector('#demoParam');
  const out = ctrl.querySelector('#demoVal');
  input.oninput = () => { out.textContent = input.value; draw(Number(input.value)); };
  draw(5);
};

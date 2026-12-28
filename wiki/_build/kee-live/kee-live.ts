/**
 * The live Kee on the "Meet Kee" page: the product's own character with a few
 * things to try. It never says what Kee does; people find out, and the row of
 * golden balls counts what they have found. Browser only: nothing is sent.
 */
import { stage } from '@kee/stage';
import { keeFeels, type KeeMood, type KeeSign } from '@kee/moods';

const FINDS = ['greet', 'shy', 'think', 'write', 'bulb', 'question', 'alert', 'heart', 'out', 'tick', 'lock', 'moon'];
const CSS = `
.kl{--dx-ai-mascot:#8b5cf6;--dx-ai-mascot-cool:#6366f1;--dx-ai-mascot-warm:#ec4899;--dx-ai-mascot-shade:#3b1d8f;--dx-ai-mascot-light:#ffffff;--dx-ai-mascot-gold:#fbbf24;
--l:color-mix(in srgb,currentColor 22%,transparent);border-radius:16px;overflow:hidden;background:color-mix(in srgb,#8b5cf6 13%,transparent);margin:0 0 24px}
.kl *{box-sizing:border-box}.kl-top{display:grid;place-items:center;padding:84px 16px 44px}.kl-kee{position:relative;width:min(240px,56vw);aspect-ratio:1;pointer-events:none}
.kl-kee canvas{position:absolute;inset:-35%;width:170%;height:170%;max-width:none}.kl-kee img{width:100%}
.kl-found{display:flex;gap:9px;justify-content:center;flex-wrap:wrap;padding:0 16px 22px}.kl-found i{width:12px;height:12px;border-radius:50%;border:1.5px solid var(--l);transition:background .3s,border-color .3s}.kl-found i.on{background:#fbbf24;border-color:#d99a06}
.kl-play{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;padding:20px;border-top:1px solid var(--l)}
.kl textarea,.kl input{font:inherit;font-size:16px;color:inherit;background:transparent;border:1px solid var(--l);border-radius:8px;padding:10px 12px;width:100%;min-height:46px}.kl textarea{grid-column:1/-1;resize:vertical;min-height:92px}
.kl button{font:inherit;font-weight:500;color:inherit;background:transparent;border:1px solid var(--l);border-radius:8px;min-height:46px;padding:0 16px;cursor:pointer}.kl button:hover{border-color:#8b5cf6}.kl :focus-visible{outline:3px solid #8b5cf6;outline-offset:2px}
.kl-row{display:flex;gap:12px;flex-wrap:wrap}.kl-row button{flex:1 1 auto}
@media(max-width:560px){.kl-play{grid-template-columns:minmax(0,1fr)}}`;

function start(root: HTMLElement): void {
  root.className = 'kl';
  root.innerHTML = `<style>${CSS}</style><div class="kl-top"><div class="kl-kee"></div></div><div class="kl-found" role="img"></div>
<div class="kl-play"><textarea aria-label="A page to write" placeholder="Write something"></textarea><input type="password" autocomplete="off" aria-label="A password box (nothing is kept)" placeholder="Password">
<div class="kl-row"><button type="button" data-do="ask">Ask Kee</button><button type="button" data-do="publish">Publish</button><button type="button" data-do="like" aria-label="Thumbs up">👍</button></div></div>`;
  const box = root.querySelector<HTMLElement>('.kl-kee')!;
  const found = root.querySelector<HTMLElement>('.kl-found')!;
  const still = root.dataset.still ?? '';
  const canvas = document.createElement('canvas');
  // The colours are set on the root, where the renderer reads them.
  for (const [k, v] of Array.from(CSS.matchAll(/(--dx-ai-mascot[a-z-]*):(#[0-9a-f]{6})/g), (m) => [m[1], m[2]])) document.documentElement.style.setProperty(k, v);
  const moves = !window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const buddy = moves ? stage.add(canvas, box.clientWidth) : null;
  if (!buddy) {
    box.innerHTML = `<img src="${still}" alt="Kee, a small violet alien with a golden ball on one feeler">`;
    found.remove();
    root.querySelector('.kl-play')!.remove();
    return;
  }
  box.append(canvas);
  buddy.measure();
  new IntersectionObserver((e) => stage.show(buddy, e[e.length - 1].isIntersecting)).observe(box);
  found.innerHTML = FINDS.map(() => '<i></i>').join('');
  const seen = new Set<string>();
  const look = () => {
    const now = buddy.showing();
    for (const x of [now.mood, now.sign]) {
      if (!FINDS.includes(x) || seen.has(x)) continue;
      seen.add(x);
      found.children[seen.size - 1].className = 'on';
    }
    found.setAttribute('aria-label', `${seen.size} of ${FINDS.length} found`);
  };
  look();
  window.setInterval(look, 250);

  let timers: number[] = [];
  const later = (ms: number, fn: () => void) => timers.push(window.setTimeout(fn, ms));
  const feel = (mood: KeeMood, sign?: KeeSign) => {
    keeFeels('idle');
    keeFeels(mood, sign);
  };
  const ends = [() => feel('happy', 'bulb'), () => feel('confused'), () => { feel('idle', 'alert'); later(4500, () => feel('happy', 'tick')); }, () => feel('failed')];
  let turn = 0;
  const does: Record<string, () => void> = {
    ask: () => {
      keeFeels('reading', 'think');
      later(2600, () => keeFeels('reading', 'write'));
      later(5200, ends[turn++ % ends.length]);
    },
    publish: () => feel('celebrate'),
    like: () => feel('happy', 'heart'),
  };
  root.querySelectorAll<HTMLButtonElement>('[data-do]').forEach((b) =>
    b.addEventListener('click', () => {
      timers.forEach(clearTimeout);
      timers = [];
      does[b.dataset.do!]();
    }),
  );
}

document.querySelectorAll<HTMLElement>('[data-kee-live]').forEach(start);

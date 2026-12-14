// Paste into use_figma on a design file in the organization plan.
// Fill CONFIG and OPTS. Leave everything below the line alone.
// Returns each page's root id and its screenshot slot id (the slot is where upload_assets puts the image).
const CONFIG = {
  logoSetKey: 'PASTE_COMPONENT_SET_KEY', // search_design_system: "Cohere Logos"
  logoVariant: 'Logo=Cohere Health',
  eyebrow: 'PROPOSED UPDATE FOR INTAKE',
  client: 'the client',
  today: 'ONE PLAIN-ENGLISH PARAGRAPH: how it works today and what goes wrong.',
  status: 'Status: proposal for review. Nothing is built until the client and Cohere Health sign off on the questions above.',
  pageName: 'Client one-pagers'
};
const OPTS = [
  {
    n: 1, tag: 'ALTERNATIVE',
    title: 'Option 1: <plain-English title>',
    summary: 'One sentence a client can repeat to a colleague.',
    whats: ['What staff do first.', 'What the system does next.', 'What is unchanged.'],
    why: ['Why this option is worth considering.'],
    impact: ['Extra steps for provider staff.', 'What appears on screen.', 'What could go wrong.'],
    ask: ['A question the client can answer.'],
    slot: { w: 380, h: 332, side: true } // side:true = beside bullets (w 380). side:false = full width below (w 816)
  }
];
// ---------------------------------------------------------------------------
const H = h => ({ r: parseInt(h.slice(1,3),16)/255, g: parseInt(h.slice(3,5),16)/255, b: parseInt(h.slice(5,7),16)/255 });
const C = { ink:H('#212936'), white:H('#FFFFFF'), kick:H('#7FD6EA'), teal:H('#039EC3'), muted:H('#5B6777'), pale:H('#E6F6FA'), amber:H('#FFF6E0'), border:H('#DADFE8'), page:H('#F8FBFC') };
const W = 880, PAD = 32, CW = W - 2 * PAD;
for (const s of ['Regular','Medium','SemiBold','Bold']) await figma.loadFontAsync({ family: 'Figtree', style: s });

function frame(name, o = {}) {
  const f = figma.createAutoLayout(o.dir || 'VERTICAL', { name });
  f.itemSpacing = o.gap ?? 12;
  const p = o.pad ?? 0;
  f.paddingLeft = f.paddingRight = f.paddingTop = f.paddingBottom = p;
  f.fills = o.fill ? [{ type: 'SOLID', color: o.fill }] : [];
  if (o.radius) f.cornerRadius = o.radius;
  if (o.stroke) { f.strokes = [{ type: 'SOLID', color: o.stroke }]; f.strokeWeight = o.sw || 1; f.strokeAlign = 'INSIDE'; }
  return f;
}
function add(parent, node) { parent.appendChild(node); node.layoutSizingHorizontal = 'FILL'; return node; }
function text(parent, s, w, o = {}) {
  const t = figma.createText();
  t.fontName = { family: 'Figtree', style: o.style || 'Regular' };
  t.fontSize = o.size || 16;
  t.lineHeight = { unit: 'PERCENT', value: o.lh || 150 };
  t.fills = [{ type: 'SOLID', color: o.color || C.ink }];
  t.characters = s;
  t.resize(w, 20);
  t.textAutoResize = 'HEIGHT';
  parent.appendChild(t);
  t.layoutSizingHorizontal = 'FILL';
  return t;
}
function bullets(parent, items, w) {
  for (const s of items) {
    const row = add(parent, frame('Bullet', { dir: 'HORIZONTAL', gap: 10 }));
    const dot = figma.createText();
    dot.fontName = { family: 'Figtree', style: 'Bold' };
    dot.fontSize = 16;
    dot.lineHeight = { unit: 'PERCENT', value: 150 };
    dot.fills = [{ type: 'SOLID', color: C.teal }];
    dot.characters = '•';
    row.appendChild(dot);
    text(row, s, w - 24, {});
  }
}

const logoSet = await figma.importComponentSetByKeyAsync(CONFIG.logoSetKey);
const logoVariant = logoSet.children.find(c => c.name === CONFIG.logoVariant);
if (!logoVariant) return { error: 'logo variant not found', variants: logoSet.children.map(c => c.name) };

const created = [];
let x = 0;
for (const c of figma.currentPage.children) x = Math.max(x, c.x + c.width + 160);
for (const o of OPTS) {
  const root = frame('One-pager - Option ' + o.n, { gap: 0, fill: C.white, radius: 16, stroke: C.border });
  figma.currentPage.appendChild(root);
  root.clipsContent = true;
  root.resize(W, 100);
  root.primaryAxisSizingMode = 'AUTO';
  root.x = x; root.y = 0; x += W + 160;

  const band = add(root, frame('Header', { dir: 'HORIZONTAL', pad: PAD, gap: 24, fill: C.ink }));
  band.counterAxisAlignItems = 'CENTER';
  const titleCol = add(band, frame('Title', { gap: 10 }));
  text(titleCol, CONFIG.eyebrow + '  ·  OPTION ' + o.n + ' OF ' + OPTS.length + (o.tag ? '  ·  ' + o.tag : ''), CW - 140, { style: 'SemiBold', size: 12, color: C.kick, lh: 130 });
  text(titleCol, o.title, CW - 140, { style: 'Bold', size: 26, color: C.white, lh: 120 });
  band.appendChild(logoVariant.createInstance());

  const body = add(root, frame('Body', { gap: 22, pad: PAD }));
  text(body, o.summary, CW, { style: 'SemiBold', size: 18, lh: 140 });

  const today = add(body, frame('Today', { fill: C.page, stroke: C.border, pad: 18, radius: 12, gap: 6 }));
  text(today, 'Where things stand today', CW - 36, { style: 'Bold', size: 15 });
  text(today, CONFIG.today, CW - 36, { size: 15 });

  const wn = add(body, frame('Whats new', { gap: 10 }));
  text(wn, 'What’s new?', CW, { style: 'Bold', size: 20 });
  const mkSlot = () => {
    const col = frame('Screenshot column', { gap: 6 });
    const r = figma.createRectangle();
    r.name = 'Screenshot slot';
    r.resize(o.slot.w, o.slot.h);
    r.fills = [{ type: 'SOLID', color: C.page }];
    r.strokes = [{ type: 'SOLID', color: C.border }];
    r.strokeWeight = 1; r.strokeAlign = 'INSIDE';
    r.cornerRadius = 10;
    col.appendChild(r);
    text(col, 'Sample screen. Names, IDs and dates of birth are made up.', o.slot.w, { size: 12, color: C.muted, lh: 130 });
    return { col, r };
  };
  let slotNode;
  if (o.slot.side) {
    const row = add(wn, frame('Row', { dir: 'HORIZONTAL', gap: 24 }));
    const left = add(row, frame('Bullets', { gap: 10 }));
    bullets(left, o.whats, CW - o.slot.w - 24);
    const s = mkSlot();
    row.appendChild(s.col);
    s.col.layoutSizingHorizontal = 'FIXED';
    s.col.resize(o.slot.w, s.col.height);
    slotNode = s.r;
  } else {
    bullets(wn, o.whats, CW);
    const s = mkSlot();
    wn.appendChild(s.col);
    s.col.layoutSizingHorizontal = 'FILL';
    slotNode = s.r;
  }

  const why = add(body, frame('Why', { gap: 10 }));
  text(why, 'Why this option', CW, { style: 'Bold', size: 20 });
  bullets(why, o.why, CW);

  const imp = add(body, frame('Impact', { fill: C.amber, pad: 20, radius: 12, gap: 10 }));
  text(imp, 'What is the impact for providers?', CW - 40, { style: 'Bold', size: 20 });
  bullets(imp, o.impact, CW - 40);

  const ask = add(body, frame('Ask', { fill: C.pale, stroke: C.teal, sw: 1.5, pad: 20, radius: 12, gap: 10 }));
  text(ask, 'What we need from ' + CONFIG.client, CW - 40, { style: 'Bold', size: 20 });
  bullets(ask, o.ask, CW - 40);

  const foot = add(root, frame('Footer', { fill: C.page, pad: PAD, gap: 6 }));
  text(foot, CONFIG.status, CW, { style: 'SemiBold', size: 14 });
  const others = OPTS.filter(p => p.n !== o.n).map(p => 'Option ' + p.n).join('  ·  ');
  if (others) text(foot, 'See also: ' + others, CW, { size: 13, color: C.muted });

  created.push({ n: o.n, rootId: root.id, slotId: slotNode.id, slotW: o.slot.w, slotH: o.slot.h, height: Math.round(root.height) });
}
figma.currentPage.name = CONFIG.pageName;
return created;

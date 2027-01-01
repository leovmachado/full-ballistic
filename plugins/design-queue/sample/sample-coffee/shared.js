/* Shared by the three sample options: the menu, the order, and the theme and state from the address. */
const PT = document.documentElement.lang === 'pt';
const t = (en, pt) => PT ? pt : en;
const ask = new URLSearchParams(location.search);
document.documentElement.dataset.theme = ask.get('theme') === 'dark' ? 'dark' : 'light';
const CLOSED = ask.get('state') === 'closed';
const MENU = [
  {id:'flat', name:'Flat white', price:4.5, group:0, cup:'#C98B5B', bg:'#F3C9A0', note:t('Smooth, with steamed milk', 'Suave, com leite vaporizado')},
  {id:'esp', name:'Espresso', price:3, group:0, cup:'#4A2A1B', bg:'#E8A27C', note:t('Short and strong', 'Curto e forte')},
  {id:'cap', name:'Cappuccino', price:4.75, group:0, cup:'#B9794A', bg:'#F6DDA6', note:t('Plenty of foam', 'Com bastante espuma')},
  {id:'ice', name:t('Iced latte', 'Latte gelado'), price:5, group:1, cup:'#9C6B4A', bg:'#A9D3DF', note:t('Over ice, oat or whole milk', 'Com gelo e leite à sua escolha')},
  {id:'mat', name:'Matcha', price:5.25, group:1, cup:'#6E9B45', bg:'#CFE0A6', note:t('Whisked green tea', 'Chá verde batido')},
  {id:'lem', name:t('Lemonade', 'Limonada'), price:4, group:1, cup:'#E8C531', bg:'#F7EDA0', note:t('Squeezed this morning', 'Espremida hoje cedo')},
];
const GROUPS = [t('Hot', 'Quentes'), t('Cold', 'Gelados')];
let order = ask.get('state') === 'order' ? {flat:1, mat:1} : {};
let sent = false;
const money = n => PT ? 'R$ ' + (n * 3).toFixed(2).replace('.', ',') : '$' + n.toFixed(2);
const count = () => Object.values(order).reduce((a, b) => a + b, 0);
const total = () => MENU.reduce((sum, m) => sum + m.price * (order[m.id] || 0), 0);
const change = (id, by) => { order = {...order, [id]:Math.max(0, (order[id] || 0) + by)}; sent = false; };
const cup = m => `<svg viewBox="0 0 80 80" aria-hidden="true"><path d="M58 32h6a9 9 0 0 1 0 18h-7" fill="none" stroke="#fff" stroke-width="5"/><path d="M14 26h46l-4 34a8 8 0 0 1-8 7H26a8 8 0 0 1-8-7z" fill="#fff"/><ellipse cx="37" cy="27" rx="23" ry="7" fill="#fff"/><ellipse cx="37" cy="28" rx="19" ry="5" fill="${m.cup}"/></svg>`;
const items = n => n === 1 ? t('1 drink', '1 bebida') : t(n + ' drinks', n + ' bebidas');
const orderLabel = () => sent ? t('Ordered. Ready at 9:10', 'Pedido feito. Pronto às 9h10') : CLOSED ? t('Closed. Opens at 7:00', 'Fechado. Abre às 7h') : count() ? t('Order', 'Pedir') + ` ${items(count())}, ${money(total())}` : t('Pick a drink', 'Escolha uma bebida');
const canOrder = () => !CLOSED && !sent && count() > 0;
/* Redraw and keep the keyboard where it was. */
const redraw = draw => { const k = document.activeElement && document.activeElement.dataset.k; draw(); if (k) { const el = document.querySelector(`[data-k="${k}"]`); if (el) el.focus(); } };
const listen = draw => document.addEventListener('click', e => {
  const b = e.target.closest('button'); if (!b || b.disabled) return;
  if (b.dataset.add) change(b.dataset.add, 1);
  if (b.dataset.less) change(b.dataset.less, -1);
  if (b.dataset.send) { sent = true; order = {}; }
  redraw(draw);
});

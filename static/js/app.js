(() => {
 'use strict';
 const fa = value => new Intl.NumberFormat('fa-IR').format(value);
 const money = value => `${fa(value)} تومان`;
 const cartDialog = document.querySelector('#cart-dialog');
 const searchDialog = document.querySelector('#search-dialog');
 let catalog = [], cart = [], detailQuantity = 1, toastTimer;
 try { const saved = JSON.parse(localStorage.getItem('shirineh-cart-v1') || '[]'); if (Array.isArray(saved)) cart = saved.filter(x => x && Number.isInteger(x.id) && Number.isInteger(x.quantity) && x.quantity > 0 && x.quantity <= 20).slice(0, 30); } catch (_) { cart = []; }
 const toast = message => { const el = document.querySelector('#toast'); el.textContent = message; el.classList.add('visible'); clearTimeout(toastTimer); toastTimer = setTimeout(() => el.classList.remove('visible'), 3200); };
 const save = () => { try { localStorage.setItem('shirineh-cart-v1', JSON.stringify(cart)); } catch (_) { toast('مرورگر اجازه ذخیره سبد را نداد؛ انتخاب‌ها تا بستن صفحه باقی می‌مانند.'); } document.querySelectorAll('.cart-count').forEach(el => el.textContent = fa(cart.reduce((n, x) => n + x.quantity, 0))); document.querySelector('#order-review').hidden = true; };
 const catalogueReady = fetch('/api/catalog').then(r => { if (!r.ok) throw Error(); return r.json(); }).then(data => { catalog = data; cart = cart.filter(x => catalog.some(p => p.id === x.id)); save(); }).catch(() => { toast('بارگذاری محصولات انجام نشد؛ صفحه را دوباره باز کن.'); });
 function node(tag, className, text) { const el = document.createElement(tag); if (className) el.className = className; if (text !== undefined) el.textContent = text; return el; }
 function showDialog(dialog) { if (!dialog.open) dialog.showModal(); document.body.classList.add('modal-open'); }
 function renderCart() {
  const host = document.querySelector('#cart-items'); host.replaceChildren(); let total = 0;
  if (!cart.length) { const empty = node('div', 'cart-empty'); empty.append(node('span', 'empty-flower', '✳'), node('h3', '', 'هنوز خوشمزه‌ای انتخاب نکردی.'), node('p', '', 'یه کوکی کوچیک، شروع خوبیه.')); const link = node('a', 'button', 'بریم سراغ ویترین ↖'); link.href = '/shop'; empty.append(link); host.append(empty); }
  cart.forEach(line => { const p = catalog.find(p => p.id === line.id); if (!p) return; total += p.price * line.quantity;
   const row = node('div', 'cart-row'); const image = node('img'); image.src = `/static/images/${p.image}`; image.alt = p.name;
   const content = node('div'); content.append(node('h3', '', p.name), node('p', '', money(p.price)));
   const actions = node('div', 'cart-row-actions'), quantity = node('div', 'quantity-control');
   [-1, 1].forEach((delta, index) => { if (index) quantity.append(node('span', '', fa(line.quantity))); const b = node('button', '', delta < 0 ? '−' : '+'); b.setAttribute('aria-label', `${delta < 0 ? 'کاهش' : 'افزایش'} تعداد ${p.name}`); b.addEventListener('click', () => { const next = line.quantity + delta; if (next > 20) return toast('حداکثر تعداد هر محصول ۲۰ بسته است.'); if (next < 1) cart = cart.filter(x => x.id !== p.id); else line.quantity = next; save(); renderCart(); }); quantity.append(b); });
   const remove = node('button', 'cart-remove', 'حذف'); remove.setAttribute('aria-label', `حذف ${p.name}`); remove.addEventListener('click', () => { cart = cart.filter(x => x.id !== p.id); save(); renderCart(); }); actions.append(quantity, remove); content.append(actions); row.append(image, content); host.append(row);
  });
  document.querySelector('#cart-summary').hidden = !cart.length; document.querySelector('#cart-total').textContent = money(total);
 }
 document.querySelectorAll('[data-open-cart]').forEach(el => el.addEventListener('click', async () => { await catalogueReady; renderCart(); showDialog(cartDialog); }));
 document.querySelectorAll('[data-open-search]').forEach(el => el.addEventListener('click', () => showDialog(searchDialog)));
 document.querySelectorAll('dialog').forEach(dialog => { dialog.querySelectorAll('[data-close-dialog]').forEach(b => b.addEventListener('click', () => dialog.close())); dialog.addEventListener('close', () => document.body.classList.remove('modal-open')); dialog.addEventListener('click', e => { if (e.target !== dialog) return; const rect = dialog.getBoundingClientRect(); if (e.clientX < rect.left || e.clientX > rect.right || e.clientY < rect.top || e.clientY > rect.bottom) dialog.close(); }); });
 document.querySelectorAll('[data-add]').forEach(button => button.addEventListener('click', async () => { await catalogueReady; const id = Number(button.dataset.add), product = catalog.find(p => p.id === id); if (!product) return toast('محصول در دسترس نیست؛ دوباره تلاش کن.'); const qty = button.hasAttribute('data-use-quantity') ? detailQuantity : 1; const line = cart.find(x => x.id === id); if ((line?.quantity || 0) + qty > 20) return toast('حداکثر تعداد هر محصول ۲۰ بسته است.'); if (line) line.quantity += qty; else cart.push({id, quantity: qty}); save(); toast(`${product.name} به سبد شیرینت اضافه شد ✓`); }));
 document.querySelector('[data-detail-minus]')?.addEventListener('click', () => { detailQuantity = Math.max(1, detailQuantity - 1); document.querySelector('#detail-quantity').textContent = fa(detailQuantity); });
 document.querySelector('[data-detail-plus]')?.addEventListener('click', () => { detailQuantity = Math.min(20, detailQuantity + 1); document.querySelector('#detail-quantity').textContent = fa(detailQuantity); });
 document.querySelector('[data-menu-toggle]').addEventListener('click', e => { const button = e.currentTarget, nav = document.querySelector('.mobile-nav'); nav.hidden = !nav.hidden; button.setAttribute('aria-expanded', String(!nav.hidden)); button.setAttribute('aria-label', nav.hidden ? 'باز کردن منو' : 'بستن منو'); });
 document.querySelector('#review-order').addEventListener('click', async e => {
  const button = e.currentTarget; button.disabled = true;
  try { const response = await fetch('/api/cart/quote', {method: 'POST', headers: {'Content-Type': 'application/json', 'X-CSRF-Token': document.querySelector('meta[name="csrf-token"]').content}, body: JSON.stringify({items: cart})}); const quote = await response.json(); if (!response.ok) throw Error(quote.error || 'خطایی رخ داد؛ دوباره تلاش کن.');
   const review = document.querySelector('#order-review'); review.replaceChildren(node('h3', '', 'خلاصه انتخاب‌های خوشمزه‌ات')); const list = node('ul'); quote.items.forEach(p => list.append(node('li', '', `${p.name} × ${fa(p.quantity)} — ${money(p.subtotal)}`))); review.append(list, node('strong', '', `جمع محصولات: ${money(quote.total)}`));
   const text = ['سلام گوبی بار! این انتخاب‌های منه:', ...quote.items.map(p => `${p.name} × ${fa(p.quantity)} — ${money(p.subtotal)}`), `جمع محصولات: ${money(quote.total)}`, 'لطفاً موجودی و شرایط ارسال را اعلام کنید.'].join('\n');
   if (quote.demo) review.append(node('p', 'demo-note', 'این یک پیش‌نمایش است. هیچ سفارش، رزرو یا پرداختی ثبت نشده است.'));
   else if (/^\d{10,15}$/.test(quote.whatsapp)) { const link = node('a', 'button', 'هماهنگی سفارش در واتس‌اپ ↖'); link.href = `https://wa.me/${quote.whatsapp}?text=${encodeURIComponent(text)}`; link.target = '_blank'; link.rel = 'noopener noreferrer'; review.append(link); }
   else review.append(node('p', 'demo-note', 'راه ارتباطی سفارش هنوز تنظیم نشده است.'));
   const copy = node('button', 'text-link', 'کپی خلاصه انتخاب‌ها'); copy.addEventListener('click', async () => { try { await navigator.clipboard.writeText(text); toast('خلاصه انتخاب‌ها کپی شد ✓'); } catch (_) { toast('کپی خودکار ممکن نیست؛ متن خلاصه را انتخاب و کپی کن.'); } }); review.append(copy); review.hidden = false;
  } catch (error) { toast(error.message || 'ارتباط برقرار نشد؛ دوباره تلاش کن.'); } finally { button.disabled = false; }
 });
 window.addEventListener('storage', event => { if (event.key !== 'shirineh-cart-v1') return; try { const next = JSON.parse(event.newValue || '[]'); if (Array.isArray(next)) cart = next.filter(x => x && Number.isInteger(x.id) && catalog.some(p => p.id === x.id) && Number.isInteger(x.quantity) && x.quantity > 0 && x.quantity <= 20).slice(0,30); } catch (_) { cart = []; } save(); if (cartDialog.open) renderCart(); });
 save();
})();

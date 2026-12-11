"""Shirineh: a Persian handmade bakery catalogue, with no admin panel."""
import os
import secrets
from flask import Flask, abort, jsonify, render_template, request, session
from werkzeug.exceptions import HTTPException
from catalog import PRODUCTS, CATEGORIES


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    # A stable private key is generated outside the public directory if not provided.
    os.makedirs(app.instance_path, exist_ok=True)
    key_path = os.path.join(app.instance_path, 'secret.key')
    secret = os.environ.get('SECRET_KEY')
    if not secret:
        try:
            with open(key_path, 'x', encoding='ascii') as handle:
                handle.write(secrets.token_hex(32))
            os.chmod(key_path, 0o600)
        except FileExistsError:
            pass
        with open(key_path, encoding='ascii') as handle:
            secret = handle.read().strip()
    app.config.update(SECRET_KEY=secret, MAX_CONTENT_LENGTH=16 * 1024,
                      SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE='Lax',
                      SESSION_COOKIE_SECURE=os.environ.get('COOKIE_SECURE') == '1',
                      WHATSAPP_NUMBER=os.environ.get('WHATSAPP_NUMBER', ''),
                      DEMO_CATALOG=os.environ.get('DEMO_CATALOG', '1') != '0')
    if test_config:
        app.config.update(test_config)

    @app.template_filter('fa')
    def persian(value):
        return str(value).translate(str.maketrans('0123456789,', '۰۱۲۳۴۵۶۷۸۹٬'))

    @app.template_filter('money')
    def money(value):
        return persian(f'{value:,}')

    @app.context_processor
    def shared():
        if 'csrf_token' not in session:
            session['csrf_token'] = secrets.token_urlsafe(32)
        return dict(categories=CATEGORIES, csrf_token=session['csrf_token'])

    @app.get('/')
    def home():
        return render_template('home.html', products=PRODUCTS[:8], title='گوبی بار | شیرینی و شکلات دست‌ساز')

    @app.get('/shop')
    def shop():
        category = request.args.get('category', 'all')
        query = request.args.get('q', '').strip()[:80]
        sort = request.args.get('sort', 'featured')
        filtered = [p for p in PRODUCTS if (category == 'all' or p['category'] == category)
                    and (not query or query.casefold() in (p['name'] + ' ' + p['description'] + ' ' + p['english'] + ' ' + p['slug']).casefold())]
        if sort in ('price-asc', 'price-desc'):
            filtered.sort(key=lambda p: p['price'], reverse=sort == 'price-desc')
        return render_template('shop.html', products=filtered, selected=category, query=query,
                               sort=sort, title='ویترین گوبی بار | شیرینی و شکلات دست‌ساز')

    @app.get('/products/<slug>')
    def product(slug):
        item = next((p for p in PRODUCTS if p['slug'] == slug), None)
        if not item:
            abort(404)
        related = [p for p in PRODUCTS if p['id'] != item['id'] and p['category'] == item['category']][:3]
        return render_template('product.html', product=item, products=related, title=item['name'] + ' | گوبی بار')

    @app.get('/about')
    def about():
        return render_template('about.html', title='داستان گوبی بار | شیرینی از جنس حال خوب')

    @app.get('/faq')
    def faq():
        return render_template('faq.html', title='راهنمای انتخاب و سفارش | گوبی بار')

    @app.get('/api/catalog')
    def catalog():
        return jsonify(PRODUCTS)

    @app.post('/api/cart/quote')
    def quote():
        token = request.headers.get('X-CSRF-Token', '')
        if not token or not secrets.compare_digest(token, session.get('csrf_token', '')):
            return jsonify(error='نشست شما تازه شده است؛ صفحه را دوباره باز کنید.'), 403
        body = request.get_json(silent=True)
        if not isinstance(body, dict) or not isinstance(body.get('items'), list) or len(body['items']) > 30:
            return jsonify(error='سبد خرید معتبر نیست.'), 400
        lookup = {p['id']: p for p in PRODUCTS}
        normalized = {}
        for line in body['items']:
            if not isinstance(line, dict):
                return jsonify(error='محصول معتبر نیست.'), 400
            pid, qty = line.get('id'), line.get('quantity')
            if type(pid) is not int or pid not in lookup or type(qty) is not int or not 1 <= qty <= 20:
                return jsonify(error='محصول یا تعداد معتبر نیست.'), 400
            normalized[pid] = normalized.get(pid, 0) + qty
            if normalized[pid] > 20:
                return jsonify(error='حداکثر تعداد هر محصول ۲۰ بسته است.'), 400
        lines = [dict(id=pid, name=lookup[pid]['name'], quantity=qty,
                      price=lookup[pid]['price'], subtotal=lookup[pid]['price'] * qty)
                 for pid, qty in normalized.items()]
        return jsonify(items=lines, total=sum(p['subtotal'] for p in lines),
                       currency='تومان', demo=app.config['DEMO_CATALOG'],
                       whatsapp=app.config['WHATSAPP_NUMBER'])

    @app.get('/health')
    def health():
        return jsonify(status='ok')

    @app.get('/robots.txt')
    def robots():
        return 'User-agent: *\nAllow: /\nDisallow: /api/\n', 200, {'Content-Type': 'text/plain'}

    @app.errorhandler(HTTPException)
    def http_error(error):
        return render_template('error.html', code=error.code, title='صفحه پیدا نشد | گوبی بار'), error.code

    @app.after_request
    def headers(response):
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'SAMEORIGIN'
        response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
        response.headers['Content-Security-Policy'] = "default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; font-src 'self'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'"
        return response

    return app


app = create_app()

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=False)

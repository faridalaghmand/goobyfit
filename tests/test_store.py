import re
from pathlib import Path
import pytest
from app import create_app
from catalog import PRODUCTS

@pytest.fixture
def client():
    app = create_app({'TESTING': True, 'SECRET_KEY': 'test-only', 'DEMO_CATALOG': True})
    return app.test_client()

def csrf(client):
    html = client.get('/').get_data(as_text=True)
    return re.search(r'name="csrf-token" content="([^"]+)"', html).group(1)

@pytest.mark.parametrize('path', ['/', '/shop', '/about', '/faq', '/health', '/robots.txt'] + ['/products/' + p['slug'] for p in PRODUCTS])
def test_pages(client, path):
    assert client.get(path).status_code == 200

def test_filter_search_sort(client):
    html = client.get('/shop?category=chocolates').get_data(as_text=True)
    assert html.count('<article class="product-card">') == 5
    assert '/products/new-york-cookie' not in html
    assert client.get('/shop?q=zzzzzzzz').get_data(as_text=True).count('<article class="product-card">') == 0
    assert client.get('/shop?q=cookie').get_data(as_text=True).count('<article class="product-card">') == 7
    html = client.get('/shop?sort=price-asc').get_data(as_text=True)
    assert html.index('/products/new-york-cookie') < html.index('/products/little-joy-box')

def test_quote_uses_server_prices_and_merges_duplicates(client):
    token = csrf(client)
    result = client.post('/api/cart/quote', json={'items': [{'id': 1, 'quantity': 2, 'price': 1}, {'id': 1, 'quantity': 1}, {'id': 3, 'quantity': 2}]}, headers={'X-CSRF-Token': token})
    assert result.status_code == 200
    data = result.json
    assert data['total'] == 3 * PRODUCTS[0]['price'] + 2 * PRODUCTS[2]['price']
    assert len(data['items']) == 2 and data['demo'] is True

@pytest.mark.parametrize('line', [{'id': 1, 'quantity': 0}, {'id': 999, 'quantity': 1}, {'id': 1, 'quantity': 21}, {'id': 1, 'quantity': True}, {'id': True, 'quantity': 1}, None, {'id': 1, 'quantity': '2'}])
def test_quote_rejects_invalid_lines(client, line):
    token = csrf(client)
    assert client.post('/api/cart/quote', json={'items': [line]}, headers={'X-CSRF-Token': token}).status_code == 400

def test_csrf_and_missing_product(client):
    assert client.post('/api/cart/quote', json={'items': []}).status_code == 403
    assert client.get('/products/no-such-cookie').status_code == 404
    assert client.get('/admin').status_code == 404

def test_assets_and_internal_links(client):
    for route in ['/', '/shop', '/about', '/faq'] + ['/products/' + p['slug'] for p in PRODUCTS]:
        html = client.get(route).get_data(as_text=True)
        for target in set(re.findall(r'(?:src|href)="(/[^"#]*)"', html)):
            assert client.get(target).status_code == 200, (route, target)
    assert client.get('/static/fonts/peyda-vf.woff2').status_code == 200

def test_security_headers_and_escaped_search(client):
    response = client.get('/shop?q=%3Cscript%3Ealert(1)%3C/script%3E')
    assert '<script>alert(1)</script>' not in response.get_data(as_text=True)
    assert response.headers['X-Content-Type-Options'] == 'nosniff'
    assert "default-src 'self'" in response.headers['Content-Security-Policy']


def test_catalogue_has_twenty_distinct_product_images(client):
    import hashlib
    assert len(PRODUCTS) == 20
    assert len({p['image'] for p in PRODUCTS}) == 20
    hashes = [hashlib.sha256((Path(__file__).resolve().parents[1] / 'static/images' / p['image']).read_bytes()).hexdigest() for p in PRODUCTS]
    assert len(set(hashes)) == 20
    html = client.get('/').get_data(as_text=True)
    assert 'گوبی بار' in html and 'شیرینه' not in html
    images = re.findall(r'<img[^>]+src="([^"]+)"', html)
    assert len(images) == len(set(images))

# CHARDHO SILKS

**Where Tradition Meets Trend** — a luxury storefront for handwoven Indian silk sarees.

The entire experience lives in a single, self-contained [`index.html`](index.html): a hash-routed
storefront with thirty-nine sarees across fifteen handloom categories, four curated collections, wishlist,
cart, demo checkout and account area. The catalogue spans Kanjivaram, Banarasi, Paithani,
Dharmavaram, Gadwal, Patola, Chanderi, Maheshwari, Muga, Tanchoi, Tussar, Mysore silk, Pochampally,
Uppada and Semi Kanchipattu — the last a line of twenty everyday sarees under ₹3,000. Open the file
directly in Chrome or Edge, or serve it with the small Flask wrapper.

## Run it

**Directly (no server):** open `index.html` in Chrome or Edge. Everything works offline — the
typefaces are embedded and product photography is loaded from `static/images/`.

**With the preview server:**

```bash
python3 serve.py       # http://localhost:8000
```

It sends `Cache-Control: no-store`, so a refresh always picks up the latest build
instead of a cached copy of the page or its images.

**With Flask:**

```bash
pip install flask
python app.py          # http://localhost:5000
```

The app serves `index.html` at `/` and exposes `/health` for deployment checks. Set `PORT` to
override the default 5000.

## What's inside

- **Storefront** — editorial two-column hero, trust bar, new arrivals, a four-weave treasury,
  atelier story, patron testimonials, newsletter and a full footer.
- **Shop** — category / weave / colour / occasion filters, price bands, six sort orders, live
  result counts and a responsive filter drawer on mobile.
- **Products** — photography, price and discount, wishlist heart, quick view, add to bag, weave,
  origin, fabric, zari and blouse details, delivery estimate and pincode check.
- **Wishlist** — persisted in `localStorage`, real header count, add-to-bag and remove, plus a
  designed empty state.
- **Cart** — slide-in bag drawer and full cart page, quantity steppers, move-to-wishlist, promo
  codes, shipping threshold and order summary.
- **Demo checkout** — contact, address, payment method (card / UPI / cash on delivery), inline
  validation, order number and confirmation screen. No payment is taken.
- **Account** — local demo sign-in, order history and quick links.
- **Search** — instant results across names, weaves, colours and collections.

## Demo conventions

- Cart: `chardho.cart.v2` · Wishlist: `chardho.wish.v2` · Account: `chardho.user.v1`
- Orders: `chardho.orders.v1` · Applied promo: `chardho.coupon.v1`
- Promo codes: `CHARDHO10` (10% off, capped at ₹2,500) and `WELCOME500` (₹500 off orders over ₹5,000).
- Free pan-India shipping above ₹9,999, otherwise ₹149.
- Nothing is uploaded: cart, wishlist, account and orders stay in the browser.

## Project layout

```
index.html            the storefront (markup, styles, app and embedded fonts)
static/images/        product, detail and border photography
app.py                optional Flask wrapper
serve.py              static preview server (no-store, port 8000)
templates/home.html   legacy redirect, kept for compatibility
```

## Credits

Product photography is AI-generated for this demonstration. Type is set in **Cormorant Garamond**
and **Jost**, both licensed under the SIL Open Font License 1.1 (the licence text is embedded in
`index.html`).

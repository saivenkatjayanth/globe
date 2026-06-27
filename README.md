# Globe Musical Center — Online Catalog & WhatsApp Ordering

A simple electronics shop website built with **FastAPI**. There is **no payment
gateway** — customers browse products, build a cart in their browser, and then
click **"Order via WhatsApp"**, which opens WhatsApp with a pre-filled message
listing everything in their cart (product names, quantities, prices, and total).
You receive the order as a normal WhatsApp message on **+91 8247593440** and
confirm payment/delivery manually.

---

## 1. Project structure

```
electronics_shop/
├── app/
│   ├── main.py              FastAPI app & routes
│   ├── products.py          Product catalog (EDIT THIS to add real products)
│   ├── static/
│   │   ├── css/style.css    All styling
│   │   ├── js/cart.js       Cart logic (localStorage-based)
│   │   └── images/products/ Product photos go here
│   └── templates/
│       ├── base.html        Shared header/footer/nav
│       ├── index.html       Product listing / homepage
│       ├── cart.html        Cart page + WhatsApp order button
│       ├── about.html       About Us page
│       └── contact.html     Contact Us page
├── requirements.txt
└── README.md
```

## 2. Running the website locally

You need Python 3.9+ installed.

```bash
# 1. Move into the project folder
cd electronics_shop

# 2. (Recommended) create a virtual environment
python3 -m venv venv
source venv/bin/activate        # on Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the server
uvicorn app.main:app --reload
```

Then open **http://127.0.0.1:8000** in your browser.

- `--reload` auto-restarts the server when you edit code — useful while you customize things.
- To make the site reachable on your local network (e.g. to test on your phone), run:
  `uvicorn app.main:app --host 0.0.0.0 --port 8000` and visit `http://<your-computer-ip>:8000` from your phone (same Wi-Fi).

## 3. Adding your real products

Open **`app/products.py`**. Each product is a Python dictionary inside the `PRODUCTS` list:

```python
{
    "id": 1,
    "category": "Feature Phones",
    "name": "Nokia Classic 105",
    "price": 1299,
    "image": "/static/images/products/placeholder.png",
    "description": "Reliable feature phone with long battery life and dual SIM support.",
},
```

To update a product:
1. Change `"name"`, `"price"`, and `"description"` to the real values.
2. **IDs must stay unique** — don't reuse the same `id` twice.
3. `"category"` must exactly match one of the 8 categories already defined (check `CATEGORIES` list at the bottom of the file, or just copy-paste an existing category string exactly).

To add a brand new product, copy one of the existing dictionary blocks, paste it into the list, give it a new unique `id`, and fill in the details.

To remove a product, just delete its dictionary block from the list.

## 4. Adding real product photos

1. Save your photo (JPG or PNG works fine) inside:
   `app/static/images/products/`
   e.g. `app/static/images/products/trimmer-t1.jpg`
2. In `app/products.py`, set that product's `"image"` field to match:
   `"image": "/static/images/products/trimmer-t1.jpg"`

Tips for product photos:
- Roughly square images (e.g. 800x800px) look best in the grid.
- Plain/white backgrounds look the most professional.
- Keep file sizes reasonable (under ~500KB each) so the site loads fast.

## 5. How the WhatsApp ordering works

- The cart is stored in the customer's **browser only** (using `localStorage`) — there is no order database or payment processing.
- When the customer clicks **"Order via WhatsApp"** on the cart page, the site builds a text message like this:

  ```
  Hello Globe Musical Center! I would like to place an order:

  1. Nokia Classic 105
     Qty: 1 x ₹1299.00 = ₹1299.00
  2. Pro Grooming Trimmer T1
     Qty: 2 x ₹799.00 = ₹1598.00

  Total: ₹2897.00

  Name: John Doe
  Delivery Address: 12 Main Street, Visakhapatnam

  Please confirm availability and delivery details. Thank you!
  ```

- It then opens: `https://wa.me/918247593440?text=<the message above, URL-encoded>`
- This opens WhatsApp (app or web) with that message pre-filled in a chat to your number, ready for the customer to hit send.
- The "Name" and "Delivery Address" fields on the cart page are optional — if the customer leaves them blank, those lines are simply left out of the message.

**Note:** The WhatsApp number used for ordering is set in `app/main.py` as `WHATSAPP_NUMBER = "918247593440"`. Your existing **click-to-chat QR link** (`https://wa.me/qr/IRP6M3MGB4C5O1`) is also linked from the Contact page and works as a quick way for people to start a chat with you directly, separate from the cart checkout flow.

## 6. Editing shop details (address, phone, email, map)

All shop details are defined near the top of **`app/main.py`**:

```python
SHOP_NAME = "Globe Musical Center"
WHATSAPP_NUMBER = "918247593440"
WHATSAPP_CHAT_LINK = "https://wa.me/qr/IRP6M3MGB4C5O1"
SHOP_ADDRESS = "9-8-65/2, Old Gajuwaka, Near Sri Kanya Theater, Gajuwaka - 530026, Visakhapatnam, India"
SHOP_PHONE = "+91 8247593440"
SHOP_EMAIL = "globemusicals@gmail.com"
SHOP_MAPS_LINK = "https://maps.app.goo.gl/DQVW7A46QKmbRh1b7?g_st=aw"
```

Change these values and they'll automatically update everywhere on the site (footer, contact page, etc).

To edit the **About Us** text, open `app/templates/about.html` and edit the paragraphs directly.

## 7. Categories

The 8 categories (Feature Phones, Trimmers, Speakers, Home Theaters, Wired Earphones,
Earpods, Headphones, Others) are defined in `app/products.py` in the `CATEGORIES` list.
Each category automatically gets its own filter tab in the navigation bar — you don't
need to edit any HTML to add/remove categories, just update that list and make sure
your product entries use matching category names.

## 8. Deploying the site online (when you're ready)

This is a standard FastAPI app, so it can be deployed on platforms like:
- **Render.com** (free tier available, easiest for beginners)
- **Railway.app**
- **PythonAnywhere**
- A VPS (DigitalOcean, AWS EC2, etc.) running `uvicorn` behind Nginx

General steps for most platforms:
1. Push this project to a GitHub repository.
2. Connect the repo to the hosting platform.
3. Set the start command to: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
4. Deploy — the platform will give you a public URL.

Feel free to come back and ask for help with deployment once you've picked a platform!

---

Questions or want to add more features (like a search bar, stock status, or multiple
images per product)? Just ask.

"""
Globe Musical Center - Online Catalog & WhatsApp Ordering
FastAPI backend.

This site has NO payment integration. Customers build a cart in the
browser (stored in the browser, not the server) and then click
"Order via WhatsApp" which opens WhatsApp with a pre-filled message
listing everything in their cart. The shop owner receives the order
as a normal WhatsApp message and confirms payment/delivery manually.
"""

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import JSONResponse
import os

from app.products import get_all_products, get_products_by_category, get_product_by_id, CATEGORIES

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

app = FastAPI(title="Globe Musical Center")

app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "app", "static")), name="static")

templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "app", "templates"))

# ---- Shop configuration: edit these values any time ----
SHOP_NAME = "Globe Musical Center"
WHATSAPP_NUMBER = "918247593440"  # country code + number, no '+', no spaces
WHATSAPP_CHAT_LINK = "https://wa.me/qr/IRP6M3MGB4C5O1"
SHOP_ADDRESS = "9-8-65/2, Old Gajuwaka, Near Sri Kanya Theater, Gajuwaka - 530026, Visakhapatnam, India"
SHOP_PHONE = "+91 8247593440"
SHOP_EMAIL = "globemusicals@gmail.com"
SHOP_MAPS_LINK = "https://maps.app.goo.gl/DQVW7A46QKmbRh1b7?g_st=aw"


def common_context(request: Request):
    """Shared values injected into every template."""
    return {
        "request": request,
        "shop_name": SHOP_NAME,
        "categories": CATEGORIES,
        "whatsapp_number": WHATSAPP_NUMBER,
        "shop_address": SHOP_ADDRESS,
        "shop_phone": SHOP_PHONE,
        "shop_email": SHOP_EMAIL,
        "shop_maps_link": SHOP_MAPS_LINK,
    }


@app.get("/")
def home(request: Request):
    products = get_all_products()
    ctx = common_context(request)
    ctx.update({"products": products, "active_category": "All"})
    return templates.TemplateResponse("index.html", ctx)


@app.get("/category/{category_name}")
def category_page(request: Request, category_name: str):
    products = get_products_by_category(category_name)
    ctx = common_context(request)
    ctx.update({"products": products, "active_category": category_name})
    return templates.TemplateResponse("index.html", ctx)


@app.get("/cart")
def cart_page(request: Request):
    ctx = common_context(request)
    return templates.TemplateResponse("cart.html", ctx)


@app.get("/about")
def about_page(request: Request):
    ctx = common_context(request)
    return templates.TemplateResponse("about.html", ctx)


@app.get("/contact")
def contact_page(request: Request):
    ctx = common_context(request)
    return templates.TemplateResponse("contact.html", ctx)


@app.get("/api/products")
def api_products():
    """Used by the frontend JS to look up product details (name/price) by id
    when building the WhatsApp order message from the cart stored in the browser."""
    return JSONResponse(get_all_products())


@app.get("/api/products/{product_id}")
def api_product(product_id: int):
    product = get_product_by_id(product_id)
    if not product:
        return JSONResponse({"error": "Product not found"}, status_code=404)
    return JSONResponse(product)

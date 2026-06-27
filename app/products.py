"""
Product catalog for Globe Musical Center.

This is sample/placeholder data. Replace the name, price, description and
image fields with your real products and photos later. To add a real photo:
  1. Put the image file inside app/static/images/products/
  2. Set "image" below to "/static/images/products/<filename>"
"""

PRODUCTS = [
    # ---------------- Feature Phones ----------------
    {
        "id": 1,
        "category": "Feature Phones",
        "name": "Nokia Classic 105",
        "price": 1299,
        "image": "/static/images/products/nokia_105.png",
        "description": "Reliable feature phone with long battery life and dual SIM support.",
    },
    {
        "id": 2,
        "category": "Feature Phones",
        "name": "itel Guru Keypad Phone",
        "price": 999,
        "image": "/static/images/products/itel_guru.png",
        "description": "Durable keypad phone with FM radio and powerful torch light.",
    },

    # ---------------- Trimmers ----------------
    {
        "id": 3,
        "category": "Trimmers",
        "name": "Pro Grooming Trimmer T1",
        "price": 799,
        "image": "/static/images/products/pro_grooming _trimmer.png",
        "description": "Cordless rechargeable trimmer with adjustable length settings.",
    },
    {
        "id": 4,
        "category": "Trimmers",
        "name": "Compact Beard Trimmer T2",
        "price": 649,
        "image": "/static/images/products/compact_trimmer.png",
        "description": "Lightweight trimmer ideal for daily grooming and detailing.",
    },


    {
        "id": 17,
        "category": "Trimmers",
        "name": "Philips beard trimmer",
        "price": 999,
        "image": "/static/images/products/ph.png",
        "description": "Lightweight trimmer ideal for daily grooming and detailing.",
    },

    # ---------------- Speakers ----------------
    {
        "id": 5,
        "category": "Speakers",
        "name": "Boombox Bluetooth Speaker",
        "price": 1499,
        "image": "/static/images/products/boom_box.png",
        "description": "Portable Bluetooth speaker with deep bass and 10-hour battery.",
    },
    {
        "id": 6,
        "category": "Speakers",
        "name": "Mini Party Speaker",
        "price": 999,
        "image": "/static/images/products/mini_party_speaker.png",
        "description": "Compact speaker with LED lights, perfect for small gatherings.",
    },

    # ---------------- Home Theaters ----------------
    {
        "id": 7,
        "category": "Home Theaters",
        "name": "5.1 Channel Home Theater System",
        "price": 8999,
        "image": "/static/images/products/5.1_boat.png",
        "description": "Immersive surround sound system for movies and music.",
    },
    {
        "id": 8,
        "category": "Home Theaters",
        "name": "Soundbar with Subwoofer",
        "price": 5499,
        "image": "/static/images/products/zeb_sound_bar.png",
        "description": "Sleek soundbar with wireless subwoofer for cinematic audio.",
    },

    # ---------------- Wired Earphones ----------------
    {
        "id": 9,
        "category": "Wired Earphones",
        "name": "Classic Wired Earphones",
        "price": 199,
        "image": "/static/images/products/classic_earphones_wired.png",
        "description": "Comfortable in-ear wired earphones with clear sound quality.",
    },
    {
        "id": 10,
        "category": "Wired Earphones",
        "name": "Bass Boost Wired Earphones",
        "price": 299,
        "image": "/static/images/products/bass_boost_earphones.png",
        "description": "Enhanced bass wired earphones with tangle-free cable.",
    },

    # ---------------- Earpods ----------------
    {
        "id": 11,
        "category": "Earpods",
        "name": "TWS Earpods Pro",
        "price": 1299,
        "image": "/static/images/products/tws_earpopds_pro.png",
        "description": "True wireless earpods with touch controls and charging case.",
    },
    {
        "id": 12,
        "category": "Earpods",
        "name": "TWS Earpods Lite",
        "price": 899,
        "image": "/static/images/products/earpods_lite.png",
        "description": "Affordable true wireless earpods with great call clarity.",
    },

    # ---------------- Headphones ----------------
    {
        "id": 13,
        "category": "Headphones",
        "name": "Over-Ear Wireless Headphones",
        "price": 1999,
        "image": "/static/images/products/boat_headphones.png",
        "description": "Wireless over-ear headphones with noise isolation and deep bass.",
    },
    {
        "id": 14,
        "category": "Headphones",
        "name": "On-Ear Wired Headphones",
        "price": 799,
        "image": "/static/images/products/boat_headphones2.png",
        "description": "Lightweight on-ear headphones, great for everyday use.",
    },

    # ---------------- Others ----------------
    {
        "id": 15,
        "category": "Others",
        "name": "USB Type-C Cable",
        "price": 149,
        "image": "/static/images/products/type_c_cable.png",
        "description": "Durable fast-charging USB Type-C cable, 1 meter length.",
    },
    {
        "id": 16,
        "category": "Others",
        "name": "Mobile Holder Stand",
        "price": 249,
        "image": "/static/images/products/mobile_holder.png",
        "description": "Adjustable desktop mobile stand, compatible with all phones.",
    },
]

CATEGORIES = [
    "Feature Phones",
    "Trimmers",
    "Speakers",
    "Home Theaters",
    "Wired Earphones",
    "Earpods",
    "Headphones",
    "Others",
]


def get_all_products():
    return PRODUCTS


def get_products_by_category(category: str):
    return [p for p in PRODUCTS if p["category"] == category]


def get_product_by_id(product_id: int):
    for p in PRODUCTS:
        if p["id"] == product_id:
            return p
    return None

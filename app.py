from flask import Flask, render_template, redirect, url_for, session, request, jsonify, flash
import json

app = Flask(__name__)
app.secret_key = "techdrop-secret-2024"

products = [
    {
        "id": 1,
        "name": "Wireless Headphones",
        "price": 89.99,
        "description": "Premium noise-cancelling headphones with 30hr battery life.",
        "long_description": "Experience audio like never before. These wireless headphones feature active noise cancellation that blocks out the world so you can focus on what matters. With 30 hours of battery life, a quick 10-minute charge gives you 3 hours of playback. The premium 40mm drivers deliver rich, detailed sound across all frequencies.",
        "emoji": "🎧",
        "badge": "Best Seller",
        "specs": {
            "Driver Size": "40mm dynamic",
            "Frequency Response": "20Hz – 20kHz",
            "Battery Life": "30 hours ANC on",
            "Charging": "USB-C, 10min = 3hr",
            "Connectivity": "Bluetooth 5.3",
            "Weight": "250g"
        },
        "rating": 4.8,
        "reviews": 1284,
        "colors": ["Midnight Black", "Pearl White", "Space Grey"]
    },
    {
        "id": 2,
        "name": "Mechanical Keyboard",
        "price": 129.99,
        "description": "Tactile RGB keyboard with cherry MX switches.",
        "long_description": "Built for those who take their typing seriously. Cherry MX Brown switches offer a satisfying tactile bump without the loud clack — perfect for long coding sessions or writing. Per-key RGB lighting with 16M colors lets you customize every key, and the full aluminum body gives it a premium, solid feel.",
        "emoji": "⌨️",
        "badge": "Top Rated",
        "specs": {
            "Switch Type": "Cherry MX Brown",
            "Layout": "TKL (87 keys)",
            "Backlight": "Per-key RGB 16M colors",
            "Connection": "USB-C detachable",
            "Anti-ghosting": "Full N-key rollover",
            "Body": "Anodized aluminum"
        },
        "rating": 4.9,
        "reviews": 876,
        "colors": ["Black", "Silver"]
    },
    {
        "id": 3,
        "name": "4K Webcam",
        "price": 74.99,
        "description": "Ultra HD webcam with auto-focus and built-in mic.",
        "long_description": "Look sharp on every call with true 4K resolution at 30fps or 1080p at 60fps for silky smooth video. The AI-powered auto-framing keeps you centered automatically, and the dual noise-cancelling microphones ensure crystal clear audio. Compatible with every major platform — Zoom, Teams, Meet, and more.",
        "emoji": "📷",
        "badge": "New",
        "specs": {
            "Resolution": "4K 30fps / 1080p 60fps",
            "Field of View": "90° adjustable",
            "Autofocus": "AI-powered face tracking",
            "Microphone": "Dual noise-cancelling",
            "HDR": "Yes",
            "Compatibility": "Windows, macOS, Linux"
        },
        "rating": 4.7,
        "reviews": 543,
        "colors": ["Graphite"]
    },
    {
        "id": 4,
        "name": "USB-C Hub",
        "price": 45.99,
        "description": "7-in-1 hub with HDMI, USB 3.0, and fast charging.",
        "long_description": "Turn your single USB-C port into a full workstation. The 7-in-1 hub features a 4K HDMI output, two USB 3.0 ports (5Gbps), USB-C PD pass-through at 100W, SD and microSD card readers, and a 3.5mm audio jack. The slim aluminum body runs cool even under heavy load.",
        "emoji": "🔌",
        "badge": None,
        "specs": {
            "Ports": "HDMI, 2x USB-A 3.0, USB-C PD, SD, microSD, 3.5mm",
            "HDMI Output": "4K@60Hz",
            "Power Delivery": "100W pass-through",
            "Data Speed": "5Gbps USB 3.0",
            "Body": "Aluminum alloy",
            "Cable Length": "20cm"
        },
        "rating": 4.6,
        "reviews": 2103,
        "colors": ["Space Grey", "Silver"]
    },
    {
        "id": 5,
        "name": "Laptop Stand",
        "price": 39.99,
        "description": "Adjustable aluminium stand for better ergonomics.",
        "long_description": "Stop hunching over your screen. This adjustable aluminum stand lifts your laptop to eye level, reducing neck and back strain. Six height settings from 15° to 45°, non-slip silicone pads protect your desk and laptop, and the open design allows full airflow to keep your machine running cool.",
        "emoji": "💻",
        "badge": None,
        "specs": {
            "Material": "Aerospace-grade aluminum",
            "Adjustable": "6 height settings",
            "Angle Range": "15° to 45°",
            "Max Load": "8kg",
            "Compatibility": "11\" to 17\" laptops",
            "Folds flat": "Yes, portable"
        },
        "rating": 4.5,
        "reviews": 3412,
        "colors": ["Silver", "Space Grey"]
    },
    {
        "id": 6,
        "name": "Mouse Pad XL",
        "price": 24.99,
        "description": "Extended desk mat with non-slip base.",
        "long_description": "Cover your entire desk with this XL mouse pad that doubles as a desk mat. The micro-textured surface gives your mouse pixel-perfect tracking while protecting your desk from scratches. The stitched anti-fray edges keep it looking clean, and the thick non-slip rubber base means it stays exactly where you put it.",
        "emoji": "🖱️",
        "badge": None,
        "specs": {
            "Size": "900 x 400 x 4mm",
            "Surface": "Micro-textured cloth",
            "Base": "Non-slip natural rubber",
            "Edges": "Machine-stitched",
            "Compatible with": "All mouse sensors",
            "Waterproof": "Splash resistant"
        },
        "rating": 4.7,
        "reviews": 5678,
        "colors": ["Black", "Midnight Blue", "Dark Green"]
    },
]

product_map = {p["id"]: p for p in products}


def get_cart():
    return session.get("cart", {})


def cart_count():
    return sum(item["qty"] for item in get_cart().values())


def cart_total():
    cart = get_cart()
    total = 0.0
    for pid, item in cart.items():
        p = product_map.get(int(pid))
        if p:
            total += p["price"] * item["qty"]
    return round(total, 2)


@app.context_processor
def inject_cart():
    return dict(cart_count=cart_count(), cart_total=cart_total())


@app.route("/")
def welcome():
    return render_template("welcome.html")


@app.route("/shop")
def shop():
    return render_template("shop.html", products=products)


@app.route("/product/<int:pid>")
def product_detail(pid):
    p = product_map.get(pid)
    if not p:
        return redirect(url_for("shop"))
    related = [x for x in products if x["id"] != pid][:3]
    return render_template("product.html", p=p, related=related)


@app.route("/cart/add", methods=["POST"])
def add_to_cart():
    pid = str(request.form.get("product_id"))
    qty = int(request.form.get("qty", 1))
    color = request.form.get("color", "")

    if not session.get("cart"):
        session["cart"] = {}

    cart = session["cart"]
    if pid in cart:
        cart[pid]["qty"] += qty
    else:
        p = product_map.get(int(pid))
        cart[pid] = {"qty": qty, "color": color or (p["colors"][0] if p else "")}

    session["cart"] = cart
    session.modified = True

    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return jsonify({"success": True, "count": cart_count(), "total": cart_total()})

    flash(f"Added to cart!")
    return redirect(request.referrer or url_for("shop"))


@app.route("/cart/update", methods=["POST"])
def update_cart():
    pid = str(request.form.get("product_id"))
    qty = int(request.form.get("qty", 1))
    cart = session.get("cart", {})
    if qty <= 0:
        cart.pop(pid, None)
    else:
        if pid in cart:
            cart[pid]["qty"] = qty
    session["cart"] = cart
    session.modified = True
    return redirect(url_for("cart"))


@app.route("/cart/remove", methods=["POST"])
def remove_from_cart():
    pid = str(request.form.get("product_id"))
    cart = session.get("cart", {})
    cart.pop(pid, None)
    session["cart"] = cart
    session.modified = True
    return redirect(url_for("cart"))


@app.route("/cart")
def cart():
    cart_data = get_cart()
    items = []
    for pid, info in cart_data.items():
        p = product_map.get(int(pid))
        if p:
            items.append({
                "product": p,
                "qty": info["qty"],
                "color": info.get("color", ""),
                "subtotal": round(p["price"] * info["qty"], 2)
            })
    subtotal = cart_total()
    shipping = 0 if subtotal > 0 else 0
    tax = round(subtotal * 0.08, 2)
    total = round(subtotal + tax, 2)
    return render_template("cart.html", items=items, subtotal=subtotal, tax=tax, total=total)


@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    cart_data = get_cart()
    if not cart_data:
        return redirect(url_for("shop"))

    items = []
    for pid, info in cart_data.items():
        p = product_map.get(int(pid))
        if p:
            items.append({
                "product": p,
                "qty": info["qty"],
                "color": info.get("color", ""),
                "subtotal": round(p["price"] * info["qty"], 2)
            })

    subtotal = cart_total()
    tax = round(subtotal * 0.08, 2)
    total = round(subtotal + tax, 2)

    if request.method == "POST":
        session["cart"] = {}
        session.modified = True
        order_id = "TD" + str(abs(hash(str(request.form.get("email", "")) + str(total))))[:6]
        return render_template("order_success.html", order_id=order_id, total=total, email=request.form.get("email", ""))

    return render_template("checkout.html", items=items, subtotal=subtotal, tax=tax, total=total)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

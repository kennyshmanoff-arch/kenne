from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "replace_this_with_any_secret_key_for_dev"  # for flash messages

# pricing
PRICE_PER_KG_CLOTHES = 40      # KSh 40 per kg
PRICE_DUVET = 500              # KSh 500 flat
PRICE_CARPET = 600             # KSh 600 flat

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/place-order", methods=["POST"])
def place_order():
    # read form values
    service = request.form.get("service")
    name = request.form.get("name", "").strip()
    phone = request.form.get("phone", "").strip()
    email = request.form.get("email", "").strip()

    # default contact values if missing (we still display the contact info)
    if not phone:
        phone = "0742470150"
    if not email:
        email = "kenneth githinji"

    # compute total
    total = 0
    details = ""

    if service == "clothes":
        weight_str = request.form.get("weight", "").strip()
        try:
            weight = float(weight_str)
        except:
            flash("Please enter a valid numeric weight for clothes (kg).")
            return redirect(url_for("index"))

        if weight < 0:
            flash("Weight cannot be negative.")
            return redirect(url_for("index"))

        # price calculation (explicit, digit by digit mindset in code)
        # total = weight * PRICE_PER_KG_CLOTHES
        total = round(weight * PRICE_PER_KG_CLOTHES, 2)
        details = f"Clothes dry cleaning — {weight} kg × KSh {PRICE_PER_KG_CLOTHES}/kg"

    elif service == "duvet":
        total = PRICE_DUVET
        details = "Duvet cleaning — flat rate"

    elif service == "carpet":
        total = PRICE_CARPET
        details = "Carpet cleaning — flat rate"

    else:
        flash("Please choose a valid service.")
        return redirect(url_for("index"))

    order = {
        "name": name or "Customer",
        "phone": phone,
        "email": email,
        "service": service,
        "details": details,
        "total": int(total) if total.is_integer() else total
    }

    # Here you would normally save the order to a DB or send an email.
    # For this simple site we just show a confirmation page.
    return render_template("confirm.html", order=order)

if __name__ == '_main_':
    app.run(debug=True)

from flask import Flask, render_template, request, redirect, url_for, send_file
import io
import csv

app = Flask(__name__)

# ------------------ Full Fabric DB ------------------
fabric_db = [
    {"name": "Cotton", "type": "Single", "image":"cotton.jpeg",
     "description": "Soft, breathable fabric ideal for shirts and summer wear.",
     "usage": "Shirts, T-shirts, Bed linens, Casual wear",
     "composition":{"Cotton":100}, "last_simulation": None},

    {"name": "Silk", "type": "Single", "image":"silk.jpeg",
     "description": "Smooth, lustrous natural fibers for luxury garments.",
     "usage": "Sarees, Dresses, Luxury garments",
     "composition":{"Silk":100}, "last_simulation": None},

    {"name": "Wool", "type": "Single", "image":"wool.jpeg",
     "description": "Warm and resilient fiber used for sweaters and coats.",
     "usage": "Sweaters, Coats, Blankets",
     "composition":{"Wool":100}, "last_simulation": None},

    {"name": "Linen", "type": "Single", "image":"linen.jpeg",
     "description": "Lightweight, breathable fabric for summer clothing.",
     "usage": "Shirts, Dresses, Summer wear",
     "composition":{"Linen":100}, "last_simulation": None},

    {"name": "Polyester", "type": "Single", "image":"polyester.jpeg",
     "description": "Durable synthetic fiber, wrinkle-resistant and quick-dry.",
     "usage": "Sportswear, Jackets, Curtains",
     "composition":{"Polyester":100}, "last_simulation": None},

    {"name": "Nylon", "type": "Single", "image":"nylon.jpeg",
     "description": "Strong synthetic fiber used in activewear and ropes.",
     "usage": "Activewear, Bags, Ropes",
     "composition":{"Nylon":100}, "last_simulation": None},

    {"name": "Rayon", "type": "Single", "image":"rayon.jpeg",
     "description": "Soft and smooth semi-synthetic fiber for clothing.",
     "usage": "Shirts, Dresses, Linings",
     "composition":{"Rayon":100}, "last_simulation": None},

    {"name": "Acrylic", "type": "Single", "image":"acrylic.jpeg",
     "description": "Lightweight synthetic fiber, wool-like feel.",
     "usage": "Sweaters, Blankets, Scarves",
     "composition":{"Acrylic":100}, "last_simulation": None},

    {"name": "Spandex", "type": "Single", "image":"spandex.jpeg",
     "description": "Highly elastic fiber used in stretch garments.",
     "usage": "Leggings, Sportswear, Swimwear",
     "composition":{"Spandex":100}, "last_simulation": None},

    {"name": "Hemp", "type": "Single", "image":"hemp.jpeg",
     "description": "Eco-friendly natural fiber, strong and breathable.",
     "usage": "Shirts, Bags, Ropes",
     "composition":{"Hemp":100}, "last_simulation": None},

    {"name": "Bamboo", "type": "Single", "image":"bamboo.jpeg",
     "description": "Soft, breathable fiber with natural antibacterial properties.",
     "usage": "T-shirts, Socks, Towels",
     "composition":{"Bamboo":100}, "last_simulation": None},

    {"name": "Modal", "type": "Single", "image":"modal.jpeg",
     "description": "Soft, smooth semi-synthetic fiber for clothing.",
     "usage": "Shirts, Underwear, Bedsheets",
     "composition":{"Modal":100}, "last_simulation": None},

    {"name": "Tencel", "type": "Single", "image":"tencel.jpeg",
     "description": "Eco-friendly fiber, soft and breathable.",
     "usage": "Shirts, Dresses, Bedding",
     "composition":{"Tencel":100}, "last_simulation": None},

    {"name": "Cashmere", "type": "Single", "image":"cashmere.jpeg",
     "description": "Luxurious, soft fiber used in sweaters and scarves.",
     "usage": "Sweaters, Scarves, Coats",
     "composition":{"Cashmere":100}, "last_simulation": None},

    {"name": "Alpaca", "type": "Single", "image":"alpaca.jpeg",
     "description": "Soft, warm fiber for luxury winter clothing.",
     "usage": "Sweaters, Coats, Scarves",
     "composition":{"Alpaca":100}, "last_simulation": None},

    # Example of Blends
    {"name": "Polyester-Cotton", "type": "Blend", "image":"polyester-cotton.jpeg",
     "description": "Durable and breathable fabric blend.",
     "usage": "Shirts, T-shirts, Casual wear",
     "composition":{"Polyester":65,"Cotton":35}, "last_simulation": None},

    {"name": "Cotton-Linen", "type": "Blend", "image":"cotton-linen.jpeg",
     "description": "Breathable and lightweight blend for summer clothing.",
     "usage": "Shirts, Dresses, Summer wear",
     "composition":{"Cotton":70,"Linen":30}, "last_simulation": None},

    {"name": "Wool-Silk", "type": "Blend", "image":"wool-silk.jpeg",
     "description": "Soft, luxurious blend for warmth and shine.",
     "usage": "Sweaters, Scarves, Jackets",
     "composition":{"Wool":80,"Silk":20}, "last_simulation": None},

    {"name": "Polyester-Wool", "type": "Blend", "image":"polyester-wool.jpeg",
     "description": "Durable, warm blend for outerwear.",
     "usage": "Coats, Jackets",
     "composition":{"Polyester":60,"Wool":40}, "last_simulation": None},

    {"name": "Nylon-Spandex", "type": "Blend", "image":"nylon-spandex.jpeg",
     "description": "Stretchy, strong blend for activewear.",
     "usage": "Leggings, Sportswear, Swimwear",
     "composition":{"Nylon":80,"Spandex":20}, "last_simulation": None},

    {"name": "Cotton-Silk", "type": "Blend", "image":"cotton-silk.jpeg",
     "description": "Soft and smooth blend for comfort and shine.",
     "usage": "Shirts, Sarees",
     "composition":{"Cotton":70,"Silk":30}, "last_simulation": None},

    {"name": "Polyester-Rayon", "type": "Blend", "image":"polyester-rayon.jpeg",
     "description": "Durable and smooth blend for casual wear.",
     "usage": "Shirts, Dresses",
     "composition":{"Polyester":60,"Rayon":40}, "last_simulation": None},

    {"name": "Cotton-Modal", "type": "Blend", "image":"cotton-modal.jpeg",
     "description": "Soft, breathable blend for casual wear.",
     "usage": "Shirts, T-shirts, Dresses",
     "composition":{"Cotton":70,"Modal":30}, "last_simulation": None},

    {"name": "Wool-Acrylic", "type": "Blend", "image":"wool-acrylic.jpeg",
     "description": "Warm, durable blend for sweaters and scarves.",
     "usage": "Sweaters, Scarves",
     "composition":{"Wool":60,"Acrylic":40}, "last_simulation": None},

    {"name": "Linen-Cotton", "type": "Blend", "image":"linen-cotton.jpeg",
     "description": "Breathable, lightweight blend for summer clothing.",
     "usage": "Shirts, Dresses",
     "composition":{"Linen":50,"Cotton":50}, "last_simulation": None},

    {"name": "Bamboo-Cotton", "type": "Blend", "image":"bamboo-cotton.jpeg",
     "description": "Soft, breathable blend for casual wear.",
     "usage": "T-shirts, Shirts",
     "composition":{"Bamboo":60,"Cotton":40}, "last_simulation": None},

    {"name": "Silk-Modal", "type": "Blend", "image":"silk-modal.jpeg",
     "description": "Smooth and soft blend for luxury wear.",
     "usage": "Shirts, Dresses",
     "composition":{"Silk":60,"Modal":40}, "last_simulation": None},

    {"name": "Polyester-Spandex", "type": "Blend", "image":"polyester-spandex.jpeg",
     "description": "Stretchy, durable blend for sportswear.",
     "usage": "Leggings, Sportswear",
     "composition":{"Polyester":80,"Spandex":20}, "last_simulation": None},

    {"name": "Wool-Cashmere", "type": "Blend", "image":"wool-cashmere.jpeg",
     "description": "Luxurious, warm blend for sweaters and coats.",
     "usage": "Sweaters, Coats",
     "composition":{"Wool":70,"Cashmere":30}, "last_simulation": None},

    {"name": "Nylon-Polyester", "type": "Blend", "image":"nylon-polyester.jpeg",
     "description": "Durable and stretchy blend for outerwear.",
     "usage": "Jackets, Activewear",
     "composition":{"Nylon":60,"Polyester":40}, "last_simulation": None},

    {"name": "Cotton-Rayon", "type": "Blend", "image":"cotton-rayon.jpeg",
     "description": "Soft and breathable blend for casual wear.",
     "usage": "Shirts, Dresses",
     "composition":{"Cotton":60,"Rayon":40}, "last_simulation": None},
]

# ---------------- Routes ----------------
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/fabric_tryon')
def fabric_tryon():
    # Placeholder or implement your 2D avatar try-on page
    return render_template('fabric_tryon.html')

@app.route('/history_page')
def history_page():
    return render_template('history_page.html')

@app.route('/settings_page')
def settings_page():
    return render_template('settings_page.html')

@app.route('/login_page')
def login_page():
    return render_template('login_page.html')

@app.route('/fabric_input')
def fabric_input():
    return render_template('fabric_input.html')

@app.route('/submit_fabric', methods=['POST'])
def submit_fabric():
    fabric_name = request.form.get('fabric_name')
    fabric_type = request.form.get('fabric_type')
    if "_" in fabric_type:
        parts = fabric_type.split('_')
        composition = {}
        for part in parts:
            key = f"composition_{part}"
            composition[part] = int(request.form.get(key, 0))
        f_type = "Blend"
    else:
        composition = request.form.get('composition')
        f_type = "Single"
    variants = [composition] if f_type == "Single" else []
    fabric_entry = {
        'name': fabric_name,
        'type': f_type,
        'composition': composition,
        'variants': variants,
        'last_simulation': None,
        'usage': request.form.get('usage', ''),
        'description': request.form.get('description', '')
    }
    fabric_db.append(fabric_entry)
    return redirect(url_for('fabric_passport'))

@app.route('/fabric_behaviour', methods=['GET', 'POST'])
def fabric_behaviour():
    if request.method == 'POST':
        fabric_name = request.form.get('fabric_select')
        temp = float(request.form.get('temp', 25))
        moisture = float(request.form.get('moisture', 50))
        stretch = float(request.form.get('stretch', 0))
        sunlight = float(request.form.get('sunlight', 2))
        wind = float(request.form.get('wind', 5))

        fabric = next((f for f in fabric_db if f['name'] == fabric_name), None)
        if not fabric:
            return "Fabric not found!", 400

        if isinstance(fabric['composition'], dict):
            base_factor = sum(fabric['composition'].values()) / 100
        else:
            base_factor = 1

        simulation_result = {
            'shrinkage_percent': round(temp * 0.05 * base_factor + moisture * 0.03, 2),
            'stretch_percent': round(stretch * 0.8 * base_factor, 2),
            'softness_rating': round(100 - (sunlight * 0.5 + wind * 0.2), 2),
            'durability_rating': round(50 + (base_factor * 50), 2)
        }
        fabric['last_simulation'] = simulation_result

        return render_template('fabric_behaviour.html', fabrics=fabric_db,
                               simulation_result=simulation_result, selected_fabric=fabric_name)
    return render_template('fabric_behaviour.html', fabrics=fabric_db)

# ---------------- CSV Download ----------------
@app.route('/download_simulation/<fabric_name>')
def download_simulation(fabric_name):
    fabric = next((f for f in fabric_db if f['name'] == fabric_name), None)
    if not fabric or not fabric.get('last_simulation'):
        return "No simulation data!", 400

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['Fabric Name', 'Shrinkage %', 'Stretch %', 'Softness /100', 'Durability /100'])
    sim = fabric['last_simulation']
    writer.writerow([fabric['name'], sim['shrinkage_percent'], sim['stretch_percent'],
                     sim['softness_rating'], sim['durability_rating']])
    output.seek(0)

    return send_file(io.BytesIO(output.getvalue().encode()),
                     mimetype='text/csv',
                     as_attachment=True,
                     download_name=f"{fabric_name}_simulation.csv")

@app.route('/fabric_passport')
def fabric_passport():
    return render_template('fabric_passport.html', fabrics=fabric_db)

@app.route('/fabric_comparison', methods=['GET', 'POST'])
def fabric_comparison():
    compared = []
    if request.method == 'POST':
        selected = request.form.getlist('compare_fabrics')
        for f_name in selected:
            fabric = next((f for f in fabric_db if f['name'] == f_name), None)
            if fabric and fabric['last_simulation']:
                compared.append(fabric)
    return render_template('fabric_comparison.html', fabrics=fabric_db, compared=compared)

# ---------------- Run Server ----------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
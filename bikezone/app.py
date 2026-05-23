from flask import Flask, render_template, request, jsonify, redirect, url_for
import sqlite3
import os

app = Flask(__name__)
DATABASE = 'bikes.db'

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS bikes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        brand TEXT NOT NULL,
        category TEXT NOT NULL,
        price INTEGER NOT NULL,
        engine_cc INTEGER,
        power_bhp REAL,
        torque_nm REAL,
        mileage_kmpl REAL,
        top_speed INTEGER,
        weight_kg INTEGER,
        fuel_tank_l REAL,
        abs INTEGER DEFAULT 0,
        image_url TEXT,
        description TEXT,
        year INTEGER
    )''')
    conn.commit()

    # Check if data already exists
    c.execute('SELECT COUNT(*) FROM bikes')
    count = c.fetchone()[0]
    if count == 0:
        seed_data(c)
        conn.commit()
    conn.close()

def seed_data(c):
    bikes = [
        ('Royal Enfield Classic 350', 'Royal Enfield', 'Cruiser', 193000, 349, 20.2, 27, 41.0, 120, 195, 13.0, 1,
         'https://imgd.aeplcdn.com/664x374/n/cw/ec/130615/classic-350-right-side-view.jpeg',
         'Iconic retro cruiser with a thumping single-cylinder engine.', 2024),

        ('KTM Duke 390', 'KTM', 'Naked', 310000, 373, 43.5, 37, 26.0, 167, 163, 13.4, 1,
         '/static/images/ktm.png',
         'Sharp, aggressive naked streetfighter with cutting-edge tech.', 2024),

        ('Honda CB350', 'Honda', 'Retro', 209000, 348, 21.1, 30, 55.0, 120, 181, 15.0, 1,
         'https://imgd.aeplcdn.com/664x374/n/cw/ec/134287/hness-cb350-right-side-view.jpeg',
         'Smooth, refined retro roadster with legendary Honda reliability.', 2024),

        ('Bajaj Pulsar NS200', 'Bajaj', 'Sports', 145000, 199, 24.5, 18.74, 35.0, 136, 156, 12.0, 0,
         'https://imgd.aeplcdn.com/664x374/n/cw/ec/45169/ns200-right-side-view-3.jpeg',
         'Performance-oriented naked sport with perimeter frame.', 2024),

        ('Yamaha R15 V4', 'Yamaha', 'Sports', 183000, 155, 18.4, 14.2, 45.0, 148, 142, 11.0, 1,
         'https://imgd.aeplcdn.com/664x374/n/cw/ec/129585/r15-v4-right-side-view.jpeg',
         'Track-bred supersport with Deltabox frame and VVA technology.', 2024),

        ('Kawasaki Ninja 400', 'Kawasaki', 'Sports', 469000, 399, 45.0, 38, 20.0, 180, 167, 14.0, 1,
         'https://imgd.aeplcdn.com/664x374/n/cw/ec/130597/ninja-400-right-side-view.jpeg',
         'Twin-cylinder supersport with Ninja styling.', 2024),

        ('Hero Splendor Plus', 'Hero', 'Commuter', 76000, 97, 8.02, 8.05, 60.0, 95, 112, 9.8, 0,
         'https://imgd.aeplcdn.com/664x374/n/cw/ec/44072/splendor-plus-right-side-view-3.jpeg',
         "India's most loved commuter — reliable and fuel-efficient.", 2024),

        ('TVS Apache RR 310', 'TVS', 'SuperSport', 279000, 312, 34.2, 27.3, 30.0, 160, 174, 11.0, 1,
         'https://imgd.aeplcdn.com/664x374/n/cw/ec/130623/apache-rr-310-right-side-view.jpeg',
         'Track-focused full fairing bike.', 2024),

        ('Suzuki Gixxer SF 250', 'Suzuki', 'Sports', 183000, 249, 26.5, 22.6, 38.0, 149, 161, 12.8, 1,
         'https://imgd.aeplcdn.com/664x374/n/cw/ec/45168/gixxer-sf-250-right-side-view-2.jpeg',
         'Full-faired quarter-litre bike.', 2024),

        ('Royal Enfield Himalayan 450', 'Royal Enfield', 'Adventure', 289000, 452, 40.02, 40, 30.0, 160, 196, 17.0, 1,
         'https://imgd.aeplcdn.com/664x374/n/cw/ec/165253/himalayan-450-right-side-view.jpeg',
         'Next-gen adventure tourer.', 2024),

        ('Bajaj Dominar 400', 'Bajaj', 'Tourer', 225000, 373, 40.0, 35, 26.0, 148, 187, 13.0, 1,
         'https://imgd.aeplcdn.com/664x374/n/cw/ec/45162/dominar-400-right-side-view-3.jpeg',
         'Power cruiser tourer.', 2024),

        ('Honda Activa 6G', 'Honda', 'Scooter', 77000, 109, 7.68, 9.0, 60.0, 90, 107, 5.3, 0,
         'https://imgd.aeplcdn.com/664x374/n/cw/ec/130615/activa-6g-right-side-view.jpeg',
         'India’s number 1 scooter.', 2024),

        ('KTM RC 390', 'KTM', 'SuperSport', 329000, 373, 43.5, 37, 24.0, 175, 163, 13.4, 1,
         'https://imgd.aeplcdn.com/664x374/n/cw/ec/130595/rc-390-right-side-view.jpeg',
         'Circuit-bred supersport.', 2024),

        ('Jawa 42 Bobber', 'Jawa', 'Cruiser', 199000, 334, 29.6, 32.74, 30.0, 125, 179, 14.0, 0,
         'https://imgd.aeplcdn.com/664x374/n/cw/ec/139499/42-bobber-right-side-view.jpeg',
         'Retro-style bobber.', 2024),

        ('Triumph Speed 400', 'Triumph', 'Roadster', 229000, 398, 39.5, 37.5, 40.0, 160, 176, 13.0, 1,
         'https://imgd.aeplcdn.com/664x374/n/cw/ec/165254/speed-400-right-side-view.jpeg',
         'Modern British roadster.', 2024),
    ]

    c.executemany('''INSERT INTO bikes 
        (name, brand, category, price, engine_cc, power_bhp, torque_nm, mileage_kmpl, 
         top_speed, weight_kg, fuel_tank_l, abs, image_url, description, year)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)''', bikes)
@app.route('/')
def index():
    conn = get_db()
    featured = conn.execute('SELECT * FROM bikes ORDER BY price DESC LIMIT 6').fetchall()
    brands = conn.execute('SELECT DISTINCT brand FROM bikes ORDER BY brand').fetchall()
    categories = conn.execute('SELECT DISTINCT category FROM bikes ORDER BY category').fetchall()
    total = conn.execute('SELECT COUNT(*) as cnt FROM bikes').fetchone()['cnt']
    conn.close()
    return render_template('index.html', featured=featured, brands=brands, categories=categories, total=total)

@app.route('/bikes')
def bikes():
    conn = get_db()
    brand = request.args.get('brand', '')
    category = request.args.get('category', '')
    min_price = request.args.get('min_price', 0, type=int)
    max_price = request.args.get('max_price', 10000000, type=int)
    sort = request.args.get('sort', 'price_asc')
    search = request.args.get('search', '')

    query = 'SELECT * FROM bikes WHERE price BETWEEN ? AND ?'
    params = [min_price, max_price]

    if brand:
        query += ' AND brand = ?'
        params.append(brand)
    if category:
        query += ' AND category = ?'
        params.append(category)
    if search:
        query += ' AND (name LIKE ? OR brand LIKE ? OR description LIKE ?)'
        params += [f'%{search}%', f'%{search}%', f'%{search}%']

    sort_map = {
        'price_asc': 'price ASC',
        'price_desc': 'price DESC',
        'name_asc': 'name ASC',
        'mileage_desc': 'mileage_kmpl DESC',
        'power_desc': 'power_bhp DESC',
    }
    query += f' ORDER BY {sort_map.get(sort, "price ASC")}'

    all_bikes = conn.execute(query, params).fetchall()
    brands = conn.execute('SELECT DISTINCT brand FROM bikes ORDER BY brand').fetchall()
    categories = conn.execute('SELECT DISTINCT category FROM bikes ORDER BY category').fetchall()
    conn.close()
    return render_template('bikes.html', bikes=all_bikes, brands=brands, categories=categories,
                           selected_brand=brand, selected_category=category,
                           min_price=min_price, max_price=max_price, sort=sort, search=search)

@app.route('/bike/<int:bike_id>')
def bike_detail(bike_id):
    conn = get_db()
    bike = conn.execute('SELECT * FROM bikes WHERE id = ?', (bike_id,)).fetchone()
    if not bike:
        conn.close()
        return redirect(url_for('bikes'))
    similar = conn.execute(
        'SELECT * FROM bikes WHERE category = ? AND id != ? LIMIT 3',
        (bike['category'], bike_id)
    ).fetchall()
    conn.close()
    return render_template('bike_detail.html', bike=bike, similar=similar)

@app.route('/compare')
def compare():
    conn = get_db()
    ids = request.args.getlist('ids', type=int)
    bikes = []
    if ids:
        placeholders = ','.join('?' * len(ids))
        bikes = conn.execute(f'SELECT * FROM bikes WHERE id IN ({placeholders})', ids).fetchall()
    all_bikes = conn.execute('SELECT id, name, brand FROM bikes ORDER BY brand, name').fetchall()
    conn.close()
    return render_template('compare.html', bikes=bikes, all_bikes=all_bikes)

@app.route('/api/bikes')
def api_bikes():
    conn = get_db()
    bikes = conn.execute('SELECT * FROM bikes').fetchall()
    conn.close()
    return jsonify([dict(b) for b in bikes])

@app.route('/api/search')
def api_search():
    q = request.args.get('q', '')
    conn = get_db()
    results = conn.execute(
        'SELECT id, name, brand, category, price FROM bikes WHERE name LIKE ? OR brand LIKE ? LIMIT 8',
        (f'%{q}%', f'%{q}%')
    ).fetchall()
    conn.close()
    return jsonify([dict(r) for r in results])

if __name__ == '__main__':
    init_db()
    app.run(debug=True)

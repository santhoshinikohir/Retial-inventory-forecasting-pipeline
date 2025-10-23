from flask import Flask, render_template, redirect, url_for, request, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, login_required, logout_user, UserMixin, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'replace-this-with-a-secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Sriya%4017@localhost/CICD'
db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)

# Forecast table
class Forecast(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product = db.Column(db.String(100), nullable=False)
    forecast_date = db.Column(db.Date, nullable=False)
    forecasted_sales = db.Column(db.Integer, nullable=False)

# Reorder table
class Reorder(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product = db.Column(db.String(100), nullable=False)
    current_stock = db.Column(db.Integer, nullable=False)
    suggested_reorder = db.Column(db.Integer, nullable=False)
    date = db.Column(db.Date, nullable=False)

# Anomaly table
class Anomaly(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product = db.Column(db.String(100), nullable=False)
    anomaly_type = db.Column(db.String(100), nullable=False)
    severity = db.Column(db.String(20), nullable=False)
    detected_on = db.Column(db.Date, nullable=False)

# CycleCount table
class CycleCount(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product = db.Column(db.String(100), nullable=False)
    aisle = db.Column(db.String(50), nullable=False)
    scheduled_date = db.Column(db.Date, nullable=False)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        try:
            if User.query.filter_by(username=username).first():
                flash('Username already exists')
                return redirect(url_for('register'))
            hashed_pw = generate_password_hash(password, method='pbkdf2:sha256')
            user = User(username=username, password=hashed_pw)
            db.session.add(user)
            db.session.commit()
            login_user(user)
            flash('Account created! Please complete your supermarket profile.')
            return redirect(url_for('profile_setup'))
        except Exception as e:
            import traceback
            print('Registration error:', e)
            print(traceback.format_exc())
            flash('Registration failed: ' + str(e))
            return redirect(url_for('register'))
    return render_template('register.html')
# Supermarket profile table
class SupermarketProfile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    name = db.Column(db.String(150), nullable=False)
    address = db.Column(db.String(250), nullable=True)
    phone = db.Column(db.String(50), nullable=True)

# Supermarket profile setup page
@app.route('/profile_setup', methods=['GET', 'POST'])
@login_required
def profile_setup():
    if request.method == 'POST':
        name = request.form['name']
        address = request.form.get('address', '')
        phone = request.form.get('phone', '')
        profile = SupermarketProfile(user_id=current_user.id, name=name, address=address, phone=phone)
        db.session.add(profile)
        db.session.commit()
        flash('Profile saved! Now add your inventory.')
        return redirect(url_for('setup_inventory'))
    return render_template('profile_setup.html')
# Inventory table
class Inventory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    product = db.Column(db.String(100), nullable=False)
    stock = db.Column(db.String(50), nullable=False)  # allow units like '10kg'

# Inventory setup page
@app.route('/setup_inventory', methods=['GET', 'POST'])
@login_required
def setup_inventory():
    if request.method == 'POST':
        items = request.form.getlist('item')
        stocks = request.form.getlist('stock')
        for item, stock in zip(items, stocks):
            if item.strip() and stock.isdigit():
                inv = Inventory(user_id=current_user.id, product=item.strip(), stock=int(stock))
                db.session.add(inv)
        db.session.commit()
        flash('Inventory saved!')
        return redirect(url_for('dashboard'))
    return render_template('setup_inventory.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash('Login failed. Check your username and password.')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('home'))

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')

# Placeholders for feature pages
@app.route('/forecast')
@login_required
def forecast():
    return render_template('forecast.html')

@app.route('/reorder')
@login_required
def reorder():
    return render_template('reorder.html')

@app.route('/anomaly')
@login_required
def anomaly():
    return render_template('anomaly.html')

@app.route('/cycle_count')
@login_required
def cycle_count():
    return render_template('cycle_count.html')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # Add demo data if tables are empty
        if not Forecast.query.first():
            demo_forecasts = [
                Forecast(product='Apples', forecast_date='2025-10-10', forecasted_sales=120),
                Forecast(product='Bananas', forecast_date='2025-10-10', forecasted_sales=150),
                Forecast(product='Oranges', forecast_date='2025-10-10', forecasted_sales=90),
                Forecast(product='Grapes', forecast_date='2025-10-10', forecasted_sales=60),
                Forecast(product='Mangoes', forecast_date='2025-10-10', forecasted_sales=80)
            ]
            db.session.add_all(demo_forecasts)
        if not Reorder.query.first():
            demo_reorders = [
                Reorder(product='Apples', current_stock=20, suggested_reorder=30, date='2025-10-10'),
                Reorder(product='Bananas', current_stock=10, suggested_reorder=40, date='2025-10-10'),
                Reorder(product='Oranges', current_stock=5, suggested_reorder=50, date='2025-10-10'),
                Reorder(product='Grapes', current_stock=8, suggested_reorder=20, date='2025-10-10'),
                Reorder(product='Mangoes', current_stock=12, suggested_reorder=25, date='2025-10-10')
            ]
            db.session.add_all(demo_reorders)
        if not Anomaly.query.first():
            demo_anomalies = [
                Anomaly(product='Bananas', anomaly_type='Sudden drop in stock', severity='Critical', detected_on='2025-10-09'),
                Anomaly(product='Oranges', anomaly_type='Unexpected spike in sales', severity='Warning', detected_on='2025-10-09'),
                Anomaly(product='Grapes', anomaly_type='Stock not updated', severity='Warning', detected_on='2025-10-08')
            ]
            db.session.add_all(demo_anomalies)
        if not CycleCount.query.first():
            demo_cycles = [
                CycleCount(product='Apples', aisle='Aisle 1', scheduled_date='2025-10-11'),
                CycleCount(product='Bananas', aisle='Aisle 2', scheduled_date='2025-10-11'),
                CycleCount(product='Oranges', aisle='Aisle 3', scheduled_date='2025-10-11'),
                CycleCount(product='Grapes', aisle='Aisle 4', scheduled_date='2025-10-11'),
                CycleCount(product='Mangoes', aisle='Aisle 5', scheduled_date='2025-10-11')
            ]
            db.session.add_all(demo_cycles)
        db.session.commit()
    app.run(debug=True)

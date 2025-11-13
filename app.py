from flask import Flask, render_template, redirect, url_for, request, flash, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import os
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = '23424244453'

if not os.path.exists('database'):
    os.makedirs('database')

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
db_path = os.path.join(BASE_DIR, 'database', 'site.db')
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(200))
    role = db.Column(db.String(10)) 

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Service(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))
    description = db.Column(db.Text)
    price = db.Column(db.Float)
    active = db.Column(db.Boolean, default=True)
    company_id = db.Column(db.Integer, db.ForeignKey('user.id'))


class Proposal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))
    description = db.Column(db.Text)
    active = db.Column(db.Boolean, default=True)
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'))



with app.app_context():
    db.create_all()
    if not User.query.first():
        company = User(name='Empresa Exemplo', email='empresa@example.com', role='company')
        company.set_password('senha')
        user = User(name='Usuário Exemplo', email='user@example.com', role='user')
        user.set_password('senha')
        db.session.add_all([company, user])
        db.session.commit()



@app.context_processor
def inject_now():
    return {'current_year': datetime.now().year, 'session': session}


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        role = request.form['role']

        if User.query.filter_by(email=email).first():
            flash('Este e-mail já está cadastrado!', 'danger')
            return redirect(url_for('register'))

        new_user = User(name=name, email=email, role=role)
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()
        flash('Registro feito com sucesso! Faça login.', 'success')
        return redirect(url_for('login_empresa' if role == 'company' else 'login_usuario'))

    return render_template('register.html')


@app.route('/login/empresa', methods=['GET', 'POST'])
def login_empresa():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = User.query.filter_by(email=email, role='company').first()
        if user and user.check_password(password):
            session['user_id'] = user.id
            session['role'] = user.role
            return redirect(url_for('empresa_dashboard'))
        flash('Credenciais inválidas.', 'danger')
    return render_template('login_empresa.html')


@app.route('/login/usuario', methods=['GET', 'POST'])
def login_usuario():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = User.query.filter_by(email=email, role='user').first()
        if user and user.check_password(password):
            session['user_id'] = user.id
            session['role'] = user.role
            return redirect(url_for('usuario_dashboard'))
        flash('Credenciais inválidas.', 'danger')
    return render_template('login_usuario.html')


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))


@app.route('/empresa')
def empresa_dashboard():
    if session.get('role') != 'company':
        return redirect(url_for('login_empresa'))
    services = Service.query.filter_by(company_id=session['user_id']).all()
    return render_template('empresa_dashboard.html', services=services)


@app.route('/empresa/novo_servico', methods=['POST'])
def novo_servico():
    if session.get('role') != 'company':
        return redirect(url_for('login_empresa'))
    title = request.form['title']
    description = request.form['description']
    price = float(request.form['price'])
    new_service = Service(title=title, description=description, price=price, company_id=session['user_id'])
    db.session.add(new_service)
    db.session.commit()
    flash('Serviço criado com sucesso!', 'success')
    return redirect(url_for('empresa_dashboard'))


@app.route('/usuario')
def usuario_dashboard():
    if session.get('role') != 'user':
        return redirect(url_for('login_usuario'))
    services = Service.query.filter_by(active=True).all()
    return render_template('usuario_dashboard.html', services=services)

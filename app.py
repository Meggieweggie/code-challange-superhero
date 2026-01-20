from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///heroes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

class Hero(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    super_name = db.Column(db.String(100), nullable=False)
    
    hero_powers = db.relationship('HeroPower', backref='hero', cascade='all, delete-orphan')

class Power(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    
    hero_powers = db.relationship('HeroPower', backref='power', cascade='all, delete-orphan')

class HeroPower(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    strength = db.Column(db.String(20), nullable=False)
    hero_id = db.Column(db.Integer, db.ForeignKey('hero.id'), nullable=False)
    power_id = db.Column(db.Integer, db.ForeignKey('power.id'), nullable=False)

@app.route('/heroes')
def get_heroes():
    heroes = Hero.query.all()
    result = []
    for hero in heroes:
        result.append({
            'id': hero.id,
            'name': hero.name,
            'super_name': hero.super_name
        })
    return jsonify(result)

@app.route('/heroes/<int:id>')
def get_hero(id):
    hero = Hero.query.get(id)
    if not hero:
        return jsonify({'error': 'Hero not found'}), 404
    
    powers_list = []
    for hp in hero.hero_powers:
        powers_list.append({
            'hero_id': hp.hero_id,
            'id': hp.id,
            'power': {
                'description': hp.power.description,
                'id': hp.power.id,
                'name': hp.power.name
            },
            'power_id': hp.power_id,
            'strength': hp.strength
        })
    
    return jsonify({
        'id': hero.id,
        'name': hero.name,
        'super_name': hero.super_name,
        'hero_powers': powers_list
    })

@app.route('/powers')
def get_powers():
    powers = Power.query.all()
    result = []
    for power in powers:
        result.append({
            'description': power.description,
            'id': power.id,
            'name': power.name
        })
    return jsonify(result)

@app.route('/powers/<int:id>')
def get_power(id):
    power = Power.query.get(id)
    if not power:
        return jsonify({'error': 'Power not found'}), 404
    return jsonify({
        'description': power.description,
        'id': power.id,
        'name': power.name
    })

@app.route('/powers/<int:id>', methods=['PATCH'])
def update_power(id):
    power = Power.query.get(id)
    if not power:
        return jsonify({'error': 'Power not found'}), 404
    
    data = request.get_json()
    new_description = data.get('description')
    
    if not new_description or len(new_description) < 20:
        return jsonify({'errors': ['Description must be present and at least 20 characters long']}), 400
    
    power.description = new_description
    db.session.commit()
    
    return jsonify({
        'description': power.description,
        'id': power.id,
        'name': power.name
    })

@app.route('/hero_powers', methods=['POST'])
def create_hero_power():
    data = request.get_json()
    
    strength = data.get('strength')
    hero_id = data.get('hero_id')
    power_id = data.get('power_id')
    
    if strength not in ['Strong', 'Weak', 'Average']:
        return jsonify({'errors': ['Strength must be one of: Strong, Weak, Average']}), 400
    
    new_hero_power = HeroPower(
        strength=strength,
        hero_id=hero_id,
        power_id=power_id
    )
    
    db.session.add(new_hero_power)
    db.session.commit()
    
    return jsonify({
        'id': new_hero_power.id,
        'hero_id': new_hero_power.hero_id,
        'power_id': new_hero_power.power_id,
        'strength': new_hero_power.strength,
        'hero': {
            'id': new_hero_power.hero.id,
            'name': new_hero_power.hero.name,
            'super_name': new_hero_power.hero.super_name
        },
        'power': {
            'description': new_hero_power.power.description,
            'id': new_hero_power.power.id,
            'name': new_hero_power.power.name
        }
    }), 201

if __name__ == '__main__':
    app.run(debug=True)
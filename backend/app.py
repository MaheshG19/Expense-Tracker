from flask import Flask, request, jsonify, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND = os.path.abspath(os.path.join(BASE_DIR, '..', 'frontend'))

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(BASE_DIR, 'expense_tracker.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    type = db.Column(db.String(20), nullable=False)
    date = db.Column(db.Date, nullable=False)
    description = db.Column(db.Text, default='')

    def to_dict(self):
        return {'id': self.id, 'name': self.name, 'category': self.category,
                'amount': self.amount, 'type': self.type,
                'date': self.date.isoformat(), 'description': self.description}

@app.route('/')
def home():
    return send_from_directory(FRONTEND, 'index.html')

@app.route('/<path:path>')
def frontend(path):
    return send_from_directory(FRONTEND, path)

@app.get('/api/transactions')
def get_transactions():
    return jsonify([t.to_dict() for t in Transaction.query.order_by(Transaction.date.desc()).all()])

@app.post('/api/transactions')
def create_transaction():
    data = request.get_json() or {}
    required = ['name', 'category', 'amount', 'type', 'date']
    missing = [field for field in required if not data.get(field)]
    if missing:
        return jsonify({'error': 'Missing: ' + ', '.join(missing)}), 400
    try:
        t = Transaction(name=data['name'].strip(), category=data['category'],
                        amount=float(data['amount']), type=data['type'],
                        date=datetime.strptime(data['date'], '%Y-%m-%d').date(),
                        description=data.get('description',''))
        db.session.add(t); db.session.commit()
        return jsonify(t.to_dict()), 201
    except Exception as exc:
        db.session.rollback()
        return jsonify({'error': str(exc)}), 400

@app.put('/api/transactions/<int:tid>')
def update_transaction(tid):
    t = Transaction.query.get_or_404(tid); data = request.get_json()
    for field in ['name','category','description','type']:
        if field in data: setattr(t, field, data[field])
    if 'amount' in data: t.amount=float(data['amount'])
    if 'date' in data: t.date=datetime.strptime(data['date'], '%Y-%m-%d').date()
    db.session.commit()
    return jsonify(t.to_dict())

@app.delete('/api/transactions/<int:tid>')
def delete_transaction(tid):
    t = Transaction.query.get_or_404(tid); db.session.delete(t); db.session.commit()
    return jsonify({'message':'Transaction deleted'})

@app.get('/api/summary')
def summary():
    income = db.session.query(db.func.coalesce(db.func.sum(Transaction.amount), 0)).filter(Transaction.type == 'Income').scalar()
    expense = db.session.query(db.func.coalesce(db.func.sum(Transaction.amount), 0)).filter(Transaction.type == 'Expense').scalar()
    return jsonify({
        'income': float(income or 0),
        'expense': float(expense or 0),
        'balance': float((income or 0) - (expense or 0))
    })

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)

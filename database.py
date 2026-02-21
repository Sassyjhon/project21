"""
Database models for Smart Expense Tracker
"""
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()


class User(db.Model):
    """User authentication model"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    transactions = db.relationship('Transaction', backref='user', lazy=True)
    budgets = db.relationship('Budget', backref='user', lazy=True)
    savings_goals = db.relationship('SavingsGoal', backref='user', lazy=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'created_at': self.created_at.isoformat()
        }


class Category(db.Model):
    """Expense categories"""
    __tablename__ = 'categories'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    color = db.Column(db.String(7), default='#6366f1')
    icon = db.Column(db.String(50), default='💳')
    keywords = db.Column(db.Text, default='')
    
    transactions = db.relationship('Transaction', backref='category', lazy=True)
    budgets = db.relationship('Budget', backref='category', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'color': self.color,
            'icon': self.icon,
            'keywords': self.keywords.split(',') if self.keywords else []
        }


class Transaction(db.Model):
    """Individual transactions"""
    __tablename__ = 'transactions'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=True)
    
    date = db.Column(db.Date, nullable=False)
    description = db.Column(db.String(500), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    transaction_type = db.Column(db.String(10), default='expense')
    merchant = db.Column(db.String(200))
    reference = db.Column(db.String(100))
    is_manual = db.Column(db.Boolean, default=False)
    category_corrected = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'date': self.date.isoformat(),
            'description': self.description,
            'amount': self.amount,
            'transaction_type': self.transaction_type,
            'merchant': self.merchant,
            'reference': self.reference,
            'is_manual': self.is_manual,
            'category_corrected': self.category_corrected,
            'category': self.category.to_dict() if self.category else None,
            'category_id': self.category_id,
            'created_at': self.created_at.isoformat()
        }


class Budget(db.Model):
    """Monthly budgets per category"""
    __tablename__ = 'budgets'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    month = db.Column(db.Integer, nullable=False)
    year = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    __table_args__ = (
        db.UniqueConstraint('user_id', 'category_id', 'month', 'year', name='unique_budget'),
    )
    
    def to_dict(self):
        return {
            'id': self.id,
            'category_id': self.category_id,
            'category': self.category.to_dict() if self.category else None,
            'amount': self.amount,
            'month': self.month,
            'year': self.year
        }


class SavingsGoal(db.Model):
    """Savings goals with target amounts and deadlines"""
    __tablename__ = 'savings_goals'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(200), nullable=False)          # e.g. "New Car"
    icon = db.Column(db.String(10), default='🎯')
    target_amount = db.Column(db.Float, nullable=False)        # Goal total
    current_amount = db.Column(db.Float, default=0.0)          # Saved so far
    deadline = db.Column(db.Date, nullable=True)               # Optional target date
    color = db.Column(db.String(7), default='#6366f1')
    is_completed = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    entries = db.relationship('SavingsEntry', backref='goal',
                               lazy=True, cascade='all, delete-orphan')

    @property
    def percentage(self):
        if self.target_amount <= 0:
            return 0
        return min(round(self.current_amount / self.target_amount * 100, 1), 100)

    @property
    def remaining(self):
        return max(self.target_amount - self.current_amount, 0)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'icon': self.icon,
            'target_amount': self.target_amount,
            'current_amount': self.current_amount,
            'remaining': self.remaining,
            'percentage': self.percentage,
            'deadline': self.deadline.isoformat() if self.deadline else None,
            'color': self.color,
            'is_completed': self.is_completed,
            'created_at': self.created_at.isoformat(),
            'entries': [e.to_dict() for e in sorted(self.entries, key=lambda x: x.created_at, reverse=True)]
        }


class SavingsEntry(db.Model):
    """Individual deposits/withdrawals on a savings goal"""
    __tablename__ = 'savings_entries'

    id = db.Column(db.Integer, primary_key=True)
    goal_id = db.Column(db.Integer, db.ForeignKey('savings_goals.id'), nullable=False)
    amount = db.Column(db.Float, nullable=False)       # Positive = deposit, Negative = withdrawal
    note = db.Column(db.String(300), default='')
    entry_type = db.Column(db.String(10), nullable=False)  # 'deposit' or 'withdrawal'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'goal_id': self.goal_id,
            'amount': self.amount,
            'note': self.note,
            'entry_type': self.entry_type,
            'created_at': self.created_at.isoformat()
        }

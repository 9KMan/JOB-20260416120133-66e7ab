from datetime import datetime
from app import db


class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    full_name = db.Column(db.String(200))
    bio = db.Column(db.Text)
    hourly_rate = db.Column(db.Float, default=0.0)
    skills = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    jobs = db.relationship('Job', backref='client', lazy='dynamic', foreign_keys='Job.client_id')
    bids = db.relationship('Bid', backref='freelancer', lazy='dynamic')

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'full_name': self.full_name,
            'bio': self.bio,
            'hourly_rate': self.hourly_rate,
            'skills': self.skills,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class Job(db.Model):
    __tablename__ = 'jobs'

    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    budget_min = db.Column(db.Float, nullable=False)
    budget_max = db.Column(db.Float, nullable=False)
    duration_days = db.Column(db.Integer)
    skills_required = db.Column(db.Text)
    status = db.Column(db.String(50), default='open')
    category = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    bids = db.relationship('Bid', backref='job', lazy='dynamic')
    milestones = db.relationship('Milestone', backref='job', lazy='dynamic')

    def to_dict(self):
        return {
            'id': self.id,
            'client_id': self.client_id,
            'title': self.title,
            'description': self.description,
            'budget_min': self.budget_min,
            'budget_max': self.budget_max,
            'duration_days': self.duration_days,
            'skills_required': self.skills_required,
            'status': self.status,
            'category': self.category,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class Bid(db.Model):
    __tablename__ = 'bids'

    id = db.Column(db.Integer, primary_key=True)
    job_id = db.Column(db.Integer, db.ForeignKey('jobs.id'), nullable=False)
    freelancer_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    proposal = db.Column(db.Text, nullable=False)
    estimated_days = db.Column(db.Integer)
    status = db.Column(db.String(50), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    milestones = db.relationship('Milestone', backref='bid', lazy='dynamic')

    def to_dict(self):
        return {
            'id': self.id,
            'job_id': self.job_id,
            'freelancer_id': self.freelancer_id,
            'amount': self.amount,
            'proposal': self.proposal,
            'estimated_days': self.estimated_days,
            'status': self.status,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class Milestone(db.Model):
    __tablename__ = 'milestones'

    id = db.Column(db.Integer, primary_key=True)
    bid_id = db.Column(db.Integer, db.ForeignKey('bids.id'), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey('jobs.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    amount = db.Column(db.Float, nullable=False)
    due_days = db.Column(db.Integer)
    status = db.Column(db.String(50), default='pending')
    completed_at = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'bid_id': self.bid_id,
            'job_id': self.job_id,
            'title': self.title,
            'description': self.description,
            'amount': self.amount,
            'due_days': self.due_days,
            'status': self.status,
            'completed_at': self.completed_at.isoformat() if self.completed_at else None
        }

from flask import Blueprint, request, jsonify
from app import db
from app.models import User, Job, Bid, Milestone

api_bp = Blueprint('api', __name__)


@api_bp.route('/users', methods=['GET'])
def get_users():
    users = User.query.all()
    return jsonify([u.to_dict() for u in users])


@api_bp.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = User.query.get_or_404(user_id)
    return jsonify(user.to_dict())


@api_bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    user = User(
        username=data.get('username'),
        email=data.get('email'),
        password_hash=data.get('password_hash', ''),
        full_name=data.get('full_name'),
        bio=data.get('bio'),
        hourly_rate=data.get('hourly_rate', 0.0),
        skills=data.get('skills')
    )
    db.session.add(user)
    db.session.commit()
    return jsonify(user.to_dict()), 201


@api_bp.route('/jobs', methods=['GET'])
def get_jobs():
    status = request.args.get('status')
    query = Job.query
    if status:
        query = query.filter_by(status=status)
    jobs = query.order_by(Job.created_at.desc()).all()
    return jsonify([j.to_dict() for j in jobs])


@api_bp.route('/jobs/<int:job_id>', methods=['GET'])
def get_job(job_id):
    job = Job.query.get_or_404(job_id)
    return jsonify(job.to_dict())


@api_bp.route('/jobs', methods=['POST'])
def create_job():
    data = request.get_json()
    job = Job(
        client_id=data.get('client_id'),
        title=data.get('title'),
        description=data.get('description'),
        budget_min=data.get('budget_min', 0),
        budget_max=data.get('budget_max', 0),
        duration_days=data.get('duration_days'),
        skills_required=data.get('skills_required'),
        category=data.get('category'),
        status='open'
    )
    db.session.add(job)
    db.session.commit()
    return jsonify(job.to_dict()), 201


@api_bp.route('/jobs/<int:job_id>/bids', methods=['GET'])
def get_job_bids(job_id):
    Job.query.get_or_404(job_id)
    bids = Bid.query.filter_by(job_id=job_id).all()
    return jsonify([b.to_dict() for b in bids])


@api_bp.route('/bids', methods=['GET'])
def get_bids():
    bids = Bid.query.order_by(Bid.created_at.desc()).all()
    return jsonify([b.to_dict() for b in bids])


@api_bp.route('/bids/<int:bid_id>', methods=['GET'])
def get_bid(bid_id):
    bid = Bid.query.get_or_404(bid_id)
    return jsonify(bid.to_dict())


@api_bp.route('/bids', methods=['POST'])
def create_bid():
    data = request.get_json()
    bid = Bid(
        job_id=data.get('job_id'),
        freelancer_id=data.get('freelancer_id'),
        amount=data.get('amount'),
        proposal=data.get('proposal'),
        estimated_days=data.get('estimated_days'),
        status='pending'
    )
    db.session.add(bid)
    db.session.commit()
    return jsonify(bid.to_dict()), 201


@api_bp.route('/bids/<int:bid_id>/accept', methods=['POST'])
def accept_bid(bid_id):
    bid = Bid.query.get_or_404(bid_id)
    bid.status = 'accepted'
    job = Job.query.get(bid.job_id)
    if job:
        job.status = 'in_progress'
    db.session.commit()
    return jsonify(bid.to_dict())


@api_bp.route('/milestones', methods=['GET'])
def get_milestones():
    milestones = Milestone.query.order_by(Milestone.created_at.desc()).all()
    return jsonify([m.to_dict() for m in milestones])


@api_bp.route('/milestones/<int:milestone_id>', methods=['GET'])
def get_milestone(milestone_id):
    milestone = Milestone.query.get_or_404(milestone_id)
    return jsonify(milestone.to_dict())


@api_bp.route('/milestones', methods=['POST'])
def create_milestone():
    data = request.get_json()
    milestone = Milestone(
        bid_id=data.get('bid_id'),
        job_id=data.get('job_id'),
        title=data.get('title'),
        description=data.get('description'),
        amount=data.get('amount'),
        due_days=data.get('due_days'),
        status='pending'
    )
    db.session.add(milestone)
    db.session.commit()
    return jsonify(milestone.to_dict()), 201


@api_bp.route('/milestones/<int:milestone_id>/complete', methods=['POST'])
def complete_milestone(milestone_id):
    from datetime import datetime
    milestone = Milestone.query.get_or_404(milestone_id)
    milestone.status = 'completed'
    milestone.completed_at = datetime.utcnow()
    db.session.commit()
    return jsonify(milestone.to_dict())

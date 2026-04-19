import pytest
from app import create_app, db
from app.models import User, Job, Bid, Milestone


@pytest.fixture
def app():
    app = create_app('testing')
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


class TestHealthEndpoint:
    def test_health_check(self, client):
        response = client.get('/health')
        assert response.status_code == 200
        data = response.get_json()
        assert data['status'] == 'healthy'


class TestUserEndpoints:
    def test_create_user(self, client):
        response = client.post('/api/users', json={
            'username': 'testuser',
            'email': 'test@example.com',
            'password_hash': 'hashed_password',
            'full_name': 'Test User',
            'hourly_rate': 50.0
        })
        assert response.status_code == 201
        data = response.get_json()
        assert data['username'] == 'testuser'
        assert data['email'] == 'test@example.com'

    def test_get_users(self, client):
        client.post('/api/users', json={
            'username': 'user1',
            'email': 'user1@example.com',
            'password_hash': 'hash1'
        })
        response = client.get('/api/users')
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 1

    def test_get_user(self, client):
        create_resp = client.post('/api/users', json={
            'username': 'getuser',
            'email': 'getuser@example.com',
            'password_hash': 'hash'
        })
        user_id = create_resp.get_json()['id']
        response = client.get(f'/api/users/{user_id}')
        assert response.status_code == 200
        assert response.get_json()['username'] == 'getuser'


class TestJobEndpoints:
    def test_create_job(self, client, app):
        with app.app_context():
            user = User(username='client1', email='client@example.com', password_hash='hash')
            db.session.add(user)
            db.session.commit()
            user_id = user.id

        response = client.post('/api/jobs', json={
            'client_id': user_id,
            'title': 'Build a Website',
            'description': 'Need a modern responsive website',
            'budget_min': 500,
            'budget_max': 1000,
            'duration_days': 14,
            'skills_required': 'HTML,CSS,JavaScript',
            'category': 'Web Development'
        })
        assert response.status_code == 201
        data = response.get_json()
        assert data['title'] == 'Build a Website'
        assert data['status'] == 'open'

    def test_get_jobs(self, client):
        response = client.get('/api/jobs')
        assert response.status_code == 200
        assert isinstance(response.get_json(), list)

    def test_get_job_bids(self, client, app):
        with app.app_context():
            user = User(username='client2', email='client2@example.com', password_hash='hash')
            db.session.add(user)
            db.session.commit()
            job = Job(
                client_id=user.id,
                title='Test Job',
                description='Description',
                budget_min=100,
                budget_max=200
            )
            db.session.add(job)
            db.session.commit()
            job_id = job.id

        response = client.get(f'/api/jobs/{job_id}/bids')
        assert response.status_code == 200
        assert isinstance(response.get_json(), list)


class TestBidEndpoints:
    def test_create_bid(self, client, app):
        with app.app_context():
            client_user = User(username='client3', email='client3@example.com', password_hash='hash')
            freelancer = User(username='freelancer1', email='freelancer@example.com', password_hash='hash')
            db.session.add(client_user)
            db.session.add(freelancer)
            db.session.commit()
            job = Job(
                client_id=client_user.id,
                title='Project',
                description='Description',
                budget_min=500,
                budget_max=1000
            )
            db.session.add(job)
            db.session.commit()
            job_id = job.id
            freelancer_id = freelancer.id

        response = client.post('/api/bids', json={
            'job_id': job_id,
            'freelancer_id': freelancer_id,
            'amount': 750,
            'proposal': 'I can do this work',
            'estimated_days': 10
        })
        assert response.status_code == 201
        data = response.get_json()
        assert data['amount'] == 750
        assert data['status'] == 'pending'

    def test_accept_bid(self, client, app):
        with app.app_context():
            client_user = User(username='client4', email='client4@example.com', password_hash='hash')
            freelancer = User(username='freelancer2', email='freelancer2@example.com', password_hash='hash')
            db.session.add(client_user)
            db.session.add(freelancer)
            db.session.commit()
            job = Job(
                client_id=client_user.id,
                title='Project 2',
                description='Description',
                budget_min=500,
                budget_max=1000
            )
            db.session.add(job)
            db.session.commit()
            bid = Bid(
                job_id=job.id,
                freelancer_id=freelancer.id,
                amount=600,
                proposal='My proposal',
                estimated_days=7
            )
            db.session.add(bid)
            db.session.commit()
            bid_id = bid.id

        response = client.post(f'/api/bids/{bid_id}/accept')
        assert response.status_code == 200
        data = response.get_json()
        assert data['status'] == 'accepted'


class TestMilestoneEndpoints:
    def test_create_milestone(self, client, app):
        with app.app_context():
            client_user = User(username='client5', email='client5@example.com', password_hash='hash')
            freelancer = User(username='freelancer3', email='freelancer3@example.com', password_hash='hash')
            db.session.add(client_user)
            db.session.add(freelancer)
            db.session.commit()
            job = Job(
                client_id=client_user.id,
                title='Project 3',
                description='Description',
                budget_min=1000,
                budget_max=2000
            )
            db.session.add(job)
            db.session.commit()
            bid = Bid(
                job_id=job.id,
                freelancer_id=freelancer.id,
                amount=1500,
                proposal='Proposal',
                estimated_days=14
            )
            db.session.add(bid)
            db.session.commit()
            bid_id = bid.id
            job_id = job.id

        response = client.post('/api/milestones', json={
            'bid_id': bid_id,
            'job_id': job_id,
            'title': 'Phase 1 - Design',
            'description': 'Design mockups',
            'amount': 500,
            'due_days': 5
        })
        assert response.status_code == 201
        data = response.get_json()
        assert data['title'] == 'Phase 1 - Design'
        assert data['status'] == 'pending'

    def test_complete_milestone(self, client, app):
        with app.app_context():
            client_user = User(username='client6', email='client6@example.com', password_hash='hash')
            freelancer = User(username='freelancer4', email='freelancer4@example.com', password_hash='hash')
            db.session.add(client_user)
            db.session.add(freelancer)
            db.session.commit()
            job = Job(
                client_id=client_user.id,
                title='Project 4',
                description='Description',
                budget_min=500,
                budget_max=1000
            )
            db.session.add(job)
            db.session.commit()
            bid = Bid(
                job_id=job.id,
                freelancer_id=freelancer.id,
                amount=750,
                proposal='Proposal',
                estimated_days=10
            )
            db.session.add(bid)
            db.session.commit()
            milestone = Milestone(
                bid_id=bid.id,
                job_id=job.id,
                title='Phase 1',
                amount=250,
                due_days=5
            )
            db.session.add(milestone)
            db.session.commit()
            milestone_id = milestone.id

        response = client.post(f'/api/milestones/{milestone_id}/complete')
        assert response.status_code == 200
        data = response.get_json()
        assert data['status'] == 'completed'
        assert data['completed_at'] is not None

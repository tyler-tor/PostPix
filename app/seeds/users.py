import secrets

from flask import current_app

from app.media import seed_avatar_url
from app.models import db, User
from .seed_data import DEMO, FOLLOWS, USERS


def seed_users():
    """Create the seed users and who follows whom. Returns {seed number: User}.

    Everyone's password is 'password' locally. In production only the demo
    user keeps it (the "Demo Login" button); the other seed accounts get a
    random password nobody knows, so nobody can log in as them.
    """
    production = current_app.config.get('IS_PRODUCTION', False)
    users = {}
    for n, (username, email, first, last) in USERS.items():
        password = secrets.token_urlsafe(24) if production and n != DEMO else 'password'
        users[n] = User(username=username, email=email, password=password,
                        first_name=first, last_name=last, profile_picture=seed_avatar_url(n))
    for follower, followed in FOLLOWS.items():
        users[follower].follows = [users[n] for n in followed]
    db.session.add_all(users.values())
    db.session.flush()
    return users

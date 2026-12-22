from app.models import db, Comment
from .seed_data import COMMENTS


def seed_comments(users, posts):
    """users/posts: {seed number: row} from seed_users()/seed_posts()."""
    db.session.add_all(Comment(user_id=users[u].id, post_id=posts[p].id, body=body)
                       for u, p, body in COMMENTS)
    db.session.flush()

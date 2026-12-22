from sqlalchemy import func, select, update

from app.models import db, Post, PostLike
from .seed_data import likes


def recount_post_likes():
    """Set every posts.likes counter to the real number of post_likes rows."""
    real_count = (select(func.count(PostLike.id))
                  .where(PostLike.post_id == Post.id)
                  .scalar_subquery())
    db.session.execute(update(Post).values(likes=real_count)
                       .execution_options(synchronize_session=False))


def seed_post_likes(users, posts):
    """users/posts: {seed number: row} from seed_users()/seed_posts()."""
    db.session.add_all(PostLike(user_id=users[u].id, post_id=posts[p].id) for u, p in likes())
    db.session.flush()
    recount_post_likes()

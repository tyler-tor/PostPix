from app.media import seed_post_image
from app.models import db, Post
from .seed_data import POSTS


# Images: seed_post_image(n) gives post n's image from media_manifest.json:
# MEDIA_BASE_URL + its S3 key (plus a small thumbnail for grids and the size,
# so the page reserves the space before the image arrives).
# Like counts are NOT set here: posts.likes is recalculated from the real
# post_likes rows at the end of seed_post_likes() so they always match.


def seed_posts(users):
    """users: {seed number: User} from seed_users(). Returns {seed number: Post}."""
    posts = {}
    for n, (owner, caption) in POSTS.items():
        image = seed_post_image(n)
        posts[n] = Post(user_id=users[owner].id, caption=caption, likes=0,
                        img_url=image['url'], thumb_url=image['thumb_url'],
                        img_width=image['width'], img_height=image['height'])
    db.session.add_all(posts.values())
    db.session.flush()
    return posts

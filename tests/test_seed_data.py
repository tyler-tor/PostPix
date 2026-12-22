"""The demo seed data and `flask seed replace`."""
from sqlalchemy import func, select

from app.models import Comment, Post, PostLike, User, db
from app.models.user import DEMO_EMAIL, follows
from app.seeds import _seed, seed_commands
from app.seeds.seed_data import COMMENTS, DEMO, FOLLOWS, POSTS, USERS, likes
from app.media import load_manifest


def count(model):
    return db.session.scalar(select(func.count()).select_from(model))


def test_seed_data_is_consistent():
    assert USERS[DEMO][1] == DEMO_EMAIL
    assert len({u[0] for u in USERS.values()}) == len({u[1] for u in USERS.values()}) == len(USERS)
    captions = [c for _, c in POSTS.values()]
    assert len(set(captions)) == len(captions) == 50          # demo reset matches by caption
    assert all(len(c) <= 150 for c in captions)               # posts.caption is String(150)
    assert all(u in USERS for u, _ in POSTS.values())
    assert all(u in USERS and p in POSTS and len(b) <= 255 for u, p, b in COMMENTS)
    rows = likes()
    assert len(set(rows)) == len(rows)
    assert all(POSTS[p][0] != u for u, p in rows)             # nobody likes their own post
    assert rows == likes()                                    # same every run
    assert all(n not in f for n, f in FOLLOWS.items())


def test_drawings_belong_to_the_illustrators_and_photos_to_everyone_else():
    manifest = load_manifest()['posts']
    illustrators = {n for n, u in USERS.items() if u[0] in ('nora.inks', 'sam.sketches')}
    for n, (owner, _) in POSTS.items():
        assert (manifest[str(n)]['kind'] == 'drawing') == (owner in illustrators), n


def test_seed_creates_everything(app):
    _seed()
    assert count(User) == 15 and count(Post) == 50 and count(Comment) == len(COMMENTS)
    assert count(PostLike) == len(likes())
    assert count(follows) == sum(len(v) for v in FOLLOWS.values())
    # like counters match the rows
    for post in db.session.scalars(select(Post)):
        assert post.likes == count(select(PostLike).where(PostLike.post_id == post.id).subquery())


def test_production_seed_locks_everyone_but_the_demo_user(app, client):
    app.config['IS_PRODUCTION'] = True
    _seed()
    app.config['IS_PRODUCTION'] = False
    assert client.post('/api/auth/login', json={'email': 'maya@example.com', 'password': 'password'}).status_code in (400, 401)
    assert client.post('/api/auth/login', json={'email': DEMO_EMAIL, 'password': 'password'}).status_code == 200


def test_replace_is_a_dry_run_without_yes(app):
    _seed()
    db.session.add(User(username='tester', email='tester@example.com', password='x', first_name='T', last_name='T'))
    db.session.commit()
    result = app.test_cli_runner().invoke(seed_commands, ['replace'])
    assert result.exit_code == 0, result.output
    assert 'tester <tester@example.com>' in result.output and 'Dry run' in result.output
    assert count(User) == 16


def test_replace_swaps_old_data_for_the_seed(app):
    old = User(username='old', email='old@aa.io', password='x', first_name='O', last_name='D')
    db.session.add(old)
    db.session.flush()
    db.session.add(Post(user_id=old.id, img_url='https://x/old.jpg', caption='old post', likes=0))
    db.session.commit()
    app.config['IS_PRODUCTION'] = True            # allowed in production, unlike --reset
    result = app.test_cli_runner().invoke(seed_commands, ['replace', '--yes'])
    assert result.exit_code == 0, result.output
    assert count(User) == 15 and count(Post) == 50
    assert db.session.scalar(select(User).where(User.email == 'old@aa.io')) is None
    assert db.session.scalar(select(func.count()).select_from(Post).where(Post.caption == 'old post')) == 0

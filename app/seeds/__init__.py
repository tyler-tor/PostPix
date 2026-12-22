"""`flask seed ...` commands.

Rules:
- `flask seed all` is SAFE to run on every deploy: it only seeds an EMPTY
  database (no users) and otherwise does nothing.
- `flask seed all --reset` and `flask seed undo` DELETE all data. They are for
  local development only and refuse to run in production.
- `flask seed replace` swaps the old demo data for the current seed data, in
  production too (Lab 6, Seed media). Without --yes it only shows what it
  would do. It deletes EVERY user, post, comment, like and follow, so it is
  only for a database that holds nothing but demo data.
"""
import click
from flask import current_app
from flask.cli import AppGroup
from sqlalchemy import delete, func, select

from app.models import db, User, Post, Comment, PostLike
from app.models.user import follows
from .users import seed_users
from .posts import seed_posts
from .comments import seed_comments
from .postLikes import seed_post_likes
from .seed_data import COMMENTS, FOLLOWS, POSTS, USERS, likes

# Creates a seed group to hold our commands
# So we can type `flask seed --help`
seed_commands = AppGroup('seed')


def _is_production():
    return current_app.config['IS_PRODUCTION']


def _refuse_in_production(command):
    if _is_production():
        raise click.ClickException(
            f'`{command}` deletes all data and is disabled in production. '
            'Restore from a backup instead, or run it against a local database.')


def _has_data():
    return db.session.scalar(select(func.count()).select_from(User)) > 0


def _delete_all(commit=True):
    """Delete every row, children before parents, so foreign keys never break."""
    db.session.execute(delete(PostLike))
    db.session.execute(delete(Comment))
    db.session.execute(delete(follows))
    db.session.execute(delete(Post))
    db.session.execute(delete(User))
    if commit:
        db.session.commit()


def _seed(commit=True):
    users = seed_users()
    posts = seed_posts(users)
    seed_comments(users, posts)
    seed_post_likes(users, posts)
    # Add other seed functions here
    if commit:
        db.session.commit()


def _counts():
    return {name: db.session.scalar(select(func.count()).select_from(table))
            for name, table in (('users', User), ('posts', Post), ('comments', Comment),
                                ('likes', PostLike), ('follows', follows))}


# Creates the `flask seed all` command
@seed_commands.command('all')
@click.option('--reset', is_flag=True,
              help='Delete ALL existing data first, then seed (local development only).')
def seed(reset):
    """Seed demo data into an empty database (safe to run on every deploy)."""
    if reset:
        _refuse_in_production('flask seed all --reset')
        _delete_all()
        click.echo('Deleted all existing data.')
    elif _has_data():
        click.echo('Database already has data. Skipping seed.')
        return
    _seed()
    click.echo('Seeded demo data.')


# Creates the `flask seed undo` command
@seed_commands.command('undo')
def undo():
    """Delete ALL data (local development only)."""
    _refuse_in_production('flask seed undo')
    _delete_all()
    click.echo('Deleted all data.')


# Creates the `flask seed replace` command
@seed_commands.command('replace')
@click.option('--yes', is_flag=True, help='Really do it (without it: a dry run).')
def replace(yes):
    """Replace ALL data with the current seed data (dry run unless --yes)."""
    seed_emails = {email for _, email, _, _ in USERS.values()}
    now = _counts()
    click.echo('Now in the database: ' + ', '.join(f'{v} {k}' for k, v in now.items()))
    extra = db.session.execute(select(User.username, User.email)
                               .where(User.email.not_in(seed_emails))
                               .order_by(User.id)).all()
    if extra:
        click.echo(f'{len(extra)} user(s) that are not in the seed data will be deleted too:')
        for username, email in extra:
            click.echo(f'  {username} <{email}>')
    click.echo(f'The seed data: {len(USERS)} users, {len(POSTS)} posts, {len(COMMENTS)} comments, '
               f'{len(likes())} likes, {sum(len(v) for v in FOLLOWS.values())} follows.')
    if not yes:
        click.echo('Dry run: nothing changed. Run again with --yes to replace everything.')
        return
    try:
        _delete_all(commit=False)
        _seed(commit=False)
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise
    after = _counts()
    click.echo('Replaced. Now: ' + ', '.join(f'{v} {k}' for k, v in after.items()))

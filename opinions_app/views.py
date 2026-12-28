
from random import randrange

from . import db
from .models import Opinion


def random_opinion():
    """Возвращает случайное мнение из базы данных."""
    count = db.session.query(Opinion).count()

    if count == 0:
        return None

    offset = randrange(count)

    return Opinion.query.offset(offset).first()

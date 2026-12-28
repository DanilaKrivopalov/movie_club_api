
from datetime import datetime

from . import db


class Opinion(db.Model):
    """Модель мнения о фильме."""

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(128), nullable=False)
    text = db.Column(db.Text, nullable=False, unique=True)
    source = db.Column(db.String(256), nullable=True)
    timestamp = db.Column(
        db.DateTime,
        index=True,
        default=datetime.utcnow
    )
    added_by = db.Column(db.String(64), nullable=True)

    def to_dict(self):
        """Преобразует объект модели в словарь."""
        return {
            'id': self.id,
            'title': self.title,
            'text': self.text,
            'source': self.source,
            'timestamp': self.timestamp,
            'added_by': self.added_by,
        }

    def from_dict(self, data):
        """Обновляет атрибуты модели данными из словаря."""
        for field in ('title', 'text', 'source', 'added_by'):
            if field in data:
                setattr(self, field, data[field])


from flask import jsonify, request

from . import app, db
from .models import Opinion
from .views import random_opinion


@app.route('/api/opinions/', methods=['GET'])
def get_opinions():
    """Возвращает список всех мнений с возможностью фильтрации."""
    title = request.args.get('title')

    query = Opinion.query

    if title:
        query = query.filter(Opinion.title.ilike(f'%{title}%'))

    opinions = query.all()

    return jsonify({
        'opinions': [opinion.to_dict() for opinion in opinions]
    }), 200


@app.route('/api/opinions/', methods=['POST'])
def add_opinion():
    """Добавляет новое мнение."""
    data = request.get_json()

    if not data or not data.get('title') or not data.get('text'):
        return jsonify({
            'error': 'Поля title и text обязательны'
        }), 400

    opinion = Opinion()
    opinion.from_dict(data)

    db.session.add(opinion)
    db.session.commit()

    return jsonify({
        'opinion': opinion.to_dict()
    }), 201


@app.route('/api/opinions/<int:id>/', methods=['GET'])
def get_opinion(id):
    """Возвращает мнение по идентификатору."""
    opinion = db.session.get(Opinion, id)

    if opinion is None:
        return jsonify({'error': 'Мнение не найдено'}), 404

    return jsonify({
        'opinion': opinion.to_dict()
    }), 200


@app.route('/api/opinions/<int:id>/', methods=['PATCH'])
def update_opinion(id):
    """Обновляет существующее мнение."""
    opinion = db.session.get(Opinion, id)

    if opinion is None:
        return jsonify({'error': 'Мнение не найдено'}), 404

    data = request.get_json()

    if data:
        opinion.from_dict(data)

    db.session.commit()

    return jsonify({
        'opinion': opinion.to_dict()
    }), 200


@app.route('/api/opinions/<int:id>/', methods=['DELETE'])
def delete_opinion(id):
    """Удаляет мнение по идентификатору."""
    opinion = db.session.get(Opinion, id)

    if opinion is None:
        return jsonify({'error': 'Мнение не найдено'}), 404

    db.session.delete(opinion)
    db.session.commit()

    return '', 204


@app.route('/api/opinions/random/', methods=['GET'])
def get_random_opinion():
    """Возвращает случайное мнение."""
    opinion = random_opinion()

    if opinion is None:
        return jsonify({'error': 'В базе нет мнений'}), 404

    return jsonify({
        'opinion': opinion.to_dict()
    }), 200

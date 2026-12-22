from flask import jsonify, request

from . import app, db
from .models import Opinion
from .views import random_opinion


@app.route('/api/opinions/', methods=['GET'])
def get_opinions():
    """Возвращает список всех мнений."""
    title = request.args.get('title')
    query = Opinion.query

    if title:
        query = query.filter(Opinion.title.ilike(f'%{title}%'))

    opinions = query.all()
    opinions_list = [opinion.to_dict() for opinion in opinions]
    return jsonify({'opinions': opinions_list}), 200


@app.route('/api/opinions/', methods=['POST'])
def add_opinion():
    """Создает новое мнение."""
    data = request.get_json()
    if not isinstance(data, dict) or 'title' not in data or 'text' not in data:
        return jsonify({'error': 'Поля title и text обязательны'}), 400

    opinion = Opinion()
    opinion.from_dict(data)
    db.session.add(opinion)
    db.session.commit()
    return jsonify({'opinion': opinion.to_dict()}), 201


@app.route('/api/opinions/<int:id>/', methods=['GET'])
def get_opinion(id):
    """Возвращает мнение."""
    opinion = db.session.get(Opinion, id)
    if opinion is None:
        return jsonify({'error': 'Мнение не найдено'}), 404

    return jsonify({'opinion': opinion.to_dict()}), 200


@app.route('/api/opinions/<int:id>/', methods=['PATCH'])
def update_opinion(id):
    """Обновляет мнение, которое уже существует."""
    data = request.get_json()
    opinion = db.session.get(Opinion, id)
    if opinion is None:
        return jsonify({'error': 'Мнение не найдено'}), 404

    opinion.title = data.get('title', opinion.title)
    opinion.text = data.get('text', opinion.text)
    opinion.source = data.get('source', opinion.source)
    opinion.added_by = data.get('added_by', opinion.added_by)
    db.session.commit()
    return jsonify({'opinion': opinion.to_dict()}), 200


@app.route('/api/opinions/<int:id>/', methods=['DELETE'])
def delete_opinion(id):
    """Удаляет мнение и возвращает пустое мнение."""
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

    if opinion is not None:
        return jsonify({'opinion': opinion.to_dict()}), 200

    return jsonify({'error': 'В базе нет мнений'}), 404

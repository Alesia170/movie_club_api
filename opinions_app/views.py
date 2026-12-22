from random import randrange

from opinions_app.models import Opinion


def random_opinion():
    quantity = Opinion.query.count()

    if quantity:
        offset_value = randrange(quantity)
        opinion = Opinion.query.offset(offset_value).first()
        return opinion

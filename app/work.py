from app.db import Session
from app.product import Product

def show_all():
    db = Session()
    data = db.query(Product).all()
    db.close()
    return data


def add_product(name, price):
    db = Session()
    p = Product(name=name, price=price)
    db.add(p)
    db.commit()
    db.close()
    return p


def get_product(id):
    db = Session()
    p = db.query(Product).filter(Product.id == id).first()
    db.close()
    return p


def update_product(id, name, price):
    db = Session()
    p = db.query(Product).filter(Product.id == id).first()

    if p:
        p.name = name
        p.price = price
        db.commit()

    db.close()
    return p


def delete_product(id):
    db = Session()
    p = db.query(Product).filter(Product.id == id).first()

    if p:
        db.delete(p)
        db.commit()

    db.close()
    return p
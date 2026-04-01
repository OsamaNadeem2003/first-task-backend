import click
from app.work import show_all, add_product, get_product, update_product, delete_product

@click.group()
def cli():
    pass


@cli.command()
def list():
    data = show_all()

    if len(data) == 0:
        print("empty")
        return

    for x in data:
        print(x.id, x.name, x.price)


@cli.command()
@click.argument("name")
@click.argument("price")
def add(name, price):
    price = float(price)
    p = add_product(name, price)
    print("done")


@cli.command()
@click.argument("id")
def get(id):
    id = int(id)
    p = get_product(id)

    if p is None:
        print("not found")
    else:
        print(p.id, p.name, p.price)


@cli.command()
@click.argument("id")
@click.argument("name")
@click.argument("price")
def update(id, name, price):
    id = int(id)
    price = float(price)

    p = update_product(id, name, price)

    if p is None:
        print("not found")
    else:
        print("updated")


@cli.command()
@click.argument("id")
def delete(id):
    id = int(id)
    p = delete_product(id)

    if p is None:
        print("not found")
    else:
        print("deleted")
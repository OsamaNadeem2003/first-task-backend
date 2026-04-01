from app.db import Base, engine
from app.cli import cli
from app.product import Product

Base.metadata.create_all(engine)

cli()
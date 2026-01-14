# stores = {}
# items = {
#     1: {
#         "name": "Chair",
#         "price": 17.99
#     },
#
#     2: {
#         "name": "Tables",
#         "price": 18.90
#     }
# }

from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()
# This create SQLAlchemy object database from flask_sqlalchemy
# and link it to flask App(main app.py)
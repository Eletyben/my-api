import uuid
from flask import request
from flask.views import MethodView
from flask_smorest import Blueprint, abort

from schemas import StoreSchema
from db import db
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from models import StoreModel


blp = Blueprint("stores", __name__, description= "Operation on stores")

@blp.route("/store/<int:store_id>")
class Store(MethodView):
    @blp.response(200, StoreSchema)
    def get(self, store_id):
        store = StoreModel.query.get_or_404(store_id)

    def delete(self, store_id):
      store = StoreModel.query.get_or_404(store_id)
      db.session.delete(store)
      db.session.commit()
      return {"Message": "Store Deleted!"}
      #raise NotImplementedError("Deleting a store is not implemented!")

@blp.route("/store")
class StoreList(MethodView):
    @blp.response(200, StoreSchema(many=True))
    def get(self):  # this is the function associated with end point
        return StoreModel.query.all()

    @blp.arguments(StoreSchema)
    @blp.response(200, StoreSchema)
    def post(self, store_data):
        store = StoreModel(**store_data)
        try:
            db.session.add(store)
            db.session.commit()
        except IntegrityError:
            abort(400,message = "A store with that name already exist!")


        except SQLAlchemyError:
            abort(500, message="An error while inserting data store!")



        return store

#Marshmallow can trun object into JSON

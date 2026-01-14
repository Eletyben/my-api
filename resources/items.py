from flask.views import MethodView
from flask_smorest import Blueprint, abort

from schemas import ItemSchema,ItemUpdateSchema
from models import ItemModel
from db import db
from sqlalchemy.exc import SQLAlchemyError
from flask_jwt_extended import jwt_required, get_jwt

blp = Blueprint("items", __name__, description= "Operations on items")

@jwt_required()
@blp.route("/item/<int:item_id>")
class Item(MethodView):
    @blp.response(200, ItemSchema) # 200 = status code
    def get(self, item_id):
        item = ItemModel.query.get_or_404(item_id)
        return item

    @jwt_required()
    def delete(self, item_id):
        jwt = get_jwt()
        if not jwt.get("is_admin"):
            abort(401, message= "Admin privilege required!")
        item = ItemModel.query.get_or_404(item_id)
        db.session.delete(item)
        db.session.commit()
        return {"Message": "Item deleted!"}
        #raise NotImplementedError("Deleting an item is not implemented!")

    @jwt_required()
    @blp.arguments(ItemUpdateSchema)
    @blp.response(200, ItemSchema)
    def put(self,item_data, item_id):
        item = ItemModel.query.get(item_id)
        if item:
            item.price = item_data["price"]
            item.name = item_data["name"]
        #raise NotImplementedError("Updating an item is not implemented!")
        else:
           item = ItemModel(id=item_id,**item_data)

        db.session.add(item)
        db.session.commit()
        return item

    @jwt_required()
    @blp.route("/item")
    class ItemList(MethodView):
        @blp.response(200, ItemSchema(many=True)) #This will turn items to list automatically
        def get(self):
            return ItemModel.query.all()

    @jwt_required()
    @blp.arguments(ItemSchema)
    @blp.response(201, ItemSchema)
    def post(self, item_data):
        item = ItemModel(**item_data)
        try:
            db.session.add(item)
            db.session.commit()
        except SQLAlchemyError:
            abort(500, message="An error while inserting data item!")

        return item

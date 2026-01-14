from db import db


class ItemModel(db.Model):
#This now become mappint between a row in a table to python class for python object
    __tablename__ = "items"
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(80), unique = True, nullable=False)
   #name = will be at db.column, it will be string with 80 characters, will be unique,
    # and cannot be create item that doesn't have a name(nullable = false)

    description = db.Column(db.String)
    price = db.Column(db.Float(precision=2), unique=False, nullable=False)
    store_id = db.Column(db.Integer,db.ForeignKey("stores.id"), unique=False, nullable=False)
    # db.ForeignKey("store.id) = store id is mapping/looking for id in the store
    # with foreignKey cannot be created item with different store id
    store = db.relationship("StoreModel",back_populates="items")
    # Grap me the store object that has this store id

#store_id = db.Column(db.Integer,db.ForeignKey("stores.id"), unique=False, nullable=False)
#store = db.relationship("StoreModel",back_populate="items")
#____________________________________________________________________________________

# In the StoreModel class there is a store tables that has stores_id, so we can then
# find the relationship with StoreModel class
# And it will automatically populate the store variable with a StoreModel object
# who id matched (stores.id) with store id key

    tags = db.relationship("TagModel", back_populates= "items", secondary="items_tags")
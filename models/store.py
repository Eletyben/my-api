from db import db

class StoreModel(db.Model):
    __tablename__ = "stores"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String,unique=True,nullable=False)
    items = db.relationship("ItemModel", back_populates="store",lazy="dynamic", cascade="all, delete")
    # This is switch between store and items
# lazy =dynamic = items are not going to be fatch from the database until we tell it to
#aka not gonna prefatch them

    tags = db.relationship("TagModel", back_populates="store", lazy="dynamic")
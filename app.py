from flask import Flask, jsonify
from flask_smorest import Api

from db import db
import models
import os

from resources.items import blp as ItemBlueprint
from resources.store import blp as StoreBlueprint
from resources.tags import blp as TagBlueprint
from flask_jwt_extended import JWTManager
from resources.user import blp as userBlueprint
from blocklist import BLOCKLIST
from flask_migrate import Migrate

def create_app(db_url=None): #This is factory pattern
    #Create db_url so that we can pass in app database when we want it
    app = Flask(__name__)

    app.config["PROPAGATE_EXCEPTIONS"] = True
    app.config["API_TITLE"] = "Stores REST API"
    app.config["API_VERSION"] = "v1"
    app.config["OPENAPI_VERSION"] ="3.0.3"
    app.config["OPENAPI_URL_PREFIX"]= "/"
    app.config["OPENAPI_SWAGGER_UI_PATH"] = "/swagger-ui"
    app.config["OPENAPI_SWAGGER_UI_URL"] = "https://cdn.jsdelivr.net/npm/swagger-ui-dist/"
    app.config["SQLALCHEMY_DATABASE_URI"] = db_url or os.getenv("DATABASE_URL","sqlite:///data.db")
                             # os.getenv = access enviroment

    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    # initialize app (pass in app)
    migrate = Migrate(app, db)

    api =Api(app)


    app.config["JWT_SECRETE_KEY"] = "Muon"
    jwt = JWTManager(app)

    @jwt.token_in_blocklist_loader
    def check_if_token_in_blocklist(jwt_header, jwt_payload):
        return jwt_payload["jti"] in BLOCKLIST

    @jwt.revoked_token_loader
    def revoked_token_callback(jwt_header, jwt_payload):
        return (
            jsonify(
                {"description": "The token has been revoked",
                 "error": "token revoked"}
            ),401,
        )

    @jwt.needs_fresh_token_loader
    def token_not_refresh_callback(jwt_header, jwt_payload):
        return (jsonify({
            "description": "The token is not fresh",
            "error": "fresh_token_required",
        }), 401,)


    @jwt.additional_claims_loader
    def add_claims_to_jwt(identity):
        if identity == 1:
            return {"is_admin: True"}
        return {"is_admin": False}

    @jwt.expired_token_loader
    def expire_token_callback(jwt_header, jwt_payload):
        return (
            jsonify({"message": "The token has expired"}),401,
        )
    @jwt.invalid_token_loader
    def invalid_token_callback(error):
        return (
            jsonify(
                {"message": "Signature verification failed!"}
            ),401,
        )
    @jwt.unauthorized_loader
    def missing_token_callback(error):
        return (
            jsonify(
                {
                    "description": "Request does not contain an access token",
                    "error": "authorization_requested",
                }
            ), 401,
        )

   #Create secret key
    app.config["JWT_SECRET_KEY"] = "2350993872030734333965118395085431748"
    jwt = JWTManager(app)


    # with app.app_context(): #define a function that will run before the first request ever process in the app
    #  db.create_all()
    # # @app.before_first_request
    # # def create_tables():

    api.register_blueprint(ItemBlueprint)
    api.register_blueprint(StoreBlueprint)
    api.register_blueprint(TagBlueprint)
    api.register_blueprint(userBlueprint)

    return app


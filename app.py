from flask import Flask
import os
from flask_smorest import Api
from flask_migrate import Migrate
from db import db
import models

from resources.continent import blp as ContinentBlueprint
from resources.country import blp as CountryBlueprint
from resources.field import blp as FieldBlueprint
from resources.wellbore import blp as WellboreBlueprint


def create_app():
    app = Flask(__name__)
    
    app.config['PROPAGATE_EXCEPTIONS'] = True
    app.config['API_TITLE'] = "Energy MetaData API"
    app.config['API_VERSION'] = "v1"
    app.config['OPENAPI_VERSION'] = "3.0.3"
    app.config['OPENAPI_URL_PREFIX'] = "/"
    app.config['OPENAPI_SWAGGER_UI_PATH'] = "/energymetadata-api"
    app.config['OPENAPI_SWAGGER_UI_URL'] = "https://cdn.jsdelivr.net/npm/swagger-ui-dist/"
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate = Migrate(app, db)

    api = Api(app)

    api.register_blueprint(ContinentBlueprint, name='continent')
    api.register_blueprint(CountryBlueprint, name='country')
    api.register_blueprint(FieldBlueprint, name='field')
    api.register_blueprint(WellboreBlueprint, name='wellbore')

    return app
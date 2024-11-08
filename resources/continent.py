from flask import request
from flask.views import MethodView
from flask_smorest import Blueprint, abort
from schemas import PlainContinentSchema, ContinentSchema, ContinentUpdateSchema
from models import ContinentModel
from db import db

blp = Blueprint('Continent', __name__, description = 'Operations on continents')

@blp.route('/continents')
class ContinentList(MethodView):
    @blp.response(200, PlainContinentSchema(many=True))
    def get(self):
        return ContinentModel.query.all()

    @blp.arguments(ContinentSchema)
    @blp.response(201, ContinentSchema)
    def post(self, new_data):
        new_continent = ContinentModel(**new_data)
        db.session.add(new_continent)
        db.session.commit()
        return new_continent

@blp.route("/continents/<int:continent_id_uuid>")
class Continent(MethodView):
    @blp.response(200, PlainContinentSchema)
    def get(self, continent_id_uuid):
        return ContinentModel.query.get_or_404(continent_id_uuid)
    
    @blp.arguments(ContinentUpdateSchema)
    @blp.response(200, PlainContinentSchema)
    def put(self, update_date, continent_id_uuid):
        continent = ContinentModel.query.get_or_404(continent_id_uuid)
        for key, value in update_date.items():
            setattr(continent, key, value)
        db.session.commit()
        return continent
    
    @blp.response(204)
    def delete(self, continent_id_uuid):
        continent = ContinentModel.query.get_or_404(continent_id_uuid)
        db.session.delete(continent)
        db.session.commit()
        return
    

@blp.route("/continents/<int:continent_id_uuid>/countries")
class ContinentDetails(MethodView):
    @blp.response(200, ContinentSchema)
    def get(self, continent_id_uuid):
        return ContinentModel.query.get_or_404(continent_id_uuid)

#@blb.route("/continent/countries/<int:country_id_uuid>")
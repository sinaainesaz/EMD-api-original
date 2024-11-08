from flask import request
from flask.views import MethodView
from flask_smorest import Blueprint, abort
from schemas import PlainCountrySchema, CountrySchema, CountryUpdateSchema
from models import CountryModel
from db import db

blp = Blueprint('Country', __name__, description = 'Operations on countries')

@blp.route('/countries')
class CountryList(MethodView):
    @blp.response(200, PlainCountrySchema(many=True))
    def get(self):
        return CountryModel.query.all()

    @blp.arguments(CountrySchema)
    @blp.response(201, CountrySchema)
    def post(self, new_data):
        new_country = CountryModel(**new_data)
        db.session.add(new_country)
        db.session.commit()
        return new_country
    
@blp.route("/countries/<int:country_id_uuid>")
class Country(MethodView):
    @blp.response(200, PlainCountrySchema)
    def get(self, country_id_uuid):
        return CountryModel.query.get_or_404(country_id_uuid)
    
    @blp.arguments(CountryUpdateSchema)
    @blp.response(200, PlainCountrySchema)
    def put(self, update_date, country_id_uuid):
        country = CountryModel.query.get_or_404(country_id_uuid)
        for key, value in update_date.items():
            setattr(country, key, value)
        db.session.commit()
        return country
    
    @blp.response(204)
    def delete(self, country_id_uuid):
        country = CountryModel.query.get_or_404(country_id_uuid)
        db.session.delete(country)
        db.session.commit()
        return
    
@blp.route("/countries/<int:country_id_uuid>/continent/fields")
class CountryDetails(MethodView):
    @blp.response(200, CountrySchema)
    def get(self, country_id_uuid):
        return CountryModel.query.get_or_404(country_id_uuid)
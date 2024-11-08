from flask import request
from flask.views import MethodView
from flask_smorest import Blueprint, abort
from schemas import PlainWellboreSchema, WellboreSchema, WellboreUpdateSchema
from models import WellboreModel
from db import db

blp = Blueprint('Wellbore', __name__, description = 'Operations on wellbores')

@blp.route('/wellbores')
class WellboreList(MethodView):
    @blp.response(200, PlainWellboreSchema(many=True))
    def get(self):
        return WellboreModel.query.all()

    @blp.arguments(WellboreSchema)
    @blp.response(201, WellboreSchema)
    def post(self, new_data):
        new_wellbore = WellboreModel(**new_data)
        db.session.add(new_wellbore)
        db.session.commit()
        return new_wellbore
    
@blp.route("/wellbores/<int:wellbore_id_uuid>")
class Wellbore(MethodView):
    @blp.response(200, PlainWellboreSchema)
    def get(self, wellbore_id_uuid):
        return WellboreModel.query.get_or_404(wellbore_id_uuid)
    
    @blp.arguments(WellboreUpdateSchema)
    @blp.response(200, PlainWellboreSchema)
    def put(self, update_date, wellbore_id_uuid):
        wellbore = WellboreModel.query.get_or_404(wellbore_id_uuid)
        for key, value in update_date.items():
            setattr(wellbore, key, value)
        db.session.commit()
        return wellbore
    
    @blp.response(204)
    def delete(self, wellbore_id_uuid):
        wellbore = WellboreModel.query.get_or_404(wellbore_id_uuid)
        db.session.delete(wellbore)
        db.session.commit()
        return
    
@blp.route("/wellbores/<int:wellbore_id_uuid>/field/location")
class WellboreDetails(MethodView):
    @blp.response(200, WellboreSchema)
    def get(self, wellbore_id_uuid):
        return WellboreModel.query.get_or_404(wellbore_id_uuid)
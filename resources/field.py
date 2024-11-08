from flask import request
from flask.views import MethodView
from flask_smorest import Blueprint, abort
from schemas import PlainFieldSchema, FieldSchema, FieldUpdateSchema
from models import FieldModel
from db import db

blp = Blueprint('Field', __name__, description = 'Operations on fields')

@blp.route('/fields')
class FieldList(MethodView):
    @blp.response(200, PlainFieldSchema(many=True))
    def get(self):
        return FieldModel.query.all()

    @blp.arguments(FieldSchema)
    @blp.response(201, FieldSchema)
    def post(self, new_data):
        new_field = FieldModel(**new_data)
        db.session.add(new_field)
        db.session.commit()
        return new_field
    
@blp.route("/fields/<int:field_id_uuid>")
class Field(MethodView):
    @blp.response(200, PlainFieldSchema)
    def get(self, field_id_uuid):
        return FieldModel.query.get_or_404(field_id_uuid)
    
    @blp.arguments(FieldUpdateSchema)
    @blp.response(200, PlainFieldSchema)
    def put(self, update_date, field_id_uuid):
        field = FieldModel.query.get_or_404(field_id_uuid)
        for key, value in update_date.items():
            setattr(field, key, value)
        db.session.commit()
        return field
    
    @blp.response(204)
    def delete(self, field_id_uuid):
        field = FieldModel.query.get_or_404(field_id_uuid)
        db.session.delete(field)
        db.session.commit()
        return
    
@blp.route("/fields/<int:field_id_uuid>/country/location/wellbores")
class FieldDetails(MethodView):
    @blp.response(200, FieldSchema)
    def get(self, field_id_uuid):
        return FieldModel.query.get_or_404(field_id_uuid)
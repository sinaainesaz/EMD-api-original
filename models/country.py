from db import db
import uuid
from sqlalchemy.dialects.postgresql import UUID

class CountryModel(db.Model):
    __tablename__ = 'country'

    country_id_uuid = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    country_id_national = db.Column(db.String, nullable=False)
    iso_code2 = db.Column(db.String(2), nullable=False)
    iso_code3 = db.Column(db.String(3), nullable=False)
    is_obsolete = db.Column(db.Boolean, default=False)
    name_eng = db.Column(db.String, nullable=False)
    name_native = db.Column(db.String, nullable=True)
    continent_id_uuid = db.Column(UUID(as_uuid=True), db.ForeignKey('continent.continent_id_uuid'))
    continent = db.relationship('ContinentModel', back_populates='countries')
    fields = db.relationship('FieldModel', back_populates='country', lazy='dynamic')


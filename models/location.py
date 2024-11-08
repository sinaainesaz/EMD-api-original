from db import db
import uuid
from sqlalchemy.dialects.postgresql import UUID

class LocationModel(db.Model):
    __tablename__ = 'location'

    location_id_uuid = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    centroid_latitude_wgs84 = db.Column(db.Numeric(16, 8), nullable=True)
    centroid_longitude_wgs84 = db.Column(db.Numeric(16, 8), nullable=True)
    description = db.Column(db.String, nullable=True)

    continents = db.relationship('ContinentModel', back_populates='location', lazy='dynamic')
    countries = db.relationship('CountryModel', back_populates='location', lazy='dynamic')
    fields = db.relationship('FieldModel', back_populates='location', lazy='dynamic')
    wellbores = db.relationship('WellboreModel', back_populates='location', lazy='dynamic')

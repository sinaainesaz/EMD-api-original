from db import db
import uuid
from sqlalchemy.dialects.postgresql import UUID

class FieldModel(db.Model):
    __tablename__ = 'field'

    field_id_uuid = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    field_id_national = db.Column(db.String, nullable=False)
    field_id_global = db.Column(db.String, nullable=False)
    field_id_tenant = db.Column(db.String, nullable=False)

    name = db.Column(db.String, nullable=False)
    type = db.Column(db.String, nullable=False)
    operator = db.Column(db.String, nullable=False)
    status = db.Column(db.String, nullable=False)

    created_at = db.Column(db.DateTime, nullable=False)
    updated_at = db.Column(db.DateTime, nullable=False)
    field_description = db.Column(db.String, nullable=False)
    first_exploitationDate = db.Column(db.DateTime, nullable=False)
    last_exploitationDate = db.Column(db.DateTime, nullable=False)

    discoveryDate = db.Column(db.DateTime, nullable=False)
    main_area = db.Column(db.String, nullable=False)
    is_obsolete = db.Column(db.Boolean, nullable=False)
    current_reserves = db.Column(db.Float, nullable=False)


    location_id_uuid = db.Column(UUID(as_uuid=True), db.ForeignKey('location.location_id_uuid'))
    location = db.relationship('LocationModel', back_populates='continent')
    country_id_uuid = db.Column(UUID(as_uuid=True), db.ForeignKey('country.country_id_uuid'))
    countriy = db.relationship('CountryModel', back_populates='field')
    wellbores = db.relationship('WellboreModel', back_populates='field', lazy='dynamic')


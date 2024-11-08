from db import db
import uuid
from sqlalchemy.dialects.postgresql import UUID

class WellboreModel(db.Model):
    __tablename__ = 'wellbore'

    wellbore_id_uuid = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    wellbore_id_national = db.Column(db.String, nullable=False)
    wellbore_id_global = db.Column(db.String, nullable=False)
    wellbore_id_tenant = db.Column(db.String, nullable=False)

    name = db.Column(db.String, nullable=False)

    field_name = db.Column(db.String, nullable=False)
    main_area = db.Column(db.String, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False)
    updated_at = db.Column(db.DateTime, nullable=False)
    total_depth = db.Column(db.Float, nullable=False)
    is_obsolete = db.Column(db.Boolean, nullable=False)

    formation_name_at_total_depth = db.Column(db.String, nullable=False)
    wellbore_description = db.Column(db.String, nullable=False)

    first_exploitationDate = db.Column(db.DateTime, nullable=False)
    last_exploitationDate = db.Column(db.DateTime, nullable=False)

    location_id_uuid = db.Column(UUID(as_uuid=True), db.ForeignKey('location.location_id_uuid'))
    location = db.relationship('LocationModel', back_populates='continent')
    field_id_uuid = db.Column(UUID(as_uuid=True), db.ForeignKey('field.field_id_uuid'))
    field = db.relationship('FieldModel', back_populates='wellbore')

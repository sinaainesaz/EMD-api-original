from db import db
import uuid
from sqlalchemy.dialects.postgresql import UUID

class ContinentModel(db.Model):
    __tablename__ = 'continent'

    continent_id_uuid = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    continent_iso = db.Column(db.String, nullable=False)
    name_eng = db.Column(db.String, nullable=False)
    countries = db.relationship('CountryModel', back_populates='continent', lazy='dynamic')
from marshmallow import Schema, fields


# Plain schema for all the entities
class PlainContinentSchema(Schema):
    continent_id_uuid = fields.UUID(dump_only=True)
    name_eng = fields.Str()

class PlainCountrySchema(Schema):
    country_id_uuid = fields.UUID(dump_only=True)
    country_id_national = fields.Str()


    continent_id_uuid = fields.UUID()
    location_id_uuid = fields.UUID()

    iso_code2 = fields.Str()
    iso_code3 = fields.Str()
    is_obsolete = fields.Bool()
    name_eng = fields.Str()
    name_native = fields.Str()


class PlainFieldSchema(Schema):
    field_id_uuid = fields.UUID(dump_only=True)
    field_id_national = fields.Str()
    field_id_global = fields.Str()
    field_id_tenant = fields.Str()

    name = fields.Str()
    type = fields.Str()
    operator = fields.Str()
    status = fields.Str()

    created_at = fields.DateTime()
    updated_at = fields.DateTime()
    field_description = fields.Str()

    first_exploitationDate = fields.DateTime()
    last_exploitationDate = fields.DateTime()
    discoveryDate = fields.DateTime()
    main_area = fields.Str()
    is_obsolete = fields.Bool()
    current_reserves = fields.Str()
    country_id_uuid = fields.UUID()
    location_id_uuid = fields.UUID()

class PlainWellboreSchema(Schema):

    wellbore_id_uuid = fields.UUID(dump_only=True)
    wellbore_id_national = fields.Str()
    wellbore_id_global = fields.Str()
    wellbore_id_tenant = fields.Str()

    field_id_uuid = fields.UUID()

    field_name = fields.Str()
    main_area = fields.Str()

    created_at = fields.DateTime()
    updated_at = fields.DateTime()

    total_depth = fields.Float()

    is_obsolete = fields.Bool()

    formation_name_at_total_depth = fields.Str()
    wellbore_description = fields.Str()
    first_exploitationDate = fields.DateTime()
    last_exploitationDate = fields.DateTime()

    location_id_uuid = fields.UUID()

class PlainLocationSchema(Schema):
    location_id_uuid = fields.UUID(dump_only=True)
    latitude_wgs84 = fields.Float()
    longitude_wgs84 = fields.Float()
    centroid_latitude_wgs84 = fields.Float()
    centroid_longitude_wgs84 = fields.Float()
    description = fields.Str()

# handling relations for the continent entity

class ContinentSchema(PlainContinentSchema):
    countries = fields.List(fields.Nested('PlainCountrySchema'), dump_only=True)

class ContinentUpdateSchema(Schema):
    name_eng = fields.Str()

# handling relations for the country entity
class CountrySchema(PlainCountrySchema):
    continent = fields.Nested(PlainContinentSchema(), dump_only=True)
    continent_id_uuid = fields.UUID(required=True, load_only=True)
    fields = fields.List(fields.Nested('PlainFieldSchema'), dump_only=True)

class CountryUpdateSchema(Schema):
    country_id_national = fields.Str()
    iso_code2 = fields.Str()
    iso_code3 = fields.Str()
    is_obsolete = fields.Bool()
    name_eng = fields.Str()
    name_native = fields.Str()

# handling relations for the field entity

class FieldSchema(PlainFieldSchema):

    country = fields.Nested(PlainCountrySchema(), dump_only=True)
    wellbores = fields.List(fields.Nested('PlainWellboreSchema'), dump_only=True)
    location = fields.Nested(PlainLocationSchema(), dump_only=True)

class FieldUpdateSchema(Schema):

    field_id_national = fields.Str()
    field_id_global = fields.Str()
    field_id_tenant = fields.Str()

    name = fields.Str()
    type = fields.Str()
    operator = fields.Str()
    status = fields.Str()

    created_at = fields.DateTime()
    updated_at = fields.DateTime()
    field_description = fields.Str()

    first_exploitationDate = fields.DateTime()
    last_exploitationDate = fields.DateTime()
    discoveryDate = fields.DateTime()
    main_area = fields.Str()
    is_obsolete = fields.Bool()
    current_reserves = fields.Str()
    location_id_uuid = fields.UUID()


# handling relations for the wellbore entity

class WellboreSchema(PlainWellboreSchema):

    field = fields.Nested(PlainFieldSchema(), dump_only=True)
    location = fields.Nested(PlainLocationSchema(), dump_only=True)

class WellboreUpdateSchema(Schema):

    wellbore_id_national = fields.Str()
    wellbore_id_global = fields.Str()
    wellbore_id_tenant = fields.Str()
    name = fields.Str()
    field_id_uuid = fields.UUID()

    field_name = fields.Str()
    main_area = fields.Str()

    created_at = fields.DateTime()
    updated_at = fields.DateTime()

    total_depth = fields.Float()

    is_obsolete = fields.Bool()

    formation_name_at_total_depth = fields.Str()
    wellbore_description = fields.Str()
    first_exploitationDate = fields.DateTime()
    last_exploitationDate = fields.DateTime()

    location_id_uuid = fields.UUID()



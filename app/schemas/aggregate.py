from marshmallow import fields
from app.extensions import ma

class AllPassangersSchema(ma.Schema):
    id = fields.Str(required=True)
    first_name = fields.Str(required=True)
    second_name = fields.Str(required=True)
    gender = fields.Str(required=True)
    age = fields.Int(required=True)
    nationality = fields.Str(required=True)
    airport = fields.Str(required=True)
    country = fields.Str(required=True)
    continent = fields.Str(required=True)


class AggregateSchema(ma.Schema):
    id = fields.Str(required=True)
    name = fields.Str(required=True)
    avg_age = fields.Float(required=True)
    max_age = fields.Float(required=True)
    min_age = fields.Float(required=True)

all_passangers_schema = AllPassangersSchema(many=True)
all_aggregate_schema = AggregateSchema(many=True)
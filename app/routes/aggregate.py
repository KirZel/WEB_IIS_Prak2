from flask import Blueprint, jsonify
from sqlalchemy import func, desc
from app.schemas.aggregate import all_passangers_schema, all_aggregate_schema
from app.models.aggregate import  get_all_passangers, get_agg_continent, get_agg_country, get_agg_airport

aggregate_bp = Blueprint('aggregate', __name__)

@aggregate_bp.route('/all/', methods=['GET'])
def all_passagers():
    results = get_all_passangers()
    return  jsonify({
        "success": True,
        "all_passangers": all_passangers_schema.dump(results)
    }), 200


@aggregate_bp.route('/continent/', methods=['GET'])
def aggregate_continent_passangers():
    results = get_agg_continent()
    return  jsonify({
        "success": True,
        "aggregate_continent_passangers": all_aggregate_schema.dump(results)
    }), 200

@aggregate_bp.route('/country/', methods=['GET'])
def aggregate_country_passangers():
    results = get_agg_country()
    return  jsonify({
        "success": True,
        "aggregate_country_passangers": all_aggregate_schema.dump(results)
    }), 200

@aggregate_bp.route('/airport/', methods=['GET'])
def aggregate_type_buildings():
    results = get_agg_airport()
    return  jsonify({
        "success": True,
        "aggregate_airport_passangers": all_aggregate_schema.dump(results)
    }), 200

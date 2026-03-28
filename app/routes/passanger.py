from flask import Blueprint, jsonify, request
from app.models.models import Passanger
from app.extensions import db
from app.schemas.schemas import passanger_schema, passangers_schema
from marshmallow import ValidationError

passanger_bp = Blueprint("passangers", __name__)


@passanger_bp.route('/', methods=['GET'])
def get_passangers():

    passangers = Passanger.query.all()
    return jsonify({
        "success": True,
        "passangers": passangers_schema.dump(passangers)
    }), 200


@passanger_bp.route('/<string:id>', methods=['GET'])
def get_passanger(id):

    passanger = Passanger.query.get(id)
    if not passanger:
        return jsonify({
            "success": False,
            "error": "Building not found"
        }), 404

    return jsonify({
        "success": True,
        "passanger": passanger_schema.dump(passanger)
    }), 200


@passanger_bp.route("/", methods=["POST"])
def create_passanger():
    try:
        data = request.get_json()
        passanger = passanger_schema.load(data, session=db.session)

        db.session.add(passanger)
        db.session.commit()
        return jsonify({
            "success": True,
            "passanger": passanger_schema.dump(passanger)
        }), 201

    except ValidationError as err:
        db.session.rollback()
        return jsonify({
            "success": False,
            "errors": err.messages
        }), 400

    except Exception as e:
        db.session.rollback()
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@passanger_bp.route("/<string:id>", methods=["PUT"])
def update_passanger(id):
    try:
        passanger = Passanger.query.get_or_404(id)
        validated_data = request.get_json()

        passanger.first_name = validated_data["first_name"]
        passanger.second_name = validated_data["second_name"]
        passanger.gender = validated_data["gender"]
        passanger.age = validated_data["age"]
        passanger.nationality = validated_data["nationality"]
        passanger.airport_id = validated_data["airport_id"]

        db.session.commit()
        return jsonify({
            "success": True,
            "passanger": passanger_schema.dump(passanger)
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500
    

@passanger_bp.route("/<string:id>", methods=["DELETE"])
def delete_passanger(id):
    try:
        passanger = Passanger.query.get_or_404(id)

        db.session.delete(passanger)
        db.session.commit()
        return jsonify({
            "success": True,
            "passanger": passanger_schema.dump(passanger)
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500
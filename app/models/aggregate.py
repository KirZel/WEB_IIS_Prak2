from app.models.models import Continent, Country, Airport, Passanger
from app.extensions import db
from sqlalchemy import func

def get_all_passangers():
    query = (
        db.session.query(
            Passanger.id,
            Passanger.first_name,
            Passanger.second_name,
            Passanger.age,
            Passanger.gender,
            Airport.name.label('airport'),
            Country.name.label('country'),
            Continent.name.label('continent'),
        )
        .select_from(Passanger)
        .join(Airport)
        .join(Country).
        join(Continent)
    )
    results = query.all()
    keys = query.statement.columns.keys()

    formatted_results = [
        {field_name: value for field_name, value in zip(keys, result)}
        for result in results
    ]
    return formatted_results


def get_agg_continent():
    result = ( db.session.query(
        Continent.id,
        Continent.name.label('name'),
        func.round(func.avg(Passanger.age), 1).label('avg_age'),
        func.min(Passanger.age).label('min_age'),
        func.max(Passanger.age).label('max_age')
    ).select_from(Passanger)
    .join(Airport)
    .join(Country)
    .join(Continent)
    ).group_by(
    Continent.name)
    return result

def get_agg_country():
    result = ( db.session.query(
        Country.id,
        Country.name.label('name'),
        func.round(func.avg(Passanger.age), 1).label('avg_age'),
        func.min(Passanger.age).label('min_age'),
        func.max(Passanger.age).label('max_age')
    ).select_from(Passanger)
    .join(Airport)
    .join(Country)
    ).group_by(
    Country.name)
    return result

def get_agg_airport():
    result = ( db.session.query(
        Airport.id,
        Airport.name.label('name'),
        func.round(func.avg(Passanger.age), 1).label('avg_age'),
        func.min(Passanger.age).label('min_age'),
        func.max(Passanger.age).label('max_age')
    ).select_from(Passanger)
    .join(Airport)
    .join(Country)
    ).group_by(
    Airport.name)
    return result
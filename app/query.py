from .models.models import Continent, Country, Airport, Passanger
from .extensions import db
from sqlalchemy import func

def query1(filter):
    result = (
        db.session.query(
            Passanger.id,
            Passanger.first_name.label('Фамилия'),
            Passanger.second_name.label('Имя'),
            Passanger.age.label('Возраст'),
            Passanger.gender.label('Пол'),
            Airport.name.label('Аэропорт'),
            Country.name.label('Страна'),
            Continent.name.label('Континент'),
        )
        .select_from(Passanger)
        .join(Airport)
        .join(Country).
        join(Continent).
        filter(Continent.name == filter)
        ).order_by(
            Passanger.age.asc(),
        )
    return result

def query2():
    result = (
        db.session.query(
            Passanger.id,
            (Passanger.first_name + ' ' + Passanger.second_name).label('Полное имя'),
            Passanger.age.label('Возраст'),
            Passanger.gender.label('Пол'),
            Airport.name.label('Аэропорт'),
            Country.name.label('Страна'),
            Continent.name.label('Континент'),
        )
        .select_from(Passanger)
        .join(Airport)
        .join(Country)
        .join(Continent)
        )
    return result
    
def query3():
    result = ( db.session.query(
        Continent.id,
        Continent.name.label('Континент'),
        func.count(Passanger.id).label('Всего пассажиров'),
        func.round(func.avg(Passanger.age), 1).label('Средний возраст'),
        func.min(Passanger.age).label('Мнимальный возраст'),
        func.max(Passanger.age).label('Максимальынй возраст')
    ).select_from(Passanger)
    .join(Airport)
    .join(Country)
    .join(Continent)
    ).group_by(
    Continent.name)
    return result

def query4(filter_gender,filter_amount):
    result = (
        db.session.query(
            Continent.name.label('Континент'),
            func.count(Passanger.id).label('Всего пассажиров'),
            func.round(func.avg(Passanger.age), 1).label('Средний возраст'),
        ).select_from(Passanger)
        .join(Airport)
        .join(Country)
        .join(Continent)
        ).filter(Passanger.gender == filter_gender
        ).group_by(Continent.name
        ).having(
            func.count(Passanger.id) > filter_amount
        )
    return result

def query5():

    subquery = db.session.query(
        func.avg(Passanger.age).label('Средний возраст')
    ).scalar_subquery()

    result = (
        db.session.query(
            Passanger.id,
            Passanger.first_name.label('Фамилия'),
            Passanger.second_name.label('Имя'),
            Passanger.age.label('Возраст'),
        ).filter(
            Passanger.age > subquery
        ).order_by(
            Passanger.age
        )
        )
    return result
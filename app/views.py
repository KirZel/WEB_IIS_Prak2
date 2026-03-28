from flask import Blueprint, render_template
from .models.models import Continent, Country, Airport, Passanger
from .extensions import db
from sqlalchemy import func
from .query import query1, query2, query3, query4, query5

main = Blueprint('main', __name__)
@main.route('/')
def index():
    continent = (
        db.session.query(
            Continent.id,
            Continent.name.label("Континент"),
        )
    )
    сountry = (
        db.session.query(
            Country.id,
            Country.name.label("Страна"),
            Continent.name.label("Континент"),
        )
        .join(Continent)
    )
    airport = (
        db.session.query(
            Airport.id,
            Airport.name.label("Аэропорт"),
            Country.name.label("Страна"),
        )
        .join(Country)
    )
    passanger = (
        db.session.query(
            Passanger.id,
            Passanger.first_name.label("Фамилия"),
            Passanger.second_name.label("Имя"),
            Passanger.gender.label("Пол"),
            Passanger.age.label("Возраст"),
            Passanger.nationality.label("Нацианальность"),
            Airport.name.label("Аэропорт"),
        )
        .join(Airport)
    )

    zapr1 = query1('Europe')
    zapr2 = query2()
    zapr3 = query3()
    zapr4 = query4('Male', 6000)
    zapr5 = query5()

    return render_template(
        'index.html',
        continent_head=continent.statement.columns.keys(), # названия столбцов
        continent_body=continent.all(), # содержимое таблицы
        country_head=сountry.statement.columns.keys(),
        country_body=сountry.all(),
        airport_head=airport.statement.columns.keys(),
        airport_body=airport.all(),
        passanger_head=passanger.statement.columns.keys(),
        passanger_body=passanger.all(),
        zapr1_head=zapr1.statement.columns.keys(),
        zapr1_body=zapr1.all(),
        zapr2_head=zapr2.statement.columns.keys(),
        zapr2_body=zapr2.all(),
        zapr3_head=zapr3.statement.columns.keys(),
        zapr3_body=zapr3.all(),
        zapr4_head=zapr4.statement.columns.keys(),
        zapr4_body=zapr4.all(),
        zapr5_head=zapr5.statement.columns.keys(),
        zapr5_body=zapr5.all(),
    )
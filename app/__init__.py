from flask import Flask
from .config import DevelopmentConfig
from .upload_db import continents_upload, country_upload, airports_upload, passanger_upload

# Импортируем маршруты
from app.views import main
from .extensions import db
from .models.models import Continent, Country, Airport, Passanger

from .query import query1

from .routes import title, passanger, aggregate


def create_app():
    app = Flask(__name__)
    app.json.ensure_ascii = False
    app.config.from_object(DevelopmentConfig)

    # Инициализация расширений
    db.init_app(app)
    app.app_context().push()

    #create()
    #query1()

    # создание базы данных на основе указанных в импорте моделей
    # если модели не импортированы создается пустая база данных
    with app.app_context():
        db.create_all()

    #continents_upload()
    #country_upload()
    #airports_upload() 
    #passanger_upload()

    # Регистрация Blueprint-ов
    app.register_blueprint(title.bp_title, url_prefix="/api/v1/title")
    app.register_blueprint(passanger.passanger_bp, url_prefix="/api/v1/passangers")
    app.register_blueprint(aggregate.aggregate_bp, url_prefix="/api/v1/aggregate")

    return app


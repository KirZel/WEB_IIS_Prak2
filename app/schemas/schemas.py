from app.models.models import Continent, Country, Airport, Passanger
from app.extensions import ma, db

class ContinentSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Continent

continent_schema = ContinentSchema()
continents_schema = ContinentSchema(many=True)

class CountrySchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Country
        
    continent_id = ma.auto_field()
    continent = ma.Nested(ContinentSchema())

country_schema = CountrySchema()
countrys_schema = CountrySchema(many=True)

class AirportSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Airport

    country_id = ma.auto_field()
    country = ma.Nested(CountrySchema())

airport_schema = AirportSchema()
airports_schema = AirportSchema(many=True)


class PassangerSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Passanger
        load_instance = True
        sqla_session = db.session
    
    airport_id = ma.auto_field()
    airport = ma.Nested(AirportSchema())

passanger_schema = PassangerSchema()
passangers_schema = PassangerSchema(many=True)




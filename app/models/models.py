from ..extensions import db 

class Continent(db.Model):
    __tablename__ = 'continent'
    id = db.Column(db.String(3), primary_key=True)
    name = db.Column('Континент', db.String(100), nullable=False)
    countries = db.relationship("Country", cascade='all, delete')
    
    def __init__(self, id, name):
        self.id = id
        self.name = name

class Country(db.Model):
    __tablename__ = 'country'
    id = db.Column(db.String(2), primary_key=True)
    name = db.Column('Страна', db.String(100), nullable=False)
    continent_id = db.Column(db.String(3), db.ForeignKey('continent.id'))
    continent = db.relationship("Continent", back_populates="countries")
    airports = db.relationship("Airport", cascade='all, delete')
    
    def __init__(self, id, name, continent_id):
        self.id = id
        self.name = name
        self.continent_id = continent_id

class Airport(db.Model):
    __tablename__ = 'airport'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column('Аэропорт', db.String(100), nullable=False)
    country_id = db.Column(db.String(2), db.ForeignKey('country.id'))
    country = db.relationship("Country", back_populates="airports")
    passangers = db.relationship("Passanger", cascade='all, delete')
    
    def __init__(self, id, name, country_id):
        self.id = id
        self.name = name
        self.country_id = country_id

class Passanger(db.Model):
    __tablename__ = 'passanger'
    id = db.Column(db.String(6), primary_key=True)
    first_name = db.Column('Фамилия', db.String(100))
    second_name = db.Column('Имя', db.String(100))
    gender = db.Column('Пол', db.String(10))
    age = db.Column('Возраст', db.Integer)
    nationality = db.Column('Нацианальность', db.String(100))
    airport_id = db.Column(db.Integer, db.ForeignKey('airport.id'))
    airport = db.relationship("Airport", back_populates="passangers")
    
    def __init__(self, id, first_name, second_name, gender, age, nationality, airport_id):
        self.id = id
        self.first_name = first_name
        self.second_name = second_name
        self.gender = gender
        self.age = age
        self.nationality = nationality
        self.airport_id = airport_id

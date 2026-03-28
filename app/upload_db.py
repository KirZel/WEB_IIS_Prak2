from .models.models import Continent, Country, Airport, Passanger
from .extensions import db
import csv

def country_upload(): 
    with open("app/data/Country.csv") as f:
        reader = csv.reader(f)
        next(reader)
        for item in reader:
            new_entry = Country(item[0],item[1],item[2])
            db.session.add(new_entry)
        db.session.commit()

def passanger_upload(): 
    with open("app/data/Passangers.csv") as f:
        reader = csv.reader(f)
        next(reader)
        for item in reader:
            new_entry = Passanger(item[0],item[1],item[2],item[3],item[4],item[5],item[6])
            db.session.add(new_entry)
        db.session.commit()

def airports_upload(): 
    with open("app/data/Airports.csv", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        next(reader)
        for item in reader:
            new_entry = Airport(item[0],item[1],item[2])
            db.session.add(new_entry)
        db.session.commit()

def continents_upload(): 
    with open("app/data/Continents.csv") as f:
        reader = csv.reader(f)
        next(reader)
        for item in reader:
            new_entry = Continent(item[0],item[1])
            db.session.add(new_entry)
        db.session.commit()
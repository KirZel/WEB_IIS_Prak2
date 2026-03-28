from .extensions import db

# def create():
#     item = TypeBuilding('Небоскрёб')
#     db.session.add(item)
    
#     db.session.commit()

# def read():
#    query = TypeBuilding.query.all()
#    print(query)


# def update():
#     (TypeBuilding.query.filter(TypeBuilding.name == 'Мост')
#              .update({TypeBuilding.name: "Мосты"})
#     )             
#     db.session.commit()

#     query = TypeBuilding.query.all()
#     print(query)


# def delete():
#     TypeBuilding.query.filter(TypeBuilding.id == 9).delete()
     
#     db.session.commit()

#     query = TypeBuilding.query.all()
#     print(query)
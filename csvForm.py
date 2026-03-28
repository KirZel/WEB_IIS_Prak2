import pandas as pd

# 1. Загрузка данных
df = pd.read_csv('app/data/dataset.csv')

# Допустим, структура: ID_Заказа, Товар, Цена, ID_Клиента, Имя_Клиента, Город
# Проблема: Имя_Клиента зависит от ID_Клиента, а не от ID_Заказа.

# 2. Создаем справочник клиентов (устраняем зависимость от ID_Заказа)


df['Airport_id'] = df['Airport Name'].astype('category').cat.codes

airports = df[['Airport_id', 'Airport Name', 'Airport Country Code']].drop_duplicates(subset=['Airport_id'])

passanger = df[['Passenger ID','First Name','Last Name','Gender','Age','Nationality','Airport_id']]

country = df[['Airport Country Code', 'Country Name', 'Airport Continent']].drop_duplicates(subset=['Airport Country Code'])

continents = df[['Airport Continent', 'Continents']].drop_duplicates()

print(airports)
print(passanger)
print(country)
print(continents)

airports.to_csv('Airports.csv', index=False, encoding='utf-8-sig')
passanger.to_csv('Passangers.csv', index=False, encoding='utf-8-sig')
country.to_csv('Country.csv', index=False, encoding='utf-8-sig')
continents.to_csv('Continents.csv', index=False, encoding='utf-8-sig')

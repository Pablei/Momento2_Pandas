import pandas as pd
import random
from faker import Faker
from datetime import datetime

fake = Faker('es_CO')  # Para datos localizados en Colombia

# Lista de licores con precios aproximados (COP)
productos = {
    'Cerveza': 4000,
    'Ron': 45000,
    'Tequila': 85000,
    'Whisky': 90000,
    'Vodka': 70000,
    'Ginebra': 65000,
    'Aguardiente': 25000,
    'Champagne': 120000,
    'Vino tinto': 60000,
    'Vino blanco': 55000
}

estados = ['cerrado', 'pendiente', 'cancelado']

# Crear 10 vendedores aleatorios
vendedores = [fake.name() for _ in range(10)]

data = []

start_date = datetime(datetime.now().year, 7, 1)
end_date = datetime.now()

for _ in range(1000):
    cliente = fake.name()
    producto = random.choice(list(productos.keys()))
    precio = productos[producto]
    ciudad = fake.city()
    vendedor = random.choice(vendedores)
    fecha = fake.date_between_dates(date_start=start_date, date_end=end_date)
    estado = random.choice(estados)
    cantidad = random.randint(2, 19)  # Cantidad entre 2 y 19
    valor_venta = precio * cantidad
    comision = valor_venta * 0.05

    data.append({
        'Cliente': cliente,
        'Producto': producto,
        'Precio': precio,
        'Ciudad': ciudad,
        'Vendedor': vendedor,
        'Fecha': fecha.strftime('%Y-%m-%d'),
        'Estado': estado,
        'Cantidad': cantidad,
        'Valor de venta': valor_venta,
        'Comision': round(comision, 2)
    })

df = pd.DataFrame(data)
df.to_csv('ventas_licores.csv', index=False)

print("Archivo 'ventas_licores.csv' generado con éxito.")

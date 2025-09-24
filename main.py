
import pandas as pd

df = pd.read_csv('ventas_licores.csv')

print("CANTIDAD DE VENTAS \n",df['Cantidad'].count())
print("Valor total de ventas:\n",f"{df['Valor de venta'].sum():.0f}")

print("PROMEDIO DE COMISION PARA VENTAS CERRADAS")
# Filtrar ventas cerradas
ventas_cerradas = df[df['Estado'] == 'cerrado']

# Calcular promedio de comisión
promedio_comision = ventas_cerradas['Comision'].mean()

print(f"El promedio de comisión pagada por venta cerrada es: {promedio_comision:.2f}")

#CIUDAD CON MAS PROMEDIO DE VENTAS CERRADAS

# Contar ventas por ciudad
ventas_por_ciudad = ventas_cerradas['Ciudad'].value_counts()

# Ciudad con más ventas cerradas
ciudad_mayor_ventas = ventas_por_ciudad.idxmax()
cantidad_ventas = ventas_por_ciudad.max()

print(f"La ciudad con mayor número de ventas cerradas es {ciudad_mayor_ventas} con {cantidad_ventas} ventas.")

#VALOR TOTAL DE VENTAS POR CIUDAD
# Agrupar por ciudad y sumar el valor de venta
ventas_totales_ciudad = df.groupby('Ciudad')['Valor de venta'].sum()

print(ventas_totales_ciudad)



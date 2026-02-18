import pandas as pd

bolsahjsdgf = pd.read_csv("/workspaces/taller-pandas-miercoles/data/adausd-2025-03-19-2025-03-20-m1.csv")

bolsa.rename(columns={
    'timestamp': 'Fecha',
    'open': 'Apertura',
    'high': 'Maximo',
    'low': 'Minimo',
    'close': 'Cierre'
}, inplace=True)

bolsa['Rango_Diario'] = bolsa['Maximo'] - bolsa['Minimo']
bolsa.to_csv("guardar2.csv")
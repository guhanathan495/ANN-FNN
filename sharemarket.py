import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression


#data collection

data={
    'Date':['24-02-2026','23-02-2026','20-02-2026','19-02-2026'],
    'open':[25512.60,26641.80,25406.55,25873.35],
    'high':[25652.60,25641.80,25663.55,25885.30],
    'low':[25507.90,25327.60,25379.75,25388.75],
    'close':[25644.95,25424.65,25571.25,25454.35],
    'adj_close':[23344.76,24155.65,25664.32,28997.32],
    'volume':[439100,313700,296600,298200]
}
df=pd.DataFrame(data)

df['Date']=pd.to_datetime(df['Date'])

#model craetion
X=df[['open']]
y=df['close']

model=LinearRegression()
model.fit(X,y)

next_day_open=[[25800]]
predicted_price=model.predict(next_day_open)

print(f"predicted_price{predicted_price[0]}")
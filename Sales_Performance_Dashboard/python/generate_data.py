"""Generate 1,500 reproducible synthetic retail transactions with controlled data issues."""
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"data/raw/sales_raw.csv"
def generate(n=1500,seed=42):
    rng=np.random.default_rng(seed)
    products=[("P001","Laptop","Electronics",55000),("P002","Smartphone","Electronics",22000),("P003","Wireless Mouse","Electronics",799),("P004","USB Keyboard","Electronics",999),("P005","Office Chair","Furniture",6500),("P006","Study Table","Furniture",8500),("P007","Notebook Pack","Stationery",180),("P008","Pen Set","Stationery",120),("P009","Water Bottle","Accessories",399),("P010","Backpack","Accessories",1299),("P011","Mixer Grinder","Home Appliances",3200),("P012","Air Fryer","Home Appliances",6500)]
    customers=[(f"C{i:04d}",f"Customer {i:03d}") for i in range(1,251)]
    rows=[]
    for i in range(n):
        p=products[int(rng.integers(len(products)))]; c=customers[int(rng.integers(len(customers)))]
        dt=pd.Timestamp("2025-01-01")+pd.Timedelta(days=int(rng.integers(365)))
        rows.append([f"O{i+1:05d}",dt.strftime("%Y-%m-%d"),c[0],c[1],p[0],p[1],p[2],rng.choice(["North","South","East","West","Central"]),int(rng.integers(1,5)),p[3],float(rng.choice([0,.05,.10,.15,.20],p=[.25,.25,.25,.18,.07])),rng.choice(["UPI","Credit Card","Debit Card","Cash","Net Banking"])])
    cols=["OrderID","OrderDate","CustomerID","CustomerName","ProductID","ProductName","Category","Region","Quantity","UnitPrice","Discount","PaymentMethod"]
    df=pd.DataFrame(rows,columns=cols); df=pd.concat([df,df.iloc[:8]],ignore_index=True)
    for i in [20,145,390,710,1001]: df.loc[i,"CustomerName"]=None
    for i in [50,260,850]: df.loc[i,"OrderDate"]="not-a-date"
    for i in [70,500]: df.loc[i,"Quantity"]=-2
    for i in [80,600]: df.loc[i,"UnitPrice"]=-100
    for i in [90,620]: df.loc[i,"Discount"]=1.5
    for i in [110,700]: df.loc[i,"Category"]=" electronics "
    for i in [120,710]: df.loc[i,"Region"]="north "
    OUT.parent.mkdir(parents=True,exist_ok=True); df.to_csv(OUT,index=False)
    print(f"Generated {len(df)} rows at {OUT}")
if __name__=="__main__": generate()

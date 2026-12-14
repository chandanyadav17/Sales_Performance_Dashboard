from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]; DATA=ROOT/"data/processed/sales_clean.csv"; OUT=ROOT/"visualizations"; REP=ROOT/"reports"
def run(df):
 df["OrderDate"]=pd.to_datetime(df.OrderDate); OUT.mkdir(exist_ok=True); REP.mkdir(exist_ok=True)
 monthly=df.groupby(df.OrderDate.dt.to_period("M")).NetSales.sum()
 category=df.groupby("Category").NetSales.sum().sort_values(ascending=False)
 region=df.groupby("Region").NetSales.sum().sort_values(ascending=False)
 product=df.groupby("ProductName").NetSales.sum().sort_values(ascending=False)
 kpis={"Net Sales":df.NetSales.sum(),"Gross Sales":df.GrossSales.sum(),"Discount Amount":df.DiscountAmount.sum(),"Orders":df.OrderID.nunique(),"Units Sold":df.Quantity.sum(),"Average Order Value":df.groupby("OrderID").NetSales.sum().mean()}
 charts=[(monthly.index.astype(str),monthly.values,"Monthly Net Sales","Month","INR","monthly_sales.png"),(category.index,category.values,"Sales by Category","Category","INR","category_sales.png"),(region.index,region.values,"Sales by Region","Region","INR","regional_sales.png"),(product.head(10).index,product.head(10).values,"Top 10 Products","Product","INR","top_products.png")]
 for x,y,title,xl,yl,name in charts:
  fig,ax=plt.subplots(figsize=(10,5)); ax.bar(x,y); ax.set(title=title,xlabel=xl,ylabel=yl); ax.tick_params(axis="x",rotation=30); fig.tight_layout(); fig.savefig(OUT/name,dpi=150); plt.close(fig)
 pd.DataFrame([kpis]).to_csv(REP/"KPI_SUMMARY.csv",index=False)
 lines=["# Exploratory Data Analysis","","> Calculated from the synthetic cleaned dataset.","","## KPIs"]+[f"- **{k}:** {v:,.2f}" for k,v in kpis.items()]
 lines += ["","## Findings",f"- Leading category: **{category.index[0]}** (₹{category.iloc[0]:,.2f}).",f"- Leading region: **{region.index[0]}** (₹{region.iloc[0]:,.2f}).",f"- Leading product: **{product.index[0]}** (₹{product.iloc[0]:,.2f}).",f"- Best month: **{monthly.idxmax()}** (₹{monthly.max():,.2f}).",""]
 (REP/"EDA_REPORT.md").write_text("\\n".join(lines),encoding="utf-8")
 for name,series in [("CATEGORY_SUMMARY",category),("REGION_SUMMARY",region),("PRODUCT_SUMMARY",product)]: series.rename_axis("Name").reset_index(name="NetSales").to_csv(REP/f"{name}.csv",index=False)
 return kpis
if __name__=="__main__":
 if not DATA.exists(): raise SystemExit("Run clean_data.py first")
 print(run(pd.read_csv(DATA)))

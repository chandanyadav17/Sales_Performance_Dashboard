from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]; FILE=ROOT/"data/processed/sales_clean.csv"
def validate(df):
 return {"No duplicates":not df.duplicated().any(),"No missing cells":not df.isna().any().any(),"Valid dates":pd.to_datetime(df.OrderDate,errors="coerce").notna().all(),"Positive quantities":(df.Quantity>0).all(),"Positive prices":(df.UnitPrice>0).all(),"Valid discounts":df.Discount.between(0,1).all(),"Sales reconcile":(df.GrossSales-df.DiscountAmount-df.NetSales).abs().max()<.01}
if __name__=="__main__":
 if not FILE.exists(): raise SystemExit("Run clean_data.py first")
 df=pd.read_csv(FILE); results=validate(df)
 for k,v in results.items(): print(("PASS" if v else "FAIL")+": "+k)
 if not all(results.values()): raise SystemExit(1)
 print(f"All checks passed for {len(df)} rows.")

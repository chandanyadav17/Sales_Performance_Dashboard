from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/"data/raw/sales_raw.csv"; OUT=ROOT/"data/processed"; REPORT=ROOT/"reports"
def clean_data(df):
    raw_count=len(df); missing_before=int(df.isna().sum().sum())
    df=df.drop_duplicates().copy(); duplicates=raw_count-len(df)
    for c in ["OrderID","CustomerID","CustomerName","ProductID","ProductName","Category","Region","PaymentMethod"]:
        df[c]=df[c].astype("string").str.strip()
    for c in ["Category","Region","PaymentMethod"]: df[c]=df[c].str.title()
    df["OrderDate"]=pd.to_datetime(df["OrderDate"],errors="coerce")
    for c in ["Quantity","UnitPrice","Discount"]: df[c]=pd.to_numeric(df[c],errors="coerce")
    bad=df["OrderDate"].isna()|df["Quantity"].isna()|df["UnitPrice"].isna()|(df["Quantity"]<=0)|(df["UnitPrice"]<=0)|df["Discount"].isna()|(df["Discount"]<0)|(df["Discount"]>1)
    invalid=int(bad.sum()); df=df.loc[~bad].copy()
    df["CustomerName"]=df["CustomerName"].fillna("Unknown Customer")
    df["GrossSales"]=df["Quantity"]*df["UnitPrice"]
    df["DiscountAmount"]=df["GrossSales"]*df["Discount"]
    df["NetSales"]=df["GrossSales"]-df["DiscountAmount"]
    df["Year"]=df["OrderDate"].dt.year; df["Month"]=df["OrderDate"].dt.month
    df["MonthName"]=df["OrderDate"].dt.strftime("%B"); df["Quarter"]="Q"+df["OrderDate"].dt.quarter.astype(str)
    df["OrderDate"]=df["OrderDate"].dt.strftime("%Y-%m-%d")
    df=df.sort_values(["OrderDate","OrderID"]).reset_index(drop=True)
    report=pd.DataFrame([["Raw rows",raw_count],["Duplicate rows removed",duplicates],["Invalid rows removed",invalid],["Clean rows",len(df)],["Missing cells before cleaning",missing_before],["Missing cells after cleaning",int(df.isna().sum().sum())]],columns=["Metric","Value"])
    return df,report
if __name__=="__main__":
    OUT.mkdir(parents=True,exist_ok=True); REPORT.mkdir(exist_ok=True)
    cleaned,report=clean_data(pd.read_csv(RAW))
    cleaned.to_csv(OUT/"sales_clean.csv",index=False); report.to_csv(OUT/"data_quality_report.csv",index=False)
    (REPORT/"DATA_QUALITY_REPORT.md").write_text("# Data Quality Report\\n\\n"+report.to_markdown(index=False),encoding="utf-8")
    print(report.to_string(index=False))

import pandas as pd, sqlite3, pathlib
db = "outputs/clinical.db"
pathlib.Path("outputs").mkdir(parents=True, exist_ok=True)
con = sqlite3.connect(db)
dm = pd.read_csv("data/dm.csv")
dm.to_sql("raw_dm", con, if_exists="replace", index=False)
con.execute("create table if not exists sdtm_dm as select studyid, usubjid, age, sex, country from (select 'DEMO123' as studyid, USUBJID, AGE, SEX, COUNTRY from raw_dm)")
con.commit(); con.close()
print("✅ Loaded raw_dm and created sdtm_dm in outputs/clinical.db")

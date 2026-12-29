"""Confronta la stima attuale (Random Forest valutata anche sui dati di addestramento) con quella fuori campione (OOF).
Uso, dalla radice del repo: python upgrade/verifica_stima.py . Opel_Corsa"""
import sys, pandas as pd, numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split, GroupKFold, cross_val_predict
root, n = sys.argv[1:]
d = pd.read_csv(f"{root}/data/processed/{n}/data_dummy_{n}.csv")
X = d.drop(columns=["Prezzo","Distanza","Venditore"]).astype(float); y = d["Prezzo"]
rf = lambda: RandomForestRegressor(random_state=42, n_jobs=2)
tr, te = train_test_split(d.index, test_size=.2, random_state=42)
cur = rf().fit(X.loc[tr], y[tr]).predict(X)          # come fa oggi il programma
g = X.groupby(list(X.columns)).ngroup()              # auto identiche nello stesso fold
oof = cross_val_predict(rf(), X, y, groups=g, cv=GroupKFold(5))
rm = lambda a,b: round(float(np.sqrt(np.mean((a-b)**2))))
med = lambda a,b: round(float(np.median(np.abs(a-b))))
a, b = (cur-y)>100, (oof-y)>100
print(f"{n}: righe={len(d)} auto_ripetute={int(X.duplicated().sum())} RMSE train={rm(cur[tr],y[tr])} test={rm(cur[te],y[te])} OOF={rm(oof,y)} | errore mediano attuale={med(cur,y)} OOF={med(oof,y)} | convenienti ora={a.sum()} OOF={b.sum()} verdetto_diverso={(a!=b).mean():.0%} | risparmio mediano ora={round((cur-y)[a].median())} OOF={round((oof-y)[b].median())}")

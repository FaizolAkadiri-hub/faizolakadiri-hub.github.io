"""Reproduce portfolio aggregates from the original private source files.
Run: python code/analyze.py --sav /path/Untitled3.sav
Numeric, little-endian byte-compressed SAV reader is intentionally restricted to this file format.
"""
import argparse,struct,json, pathlib,hashlib
import numpy as np,pandas as pd
from scipy.stats import chi2_contingency
ROOT=pathlib.Path(__file__).resolve().parents[1]
def read_sav(path):
 b=pathlib.Path(path).read_bytes(); assert b[:4]==b'$FL2'
 layout,nvar,comp,weight,n,bias=struct.unpack_from('<5id',b,64); assert (layout,comp,weight)==(2,1,0)
 p=176; names=[]; long={}
 while True:
  t=struct.unpack_from('<i',b,p)[0];p+=4
  if t==2:
   typ,lab,miss,pf,wf,name=struct.unpack_from('<5i8s',b,p);p+=28;assert typ==0 and miss==0
   names.append(name.decode().strip())
   if lab:
    z=struct.unpack_from('<i',b,p)[0];p+=4+(z+3)//4*4
  elif t==3:
   z=struct.unpack_from('<i',b,p)[0];p+=4
   for _ in range(z):p+=8+((1+b[p+8]+7)//8)*8
  elif t==4:
   z=struct.unpack_from('<i',b,p)[0];p+=4+4*z
  elif t==6:
   z=struct.unpack_from('<i',b,p)[0];p+=4+80*z
  elif t==7:
   s,sz,z=struct.unpack_from('<3i',b,p);p+=12
   if s==13:long=dict(x.split('=',1) for x in b[p:p+sz*z].decode().split('\t') if '=' in x)
   p+=sz*z
  elif t==999:p+=4;break
  else:raise ValueError(t)
 vals=[]
 while len(vals)<n*nvar:
  codes=b[p:p+8];p+=8
  for c in codes:
   if c==0:continue
   if c==252:break
   if c==253: vals.append(struct.unpack_from('<d',b,p)[0]);p+=8
   elif c==255:vals.append(np.nan)
   elif c==254:raise ValueError('unexpected string')
   else:vals.append(c-bias)
  if 252 in codes:break
 assert len(vals)==n*nvar and len(names)==nvar
 return pd.DataFrame(np.array(vals).reshape(n,nvar),columns=[long.get(x,x) for x in names])
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--sav',required=True);a=ap.parse_args()
 df=read_sav(a.sav); ref=pd.read_csv(ROOT/'data/thesis_reference.csv'); assert df.shape==(422,40)
 items=df.iloc[:,5:33]; assert items.isin([1,2,3,4]).all().all()
 out=ref.copy(); out['variable']=items.columns
 for i,c in enumerate(['strongly_agree','agree','disagree','strongly_disagree']):out[c]=[(items[k]==4-i).sum() for k in items]
 countcols=['strongly_agree','agree','disagree','strongly_disagree']; out['matches_thesis']=(out[countcols]==ref[countcols]).all(axis=1)
 out['agreement_pct']=(100*(out.strongly_agree+out.agree)/len(df)).round(2);out.to_csv(ROOT/'data/items.csv',index=False)
 demo=pd.read_csv(ROOT/'data/demographics_reference.csv'); rows=[]
 for (dim, g),col in zip(demo.groupby('dimension',sort=False),df.columns[:5]):
  for i,(_,r) in enumerate(g.iterrows(),1):rows.append(dict(dimension=dim,category=r.category,code=i,count=int((df[col]==i).sum()),reference_count=int(r['count'])))
 demos=pd.DataFrame(rows); demos.to_csv(ROOT/'data/demographics.csv',index=False)
 groups=[]
 for j,(theme,g) in enumerate(out.groupby('theme',sort=False)):
  q=items.iloc[:,j*4:j*4+4];k=q.shape[1]; alpha=k/(k-1)*(1-q.var(ddof=1).sum()/q.sum(axis=1).var(ddof=1)); target=df.iloc[:,33+j]; total=q.sum(axis=1); mean=q.mean(axis=1)
  groups.append(dict(theme=theme,composite=df.columns[33+j],alpha_raw=round(float(alpha),3),sum_matches=int((target==total).sum()),mean_matches=int((target==mean).sum()),rounded_mean_matches=int((target==mean.round()).sum()),corr_with_sum=round(float(target.corr(total)),3),stored_values=' / '.join(map(lambda x:f'{x:g}',sorted(target.unique())))))
 pd.DataFrame(groups).to_csv(ROOT/'data/reliability_audit.csv',index=False)
 # Exploratory cross-tab: education vs agreement with maternal education programmes (item 12).
 target=items.iloc[:,11]>=3; tab=pd.crosstab(df.iloc[:,2],target).reindex(columns=[False,True],fill_value=0)
 stat,p,dof,expected=chi2_contingency(tab); cramer=float(np.sqrt(stat/(len(df)*min(tab.shape[0]-1,tab.shape[1]-1))))
 cross=[]
 for i,(idx,r) in enumerate(tab.iterrows()):cross.append(dict(category=demo[demo.dimension=='Educational Level'].iloc[i].category,disagree=int(r[False]),agree=int(r[True]),total=int(r.sum()),agreement_pct=round(100*r[True]/r.sum(),2)))
 pd.DataFrame(cross).to_csv(ROOT/'data/education_crosstab.csv',index=False)
 # only aggregate outputs
 metrics=dict(n=len(df),variables=len(df.columns),missing=int(df.isna().sum().sum()),duplicate_profiles=int(df.iloc[:,:33].duplicated().sum()),item_matches=int(out.matches_thesis.sum()),demo_matches=int((demos['count']==demos.reference_count).sum()),demo_categories=len(demos),cross=dict(chi2=round(stat,4),p=round(p,6),dof=dof,min_expected=round(float(expected.min()),3),cramers_v=round(cramer,4)) )
 (ROOT/'data/metrics.json').write_text(json.dumps(metrics,indent=2)); print(json.dumps(metrics,indent=2)); print(pd.DataFrame(groups).to_string(index=False))
if __name__=='__main__':main()

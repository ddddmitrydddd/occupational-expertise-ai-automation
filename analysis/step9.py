import pandas as pd, numpy as np
from pathlib import Path
p=Path(__file__).resolve().parents[1] / 'data' / 'local'; e=pd.read_csv(p/'WORKBank_expert_ratings.csv.txt').drop_duplicates(); w=pd.read_csv(p/'WORKBank_worker_desires.csv'); t=pd.read_csv(p/'1task_data_task_statement_with_metadata.txt'); m=pd.read_csv(p/'WORKBank_worker_metadata.csv');
for name,d,key in [('tasks',t,'Task ID'),('workers',m,'User ID'),('ratings',w,'Task ID'),('experts',e,'Task ID')]: print(name,len(d),d[key].nunique(), 'missing keys',d[key].isna().sum())
for name,left,right,key in [('worker-task',w,t,'Task ID'),('worker-metadata',w,m,'User ID'),('expert-task',e,t,'Task ID')]:
 print(name,'right duplicate keys',right[key].duplicated().sum(),'unmatched',(~left[key].isin(right[key])).sum())
print('worker-task duplicate pairs',w.duplicated(['User ID','Task ID']).sum()); print('expert-task duplicate pairs',e.duplicated(['User ID','Task ID']).sum()); print('singleton workers',sum(w.groupby('User ID').size()==1))
# One-way random effects ICC(1,1), unequal group sizes, independent raters assumed exchangeable.
x=e.groupby(['Task ID','User ID'])['Domain Expertise Requirement'].mean().reset_index(); x=x[x.groupby('Task ID')['User ID'].transform('size')>=2]; g=x.groupby('Task ID')['Domain Expertise Requirement']; n=g.size(); means=g.mean(); N=len(x); k=len(n); grand=x['Domain Expertise Requirement'].mean(); msb=(n*(means-grand)**2).sum()/(k-1); msw=((x['Domain Expertise Requirement']-g.transform('mean'))**2).sum()/(N-k); n0=(N-(n*n).sum()/N)/(k-1); icc=(msb-msw)/(msb+(n0-1)*msw); print('ICC(1,1)',icc,'tasks',k,'ratings',N,'effective raters',n0,'MSB',msb,'MSW',msw); print('approx reliability of mean at effective n',icc*n0/(1+(n0-1)*icc))

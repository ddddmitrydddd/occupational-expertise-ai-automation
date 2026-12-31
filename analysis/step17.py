from pathlib import Path
import pandas as pd,numpy as np,statsmodels.formula.api as smf
p=Path(__file__).resolve().parents[1] / 'data' / 'local'; w=pd.read_csv(p/'WORKBank_worker_desires.csv').rename(columns={'Automation Desire Rating':'desire','User ID':'worker','Core Skill Rating':'core','Enjoyment Rating':'enjoyment','Job Security Rating':'security','Domain Expertise Requirement':'worker_expertise'}); e=pd.read_csv(p/'WORKBank_expert_ratings.csv.txt').drop_duplicates().rename(columns={'Domain Expertise Requirement':'expertise','Automation Capacity Rating':'capacity'}); a=e.groupby(['Task ID','User ID'])[['expertise','capacity']].mean().groupby(level=0).mean(); t=pd.read_csv(p/'1task_data_task_statement_with_metadata.txt')[['Task ID','O*NET-SOC Code']].drop_duplicates(); d=w.merge(a,on='Task ID').merge(t,on='Task ID'); d['major']=d['O*NET-SOC Code'].str[:2]; cols=['desire','expertise','worker_expertise','capacity','enjoyment','core','security']; print('Exploratory occupational major groups; minimum 100 complete observations and 30 workers after filtering');
from statsmodels.stats.multitest import multipletests
q=d[['worker','Task ID','major']+cols].dropna().copy(); q=q[q.groupby(['major','worker']).worker.transform('size')>=2].copy(); counts=q.groupby('major').worker.agg(['size','nunique']); groups=counts[(counts['size']>=100)&(counts['nunique']>=30)].index; q=q[q.major.isin(groups)].copy(); q[cols]-=q.groupby(['major','worker'])[cols].transform('mean'); predictors=cols[1:]; names=[]
for g in groups:
 for v in predictors:
  n=f'{v}_{g}'; q[n]=q[v]*(q.major==g); names.append(n)
m=smf.ols('desire~'+'+'.join(names)+'-1',q).fit(cov_type='cluster',cov_kwds={'groups':np.column_stack([pd.factorize(q.worker)[0],pd.factorize(q['Task ID'])[0]])}); print('N',len(q),'workers',q.worker.nunique());
for v in ['expertise','worker_expertise','enjoyment']:
 ns=[f'{v}_{g}' for g in groups]; print(v,'joint equality p',float(m.f_test(','.join(f'{n}={ns[0]}' for n in ns[1:])).pvalue)); print(pd.DataFrame({'coef':m.params[ns],'p':m.pvalues[ns],'holm':multipletests(m.pvalues[ns],method='holm')[1]}).round(4).to_string())

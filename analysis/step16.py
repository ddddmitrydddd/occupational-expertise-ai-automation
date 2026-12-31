from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parents[1] / "data" / "local")
import pandas as pd
x=pd.read_csv('ATE_occupation_results_decoded.csv');t=pd.read_csv('ATE_tasks_file_decoded.csv');m=pd.read_csv('ATE_onet_matches_decoded.csv'); g=m[m.match_quality.eq('good')].drop_duplicates(['soc_code','task_id']); a=t.assign(covered=t.set_index(['soc_code','task_id']).index.isin(g.set_index(['soc_code','task_id']).index)).groupby('soc_code').agg(tasks=('task_id','size'),eligible=('software_performable','sum'),covered=('covered','sum')); z=x.merge(a,left_on='onet_soc_code',right_index=True,validate='one_to_one'); print('occupations',len(z)); print([(i,j,int((z[i]!=z[j]).sum())) for i,j in [('tasks','n_tasks_onet'),('eligible','n_tasks_software_performable'),('covered','n_matched_tasks')]]); print('missing delta by matched task count',x.loc[x.delta_expertise.isna(),'n_matched_tasks'].value_counts().to_dict())

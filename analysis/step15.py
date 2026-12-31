from pathlib import Path
exec(open(str(Path(__file__).with_name('step14.py'))).read().split('for cols in')[0])
from statsmodels.stats.multitest import multipletests
# Within-worker interaction models, continuous moderators centered at sample means.
for moderator in ['enjoyment','perceived','sfi_percentile_within_occupation']:
 z=a.dropna(subset=['desire','covered',moderator]).copy(); z=z.groupby('worker').filter(lambda x:len(x)>1).copy(); z['mod']=z[moderator]-z[moderator].mean(); z['interaction']=z.covered*z['mod']; cols=['desire','covered','mod','interaction']; z[cols]=z[cols]-z.groupby('worker')[cols].transform('mean'); f=smf.ols('desire~covered+mod+interaction-1',z).fit(cov_type='cluster',cov_kwds={'groups':np.column_stack([pd.factorize(z.worker)[0],pd.factorize(z.task_id)[0]])}); print('interaction',moderator,len(z),f.params.interaction,f.conf_int().loc['interaction'].tolist(),f.pvalues.interaction)
a['major']=a.soc_code.str[:2]; out=[]
for g,z in a.groupby('major'):
 z=z.groupby('worker').filter(lambda x:len(x)>1).copy();
 if len(z)<100 or z.worker.nunique()<30 or z.covered.nunique()<2: continue
 cols=['desire','covered']; z[cols]=z[cols]-z.groupby('worker')[cols].transform('mean'); f=smf.ols('desire~covered-1',z).fit(cov_type='cluster',cov_kwds={'groups':np.column_stack([pd.factorize(z.worker)[0],pd.factorize(z.task_id)[0]])}); out.append([g,len(z),f.params.covered,f.pvalues.covered])
r=pd.DataFrame(out,columns=['group','n','coef','p']); r['holm_p']=multipletests(r.p,method='holm')[1]; print(r.to_string(index=False))

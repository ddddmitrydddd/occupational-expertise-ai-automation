"""Read the analysis fields from the original ATE tables."""
from pathlib import Path
import pandas as pd
p=Path(__file__).resolve().parents[1]/'data'/'local'
for name in ['occupation_results','tasks_file','onet_matches']:
    cols=['task_id','soc_code','match_quality','rank','sfi_score','tool_id'] if name=='onet_matches' else None
    pd.read_parquet(p/f'ATE_{name}.parquet',columns=cols).to_csv(p/f'ATE_{name}_decoded.csv',index=False)


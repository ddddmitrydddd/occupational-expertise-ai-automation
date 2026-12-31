from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
p=Path(__file__).resolve().parents[1]
labels=['Worker-rated expertise','Expert-rated expertise','Enjoyment','ATE coverage (adjusted)']
b=np.array([-.141,.007,-.283,.036]); lo=np.array([-.183,-.042,-.326,-.031]); hi=np.array([-.099,.055,-.240,.103])
fig,ax=plt.subplots(figsize=(8,3.4)); y=np.arange(len(b)); ax.errorbar(b,y,xerr=[b-lo,hi-b],fmt='o',capsize=4); ax.axvline(0,color='gray',linestyle='--'); ax.set_yticks(y,labels); ax.invert_yaxis(); ax.set_xlabel('Conditional association with automation desire (scale points)'); ax.set_title('Project 6 | Estimates and 95% confidence intervals'); fig.tight_layout(); fig.savefig(p/'figures'/'Project6_coefficients.png',dpi=180)


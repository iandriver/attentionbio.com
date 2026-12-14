"""Matched-team descriptive changes; never infers adoption from leaderboard scores.
Inputs: dated validation CSVs. Outputs: interval counts, cohort trends, figures and hashes.
"""
import csv,json,hashlib,argparse,subprocess
from pathlib import Path
import numpy as np
K=['pds','mse','nmae','fid','reach','jac']
A='vcc2026-valA-r4+vcc2026-valB-r4+vcc2026-valC-r4'
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
 root=Path(__file__).resolve().parents[2];ss=[];files=[]
 for f in sorted((root/'findings/data').glob('leaderboard_2026-*.csv')):
  rows=[r for r in csv.DictReader(f.open()) if r.get('anchor_version')==A and r.get('panel_id')=='vcc2026-val-1' and r.get('partition')=='val' and r.get('score_avg') not in ('',None)]
  if not rows:continue
  assert len({r['team_id'] for r in rows})==len(rows)
  ss.append((f.stem[12:],{r['team_id']:r for r in rows}));files.append(f)
 initial=sorted(ss[0][1],key=lambda t:float(ss[0][1][t]['score_avg']),reverse=True)[:100]
 cohort=set(initial).intersection(*(set(r) for _,r in ss));out=[];individual=[];stable=[];series=[]
 for date,rows in ss:
  series.append({'date':date,'n':len(cohort),**{k:float(np.median([float(rows[t]['score_'+k]) for t in cohort])) for k in K}})
 for (date0,r0),(date1,r1) in zip(ss,ss[1:]):
  common=sorted(set(r0)&set(r1));changed=[t for t in common if r0[t]['id']!=r1[t]['id']];same=[t for t in common if r0[t]['id']==r1[t]['id']]
  ds=np.array([[float(r1[t]['score_'+k])-float(r0[t]['score_'+k]) for k in K] for t in changed]).reshape(-1,6)
  for t in same:
   if max(abs(float(r1[t]['score_'+k])-float(r0[t]['score_'+k])) for k in K)>1e-10:stable.append({'team':t,'from':date0,'to':date1,'entry':r1[t]['id']})
  for t,v in zip(changed,ds):individual.append({'from':date0,'to':date1,'team':t,'name':r1[t]['team_name'],'before':r0[t]['id'],'after':r1[t]['id'],**dict(zip(K,v)),'description_before':r0[t].get('description',''),'description_after':r1[t].get('description','')})
  out.append({'from':date0,'to':date1,'common':len(common),'changed':len(changed),'same':len(same),'mse_crossers':sum(float(r0[t]['score_mse'])==0 and float(r1[t]['score_mse'])>0 for t in changed),**{k:float(np.median(ds[:,i])) if len(ds) else None for i,k in enumerate(K)},**{k+'_gt001':int(sum(ds[:,i]>.01)) for i,k in enumerate(K)},'mse_nmae_gt001':int(sum((ds[:,1]>.01)&(ds[:,2]>.01))),'pds_mse_gt001':int(sum((ds[:,0]>.01)&(ds[:,1]>.01)))})
 def table(name,rows):
  with (a.out/name).open('w') as h:w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 table('intervals.csv',out);table('changed_entries.csv',individual);table('cohort.csv',series)
 import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
 from geoatlas.core import vintage
 plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none','figure.facecolor':'#fbfaf7','axes.facecolor':'#fbfaf7'})
 fig,axs=plt.subplots(1,2,figsize=(12,5.4),gridspec_kw={'width_ratios':[1,1.25]})
 from datetime import datetime
 import matplotlib.dates as md
 dates=[datetime.fromisoformat(r['date'][:10]) for r in series]
 for k in K:axs[0].plot(dates,[r[k] for r in series],label=k.upper())
 axs[0].set(title=f'Same {len(cohort)} early-leading teams',ylabel='Median scaled metric');axs[0].legend(ncol=3,fontsize=9,frameon=False);axs[0].xaxis.set_major_formatter(md.DateFormatter('%b %d'));axs[0].xaxis.set_major_locator(md.WeekdayLocator(interval=2))
 vals=np.array([[r[k] or 0 for k in K] for r in out]);v=max(abs(vals.min()),abs(vals.max()));im=axs[1].imshow(vals,aspect='auto',cmap='BrBG',vmin=-v,vmax=v)
 axs[1].set(xticks=range(6),xticklabels=[k.upper() for k in K],yticks=range(len(out)),yticklabels=[r['from'][5:]+' → '+r['to'][5:]+f"  n={r['changed']}" for r in out],title='Median change among updating teams');axs[1].tick_params(axis='y',labelsize=8)
 fig.colorbar(im,ax=axs[1],label='Scaled metric change',shrink=.7);fig.tight_layout()
 for ext in ['png','svg']:
  f=a.out/('field_changes.'+ext);fig.savefig(f,dpi=180,bbox_inches='tight');vintage.stamp(f,inputs=[Path(__file__)]+files,note='Descriptive matched-team transitions; no method-adoption inference')
 result={'cohort_n':len(cohort),'cohort_selection':'top 100 on September 3, restricted to teams present in every included snapshot','cohort_ids':sorted(cohort),'stable_entry_score_changes':stable,'intervals':out,'producer_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),'sources':{str(f.relative_to(root)):hashlib.sha256(f.read_bytes()).hexdigest() for f in files},'limits':['Intervals have unequal durations.','Updating teams are selected, not randomized.','Threshold 0.01 is descriptive, not a significance threshold.','Same recorded anchors do not prove identical scorer code.','No inference of method adoption without dated disclosures.']}
 (a.out/'analysis.json').write_text(json.dumps(result,indent=2));print(json.dumps({'cohort_n':len(cohort),'stable_changes':len(stable),'intervals':out},indent=2))
if __name__=='__main__':main()

"""Create deterministic synthetic source data and reproducible analysis outputs."""
from pathlib import Path
import csv, random
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA, OUT, IMG = ROOT/'data', ROOT/'analysis'/'outputs', ROOT/'docs'/'images'
random.seed(20260727)

def write_csv(name, rows, columns):
    with (DATA/name).open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=columns); writer.writeheader(); writer.writerows(rows)

def build_sources():
    programs = [('Career Pathways', .68), ('Digital Skills', .61), ('Supported Employment', .54), ('Youth Services', .58)]
    participants=[]; enrollments=[]; outcomes=[]
    for i in range(1,1201):
        pid=f'P{i:04d}'; program, base=random.choice(programs); month=random.randint(1,6)
        participants.append({'participant_id':pid,'program_id':program[:2].upper()+str(programs.index((program,base))+1),'intake_date':f'2026-{month:02d}-{random.randint(1,28):02d}','county_region':random.choice(['Central','North','South','West'])})
        enrollments.append({'enrollment_id':f'E{i:04d}','participant_id':pid,'program_name':program,'enrollment_status':'Completed' if random.random()<.72 else 'Active','service_hours':random.randint(8,96)})
        placed=random.random()<base
        outcomes.append({'outcome_id':f'O{i:04d}','participant_id':pid,'completion_flag':int(random.random()<.76),'placed_flag':int(placed),'hourly_wage':round(random.uniform(17.5,29.5),2) if placed else '', 'outcome_date':f'2026-07-{random.randint(1,25):02d}' if placed else ''})
    write_csv('participant_intake.csv',participants,participants[0].keys())
    write_csv('program_enrollment.csv',enrollments,enrollments[0].keys())
    write_csv('employment_outcomes.csv',outcomes,outcomes[0].keys())
    runs=[]
    for i in range(1,61):
        date=f'2026-07-{(i+1)//2:02d}'
        status='Succeeded' if i not in (9,31,52) else 'Failed'
        runs.append({'run_id':f'ADF-{i:03d}','pipeline_name':random.choice(['pl_intake_to_azuresql','pl_outcomes_incremental','pl_powerbi_semantic_refresh']),'run_date':date,'status':status,'duration_minutes':random.randint(7,33),'rows_loaded':random.randint(110,240) if status=='Succeeded' else 0})
    write_csv('adf_pipeline_runs.csv',runs,runs[0].keys())
    checks=[]
    rules=['participant_id_not_null','outcome_date_after_intake','wage_in_expected_range','duplicate_outcome_check','program_mapping_complete']
    for day in range(1,26):
        for rule in rules:
            failures=random.randint(0,4) if not (day in (10,18) and rule in rules[:3]) else random.randint(8,17)
            checks.append({'check_id':f'Q{day:02d}-{rule[:3]}','check_date':f'2026-07-{day:02d}','rule_name':rule,'records_tested':1200,'failed_records':failures,'severity':'High' if failures>7 else 'Medium' if failures else 'Low'})
    write_csv('quality_monitor_results.csv',checks,checks[0].keys())

def analyze():
    p=pd.read_csv(DATA/'participant_intake.csv'); e=pd.read_csv(DATA/'program_enrollment.csv'); o=pd.read_csv(DATA/'employment_outcomes.csv'); r=pd.read_csv(DATA/'adf_pipeline_runs.csv'); q=pd.read_csv(DATA/'quality_monitor_results.csv')
    x=e.merge(o,on='participant_id')
    summary=x.groupby('program_name').agg(participants=('participant_id','count'),completion_rate=('completion_flag','mean'),placement_rate=('placed_flag','mean'),avg_hourly_wage=('hourly_wage','mean')).reset_index()
    summary[['completion_rate','placement_rate']]*=100; summary=summary.round(1); summary.to_csv(OUT/'program_outcome_summary.csv',index=False)
    qa=q.groupby('rule_name').agg(records_tested=('records_tested','sum'),failed_records=('failed_records','sum')).reset_index(); qa['pass_rate']=(1-qa.failed_records/qa.records_tested)*100; qa.round(3).to_csv(OUT/'quality_rule_summary.csv',index=False)
    health=pd.DataFrame([{'pipeline_success_rate':round((r.status=='Succeeded').mean()*100,1),'failed_runs':int((r.status=='Failed').sum()),'quality_pass_rate':round((1-q.failed_records.sum()/q.records_tested.sum())*100,2),'participants':len(p),'placements':int(o.placed_flag.sum()),'overall_placement_rate':round(o.placed_flag.mean()*100,1)}]); health.to_csv(OUT/'leadership_kpi_cards.csv',index=False)
    plt.style.use('seaborn-v0_8-whitegrid'); fig,ax=plt.subplots(figsize=(10,5)); ax.bar(summary.program_name,summary.placement_rate,color=['#0b6e69','#138a8a','#4fa3a5','#8bc4c1']); ax.set_ylim(0,80); ax.set_ylabel('Placement rate (%)'); ax.set_title('Workforce outcome placement rate by program'); ax.tick_params(axis='x',rotation=16); fig.tight_layout(); fig.savefig(IMG/'program-placement-rate.png',dpi=180); plt.close(fig)
    daily=q.groupby('check_date').agg(failed_records=('failed_records','sum'),records_tested=('records_tested','sum')).reset_index(); daily['pass_rate']=(1-daily.failed_records/daily.records_tested)*100
    fig,ax=plt.subplots(figsize=(10,5)); ax.plot(daily.check_date,daily.pass_rate,color='#d46a24',marker='o'); ax.axhline(99.5,color='#0b6e69',linestyle='--',label='99.5% operating target'); ax.set_ylim(98.3,100.05); ax.set_ylabel('Validation pass rate (%)'); ax.set_title('Daily data-quality monitoring — July 2026'); ax.tick_params(axis='x',rotation=45); ax.legend(); fig.tight_layout(); fig.savefig(IMG/'quality-pass-rate-trend.png',dpi=180); plt.close(fig)
    fig,ax=plt.subplots(figsize=(10,5)); vals=health.iloc[0]; cards=['Pipeline success','Quality pass','Placement rate']; nums=[vals.pipeline_success_rate,vals.quality_pass_rate,vals.overall_placement_rate]; colors=['#0b6e69','#138a8a','#d46a24']; ax.bar(cards,nums,color=colors); ax.set_ylim(0,105); ax.set_ylabel('Percent'); ax.set_title('Leader-ready operational health cards'); [ax.text(i,v+2,f'{v:.1f}%',ha='center',fontweight='bold') for i,v in enumerate(nums)]; fig.tight_layout(); fig.savefig(IMG/'leadership-kpi-cards.png',dpi=180); plt.close(fig)

if __name__ == '__main__':
    build_sources(); analyze(); print('Created 5 source-style tables and 3 rendered evidence images.')

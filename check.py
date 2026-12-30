import csv, collections
from datetime import datetime, timedelta
base='/home/hatch/workspace/torodo-task5/torodo-devops-task-5/'
rows=list(csv.DictReader(open(base+'journeys_5min.csv')))
goals={'play':99.9,'search':99.5,'download':99.5}
tot=collections.defaultdict(lambda:[0,0])
for r in rows:
    tot[r['journey']][0]+=int(r['requests']); tot[r['journey']][1]+=int(r['errors'])+int(r['slow'])
for j,(req,bad) in tot.items():
    rel=100*(1-bad/req)
    print(j,req,bad,round(rel,3),'goal',goals[j],'reached' if rel>=goals[j] else 'NOT reached')
alerts=list(csv.DictReader(open(base+'alerts_today.csv')))
act=sum(1 for a in alerts if a['somebody_had_to_act']=='yes')
night=sum(1 for a in alerts if int(a['time'][11:13])>=23 or int(a['time'][11:13])<7)
print('alarms',len(alerts),'had to act',act,'night 23-07',night)
inc=list(csv.DictReader(open(base+'incidents.csv')))
for i in inc: print(i['id'],i['journey'],i['started'],i['ended'],i['first_known_from'])
# my rule: 1h window bad share > X%
data=collections.defaultdict(list)
for r in rows:
    data[r['journey']].append((datetime.fromisoformat(r['time']),int(r['requests']),int(r['errors'])+int(r['slow'])))
for X in [1,2,5]:
    fired=[]
    for j,series in data.items():
        last=None
        for idx,(t,req,bad) in enumerate(series):
            window=[x for x in series[max(0,idx-11):idx+1]]
            rq=sum(x[1] for x in window); bd=sum(x[2] for x in window)
            if rq and 100*bd/rq>X:
                if last is None or t-last>timedelta(hours=2):
                    fired.append((t,j)); last=t
    found=[]
    for i in inc:
        s=datetime.fromisoformat(i['started']); e=datetime.fromisoformat(i['ended'])
        if any(j==i['journey'] and s-timedelta(minutes=30)<=t<=e+timedelta(hours=1) for t,j in fired):
            found.append(i['id'])
    false=len(fired)-len(found)
    print('X',X,'alarms',len(fired),'incidents found',found,'false approx',false)

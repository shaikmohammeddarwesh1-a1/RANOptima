"""Simplified slotted downlink model, not a standards-compliant NR simulator."""
import csv
from collections import deque
from pathlib import Path
import numpy as np

def simulate(users, policy, offered, seed=42, slots=2000):
    rng=np.random.default_rng(seed); queues=[deque() for _ in range(users)]
    served=np.zeros(users); avg=np.ones(users); delays=[]; arrivals=0
    for t in range(slots):
        rates=rng.integers(1,9,users)
        for i in np.flatnonzero(rng.random(users)<offered/users):
            queues[i].append(t); arrivals+=1
        active=[i for i in range(users) if queues[i]]
        avg*=.99
        if not active: continue
        i=min(active,key=lambda j:(j-t)%users) if policy=='RR' else max(active,key=lambda j:rates[j]/max(avg[j],1e-6))
        count=min(int(rates[i]),len(queues[i])); served[i]+=count; avg[i]+=.01*count
        for _ in range(count): delays.append(t-queues[i].popleft()+1)
    total=int(served.sum()); backlog=sum(map(len,queues)); assert total+backlog==arrivals
    fairness=float(total**2/(users*np.sum(served**2))) if total else 0
    return [users,policy,offered,arrivals,total,backlog,total*8/slots,*(np.percentile(delays,[50,95,99]) if delays else [0]*3),fairness]

def main():
    rows=[simulate(n,p,l) for n in (10,50,100) for l in (2,6) for p in ('RR','PF')]
    out=Path(__file__).parent/'results.csv'
    with out.open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['users','policy','offered_packets_per_slot','arrivals','delivered','backlog','throughput_Mbps','p50_ms','p95_ms','p99_ms','jain']);w.writerows(rows)
    for r in rows: print(f'{r[0]:3} users {r[1]} load={r[2]} throughput={r[6]:.2f} Mbps p95={r[8]:.1f} ms backlog={r[5]} fairness={r[10]:.3f}')

if __name__=='__main__':main()

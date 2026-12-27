# RANOptima — Wireless scheduling prototype

AI-assisted educational slotted network simulation; not standards-compliant NR or Open RAN.

## Run
```powershell
python -m pip install -r requirements.txt
python benchmark.py
```

## Architecture
Seeded arrivals and channel rates → per-user queues → rotating priority (RR) or proportional fair (PF) scheduler → throughput, latency, fairness and backlog.

One user is scheduled per 1 ms slot; packets are 1000 bytes. PF uses instantaneous rate divided by exponentially averaged delivered rate. Both policies see matched random arrivals and rates. Latency is conditional on delivery; inspect backlog as well. Packet conservation is asserted.

## Baseline (100 users, offered load 6 packets/slot)
| Metric | RR-like | PF |
|---|---:|---:|
| Throughput Mbps | 34.176 | 45.156 |
| P95 latency ms | 693.85 | 221 |
| Jain fairness | 0.986 | 0.995 |
| Backlog packets | 3336 | 591 |

PF delivered about 32.1% higher throughput in this particular synthetic scenario, not a general guarantee.

## Learning roadmap
- Explain queue conservation, rate averaging and Jain fairness.
- Reproduce experiments for 10, 50 and 100 users.
- Add persistent-pointer RR, multiple seeds, confidence intervals and traffic classes.
- Extend to ns-3/5G-LENA: https://5g-lena.cttc.es/

Reinforcement learning and Open RAN interfaces are future milestones.

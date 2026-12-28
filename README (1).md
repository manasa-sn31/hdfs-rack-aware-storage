# Enterprise HDFS Rack-Aware Storage & Replication

Big Data Analytics (22CS71/22CSL76) activity, VII Semester, 2026-2027
Department of CSE (Women), Sharnbasva University, Kalaburagi

## About
A case study on fault-tolerant HDFS block placement for 100 TB of enterprise data,
using 3 racks, 24 DataNodes, 128 MB blocks and replication factor 3.

## Files
| File | Purpose |
|---|---|
| `BDA_HDFS_Rack_Aware_Activity_Report.pdf` | Full activity report |
| `simulation.py` | Placement simulation |
| `topology.py` | Rack awareness script |
| `core-site.xml` | Property that enables the script |
| `hdfs_commands.sh` | Verification, balancing and erasure coding commands |

## How to Run
```
python3 simulation.py
```

## Simulation Output
These are simulation results, not measurements from a physical cluster.
Exact counts vary slightly with the random seed.
```
Without Rack Awareness
  Blocks with all 3 replicas in one rack: 67,896 (8.29%)
  Blocks lost if Rack 1 is destroyed:     22,669
  Average inter-rack transfers per write: 1.39

With Rack Awareness
  Blocks with all 3 replicas in one rack: 0 (0.00%)
  Blocks lost if Rack 1 is destroyed:     0
  Average inter-rack transfers per write: 1.00

```

## Team
| Name | USN |
|---|---|
| Manasa SN | SW23CSE061 |
| Neelu Metri | SW23CSE070 |
| Nishpatti Teli | SW23CSE072 |

Guide: Dr. Suma S, Associate Professor

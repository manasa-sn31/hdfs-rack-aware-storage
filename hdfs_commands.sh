#!/bin/bash
# Run on a Hadoop cluster

# Verify topology and replica locations
hdfs dfsadmin -printTopology
hdfs fsck /data -files -blocks -locations -racks

# Replication, balancing and erasure coding
hdfs dfs -setrep -w 3 /data/txn
hdfs balancer -threshold 10
hdfs ec -enablePolicy -policy RS-6-3-1024k
hdfs ec -setPolicy -path /data/archive -policy RS-6-3-1024k

#!/usr/bin/env python3
"""Rack topology script (set in net.topology.script.file.name)."""
import sys

RACKS = {'10.0.1.': '/dc1/rack1',
         '10.0.2.': '/dc1/rack2',
         '10.0.3.': '/dc1/rack3'}

for ip in sys.argv[1:]:
    print(RACKS.get(ip[:ip.rfind('.') + 1], '/default-rack'))

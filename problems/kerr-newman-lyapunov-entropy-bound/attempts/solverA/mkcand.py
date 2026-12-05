"""Build a candidate JSON from a context receipt and a steps file. Usage: mkcand.py context.json steps.json premises(comma or -) out.json"""
import json, sys
c = json.load(open(sys.argv[1])); s = json.load(open(sys.argv[2]))
prem = [] if sys.argv[3] == '-' else sys.argv[3].split(',')
json.dump({"fingerprint": c["fingerprint"], "offer": c["offer"], "premises": prem, "steps": s}, open(sys.argv[4], 'w'), indent=1)

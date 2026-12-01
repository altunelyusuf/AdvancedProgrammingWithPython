#!/usr/bin/env python3
"""Guard listing: files changed by a lineage's own commits, checked against guarded areas.
usage: guard_listing_v1_0_0.py BASE_COMMIT LINEAGE_PREFIX ALLOWED_REGEX GUARDED_REGEX
A commit belongs to the lineage when its subject starts with LINEAGE_PREFIX."""
import re, subprocess, sys
base, prefix, allowed, guarded = sys.argv[1:5]
def g(*a): return subprocess.run(["git",*a],capture_output=True,text=True,check=True).stdout
commits=[l.split("|",1) for l in g("log","--format=%h|%s",f"{base}..HEAD").splitlines()]
own=[c for c,s in commits if s.startswith(prefix)]
other=[c for c,s in commits if not s.startswith(prefix)]
files={}
for c in own:
    for l in g("diff-tree","--no-commit-id","--name-status","-r","--root",c).splitlines():
        st,*p=l.split("\t"); files.setdefault(p[-1],set()).add(st[0])
gd=re.compile(guarded); al=re.compile(allowed)
hit_g=[f for f in files if gd.search(f)]
outside=[f for f in files if not al.search(f)]
print(f"base {base}; commits since: {len(commits)}; lineage commits: {len(own)}; other-work commits (not listed): {len(other)}")
print(f"files changed by lineage commits: {len(files)}")
print("modified in place (not added):",sorted(f for f,s in files.items() if "M" in s and not re.search(r'07-lineage/|\.log$',f)))
rd=[f for f,st in files.items() if "rdodi" in f and not st<={"A"}]
print("existing rdodi files modified or deleted:",len(rd),rd)
hit_g+=rd
print("GUARDED hits:",len(hit_g)); [print("  ",f,sorted(files[f])) for f in hit_g]
print("OUTSIDE allowed:",len(outside)); [print("  ",f,sorted(files[f])) for f in outside]
print("RESULT","CLEAN" if not hit_g and not outside else "FINDINGS")

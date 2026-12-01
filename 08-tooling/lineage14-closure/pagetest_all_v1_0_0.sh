#!/bin/bash
cd /home/claude/advancedprogrammingwithpython
for p in "21 9_111_0" "22 9_112_0" "23 9_113_0" "24 9_114_0"; do set -- $p; 08-tooling/lineage14-closure/pagetest_run_v1_0_0.sh $1 $2; done
echo ALLDONE > /tmp/pt_done

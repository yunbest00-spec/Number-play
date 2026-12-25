# ROOT=folder TAG=name N=8 LV= OPT= : all ghosts of the four chapters, two processes at a time
cd /home/claude/work;N=${N:-8};export N ROOT LV OPT
run(){ timeout 1500 env Z=$1 C=$2 PICK="$3" PT=$4 OUT=nov_$TAG$5.json python3 play3.py nov.py 891x411 2>&1 | grep -v "^warning" > nov_$TAG$5.log; }
( run 1,2,3,4 1 '["g_pool","g_mask","g_curtain","g_leg","g_lift","g_plaster","g_blink","g_runner"]' 8161 a; run 1,3 1 '["g_lib","g_quilt","g_curtain","g_lock","g_lift","g_plaster","g_tag","g_runner"]' 8161 b; run 1 1 '["g_cook","g_face","g_curtain","g_leg","g_lift","g_plaster","g_blink","g_runner"]' 8161 c ) &
( run 5,6,7 2 null 8162 d; run 8,9,10 3 null 8162 e; run 11,12 4 null 8162 f ) &
wait
cat nov_$TAG[a-f].log | grep -v TOTAL | sort -k2,2 -s | cut -c1-200
python3 - "$TAG" <<'P'
import json,sys,glob
R=[r for f in sorted(glob.glob('/home/claude/work/nov_'+sys.argv[1]+'[a-f].json')) for v in json.load(open(f)).values() for r in v]
n=len(R);print('ALL',sys.argv[1],'photo',round(100*sum(1 for r in R if r.get('shot') is not None)/n),'% saved',round(100*sum(1 for r in R if r.get('res')=='saved')/n),'% of',n)
P

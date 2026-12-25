# TAG=x ROOT= LAMP= : the four chapters by the automatic player, two at a time. SEXES for 1..4
cd /home/claude/work;LAMP=${LAMP:-1}
one(){ C=$1 Z=$2 SEX=$3 BOT=bot5 T=1500 OPT="{\"lamp\":$LAMP}" PRE=f$1 PT=$4 timeout 1600 python3 play3.py full5.py 891x411 > pl_$TAG$1.log 2>&1; }
( one 1 1 girl 8181; one 3 8 girl 8181 ) & ( one 2 5 boy 8182; one 4 11 boy 8182 ) & wait
for i in 1 2 3 4; do echo "$TAG ch$i $(grep -h 'finished' pl_$TAG$i.log | cut -c1-90) $(tail -1 pl_$TAG$i.log | cut -c1-60)"; grep -h CAUGHT pl_$TAG$i.log | cut -c1-150; done > pl_$TAG.txt

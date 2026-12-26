cd /home/claude/work; rm -f pn_*.jpg
(PT=8221 Z=1 PICK='["g_mask","g_leg","g_face"]' python3 play3.py pain.py 891x411;PT=8221 Z=1 PICK='["g_pool","g_tag","g_blink"]' python3 play3.py pain.py 891x411;PT=8221 C=1 Z=1,2,4 python3 play3.py pain.py 891x411) > pn1.log 2>&1 &
(PT=8222 C=2 Z=5,6,7 python3 play3.py pain.py 891x411;PT=8222 C=3 Z=8,9,10 python3 play3.py pain.py 891x411;PT=8222 C=4 Z=11,12 python3 play3.py pain.py 891x411) > pn2.log 2>&1 &
wait; grep -v KHR pn1.log pn2.log; ls pn_*_0.jpg | wc -l

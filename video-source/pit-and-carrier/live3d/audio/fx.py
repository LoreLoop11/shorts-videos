import json,subprocess,os,concurrent.futures as cf
A='''p_pass|2.5|Formula race car passes by very close at high speed, doppler whoosh, single car, no music
p_stop|2.4|Race car brakes hard, tires squeal and it stops, engine idles, close up, no music
p_gun|1.5|Pneumatic pit stop wheel gun bursts, impact wrench, close up
p_jack|1.2|Heavy metal floor jack slides under a car and clanks as it lifts
p_go|3|Race car launches from a pit stop, wheelspin then engine revs up and drives away fast
p_onb|4|Onboard race car engine at full speed then downshifting
p_rain|6|Steady rain on asphalt, soft distant thunder, ambience loop
p_slide|3.5|Car skidding a long way on wet road, locked wheels, water spray
p_tink|0.8|One tiny metal tink, single light tap on a metal pipe
p_crowd|3|Race crowd cheering in a stadium, celebration
j_fly|3.5|Fighter jet flies by extremely low and close, loud roar with doppler
j_land|3|Fighter jet lands on aircraft carrier, tire screech, arresting cable catches and jet stops
j_alarm|2.5|Hand slams a big button, then a loud ship alarm buzzer
j_cock|4|Inside fighter jet cockpit, quiet steady engine hum, ambience
j_sea|6|Open ocean wind and gentle waves on ship deck, ambience loop
j_net|1.4|Person falls into a rope safety net, thump and creaking bounce
j_gear|1.5|Aircraft landing gear lowers with hydraulic whir and clunk
j_run|1.2|Fast running footsteps on a metal deck'''
def g(l):
    n,d,p=l.split('|');f=f'fx/{n}.mp3'
    if os.path.exists(f):return n,'have'
    json.dump({'text':p,'duration_seconds':float(d),'prompt_influence':.5},open(f'fx/{n}.req','w'))
    r=subprocess.run(['curl','-s','-m','100','-H','Content-Type: application/json','-d',f'@fx/{n}.req','https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128'],capture_output=True).stdout
    if r[:1]==b'{':return n,r[:300]
    open(f,'wb').write(r);return n,len(r)
L=A.split('\n');a=g(L[8]);print(a)
if not isinstance(a[1],bytes):
    with cf.ThreadPoolExecutor(3) as e:
        for x in e.map(g,L):print(x)

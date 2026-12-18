import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
S={'tokyo':("Quiet 1970s Japanese shopping street at dusk, soft crowd murmur, distant bicycle bell, gentle evening ambience",15),
'jungle':("Tropical jungle daytime ambience, exotic birds calling, insects buzzing, leaves rustling",22),
'night':("Tropical jungle at night, crickets and frogs, small campfire crackling",22),
'shot':("Single old bolt-action rifle gunshot in a jungle with echo",2.5),
'propflyby':("Old propeller airplane flying low overhead, flyby passing left to right",6),
'jetpass':("Airplane flying by, airliner engine whoosh passing",4),
'leaflets':("Many paper leaflets fluttering and falling through the air",4),
'crumple':("Paper being crumpled in a fist",1.2),
'whoosh':("Fast cinematic swoosh whoosh transition",1.0),
'pop':("Cartoon bubble pop",0.5),
'binthud':("Book thrown into a metal trash can, clang",1.2),
'birds':("Flock of birds suddenly taking off, flapping wings",2.5),
'cock':("Rifle bolt action being cocked",1.0),
'chime':("Warm cheerful success chime with a soft bell",2.0),
'wind':("Wind rushing at high altitude over the ocean, flight",6),
'timelapse':("Fast ticking clock time lapse",2.0),
'gasp':("Crowd of two young friends laughing in disbelief",2.5),
'megaphone':("Distorted megaphone voice calling out in a jungle, words unintelligible",3),
'footsteps':("Footsteps walking on sand",3),
'bow':("Soft cloth rustle",0.8)}
def go(k):
    t,d=S[k]
    body=dict(text=t,duration_seconds=d,prompt_influence=0.5)
    r=subprocess.run(['curl','-s','-w','%{http_code}','-X','POST','https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128','-H','Content-Type: application/json','-d',json.dumps(body),'-o',f'{k}.mp3'],capture_output=True,text=True)
    return k,r.stdout
with ThreadPoolExecutor(5) as ex:
    for k,c in ex.map(go,S): print(k,c)

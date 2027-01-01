# python3 pack.py : encodes the finished pieces, joins them into the packs of the stations (../../radio) and prints the list TR for radio.js
import json,os,subprocess,soundfile as sf,concurrent.futures as cf,sys
ST={'night':[['most','minus','train2'],['pusto','snow2','akadem']],'rock':[['levyi','led','korob'],['metel','transsib','garage']],'lofi':[['chai','prosp','okna'],['dvor','pelm','trol']],'retro':[['opera','pismo','kalinka'],['katok','perron','bor','tram']],'jazz':[['vokzal','kamen','entert'],['blues','fonari','barr']],'clas':[['king','gymn','neap'],['maslen','anitra','arab','album']],'ny':[['jingle','shch','snego'],['yolka','auld','deck','silent']]}
NM=dict(most='Огни Димитровского моста',minus='Минус тридцать',train2='Последняя электричка',snow2='Снег над Обью',akadem='Ночь в Академгородке',pusto='Пустой проспект',levyi='Левый берег',garage='Гараж на Кропоткина',metel='Метель на Богдашке',led='Чёрный лёд',transsib='Транссиб',korob='Коробейники',chai='Чай в термосе',dvor='Дворники',prosp='Красный Проспект, 18:30',okna='Окна напротив',pelm='Пельмени на балконе',trol='Тёплый троллейбус',opera='Вальс у оперного',katok='Каток на «Спартаке»',perron='Перрон',bor='Заельцовский бор',pismo='Письмо на Затулинку',tram='Первый трамвай',kalinka='Калинка',vokzal='Вокзальная магистраль',kamen='Тени на Каменской',barr='Последний столик у окна',fonari='Вальс уличных фонарей',blues='Блюз замёрзшей реки',entert=('Артист эстрады','Скотт Джоплин'),maslen=('Масленица','Чайковский'),neap=('Неаполитанский танец','Чайковский'),album=('Две пьесы из Детского альбома','Чайковский'),gymn=('Гимнопедия номер один','Сати'),anitra=('Танец Анитры','Григ'),king=('В пещере горного короля','Григ'),arab=('Арабеска номер один','Дебюсси'),jingle='Бубенцы',yolka='В лесу родилась ёлочка',shch='Щедрик',auld='Старое доброе время',deck='Украсим зал ветвями',silent='Тихая ночь',snego='С Новым годом, Новосибирск')
K=[k for v in ST.values() for p in v for k in p]; assert sorted(K)==sorted(NM),set(NM)^set(K)
def enc(k):
    if not os.path.exists(k+'.mp3') or os.path.getmtime(k+'.mp3')<os.path.getmtime(k+'.wav'): subprocess.run(['lame','--quiet','--abr','80','--resample','32','-m','j','-q','0','-t',k+'.wav',k+'.mp3'],check=True)
    return k,os.path.getsize(k+'.mp3')
with cf.ThreadPoolExecutor(4) as ex: print(sum(s for _,s in ex.map(enc,K))/1e6,'MB')
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','radio'); os.makedirs(O,exist_ok=True); J={}; tot=0
for s,P in ST.items():
    J[s]=[]
    for i,p in enumerate(P):
        b=b''
        for k in p:
            d=open(k+'.mp3','rb').read(); w=sf.info(k+'.wav'); n=NM[k]; J[s].append([i+1,len(b),len(d),round(w.frames/w.samplerate),*( [n] if isinstance(n,str) else n)]); b+=d; tot+=w.frames/w.samplerate
        open(f'{O}/{s}{i+1}.mp3','wb').write(b); print(s,i+1,len(b)/1e6)
json.dump(J,open('tracks.json','w'),ensure_ascii=False,separators=(',',':')); print('minutes',tot/60); print(json.dumps(J,ensure_ascii=False,separators=(',',':')))

#!/usr/bin/env python3
"""Genera calendario_lba in www/data.json. Fonti: backdoorpodcast.com (30 giornate, date nominali domenicali),
Sportal/Sportando/OA Sport (giorno e ora esatti G1, G11-14), legabasket.it (G12 Napoli-Varese 17:00)."""
import json,sys
N={'MI':'Olimpia Milano','TS':'Trieste','TO':'Tortona','VR':'Verona','TV':'Treviso','BR':'BC Roma','VE':'Venezia','CA':'Cantù','MR':'Maxima Roma','NA':'Napoli Basketball','RE':'Reggio Emilia','TN':'Trento','VA':'Varese','VB':'Virtus Bologna','UD':'Udine','SC':'Scafati'}
NOM="""1 2026-09-27 MI-TS TO-VR TV-BR VE-CA MR-NA RE-TN VA-VB UD-SC
2 2026-10-04 VB-MR BR-TO VR-MI TN-TV TS-VE NA-RE SC-VA CA-UD
3 2026-10-11 MI-TV VE-VB MR-BR SC-VR RE-TO VA-TS CA-NA UD-TN
4 2026-10-18 VB-BR VR-SC TN-TO TS-TV VE-RE NA-MI MR-CA VA-UD
5 2026-10-25 MI-VB TO-NA TS-VR VE-TV MR-UD SC-TN RE-CA VA-BR
6 2026-11-01 VB-TS BR-SC VR-VA TN-MR TV-RE NA-VE CA-MI UD-TO
7 2026-11-08 VB-VR MI-TN TO-TV TS-BR MR-CA SC-NA RE-VE VA-UD
8 2026-11-15 BR-VR TN-VB TV-SC VE-MR NA-TS RE-VA CA-TO UD-MI
9 2026-11-22 VB-BR VR-UD TN-NA TO-MI TS-RE MR-TV SC-CA VA-VE
10 2026-12-06 BR-TN MI-SC TV-VB VE-TO NA-VR RE-MR CA-VA UD-TS
11 2026-12-13 VB-UD BR-NA VR-CA MI-RE TN-TO TS-TV SC-VE VA-MR
12 2026-12-20 TO-SC TV-VR VE-MI NA-VA MR-TS RE-VB CA-TN UD-BR
13 2026-12-27 VB-TO BR-CA VR-VE MI-MR TS-TN SC-RE VA-TV UD-NA
14 2027-01-03 MI-VA TN-VR TO-TS VE-UD NA-VB MR-SC RE-BR CA-TV
15 2027-01-10 VB-CA BR-MI VR-MR TN-VE TS-SC TV-NA VA-TO UD-RE
16 2027-01-17 MI-NA TO-UD VE-BR MR-TN SC-VB RE-TV VA-VR CA-TS
17 2027-01-24 VB-MI BR-MR VR-SC TN-RE TS-VA TV-VE NA-TO UD-CA
18 2027-01-31 TO-BR TS-UD TV-TN VE-VA MR-VB SC-MI RE-NA CA-VR
19 2027-02-07 VB-RE BR-TS VR-TV MI-VE TN-UD NA-MR SC-TO VA-CA
20 2027-02-14 TO-TN TS-VB TV-VA VE-RE NA-SC MR-MI CA-BR UD-VR
21 2027-03-07 VB-VE BR-TV MI-TO TN-TS SC-UD RE-VR VA-NA CA-MR
22 2027-03-14 VR-BR TO-VA TS-MI TV-CA VE-SC NA-TN MR-RE UD-VB
23 2027-03-21 BR-VB VR-NA MI-UD TO-VE TV-MR RE-TS VA-TN CA-SC
24 2027-03-27 VB-VA TN-CA TS-TO NA-TV MR-VR SC-BR RE-MI UD-VE
25 2027-04-04 VR-VB MI-BR TV-TS VE-TN NA-UD MR-TO VA-SC CA-RE
26 2027-04-11 VB-NA BR-RE TN-MI TO-CA TS-MR VE-VR SC-TV UD-VA
27 2027-04-18 VR-TS TN-SC TV-TO NA-BR MR-VE RE-UD VA-MI CA-VB
28 2027-04-25 VB-TV BR-VA VR-TN MI-CA TO-RE VE-NA SC-TS UD-MR
29 2027-05-02 MI-VR TN-BR TO-VB TS-NA MR-VA RE-SC CA-VE UD-TV
30 2027-05-09 VB-TN BR-UD VR-TO TV-MI VE-TS NA-CA SC-MR VA-RE"""
# esatti: (G, casa-ospite) -> (data, ora, tv)
L='LBATV';S='LBATV, Sky Sport Basket'
EX={}
def ex(g,rows):
    for d,o,m,tv in rows:EX[(g,m)]=(d,o,tv)
ex(1,[('2026-09-26','19:30','TV-BR',L),('2026-09-26','20:00','VE-CA',L),('2026-09-26','20:30','RE-TN',L),('2026-09-27','16:00','MI-TS','LBATV, Sky Sport Basket, Cielo'),('2026-09-27','17:00','TO-VR',L),('2026-09-27','18:00','UD-SC',L),('2026-09-27','18:15','MR-NA',None),('2026-09-27','19:00','VA-VB',None)])
ex(11,[('2026-12-12','20:00','TN-TO',L),('2026-12-12','20:30','BR-NA',L),('2026-12-12','20:30','VR-CA',L),('2026-12-12','20:45','SC-VE',L),('2026-12-13','12:00','MI-RE',S),('2026-12-13','12:00','VA-MR',L),('2026-12-13','18:00','TS-TV',L),('2026-12-13','18:15','VB-UD','LBATV, Sky Sport Basket, Cielo')])
ex(12,[('2026-12-19','20:00','TO-SC',L),('2026-12-19','20:00','UD-BR',L),('2026-12-19','17:00','NA-VA',L),('2026-12-19','20:30','CA-TN',L),('2026-12-20','16:00','VE-MI','LBATV, Sky Sport Basket, Cielo'),('2026-12-20','17:00','MR-TS',L),('2026-12-20','18:00','TV-VR',L),('2026-12-20','19:30','RE-VB',S)])
ex(13,[('2026-12-26','20:00','VB-TO',S),('2026-12-26','20:30','VR-VE',L),('2026-12-27','12:00','BR-CA',L),('2026-12-27','12:00','UD-NA',L),('2026-12-27','16:00','MI-MR',S),('2026-12-27','17:00','TS-TN',L),('2026-12-27','17:30','VA-TV',L),('2026-12-27','18:30','SC-RE',L)])
ex(14,[('2027-01-02','17:00','MI-VA',L),('2027-01-02','20:00','TN-VR',L),('2027-01-02','20:30','MR-SC',L),('2027-01-03','12:00','NA-VB','LBATV, Sky Sport Basket, Cielo'),('2027-01-03','17:00','TO-TS',L),('2027-01-03','17:30','CA-TV',L),('2027-01-03','18:00','VE-UD',L),('2027-01-03','19:30','RE-BR',S)])
out=[];used=set()
for line in NOM.splitlines():
    p=line.split();g=int(p[0]);d=p[1];ms=p[2:]
    assert len(ms)==8,(g,len(ms))
    teams=[t for m in ms for t in m.split('-')]
    assert sorted(teams)==sorted(N),(g,sorted(set(N)-set(teams)))
    for m in ms:
        h,a=m.split('-')
        if (g,m) in EX:used.add((g,m));dd,o,tv=EX[(g,m)];e=True
        else:dd,o,tv,e=d,None,None,False
        out.append([g,dd,o,N[h],N[a],tv,e])
assert used==set(EX),set(EX)-used
# coppie uniche andata/ritorno
from collections import Counter
out=[r for r in out if r[0]>=11]  # G1-10 già giocate; G4 della fonte ha duplicati -> scartate
pairs=[(r[3],r[4]) for r in out];c=Counter(pairs);print([(k,v,[r[0] for r in out if (r[3],r[4])==k]) for k,v in c.items() if v>1]);print(len(set(pairs)));assert len(set(pairs))==len(pairs)==160
D=json.load(open('www/data.json'))
# controllo vs righe Treviso già nei dati
bad=0
for r in [x for x in D['lba'] if x['giornata']>=11]:
    m=[x for x in out if x[0]==r['giornata'] and 'Treviso' in (x[3],x[4])][0]
    opp=m[4] if m[3]=='Treviso' else m[3]
    home=m[3]=='Treviso'
    if (r['casa_trasf']=='Casa')!=home or r['avversario'].split()[0] not in opp and opp.split()[0] not in r['avversario']:
        bad+=1;print('MISMATCH',r['giornata'],r['avversario'],r['casa_trasf'],'vs',m)
print('mismatch Treviso:',bad,'righe',len(out))
D['calendario_lba']={'fonte':'backdoorpodcast.com / LBA (date nominali domenicali); giorno e ora esatti da Sportal, Sportando, OA Sport, legabasket.it solo dove indicato','rows':out}
json.dump(D,open('www/data.json','w'),ensure_ascii=False,separators=(',',':'))

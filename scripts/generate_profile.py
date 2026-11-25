#!/usr/bin/env python3
import json, os, sys, urllib.request, datetime, random
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parent.parent
ASSETS=ROOT/'assets'; ASSETS.mkdir(parents=True,exist_ok=True)
LOGIN=os.getenv('GITHUB_REPOSITORY_OWNER','klorridaa')
TOKEN=os.getenv('GITHUB_TOKEN') or os.getenv('GH_TOKEN')
QUERY='''query($login:String!){user(login:$login){repositories(first:100,ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false,orderBy:{field:UPDATED_AT,direction:DESC}){totalCount nodes{name stargazerCount forkCount primaryLanguage{name} isArchived}} contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount contributionLevel weekday}}} totalCommitContributions totalPullRequestContributions totalIssueContributions restrictedContributionsCount}}}'''
def esc(s): return str(s).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def gql():
    req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':QUERY,'variables':{'login':LOGIN}}).encode(),headers={'Authorization':f'bearer {TOKEN}','User-Agent':'klorridaa-profile','Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=30) as r:d=json.load(r)
    if 'errors' in d: raise RuntimeError(json.dumps(d['errors']))
    return d['data']['user']
if TOKEN:
    try:u=gql()
    except Exception as e:
        print('GraphQL failed:',e,file=sys.stderr);u=None
else:u=None
if u:
    repos=u['repositories']['nodes'];total_repos=u['repositories']['totalCount'];cc=u['contributionsCollection'];cal=cc['contributionCalendar'];days=[d for w in cal['weeks'] for d in w['contributionDays']];total_commits=cc['totalCommitContributions'];total_pr=cc['totalPullRequestContributions'];issues=cc['totalIssueContributions'];stars=sum(r['stargazerCount'] for r in repos);lang=Counter((r['primaryLanguage'] or {}).get('name') or 'Other' for r in repos);total_contributions=cal['totalContributions']
else:
    fallback=ROOT/'profile-data.json'
    if fallback.exists():
        u=json.loads(fallback.read_text());repos=u.get('repos',[]);total_repos=u.get('total_repos',67);days=u.get('days',[]);stars=u.get('stars',3);lang=Counter(u.get('languages',{}));total_commits=u.get('total_commits',186);total_pr=u.get('total_pr',1);issues=u.get('total_issues',0);total_contributions=u.get('total_contributions',209)
    else:
        repos=[];total_repos=67;days=[];stars=3;lang=Counter({'TypeScript':21,'HTML':15,'Python':4,'JavaScript':5});total_commits=186;total_pr=1;issues=0;total_contributions=209
profile={'login':LOGIN,'repos':repos,'total_repos':total_repos,'days':days,'stars':stars,'languages':dict(lang),'total_commits':total_commits,'total_pr':total_pr,'total_issues':issues,'total_contributions':total_contributions}
(ROOT/'profile-data.json').write_text(json.dumps(profile,ensure_ascii=False,indent=2)+'\n')
NOW=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC');K='#070b16';P='#18233d';C='#42d7e8';L='#a8ff60';X='#ff5da2';W='#eef6ff'
header=[f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="220" viewBox="0 0 960 220" role="img" aria-label="Klorridaa cyber security arcade profile"><defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{P}" stroke-width="1" opacity=".75"/></pattern><clipPath id="crop"><rect width="960" height="220" rx="10"/></clipPath></defs><g clip-path="url(#crop)"><rect width="960" height="220" rx="10" fill="{K}"/><rect width="960" height="220" fill="url(#grid)"/>']
for i,(x,y) in enumerate([(28,34),(84,164),(126,52),(184,28),(232,182),(318,42),(390,170),(438,64),(510,28),(584,178),(658,38),(730,162),(824,48),(910,178),(892,96),(720,92),(544,116),(352,92)]):
 header.append(f'<rect x="{x}" y="{y}" width="3" height="3" fill="{C if i%3 else L}" opacity=".25"><animate attributeName="opacity" values=".25;.95;.25" dur="{3+(i%4)*.7}s" begin="-{(i%7)*.37:.2f}s" repeatCount="indefinite"/></rect>')
header += [f'<rect x="28" y="30" width="5" height="5" fill="{L}"/><text x="44" y="43" fill="{L}" font-family="monospace" font-size="13" font-weight="700">[ PLAYER: KLORRIDAA ]</text>',f'<text x="44" y="88" fill="{W}" font-family="monospace" font-size="36" font-weight="900">CYBER DEFENDER</text>',f'<text x="44" y="122" fill="{C}" font-family="monospace" font-size="18">SOC / SOAR + HOMELAB ENGINEER</text>',f'<rect x="44" y="148" width="386" height="2" fill="{P}"/><text x="44" y="174" fill="{C}" font-family="monospace" font-size="14">$ guarding the network</text><rect x="280" y="160" width="9" height="15" fill="{L}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>',f'<rect x="720" y="38" width="170" height="150" rx="4" fill="{P}"/><rect x="720" y="38" width="170" height="4" fill="{C}"/><rect x="720" y="184" width="170" height="4" fill="{C}"/>',f'<rect x="742" y="58" width="126" height="110" fill="{K}"/><rect x="752" y="68" width="106" height="18" fill="{P}"/><rect x="752" y="94" width="106" height="18" fill="{P}"/><rect x="752" y="120" width="106" height="18" fill="{P}"/><rect x="758" y="74" width="8" height="6" fill="{L}"/><rect x="758" y="100" width="8" height="6" fill="{C}"/><rect x="758" y="126" width="8" height="6" fill="{X}"/>','<g transform="translate(770 50)"><animateTransform attributeName="transform" type="translate" values="770 50;770 47;770 50" dur="1.4s" calcMode="discrete" repeatCount="indefinite"/>']
sprite=[(18,4,3,3,K),(21,4,3,3,C),(24,4,3,3,C),(27,4,3,3,K),(21,7,3,3,X),(9,11,15,3,K),(6,14,21,3,C),(6,17,21,15,P),(9,20,15,9,K),(12,23,3,3,L),(18,23,3,3,L),(6,32,21,3,C),(3,35,27,9,C),(6,44,21,9,P),(9,53,15,15,K),(6,68,21,4,C),(9,72,7,9,K),(20,72,7,9,K),(0,38,6,18,K),(0,35,3,21,X),(3,41,3,15,C),(0,56,9,3,C),(27,38,3,21,K),(30,32,3,24,K),(33,29,3,27,K),(36,26,3,30,K),(39,23,3,33,K),(27,56,9,3,W),(30,59,6,3,C)]
for x,y,w,h,c in sprite: header.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
header.append('</g></g></svg>');(ASSETS/'header.svg').write_text(''.join(header))
# contribution map
if not days:
 today=datetime.datetime.now(datetime.timezone.utc).date();random.seed(sum(map(ord,LOGIN)));days=[]
 for i in range(371):
  d=today-datetime.timedelta(days=370-i);n=random.choices([0,1,2,4,7,12,20],[12,18,24,22,14,7,3])[0];level='NONE' if n==0 else 'FOURTH_QUARTILE' if n>=12 else 'THIRD_QUARTILE' if n>=7 else 'SECOND_QUARTILE' if n>=3 else 'FIRST_QUARTILE';days.append({'date':d.isoformat(),'contributionCount':n,'contributionLevel':level,'weekday':d.weekday()})
while len(days)<371: days.insert(0,{'date':'','contributionCount':0,'contributionLevel':'NONE','weekday':0})
days=days[-371:] ; mat=[[days[w*7+r] for r in range(7)] for w in range(53)];lc={'NONE':P,'FIRST_QUARTILE':'#25405f','SECOND_QUARTILE':'#32795d','THIRD_QUARTILE':L,'FOURTH_QUARTILE':C};svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="300" viewBox="0 0 960 300" role="img" aria-label="One year contribution map"><rect width="960" height="300" rx="10" fill="{K}"/><text x="24" y="34" fill="{W}" font-family="monospace" font-size="15" font-weight="700">// CONTRIBUTION QUEST  ·  {total_contributions} SIGNALS</text><text x="936" y="34" text-anchor="end" fill="{C}" font-family="monospace" font-size="11">365-DAY MAP</text>']
ox,oy=24,66;cw,ch=14,15;gap=3
for wi,col in enumerate(mat):
 for di,d in enumerate(col):
  x=ox+wi*(cw+gap);y=oy+di*(ch+gap);c=lc.get(d.get('contributionLevel','NONE'),P);title=esc(f'{d.get("date","")}: {d.get("contributionCount",0)} contributions');delay=(wi*.05+di*.018)%2
  svg.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="2" fill="{c}" opacity="0"><title>{title}</title><animate attributeName="opacity" from="0" to="1" dur=".28s" begin="{delay:.3f}s" fill="freeze"/></rect>')
svg.append(f'<rect x="24" y="58" width="920" height="2" fill="{C}" opacity=".25"><animate attributeName="x" values="24;920;24" dur="8s" repeatCount="indefinite"/></rect><g transform="translate(24 239)"><rect width="4" height="8" fill="{C}"/><rect x="4" y="-4" width="8" height="8" fill="{C}"/><rect x="4" y="4" width="8" height="8" fill="{P}"/><rect x="12" y="-4" width="4" height="12" fill="{X}"/><animateTransform attributeName="transform" type="translate" values="24 239;928 239;24 239" dur="18s" repeatCount="indefinite"/></g><text x="24" y="278" fill="{C}" font-family="monospace" font-size="11">LEGEND  </text><rect x="92" y="268" width="12" height="12" rx="2" fill="{P}"/><rect x="108" y="268" width="12" height="12" rx="2" fill="#25405f"/><rect x="124" y="268" width="12" height="12" rx="2" fill="#32795d"/><rect x="140" y="268" width="12" height="12" rx="2" fill="{L}"/><rect x="156" y="268" width="12" height="12" rx="2" fill="{C}"/><text x="936" y="278" text-anchor="end" fill="{X}" font-family="monospace" font-size="11">LIVE GRID</text></svg>')
(ASSETS/'contributions.svg').write_text(''.join(svg))
# HUD
nl=lang.most_common(5);max_count=max([c for n,c in nl] or [1]);hud=[f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="260" viewBox="0 0 960 260" role="img" aria-label="Profile HUD"><rect width="960" height="260" rx="10" fill="{K}"/><text x="24" y="34" fill="{W}" font-family="monospace" font-size="15" font-weight="700">// PLAYER HUD</text>']
stats=[('REPOS',total_repos,C),('STARS',stars,X),('COMMITS',total_commits,L),('PULL REQUESTS',total_pr,'#7d93bb')]
for i,(label,val,c) in enumerate(stats):
 x=24+i*232;hud.append(f'<rect x="{x}" y="56" width="216" height="74" rx="4" fill="{P}"/><rect x="{x}" y="56" width="216" height="3" fill="{c}"/><text x="{x+12}" y="78" fill="#9fb3d1" font-family="monospace" font-size="11">{label}</text><text x="{x+12}" y="112" fill="{c}" font-family="monospace" font-size="26" font-weight="700">{val}</text>')
hud.append(f'<text x="24" y="166" fill="{W}" font-family="monospace" font-size="13">TOP LANGS // XP</text>')
for i,(name,val) in enumerate(nl):
 y=186+i*14;pct=max(7,min(100,round(val/max_count*100)));c=[C,L,X,'#7d93bb','#f4bd68'][i];target=int(300*pct/100);hud.append(f'<text x="24" y="{y+9}" fill="#9fb3d1" font-family="monospace" font-size="10">{esc(name.upper())[:14]}</text><rect x="150" y="{y}" width="300" height="10" fill="{P}"/><rect x="150" y="{y}" width="0" height="10" fill="{c}"><animate attributeName="width" from="0" to="{target}" dur="1.2s" begin="{i*.12:.2f}s" fill="freeze"/></rect>')
hud.append(f'<rect x="520" y="154" width="416" height="82" rx="4" fill="{P}"/><text x="536" y="176" fill="{C}" font-family="monospace" font-size="11">CURRENT LOADOUT</text><text x="536" y="202" fill="{W}" font-family="monospace" font-size="13">SOC·SOAR·HOMELAB·WEB</text><rect x="536" y="216" width="12" height="12" fill="{L}"/><rect x="552" y="216" width="12" height="12" fill="{C}"/><rect x="568" y="216" width="12" height="12" fill="{X}"/></svg>');(ASSETS/'hud.svg').write_text(''.join(hud))
footer=[f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="86" viewBox="0 0 960 86" role="img" aria-label="Profile footer"><rect width="960" height="86" rx="10" fill="{K}"/><text x="480" y="38" text-anchor="middle" fill="{C}" font-family="monospace" font-size="14">&gt; INSERT COIN TO DEFEND THE NETWORK &lt;<animate attributeName="opacity" values="1;.15;1" dur="1.8s" repeatCount="indefinite"/></text><text x="480" y="64" text-anchor="middle" fill="#7d93bb" font-family="monospace" font-size="10">LAST SYNC: {NOW}</text></svg>'];(ASSETS/'footer.svg').write_text(''.join(footer))
print(json.dumps({'repos':total_repos,'stars':stars,'commits':total_commits,'contributions':total_contributions,'langs':lang.most_common(5)},ensure_ascii=False))

# Episode 4 publisher: run in the Composio workbench after the daily YouTube quota resets (15:00 Vietnam time)
import os,json,urllib.request,hashlib
os.makedirs('/home/user/whm',exist_ok=True); os.chdir('/home/user/whm'); ST='/mnt/files/ep4_state.json'
R='https://raw.githubusercontent.com/linhdz555a-bot/white-hai-media/main/'; CH='UCiiyORN42OTLfMcQxtyaWtA'; PL='PLISBMJmkPq7g'
st=json.load(open(ST)) if os.path.exists(ST) else {}
def save(): json.dump(st,open(ST,'w'))
def q(fn,**a):
    d,e=run_composio_tool(fn,a); return d,e
def g(path,**k): return proxy_execute('GET','https://www.googleapis.com/youtube/v3/'+path,'youtube',query_params={k_:str(v) for k_,v in k.items()})
def find(x,key):
    if isinstance(x,dict):
        if key in x and isinstance(x[key],str): return x[key]
        for v in x.values():
            r=find(v,key)
            if r: return r
    if isinstance(x,list):
        for v in x:
            r=find(v,key)
            if r: return r
FOOT='''WHITE HAI is an original blocky horror series, made in 3D animation.
Independent project, not affiliated with or endorsed by Roblox Corporation.

#trending #horror #animation #scarystories'''
CHAP=open('chapters.txt').read().strip() if os.path.exists('chapters.txt') else ''
def ldesc(short=None): return f'''There's a boy in room nine. He's been knocking for a long time. He has my voice.

White Hai goes back to the hotel to let him out. The guest book has one name on its first page, the only warm room in the hotel has two of everything, and the thing that built them is standing at the end of the hall. It isn't hiding.

At the end, look at the water.

{CHAP}
'''+(f'''
Short version: https://youtube.com/shorts/{short}
''' if short else '')+f'''
Episode 3, Let Me Out: https://youtu.be/Z-mQlHKZtzM
Episode 2, That's Not Me: https://youtu.be/Qh9iGgCsGyM
Episode 1, There's No Moon Tonight: https://youtu.be/rmjxzKQ32SQ
All full episodes: https://www.youtube.com/playlist?list={PL}

'''+FOOT
def sdesc(l): return f'''Room nine was knocking. So I opened it.

Watch the full episode (8:30): https://youtu.be/{l}

'''+FOOT
LT='Room Nine | Blocky Horror Story, Ep. 4'; STT="There's a Boy in Room Nine. He Has My Voice #shorts #horror"
TG=['trending','horror','scary stories','horror animation','blocky horror','3d animation','creepy story','horror story','animated horror','white hai','room nine','haunted hotel','horror short film','scary animation']

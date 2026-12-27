# Episode 4 publisher: run in the Composio workbench after the daily YouTube quota resets (15:00 Vietnam time)
import os,json,urllib.request,hashlib
os.makedirs('/home/user/whm',exist_ok=True); os.chdir('/home/user/whm'); ST='/home/user/whm/ep4_state.json'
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

def uploads():
    d,e=g('playlistItems',part='snippet',playlistId='UU'+CH[2:],maxResults=25)
    if e or 'items' not in json.dumps(d): raise Exception(('list failed',str(e)[:300],str(d)[:300]))
    dd=d.get('data',d) if isinstance(d,dict) else d
    return {i['snippet']['title']:i['snippet']['resourceId']['videoId'] for i in dd['items']}
def up(path,title,desc):
    r,e=upload_local_file(path); assert not e,e
    d,e=q('YOUTUBE_MULTIPART_UPLOAD_VIDEO',title=title,description=desc,tags=TG,categoryId='1',privacyStatus='public',videoFile={'name':os.path.basename(path),'mimetype':'video/mp4','s3key':r['s3key']}); assert not e,str(e)[:500]
    v=find(d,'id') or find(d,'videoId'); assert v,str(d)[:500]; return v
def put(v,title,desc):
    return proxy_execute('PUT','https://www.googleapis.com/youtube/v3/videos','youtube',query_params={'part':'snippet,status'},body={'id':v,'snippet':{'title':title,'description':desc,'tags':TG,'categoryId':'1','defaultLanguage':'en','defaultAudioLanguage':'en'},'status':{'privacyStatus':'public','selfDeclaredMadeForKids':False,'embeddable':True,'license':'youtube'}})
def step(name,fn):
    if st.get(name): return st[name]
    r=fn(); st[name]=r or True; save(); print('ok',name,str(r)[:120]); return st[name]

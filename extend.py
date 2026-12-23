import requests,json,subprocess,time,concurrent.futures as cf
from pathlib import Path
D=Path('more');D.mkdir(exist_ok=True)
def collect(app):
 p=D/f'{app}.json'
 old=json.loads(Path(f'data/{app}.json').read_text(encoding='utf8'))['reviews']
 ids={str(x['recommendationid']) for x in old}
 end=min(x['timestamp_created'] for x in old)
 q=dict(appid=int(app),languages=['russian'],filter=1,num_per_page=100,cursor='*',date_range_start=1766361600,date_range_end=end)
 rows={}
 for page in range(13):
  u=requests.Request('GET','https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/',params={'input_json':json.dumps(q)}).prepare().url
  try:
   b=json.loads(subprocess.check_output(['curl.exe','-fsSL','--max-time','25','--retry','2',u]))['response']
  except Exception as e:print(app,'error',type(e).__name__,flush=True);break
  for x in b.get('reviews',[]):
   k=str(x['recommendationid'])
   if k in ids or not 1766361600<=x['timestamp_created']<=end or x['language']!='russian':continue
   row={key:x.get(key) for key in old[0] if key!='minutes'}
   row['minutes']=x['author'].get('playtime_at_review')
   rows[k]=row
  p.write_text(json.dumps(list(rows.values())[:1500-len(old)],ensure_ascii=False),encoding='utf8')
  if len(rows)+len(old)>=1500 or not b.get('reviews') or not b.get('cursor') or q['cursor']==b['cursor']:break
  q['cursor']=b['cursor'];time.sleep(.45)
 print(app,len(rows),flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(4) as pool:list(pool.map(collect,[g['id'] for g in json.loads(Path('claims.json').read_text(encoding='utf8'))['games']]))

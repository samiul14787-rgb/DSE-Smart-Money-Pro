#!/usr/bin/env python3
import argparse, datetime as dt, json, math, time, urllib.parse, urllib.request
from pathlib import Path
BASE='https://www.stockchartbd.com/api/v1.php'; OUT=Path('data')
def get(params):
    url=BASE+'?'+urllib.parse.urlencode(params); req=urllib.request.Request(url,headers={'User-Agent':'DSE-Smart-Money-Pro/4.0','Accept':'application/json'})
    with urllib.request.urlopen(req,timeout=40) as r: return json.loads(r.read().decode('utf-8-sig'))
def rows(d,keys):
    if isinstance(d,list): return d
    if isinstance(d,dict):
        for k in keys:
            if isinstance(d.get(k),list): return d[k]
        for v in d.values():
            if isinstance(v,list) and (not v or isinstance(v[0],dict)): return v
    return []
def pick(o,keys): return next((o.get(k) for k in keys if isinstance(o,dict) and o.get(k) not in (None,'')),None)
def n(v):
    try:
        x=float(str(v).replace(',','').replace('%','').strip()); return x if math.isfinite(x) else None
    except: return None
def ema(a,p):
    if len(a)<p:return None
    k=2/(p+1);v=sum(a[:p])/p
    for x in a[p:]:v=x*k+v*(1-k)
    return v
def rsi(a,p=14):
    if len(a)<=p:return None
    ds=[a[i]-a[i-1] for i in range(len(a)-p,len(a))];g=sum(max(x,0) for x in ds)/p;l=sum(max(-x,0) for x in ds)/p
    return 100 if l==0 else 100-100/(1+g/l)
def mfi(b,p=14):
    if len(b)<=p:return None
    pos=neg=0
    for i in range(len(b)-p,len(b)):
        t=(b[i]['high']+b[i]['low']+b[i]['close'])/3;pt=(b[i-1]['high']+b[i-1]['low']+b[i-1]['close'])/3;f=t*b[i]['volume']
        if t>pt:pos+=f
        elif t<pt:neg+=f
    return 100 if neg==0 else 100-100/(1+pos/neg)
def weekly(b):
    d={}
    for x in b:
        try:k=dt.date.fromisoformat(x['date'][:10]).isocalendar()[:2]
        except:continue
        if k not in d:d[k]=dict(x)
        else:
            z=d[k];z['high']=max(z['high'],x['high']);z['low']=min(z['low'],x['low']);z['close']=x['close'];z['volume']+=x['volume'];z['date']=x['date']
    return [d[k] for k in sorted(d)]
def normalize(d):
    out=[]
    for x in rows(d,['history','prices','data','results','rows','ohlcv']):
        date=pick(x,['date','trading_date','trade_date','timestamp']);c=n(pick(x,['close','closing_price','close_price','ltp']));h=n(pick(x,['high','high_price']));l=n(pick(x,['low','low_price']));v=n(pick(x,['volume','total_volume']))
        if date and c is not None and h is not None and l is not None and v is not None:out.append({'date':str(date)[:10],'open':n(pick(x,['open','opening_price'])),'high':h,'low':l,'close':c,'volume':v})
    return sorted({x['date']:x for x in out}.values(),key=lambda x:x['date'])
def analyze(c,b):
    if len(b)<60:return {'symbol':c['symbol'],'name':c.get('name'),'sector':c.get('sector'),'signal':'AVOID','score':None,'missing':['কমপক্ষে ৬০টি valid daily candle নেই'],'bars':b[-60:]}
    cl=[x['close'] for x in b];vol=[x['volume'] for x in b];w=weekly(b);wc=[x['close'] for x in w];z=b[-1];prev=b[-2]
    d20,d50,w20,w50=ema(cl,20),ema(cl,50),ema(wc,20),ema(wc,50);rd,rw,md,mw=rsi(cl),rsi(wc),mfi(b),mfi(w)
    base=sum(vol[-21:-1])/max(1,len(vol[-21:-1]));rv=z['volume']/base if base else None
    dtrend=d20 is not None and d50 is not None and d20>d50 and z['close']>d20;wt=w20 is not None and w50 is not None and w20>w50
    mom=rd is not None and rw is not None and rd>50 and rw>50;flow=md is not None and mw is not None and md>50 and mw>50;vok=rv is not None and rv>=1.2
    resistance=max(x['high'] for x in b[-21:-1]);bo=z['close']>resistance;lo=min(x['low'] for x in b[-35:]);hi=max(x['high'] for x in b[-35:]);rng=(max(x['high'] for x in b[-20:])-min(x['low'] for x in b[-20:]))/(sum(cl[-20:])/20)*100
    stable=rng<=8 and vok and z['close']<=lo*1.05;near=z['close']>=hi*.965
    score=(25 if dtrend and wt else 12 if dtrend else 0)+(20 if mom else 8 if rd is not None and rd>45 else 0)+(20 if vok and rv>=1.5 else 10 if vok else 0)+(15 if flow else 7 if md is not None and md>50 else 0)+(10 if bo else 8 if stable else 0)+(0 if near else 10)
    missing=[]
    if w20 is None or w50 is None:missing.append('Weekly EMA data insufficient')
    if rw is None:missing.append('Weekly RSI missing')
    if mw is None:missing.append('Weekly MFI missing')
    try:
        if (dt.date.today()-dt.date.fromisoformat(z['date'])).days>5:missing.append('Latest candle older than 5 calendar days')
    except:missing.append('Price date unverified')
    # No confirmed BUY: index/sector gate remains UNKNOWN until independently verified.
    signal='WATCH' if stable or score>=55 or bo else ('SELL' if z['close']<(d50 or z['close']) else 'AVOID')
    reasons=[]
    if not(dtrend and wt):reasons.append('Daily/Weekly EMA alignment incomplete')
    if not mom:reasons.append('Daily/Weekly RSI >50 incomplete')
    if not flow:reasons.append('Daily/Weekly MFI >50 incomplete')
    if not vok:reasons.append('RVOL <1.2 or unavailable')
    if not bo:reasons.append('Resistance breakout not confirmed')
    if near:reasons.append('Near recent supply zone')
    reasons+=missing+['DSEX/Sector gate UNKNOWN; Confirmed BUY disabled']
    return {'symbol':c['symbol'],'name':c.get('name'),'sector':c.get('sector'),'close':z['close'],'change_pct':(z['close']-prev['close'])/prev['close']*100 if prev['close'] else None,'score':round(score),'signal':signal,'ema20_d':d20,'ema50_d':d50,'ema20_w':w20,'ema50_w':w50,'rsi_d':rd,'rsi_w':rw,'mfi_d':md,'mfi_w':mw,'rvol':rv,'demand':lo,'supply':hi,'range20_pct':rng,'breakout':bo,'stable_accumulation':stable,'volume':z['volume'],'price_date':z['date'],'missing':missing,'reasons':reasons,'updated_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'bars':b[-260:]}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--shard',type=int,choices=range(4),required=True);a=ap.parse_args();OUT.mkdir(exist_ok=True)
    cs=rows(get({'endpoint':'companies'}),['companies','data','results','rows','stocks']);clean=[]
    for x in cs:
        sym=str(pick(x,['symbol','trading_code','code','ticker']) or '').strip().upper()
        if sym:clean.append({'symbol':sym,'name':pick(x,['name','company_name','company']),'sector':pick(x,['sector','category'])})
    u={x['symbol']:x for x in clean};companies=[u[k] for k in sorted(u)];part=companies[a.shard::4];items=[];fails=[]
    for i,c in enumerate(part):
        try:items.append(analyze(c,normalize(get({'endpoint':'history','symbol':c['symbol'],'limit':1000}))))
        except Exception as e:fails.append({'symbol':c['symbol'],'error':str(e)});items.append({'symbol':c['symbol'],'name':c.get('name'),'sector':c.get('sector'),'signal':'AVOID','score':None,'missing':['History request failed: '+str(e)],'bars':[]})
        if i+1<len(part):time.sleep(.4)
    stamp=dt.datetime.now(dt.timezone.utc).isoformat();payload={'source':'StockChartBD public JSON API (not official DSE feed)','shard':a.shard,'universe_count':len(companies),'scanned_count':len(items),'failed_count':len(fails),'updated_utc':stamp,'items':items,'failures':fails}
    (OUT/f'scan-shard-{a.shard}.json').write_text(json.dumps(payload,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    if a.shard==0:
        for endpoint,name in [('market','market.json'),('sectors','sectors.json')]:
            try:(OUT/name).write_text(json.dumps({'source':'StockChartBD','updated_utc':stamp,'data':get({'endpoint':endpoint})},ensure_ascii=False),encoding='utf-8')
            except Exception as e:print(endpoint,'pending:',e)
    print(f"Shard {a.shard}: {len(items)}/{len(part)}; total universe {len(companies)}")
    if not companies:raise SystemExit('No companies parsed; do not publish empty data')
if __name__=='__main__':main()

"""Render the accessible trilingual study with embedded data and a separate terrain layer."""
import json
import re
import shutil
from html import escape

import figure
import terrain
from analysis import WEB, DOC, HUB, make, CAPS, HOURS, PERIODS
from extract import ROOT, SMN_API
from language import WORDS, LANGS

SLUG = 'lucerne-pilatus-sunshine'
CC = 'https://creativecommons.org/licenses/by/4.0/'
TERMS = 'https://opendatadocs.meteoswiss.ch/general/terms-of-use'
ESA = ('https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/'
       'copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf#page=23')
CREDIT = ('Taza Research. Source: MeteoSwiss · SwissMetNet, 2016–2026 · CC BY 4.0. '
          'The surface map and profile have separate Copernicus WorldDEM-30 terms.')
W = WORDS['en']
FILES = [('days.csv',902,'Sunshine duration at two Swiss stations'),
         ('winters.csv',10,'Paired days and totals by winter')]


def compact(v):
    return json.dumps(v,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')


def store(path,obj):
    path.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')


def field(key):
    return f'<span data-t="{key}">{escape(W[key])}</span>'


def sources():
    src = json.loads((ROOT/'src/sources.json').read_text())
    pairs = [('SwissMetNet · MeteoSwiss',SMN_API),('Copernicus DEM GLO-30',terrain.DOI),
             (W['stationFile'],src['station_metadata']),(W['paramFile'],src['parameter_metadata']),
             (W['conditions'],TERMS),('Copernicus DEM · Registry of Open Data on AWS · 29 Dec 2026',terrain.REGISTRY),
             ('Copernicus WorldDEM-30 · Article 6',ESA)]
    return [dict(name=label,url=url) for label,url in pairs]


def metadata():
    story = dict(id=SLUG,category='Satellite lab',title=W['title'],dek=W['dek'],
                 period='Winters 2016/17 to 2025/26',stat='44 h 44 min',
                 unit='sunshine on Pilatus while Lucerne recorded zero minutes, 25–30 December 2025',
                 question=W['fork'],alt=W['mainAlt'],caption=W['caption'],
                 sections=[dict(title=W['dec'],paragraphs=[W['intro'],W['streak']]),
                           dict(title=W['fork'],paragraphs=[W['zeros'],W['reverse'],W['robust']]),
                           dict(title=W['whyMinutes'],paragraphs=[W['rounding']])],
                 method=W['method']+' '+W['timing'],limits=W['limits'],credit=CREDIT,sources=sources())
    store(ROOT/'story.json',story)
    store(WEB/'story.json',story)
    store(ROOT/'lab.json',[SLUG,None,W['title'],W['dek'],'main.png',W['mainAlt'],CREDIT,SMN_API,FILES])
    schema={'@context':'https://schema.org','@type':'Dataset','name':W['title'],'description':W['dek'],
            'url':HUB,'image':HUB+'main.png','inLanguage':list(LANGS),
            'creator':{'@type':'Organization','name':'Taza Research','url':'https://taza.ae/research/'},
            'license':CC,'creditText':CREDIT,'usageInfo':HUB+'#reuse','isBasedOn':SMN_API,
            'temporalCoverage':['%d-12-01/%d-02-%02d'%(y,y+1,29 if (y+1)%4==0 else 28) for y in range(2016,2026)],
            'spatialCoverage':[{'@type':'Place','name':n} for n in ['Lucerne, Switzerland','Pilatus, Switzerland']],
            'variableMeasured':'Daily sunshine duration in minutes',
            'distribution':[{'@type':'DataDownload','name':label,'contentUrl':HUB+f,'encodingFormat':'text/csv'}
                            for f,_,label in FILES]}
    return compact(schema)


def filters():
    controls=[]
    for key,label,choices,init in [('period','period',PERIODS,'all'),('first','at',('luz','pil'),'luz'),
                                   ('cap','cap',CAPS,0),('hours','min',HOURS,6)]:
        buf=''
        for item in choices:
            value=str(item)
            text=W.get(value,value)
            if key=='period' and value.isdigit():
                text=value+'/'+str(int(value)+1)[-2:]
            if key=='cap':
                text+=' min'
            if key=='hours':
                text+=' h'
            trans=f' data-t="{value}"' if value in W else ''
            sel=' selected' if item==init else ''
            buf+=f'<option value="{value}"{trans}{sel}>{escape(text)}</option>'
        name=field(label) if key!='hours' else '<span id="second">Pilatus</span> · '+field(label)
        controls.append(f'<label>{name}<select id="{key}">{buf}</select></label>')
    return ''.join(controls)


def illustration(rows):
    selected=[r for r in rows if '2025-12-21'<=r['date']<='2025-12-31']
    assert len(selected)==11 and sum(r['pil_min'] for r in selected[4:10])==2684
    bars,table=[],[]
    for d in selected:
        date=d['date']
        a,b=d['luz_min'],d['pil_min']
        table.append(f'<tr><th scope="row">{date}</th><td>{a}</td><td>{b}</td></tr>')
        mark='span6' if '2025-12-25'<=date<='2025-12-30' else ''
        bars.append(f'<a class="pair {mark}" href="#by-day" data-day="{date}" aria-label="{date} · LUZ {a} min · PIL {b} min">'
                    f'<span class="pillars"><i style="height:{a/5:.2f}%"><b>{a}</b></i>'
                    f'<i style="height:{b/5:.2f}%"><b>{b}</b></i></span><strong>{date[-2:]}</strong></a>')
    return ''.join(bars),''.join(table)


def build():
    rows,winters=make()
    for lang in LANGS[1:]:
        shutil.copyfile(DOC/lang/'main.png',WEB/f'main-{lang}.png')
    geo=terrain.payload()
    top=geo['points'][0]
    end=geo['points'][-1]
    raw=[[r[k] for k in ('date','winter_start','luz_min','pil_min','luz_reported_pct','pil_reported_pct')] for r in rows]
    masts=''.join(f'<div data-mast-lang="{lang}"'+(' hidden' if lang!='en' else '')+'>'+figure.mast(lang)+'</div>' for lang in LANGS)
    bars,table=illustration(rows)
    area=' '.join(f'{idx*4},{220-(z-400)*0.115:.3f}' for idx,(_,_,_,z) in enumerate(geo['points']))
    src=sources()
    keys={2:'stationFile',3:'paramFile',4:'conditions'}
    refs=''.join('<li><a href="'+escape(r['url'])+'">'+(field(keys[i]) if i in keys else escape(r['name']))+'</a></li>'
                 for i,r in enumerate(src))
    vals=dict(schema=metadata(),title=escape(W['title']),dek=escape(W['dek']),alt=escape(W['mainAlt']),
              url=HUB,mast=masts,filters=filters(),bars=bars,table=table,
              image=geo['image'],surfaceHeight=str(geo['display_h']),scale=str(geo['km_px']*2),
              colour='linear-gradient(90deg,'+','.join('#'+c for c in terrain.RAMP)+')',
              x=str(top[1]),y=str(top[2]),ex=str(end[1]),ey=str(end[2]),profile=area,
              mapAlt=escape(W['mapAlt']),esa=escape(ESA),credit=terrain.CREDIT,notice=terrain.NOTICE,cc=CC,
              references=refs,words=compact(WORDS),rows=compact(raw),points=compact(geo['points']),
              script=(ROOT/'app.js').read_text())
    page=(ROOT/'page.html').read_text()
    page=re.sub(r'@@t:([a-zA-Z]+)@@',lambda m:field(m[1]),page)
    page=re.sub(r'@@([a-zA-Z]+)@@',lambda m:vals[m[1]],page)
    assert '@@' not in page and all(v in page for v in [terrain.CREDIT,terrain.NOTICE,ESA])
    (WEB/'index.html').write_text(page,encoding='utf-8')


if __name__=='__main__':
    build()

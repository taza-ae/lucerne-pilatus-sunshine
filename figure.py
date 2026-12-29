"""Make the illustrations from station observations and a separate elevation grid."""
from html import escape

from extract import ROOT
from analysis import WEB,DOC,HUB,make,stats
from terrain import CREDIT, NOTICE, RAMP, BANDS, payload

LANGS = ('en','de','fr')
DIRS = {'en':WEB,'de':DOC/'de','fr':DOC/'fr'}
INK,MUTED,TEAL,RUST = '#0E2A33','#46616B','#00776F','#BF471B'
PALE,LINE,GOLD,SUN = '#EDF4F2','#CADBD9','#FCB741','#FFF1D5'
MIDDLE = '#75BDB2'
ADDRESS = HUB.removeprefix('https://')


def trans(lang):
    return lambda en,de,fr:(en,de,fr)[LANGS.index(lang)]


def mast(lang,kind='main'):
    w = trans(lang)
    desk = w('Switzerland  ·  Ten winters  ·  2016–2026',
             'Schweiz  ·  Zehn Winter  ·  2016–2026',
             'Suisse  ·  Dix hivers  ·  2016–2026')
    section = w('SUNSHINE','SONNENSCHEIN','ENSOLEILLEMENT')
    if kind=='relief':
        desk = w('Switzerland','Schweiz','Suisse')+'  ·  Copernicus GLO-30'
        section = 'RELIEF'
    source = (ROOT/'art/mast.svg').read_text()
    return source.replace('@@desk@@',desk).replace('@@section@@',section).replace('lang="en"',f'lang="{lang}"')


class Drawing:
    def __init__(self,lang,kind,title,alt):
        self.lang,self.kind,self.w = lang,kind,trans(lang)
        self.parts = [f'<svg xmlns="http://www.w3.org/2000/svg" lang="{lang}" width="1200" height="1200" viewBox="0 0 1200 1200" role="img" aria-labelledby="t desc" font-family="Helvetica Neue,Arial,sans-serif">',
                      '<title id="t">'+escape(title)+'</title><desc id="desc">'+escape(alt)+'</desc>',
                      '<rect width="1200" height="1200" fill="white"/>',mast(lang,kind)]

    def text(self,x,y,s,size=22,weight=550,fill=INK,anchor='start',spacing=0):
        self.parts.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{spacing}">{escape(str(s))}</text>')

    def rect(self,x,y,w,h,fill,r=0):
        self.parts.append(f'<rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" fill="{fill}" rx="{r}"/>')

    def dot(self,x,y,r,fill,stroke='none',width=0):
        self.parts.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')

    def line(self,x,y,x2,y2,color,width):
        self.parts.append(f'<path d="M{x:.3f} {y:.3f}L{x2:.3f} {y2:.3f}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>')

    def save(self):
        w = self.w
        self.parts.append('</svg>')
        out = DIRS[self.lang]
        out.mkdir(exist_ok=True,parents=True)
        (out/(self.kind+'.svg')).write_text('\n'.join(self.parts)+'\n')


def ground(x,lang):
    w = trans(lang)
    city = w('Lucerne','Luzern','Lucerne')
    title = w('Six days in December, two Swiss stations',
              'Sechs Dezembertage, zwei Wetterstationen',
              'Six jours de décembre, deux stations suisses')
    alt = w('From 25 to 30 December 2025 the Pilatus station recorded 44 hours 44 minutes of sunshine and Lucerne recorded zero.',
            'Vom 25. bis 30. Dezember 2025 wurden auf dem Pilatus 44 Stunden und 44 Minuten Sonnenschein gemessen, in Luzern null Minuten.',
            'Du 25 au 30 décembre 2025, la station du Pilate a enregistré 44 h 44 min de soleil, celle de Lucerne zéro minute.')
    f = Drawing(lang,'main',title,alt)
    f.text(48,143,title,w(49,47,46),750,spacing=-1.5)
    f.text(49,185,w('Sunshine recorded 7.4 km apart, 25 to 30 December 2025',
                    'Sonnenschein vom 25. bis 30. Dezember 2025 an zwei Stationen, die 7,4 km auseinanderliegen',
                    'Durée d’ensoleillement du 25 au 30 décembre 2025 à seulement 7,4 km de distance'),w(26,23,24),530,MUTED)
    days = [r for r in x if '2025-12-21'<=r['date']<='2025-12-31']
    selected = days[4:10]
    assert sum(r['luz_min'] for r in selected)==0
    total = sum(r['pil_min'] for r in selected)
    assert divmod(total,60)==(44,44)
    top = w('Pilatus','Pilatus','Pilate')
    for j,(name,elev,value,colour,bg) in enumerate([
            (city,'454 m','0 min',TEAL,PALE),
            (top,w('2,105 m','2 105 m','2 105 m'),'44 h 44 min',RUST,SUN)]):
        left = 48+j*562
        f.rect(left,211,542,116,bg,14)
        f.text(left+22,265,name,28,720)
        f.text(left+22,302,elev,22,520,MUTED)
        f.text(left+519,287,value,50,750,colour,'end',-1.35)
    f.text(48,383,w('Daily sunshine in minutes','Sonnenschein in Minuten pro Tag','Minutes de soleil par jour'),30,700,spacing=-.6)
    for px,place,col in [(818,city,TEAL),(990,top,RUST)]:
        f.rect(px,364,20,20,col,3)
        f.text(px+30,383,place,23,650,col)
    # The axis is shared across the eleven dates. Zero is shown as a dot.
    X = lambda j:99+j*100
    f.rect(X(4)-49,410,598,281,'#FFFAEE',10)
    f.rect(49,637,1100,1,LINE)
    for j,r in enumerate(days):
        cx = X(j)
        for k,offset,col in [('luz_min',-21,TEAL),('pil_min',21,RUST)]:
            n = r[k]
            level = 637-n*.4
            if n:
                f.rect(cx+offset-14,level,28,637-level,col,3)
            else:
                f.dot(cx+offset,636,4.5,col)
            f.text(cx+offset,level-12,n,19.5,700,col,'middle',-.4)
        f.text(cx,674,str(r['date'][-2:]),23,690 if 4<=j<10 else 540,INK,'middle')
    f.text(1148,721,w('December 2025','Dezember 2025','Décembre 2025'),19,560,MUTED,'end')
    f.text(48,778,w('What did Pilatus record when Lucerne logged zero?',
                    'Wie viel Sonne gab es auf dem Pilatus, wenn Luzern null Minuten meldete?',
                    'Quand Lucerne enregistrait zéro minute, que mesurait le Pilate ?'),w(31,28,30),710,spacing=-.65)
    f.text(49,817,w('The Lucerne station recorded zero minutes on 327 of the 902 winter dates.',
                    'An 327 von 902 Wintertagen verzeichnete die Station Luzern null Minuten Sonnenschein.',
                    'La station de Lucerne a enregistré zéro minute de soleil pendant 327 des 902 jours d’hiver.'),w(22,21,21),500,MUTED)
    s = stats(x)
    counts = [s['other_zero'],s['other_middle'],s['other_at_least']]
    labels = ['0 min',w('1 to 359 min','1 bis 359 min','1 à 359 min'),w('6 h or more','Mindestens 6 h','Au moins 6 h')]
    start = 49.
    for c,n,label in zip((INK,MIDDLE,GOLD),counts,labels):
        width = 1102*n/s['eligible']
        f.rect(start,846,width-2,114,c,5)
        ink = 'white' if c==INK else INK
        f.text(start+width/2,889,label,21,570,ink,'middle')
        f.text(start+width/2,936,str(n)+w(' days',' Tage',' jours'),31,700,ink,'middle',-.7)
        start += width
    f.text(49,1009,w('Ten winters, December to February, from 2016/17 to 2025/26. We chose six hours as the daily threshold.',
                     'Zehn Winter von 2016/17 bis 2025/26, jeweils Dezember bis Februar. Die Tagesgrenze von sechs Stunden ist frei gewählt.',
                     'Dix hivers de 2016/17 à 2025/26, de décembre à février. Le seuil de six heures porte sur le cumul quotidien.'),w(20,19,20),560)
    f.text(49,1043,w('A zero is a recorded sunshine duration. It does not identify fog or mean there was no daylight.',
                     'Null Minuten Sonnenschein bedeuten weder Dunkelheit noch einen Nachweis von Nebel.',
                     'Zéro minute de soleil ne prouve ni la présence de brouillard ni l’absence de lumière du jour.'),20,510,MUTED)
    f.rect(48,1070,1104,1,LINE)
    f.text(49,1116,'Taza Research  ·  '+ADDRESS,23,660)
    f.text(49,1160,w('Source: MeteoSwiss','Quelle: MeteoSchweiz','Source: MétéoSuisse')+'  ·  SwissMetNet LUZ + PIL  ·  2016–2026  ·  CC BY 4.0',20,540,MUTED)
    f.save()


def relief(g,lang):
    w = trans(lang)
    city = w('Lucerne','Luzern','Lucerne')
    peak = w('Pilatus','Pilatus','Pilate')
    title = w('7.4 km apart, 1,651 metres higher',
              '7,4 km entfernt, 1 651 Meter höher',
              '7,4 km de distance, 1 651 mètres de dénivelé')
    alt = w('A satellite surface model around the two stations. Elevations from MeteoSwiss are 454 m at Lucerne and 2,105 m on Pilatus.',
            'Oberflächenmodell der beiden Standorte. MeteoSchweiz gibt für Luzern 454 m und für den Pilatus 2 105 m an.',
            'Modèle de surface autour des deux stations. Les altitudes de MétéoSuisse sont de 454 m à Lucerne et de 2 105 m au Pilate.')
    f = Drawing(lang,'relief',title,alt)
    f.text(48,144,title,w(52,51,47),740,spacing=-1.35)
    f.text(49,186,w('Satellite relief around two Swiss weather stations. The line connects the sensors.',
                    'Satellitendaten zeigen das Gelände um die Wetterstationen. Der Abstand ist die Luftlinie.',
                    'Relief par satellite autour de deux stations suisses. Le trait indique la distance à vol d’oiseau.'),w(24,22,22),510,MUTED)
    vx,vy,vw = 48,218,760
    vh = vw*g['display_h']/720
    f.parts.append(f'<image href="{g["image"]}" x="{vx}" y="{vy}" width="{vw}" height="{vh:.3f}" preserveAspectRatio="none"/>')
    a,b = g['points'][0],g['points'][-1]
    coord = lambda p:(vx+p[1]*vw/720,vy+p[2]*vh/480)
    x1,y1 = coord(a)
    x2,y2 = coord(b)
    f.line(x1,y1,x2,y2,'white',6)
    f.line(x1,y1,x2,y2,INK,2.5)
    for x,y,place,mark in [(x1,y1,city,TEAL),(x2,y2,peak,RUST)]:
        f.dot(x,y,13,mark,'white',4)
        f.rect(x+22,y-25,153,50,'white',9)
        f.text(x+39,y+9,place,26,740,INK)
    f.rect(vx+15,vy+16,48,69,'white',7)
    f.text(vx+39,vy+42,'N',19,700,INK,'middle')
    f.parts.append(f'<path d="M{vx+39} {vy+46}l-9 28 9-6 9 6Z" fill="{INK}"/>')
    px = vx+31
    py = vy+vh-32
    scale = 2*g['km_px']*vw/720
    f.rect(px-14,py-40,scale+30,56,'white',8)
    f.text(px+scale/2,py-13,'2 km',19,640,INK,'middle')
    f.line(px,py,px+scale,py,INK,2)
    for e in [px,px+scale]:
        f.line(e,py-5,e,py+4,INK,2)
    xx = 838
    f.text(xx,253,w('Station elevation','Stationshöhe','Altitude des stations'),27,720,spacing=-.6)
    for j,(name,h,col) in enumerate([(city,'454 m',TEAL),(peak,w('2,105 m','2 105 m','2 105 m'),RUST)]):
        y = 305+66*j
        f.dot(xx+11,y-8,10,col)
        f.text(xx+32,y,name,24,600)
        f.text(1150,y,h,26,710,col,'end')
    f.rect(xx,411,314,1,LINE)
    f.text(xx,460,w('Surface height','Oberflächenhöhe','Hauteur de surface'),27,720,spacing=-.6)
    x=xx+1
    for j,c in enumerate(RAMP):
        f.rect(x+j*34,484,35,25,'#'+c)
    f.text(x,542,'425 m',21,560,MUTED)
    f.text(1148,542,w('2,130 m','2 130 m','2 130 m'),21,560,MUTED,'end')
    for j,t in enumerate(w(['Warm colours mark','higher surfaces. Shading','is simulated. The model','includes trees and roofs.'],
                           ['Rot und Creme stehen für','höhere Lagen. Die Schatten','sind simuliert. Auch Bäume','und Dächer zählen mit.'],
                           ['Les tons rouges et crème','indiquent les hauteurs.','L’ombrage est simulé. Le','modèle inclut arbres et toits.'])):
        f.text(xx,594+30*j,t,21.5,520,MUTED)
    f.rect(828,720,324,235,PALE,14)
    for j,t in enumerate(w(['Station instruments','measure sunshine.','The elevation grid','provides context only.','It cannot tell us when','cloud covered a site.'],
                           ['Die Stationen messen','den Sonnenschein.','Das Höhenmodell zeigt','ihre Umgebung. Es gibt','keine Auskunft über','Wolken vor Ort.'],
                           ['Les stations mesurent','l’ensoleillement.','Le modèle situe les','deux stations. Il ne','renseigne pas sur la','couverture nuageuse.'])):
        f.text(848,759+32*j,t,22,650 if j<2 else 520)
    f.rect(48,983,1104,1,LINE)
    f.text(48,1019,'Taza Research  ·  '+ADDRESS,21,670)
    f.text(48,1050,w('Source: MeteoSwiss','Quelle: MeteoSchweiz','Source: MétéoSuisse')+'  ·  LUZ + PIL  ·  Copernicus GLO-30, 2021  ·  doi:10.5270/ESA-c5d3d65',18.5,540,MUTED)
    for j,t in enumerate([CREDIT.split(' provided')[0],'provided'+CREDIT.split(' provided')[1],
                          NOTICE.split(' do not incur')[0],'do not incur'+NOTICE.split(' do not incur')[1]]):
        f.text(48,1083+25*j,t,17.5,490,MUTED)
    f.save()


def figures(rows,geo):
    for lang in LANGS:
        ground(rows,lang)
        relief(geo,lang)


if __name__=='__main__':
    figures(make()[0],payload())

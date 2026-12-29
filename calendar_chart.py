"""Ten rows of daily station readings, one per winter, split by calendar month."""
from figure import Drawing, INK, RUST, MUTED, LINE, TEAL, LANGS, ADDRESS, trans
from analysis import DOC, make


def chart(rows, winters, lang):
    w = trans(lang)
    title = w('No sunshine in Lucerne. Six hours on Pilatus?',
              '327 Tage ohne Sonne in Luzern. Und auf dem Pilatus?',
              '327 jours sans soleil à Lucerne. Et au Pilate ?')
    alt = w('Each bar shows one day. A zero at Lucerne coincided with at least six hours on Pilatus 118 times across ten winters.',
            'Jeder Balken zeigt einen Tag. An 118 Tagen wurden in Luzern null Minuten und auf dem Pilatus mindestens sechs Stunden gemessen.',
            'Chaque barre représente un jour. À 118 reprises, la station de Lucerne a enregistré zéro minute et celle du Pilate au moins six heures.')
    f = Drawing(lang, 'calendar', title, alt)
    f.text(48,147,title,w(43,42,45),750,spacing=-1.4)
    f.text(49,193,w('Each strip is one day. On 327 winter days Lucerne recorded zero minutes of sunshine.',
                    'Jeder Streifen steht für einen Tag. Farbige Streifen bedeuten null Minuten Sonne an der Station Luzern.',
                    'Une barre par jour. Les barres colorées signalent zéro minute à la station de Lucerne.'),w(25,22,24),530,MUTED)
    f.text(48,246,w('Sunshine on Pilatus','Sonnenschein auf dem Pilatus','Ensoleillement au Pilate'),25,710)
    for x, fill, text in [(48,INK,'0 min'),(242,TEAL,'1–359 min'),(478,RUST,'≥ 6 h'),(703,'#DFE7E7',w('Lucerne above zero','In Luzern mehr als 0 min','Plus de 0 min à Lucerne'))]:
        f.rect(x,270,23,23,fill,4)
        f.text(x+34,290,text,23,650)
    x0, step = 188, 9.2
    groups = [(0,31,w('December','Dezember','Décembre')),(31,31,w('January','Januar','Janvier')),(62,29,w('February','Februar','Février'))]
    f.text(48,358,w('Winter','Winter','Hiver'),24,700)
    for j,(offset,n,name) in enumerate(groups):
        x = x0 + offset*step + j*12
        f.text(x,358,name,24,710)
        f.rect(x,368,n*step-1,2,LINE)
    f.text(1153,358,w('Days','Tage','Jours'),20,700,RUST,'end')
    for i, winter in enumerate(winters):
        y = 385 + i*45
        yr = winter['winter_start']
        f.text(48,y+24,f'{yr}/{str(yr+1)[-2:]}',23,650,INK)
        sequence = [r for r in rows if r['winter_start']==yr]
        assert len(sequence)==winter['days']
        for d in sequence:
            j = {'12':0,'01':1,'02':2}[d['date'][5:7]]
            day = int(d['date'][-2:])
            x = x0 + (groups[j][0] + day - 1)*step+j*12
            colour = '#DFE7E7' if d['luz_min'] > 0 else INK if not d['pil_min'] else RUST if d['pil_min']>=360 else TEAL
            f.rect(x,y,step-1,32,colour,1.5)
        f.text(1153,y+24,str(winter['luz_zero_pil_6h'])+' / '+str(winter['luz_zero']),23,740,RUST,'end')
    f.text(49,860,w('Right column shows days with ≥ 6 h on Pilatus out of all days with zero minutes at Lucerne.',
                    'Rechts stehen die Tage mit ≥ 6 h auf dem Pilatus von allen Tagen mit null Minuten in Luzern.',
                    'À droite, jours avec ≥ 6 h au Pilate parmi les jours à zéro minute à Lucerne.'),22,550,MUTED)
    f.rect(48,893,1104,132,'#FFF1D5',12)
    f.text(71,938,w('44 hours 44 minutes on Pilatus, zero in Lucerne','44 Stunden 44 Minuten auf dem Pilatus, null in Luzern','44 h 44 min au Pilate, zéro à Lucerne'),28,720)
    f.text(71,977,w('In the bottom row, 25–30 December 2025 is the only stretch of six orange strips.',
                    'Nur in der letzten Zeile liegen sechs orange Streifen nebeneinander, vom 25. bis 30. Dezember 2025.',
                    'La dernière ligne contient la seule série de six barres orange, du 25 au 30 décembre 2025.'),w(23,21,22),520)
    f.text(49,1067,w('902 winter days. Zero minutes of recorded sunshine cannot tell us whether there was fog.',
                     '902 Wintertage. Null Minuten gemessener Sonnenschein sind kein Nachweis von Nebel.',
                     '902 jours d’hiver. Une durée nulle ne prouve pas la présence de brouillard.'),22,540,MUTED)
    f.rect(48,1090,1104,1,LINE)
    f.text(49,1127,'Taza Research  ·  '+ADDRESS,21,670)
    f.text(49,1160,w('Source: MeteoSwiss','Quelle: MeteoSchweiz','Source: MétéoSuisse')+'  ·  SwissMetNet LUZ + PIL  ·  2016–2026  ·  CC BY 4.0',20,540,MUTED)
    folder = DOC if lang == 'en' else DOC / lang
    (folder / 'calendar.svg').write_text('\n'.join(f.parts + ['</svg>'])+'\n',encoding='utf8')


if __name__ == '__main__':
    records, summaries = make()
    for language in LANGS:
        chart(records, summaries, language)

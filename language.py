"""Article and interface translations, shared by the archive and the web page."""
LANGS = ('en','de','fr')
WORDS = {lang:{} for lang in LANGS}


def t(key,en,de,fr):
    for group,text in zip(WORDS.values(),(en,de,fr)):
        assert key not in group and text.strip()
        group[key]=text


t('title',
  'Six days of sunshine on Pilatus, zero minutes in Lucerne',
  'Sechs Tage Sonne auf dem Pilatus, null Minuten in Luzern',
  'Six jours de soleil au Pilate, zéro minute à Lucerne')
t('dek',
  'From 25 to 30 December 2025, the Pilatus weather station logged 44 hours and 44 minutes of sunshine. Just 7.4 km away, the Lucerne station recorded zero minutes. We compared 902 winter dates to see how often the two stations diverged.',
  'Vom 25. bis 30. Dezember 2025 verzeichnete die Wetterstation auf dem Pilatus 44 Stunden und 44 Minuten Sonnenschein. Die Station Luzern meldete in nur 7,4 km Entfernung null Minuten. Wie häufig kam ein solcher Unterschied vor? Wir haben 902 Wintertage verglichen.',
  'Du 25 au 30 décembre 2025, la station du Pilate a enregistré 44 heures et 44 minutes de soleil. À seulement 7,4 km de là, celle de Lucerne a relevé zéro minute. Nous avons comparé 902 journées d’hiver pour savoir à quelle fréquence les deux stations divergeaient.')
t('intro',
  'On Christmas Eve both instruments recorded zero. On Christmas Day the Pilatus total rose to 440 minutes. The reading in Lucerne stayed at zero through 30 December. On 31 December, Lucerne recorded 376 minutes and Pilatus 450. The gap had narrowed to 74 minutes.',
  'Am 24. Dezember meldeten beide Stationen null Minuten. Am Weihnachtstag waren es auf dem Pilatus 440 Minuten. In Luzern blieb der Wert bis zum 30. Dezember bei null. Am 31. Dezember meldete Luzern 376 Minuten und der Pilatus 450. Der Abstand betrug noch 74 Minuten.',
  'Le 24 décembre, les deux stations ont enregistré zéro minute. Le jour de Noël, le total a atteint 440 minutes au Pilate. À Lucerne, il est resté à zéro jusqu’au 30 décembre. Le 31 décembre, Lucerne a enregistré 376 minutes et le Pilate 450. L’écart était tombé à 74 minutes.')
t('streak',
  'We looked for days with zero recorded minutes at Lucerne and at least six hours on Pilatus. Those six dates were the longest consecutive run across ten winters. We chose the threshold of six hours and identified this example after examining the full series.',
  'Wir suchten Tage mit null Minuten Sonnenschein in Luzern und mindestens sechs Stunden auf dem Pilatus. Die sechs Tage nach Heiligabend waren die längste solche Serie in den zehn Wintern. Die Schwelle von sechs Stunden haben wir selbst gewählt und das Beispiel nach Sichtung aller Daten ausgewählt.',
  'Nous avons cherché les jours avec zéro minute à Lucerne et au moins six heures de soleil au Pilate. Ces six dates formaient la plus longue série des dix hivers. Nous avons fixé ce seuil de six heures et choisi cet exemple après examen de toutes les données.')
t('mainAlt',
  'The stations logged 44 hours 44 minutes on Pilatus and zero in Lucerne from 25 to 30 December 2025. On 118 of the 327 dates when Lucerne recorded zero minutes, Pilatus recorded at least six hours.',
  'Vom 25. bis 30. Dezember 2025 verzeichnete die Station auf dem Pilatus 44 Stunden und 44 Minuten Sonne, Luzern null Minuten. An 118 von 327 Tagen mit null Minuten in Luzern gab es auf dem Pilatus mindestens sechs Stunden Sonne.',
  'Du 25 au 30 décembre 2025, le Pilate a enregistré 44 h 44 min de soleil, Lucerne zéro minute. Sur les 327 jours sans soleil mesuré à Lucerne, le Pilate en a compté 118 avec au moins six heures de soleil.')
t('caption',
  'Both daily series come from ground instruments operated by MeteoSwiss. The six highlighted dates show daily totals. The records do not say whether those minutes were consecutive.',
  'Die Tagessummen stammen von zwei Bodenstationen von MeteoSchweiz. Die sechs hervorgehobenen Tage zeigen die gemessenen Minuten. Ob die Sonne ohne Unterbruch schien, lässt sich daraus nicht ablesen.',
  'Les deux séries proviennent de stations au sol de MétéoSuisse. Les six journées en couleur montrent des cumuls quotidiens. Ils ne précisent pas si le soleil a brillé sans interruption.')
t('fork',
  'What did zero in Lucerne mean for Pilatus?',
  'Wie viel Sonne gab es bei null Minuten in Luzern auf dem Pilatus?',
  'Quand Lucerne enregistre zéro minute, que mesure le Pilate ?')
t('zeros',
  'Of 327 dates with zero minutes in Lucerne, 150 also had zero on Pilatus. Another 118 had at least six hours on the mountain. Just 59 lay between those extremes. A single average hides that split.',
  'An 327 Tagen verzeichnete Luzern null Minuten. An 150 davon waren es auch auf dem Pilatus null Minuten. An 118 Tagen schien dort mindestens sechs Stunden die Sonne. Nur 59 Tage lagen dazwischen. Ein einziger Mittelwert verdeckt diesen Unterschied.',
  'Sur 327 jours à zéro minute à Lucerne, le Pilate a lui aussi enregistré zéro minute à 150 reprises. À 118 reprises, il a reçu au moins six heures de soleil. Il ne reste que 59 jours entre ces extrêmes. Une moyenne masque cette répartition.')
t('reverse',
  'Reversing the question changes the result. Pilatus logged zero on 200 dates. On those dates the highest Lucerne reading was 165 minutes. Across all 902 dates, Lucerne had more sunshine on 199, Pilatus on 547 and the totals matched on 156.',
  'In umgekehrter Richtung sieht es anders aus. Der Pilatus meldete an 200 Tagen null Minuten. An diesen Tagen lag der höchste Wert in Luzern bei 165 Minuten. Von allen 902 Tagen hatte Luzern an 199 mehr Sonne, der Pilatus an 547. An 156 Tagen waren die Werte gleich.',
  'En inversant la question, le résultat change. Le Pilate a enregistré zéro minute pendant 200 jours. Le maximum à Lucerne ces jours-là était de 165 minutes. Sur les 902 jours, Lucerne a reçu plus de soleil 199 fois et le Pilate 547 fois. Les totaux étaient identiques 156 fois.')
t('robust',
  'Keep the 327 dates in Lucerne fixed. A cutoff of four hours on Pilatus gives 136 dates. At six hours the count is 118, at eight it is 29. For a test that accounts for changing day length, 115 of the 327 dates reached at least 80% of the daily maximum reported for Pilatus.',
  'Bleiben wir bei den 327 Tagen in Luzern. Mindestens vier Stunden Sonne gab es auf dem Pilatus an 136 Tagen, mindestens sechs an 118 und mindestens acht an 29. Um auch die wechselnde Tageslänge zu berücksichtigen, haben wir die relative Sonnenscheindauer geprüft. An 115 dieser 327 Tage erreichte sie auf dem Pilatus mindestens 80 %.',
  'Sur les mêmes 327 jours à Lucerne, on compte 136 jours avec au moins quatre heures de soleil au Pilate, 118 avec au moins six heures et 29 avec au moins huit heures. Pour tenir compte de la longueur variable du jour, on peut aussi comparer la durée relative. Elle a atteint au moins 80 % au Pilate pendant 115 de ces 327 jours.')
t('whyMinutes','Why we counted minutes','Warum die Minuten zählen','Pourquoi compter les minutes ?')
t('rounding',
  'MeteoSwiss also reports sunshine as a whole percentage of the possible daily total. That field read 0% on 14 Lucerne dates and 16 Pilatus dates with one or two minutes of sunshine. We used the minute field to identify zero days. Zero recorded sunshine still allows daylight and diffuse light.',
  'MeteoSchweiz weist auch ganze Prozentwerte der möglichen täglichen Sonnenscheindauer aus. Trotz einer oder zwei Minuten Sonnenschein stand dort in Luzern an 14 und auf dem Pilatus an 16 Tagen der Wert 0 %. Für die Nulltage haben wir die Minuten verwendet. Auch bei null Minuten Sonnenschein gibt es Tageslicht und diffuses Licht.',
  'MétéoSuisse indique aussi un pourcentage entier de la durée quotidienne possible. Cette valeur affichait 0 % malgré une ou deux minutes de soleil sur 14 jours à Lucerne et 16 au Pilate. Nous avons utilisé les minutes pour repérer les jours à zéro. La lumière du jour et la lumière diffuse restent possibles.')
t('limits',
  'These are two points at very different elevations. Sunshine duration alone cannot tell us whether fog, low cloud, terrain or another factor accounted for the difference. These observations describe past dates. They cannot predict conditions for a trip, establish a trend or describe every part of Lucerne.',
  'Die Messungen gelten für zwei Standorte in sehr unterschiedlicher Höhe. Die Sonnenscheindauer allein verrät nicht, welche Rolle Nebel, tiefe Wolken, Gelände oder andere Faktoren spielten. Die Zahlen erlauben weder eine Vorhersage für einen Ausflug noch eine Aussage über einen Klimatrend oder ganz Luzern.',
  'Ces mesures concernent deux sites à des altitudes très différentes. La seule durée du soleil ne permet pas de distinguer les effets du brouillard, des nuages bas, du relief ou d’autres facteurs. Ces observations ne prédisent pas les conditions d’une excursion et ne décrivent ni une tendance climatique ni toute la ville.')

t('mapTitle','From the city station to the crest','Von der Stadtstation zum Gipfel','De la station urbaine à la crête')
t('mapIntro',
  'The MeteoSwiss coordinates put the two stations 7.4 km apart horizontally and 1,651 metres apart in elevation. Explore the shape of the surface between the two points. The line follows the shortest path on the WGS84 ellipsoid and does not describe a travel route.',
  'Die Stationen von MeteoSchweiz liegen in der Luftlinie 7,4 km auseinander. Der Höhenunterschied beträgt 1 651 Meter. Erkunden Sie das Profil zwischen den Stationen. Die kürzeste Linie auf dem WGS84-Ellipsoid ist keine Wegbeschreibung.',
  'Les stations de MétéoSuisse sont distantes de 7,4 km à vol d’oiseau. Leur différence d’altitude est de 1 651 mètres. Explorez le profil entre les deux points. La ligne suit le trajet le plus court sur l’ellipsoïde WGS84. Elle ne décrit pas un itinéraire.')
t('mapSection','Satellite relief','Satellitenrelief','Relief par satellite')
t('gridTitle','Why the map and station heights differ','Warum die Höhenangaben abweichen','Pourquoi les altitudes diffèrent')
t('gridText',
  'MeteoSwiss gives the Pilatus station elevation as 2,105 m. The nearest Copernicus grid point reads about 2,068 m. One value locates an instrument. The other samples a surface on a steep ridge. The grid can include buildings and vegetation. We use MeteoSwiss elevations for both stations.',
  'MeteoSchweiz gibt für die Station auf dem Pilatus 2 105 m an. Am nächsten Rasterpunkt von Copernicus sind es rund 2 068 m. Der eine Wert beschreibt den Standort der Station, der andere einen Punkt auf einem steilen Grat. Bäume und Gebäude können Teil der Oberfläche sein. Für beide Stationen verwenden wir die Höhen von MeteoSchweiz.',
  'MétéoSuisse situe la station du Pilate à 2 105 m. Le point le plus proche dans la grille Copernicus se trouve à environ 2 068 m. Une valeur décrit le site de mesure, l’autre un point sur une crête abrupte. La surface peut inclure des bâtiments et des arbres. Nous retenons les altitudes de MétéoSuisse pour les deux stations.')
t('mapLimits',
  'The map uses the 2021 release of Copernicus GLO-30, based mainly on TanDEM-X observations from 2011 to 2015 with some gaps filled from other sources. Shading is simulated. It shows the shape of the surface and contains no observations of winter sunshine or cloud.',
  'Das Relief stammt aus der Ausgabe 2021 von Copernicus GLO-30. Grundlage sind überwiegend TanDEM-X-Daten von 2011 bis 2015, ergänzt aus weiteren Quellen. Die Schattierung ist simuliert. Sie zeigt die Form der Oberfläche und enthält keine Messungen von Wintersonne oder Wolken.',
  'La carte utilise l’édition 2021 de Copernicus GLO-30, fondée principalement sur les observations de TanDEM-X de 2011 à 2015 et complétée par d’autres sources. L’ombrage est simulé. Il montre la forme de la surface et ne contient aucune observation du soleil ou des nuages en hiver.')
t('mapAlt','Surface model with Lucerne at 454 metres and Pilatus at 2,105 metres.',
  'Oberflächenmodell mit den Stationen Luzern auf 454 m und Pilatus auf 2 105 m.',
  'Modèle de surface avec les stations de Lucerne à 454 m et du Pilate à 2 105 m.')
t('methodTitle','How we compared the records','Wie wir die Daten verglichen haben','Notre méthode de comparaison')
t('method',
  'We paired published daily values for Luzern (LUZ) and Pilatus (PIL) for every December, January and February from winter 2016/17 through 2025/26. This includes two leap days. All 902 dates have both minute and percentage fields for both stations.',
  'Wir verglichen die veröffentlichten Tageswerte für Luzern (LUZ) und Pilatus (PIL) für jeden Dezember, Januar und Februar von 2016/17 bis 2025/26. Darunter sind zwei Schalttage. Für alle 902 Tage liegen die Minuten und Prozentwerte beider Stationen vor.',
  'Nous avons apparié les valeurs quotidiennes publiées pour Lucerne (LUZ) et le Pilate (PIL) en décembre, janvier et février de l’hiver 2016/17 à celui de 2025/26. Les 902 dates, dont deux 29 février, ont des valeurs en minutes et en pourcentage aux deux stations.')
t('timing',
  'We matched the UTC date labels in the daily SwissMetNet files. The field sre000d0 gives minutes of sunshine and sremaxdv gives the reported whole percentage of the possible daily total. We kept the published daily values without reconstructing them from shorter intervals. Empty fields would be missing. Thresholds include equality.',
  'Massgebend war das UTC-Datum in den Tagesdateien von SwissMetNet. Das Feld sre000d0 enthält die Sonnenminuten, sremaxdv die relative Sonnenscheindauer in ganzen Prozent. Wir verwendeten die veröffentlichten Tageswerte ohne Neuberechnung aus kürzeren Intervallen. Leere Felder gelten als fehlend. Die Grenzwerte zählen mit.',
  'Nous avons associé les dates UTC des fichiers quotidiens SwissMetNet. Le champ sre000d0 indique les minutes de soleil et sremaxdv le pourcentage entier de la durée possible. Nous avons conservé les cumuls publiés sans les recalculer à partir de mesures plus courtes. Un champ vide signale une donnée manquante. Les seuils sont inclusifs.')
t('methodMap',
  'The profile samples the nearest grid point at 251 equally spaced positions including both ends. The two tiles meet at 47° N. The display uses local scale at the centre of the map. We use the published station coordinates for orientation. The analysis follows station codes and does not reconstruct changes in instruments or position.',
  'Das Profil verwendet an 251 gleichmässig verteilten Stellen einschliesslich der Endpunkte jeweils den nächsten Rasterpunkt. Die zwei Kacheln treffen sich bei 47° N. Der Massstab gilt für die Kartenmitte. Die publizierten Stationskoordinaten dienen der Orientierung. Die Zeitreihe folgt den Stationskürzeln. Änderungen der Lage oder der Messgeräte haben wir nicht rekonstruiert.',
  'Le profil utilise le point de grille le plus proche de chacune des 251 positions régulièrement espacées, extrémités comprises. Les deux tuiles se rejoignent à 47° N. L’échelle correspond au centre de la carte. Les coordonnées publiées servent de repère. L’analyse suit les codes des stations sans reconstituer les changements éventuels d’instrument ou de position.')
t('howToRead','Reading the downloads','Die Tabellen lesen','Lire les tableaux')
t('csv',
  'Each daily row gives the UTC date, starting year of winter, minutes, signed difference (Pilatus minus Lucerne), whole percentages and flags for the default test. The winter table reports totals and counts. A flag of 1 means the rule is met and 0 means it is missed.',
  'Jede Tageszeile enthält das UTC-Datum, das Anfangsjahr des Winters, die Minuten, die Differenz Pilatus minus Luzern, ganze Prozentwerte und Kennzeichen für die Grundauswahl. Die Wintertabelle enthält Summen und Anzahlen. Eine 1 bedeutet, dass die Bedingung erfüllt ist, eine 0 das Gegenteil.',
  'Chaque ligne donne la date UTC, l’année de début de l’hiver, les minutes, la différence Pilate moins Lucerne, les pourcentages entiers et les indicateurs du test initial. Le tableau par hiver présente les cumuls et les effectifs. Un 1 indique que le critère est rempli et un 0 le contraire.')

t('skip','Skip to the study','Zur Studie','Accéder à l’étude')
t('home','Satellite studies','Satellitenstudien','Études par satellite')
t('series','Switzerland  /  Ten winters  /  2016–2026','Schweiz  /  Zehn Winter  /  2016–2026','Suisse  /  Dix hivers  /  2016–2026')
t('compare','Compare dates','Tage vergleichen','Comparer les jours')
t('files','Downloads','Downloads','Téléchargements')
t('methods','Methods','Methodik','Méthodes')
t('reset','Reset','Zurücksetzen','Réinitialiser')
t('period','Period','Zeitraum','Période')
t('all','All ten winters','Alle zehn Winter','Dix hivers')
t('m12','December','Dezember','Décembre')
t('m01','January','Januar','Janvier')
t('m02','February','Februar','Février')
t('at','First station','Erste Station','Première station')
t('cap','At most','Höchstens','Au maximum')
t('min','at least','mindestens','au moins')
t('luz','Lucerne','Luzern','Lucerne')
t('pil','Pilatus','Pilatus','Pilate')
t('days','Days','Tage','Jours')
t('date','Date','Datum','Date')
t('zero','Zero minutes','Null Minuten','Zéro minute')
t('middle','In between','Dazwischen','Entre les deux')
t('out','Of {N} dates in this period, {A} met the first condition. Here is how much sunshine {B} recorded on those {A} dates.',
  'Von {N} Tagen in diesem Zeitraum erfüllten {A} die erste Bedingung. So viel Sonnenschein meldete die Station {B} an diesen {A} Tagen.',
  'Sur les {N} dates de cette période, {A} remplissent la première condition. Voici la durée du soleil à la station {B} ces {A} jours.')
t('hours','{H} hours or more','{H} Stunden oder mehr','{H} heures ou plus')
t('ratio','{C} of {A} days','{C} von {A} Tagen','{C} jours sur {A}')
t('slice','Compare both stations on any winter date or narrow the list with the two rules above.',
  'Vergleichen Sie beide Stationen an einem beliebigen Wintertag oder grenzen Sie die Liste mit den beiden Regeln ein.',
  'Comparez les deux stations à une date précise ou filtrez la liste avec les deux critères ci-dessus.')
t('both','Both conditions','Beide Bedingungen','Deux conditions')
t('one','First condition','Erste Bedingung','Première condition')
t('any','All dates in period','Alle Tage im Zeitraum','Toutes les dates de la période')
t('show','Show','Anzeigen','Afficher')
t('empty','No dates meet both conditions. Try the first condition alone or change the thresholds.',
  'Kein Tag erfüllt beide Bedingungen. Versuchen Sie es nur mit der ersten Bedingung oder ändern Sie die Grenzwerte.',
  'Aucune date ne remplit les deux conditions. Essayez le premier critère seul ou changez les seuils.')
t('byDay','One day at a time','Tag für Tag','Jour par jour')
t('rel','Reported share of possible sunshine','Anteil an der möglichen Sonnenscheindauer','Part de la durée possible')
t('gap','Difference in minutes, Pilatus minus Lucerne','Differenz in Minuten, Pilatus minus Luzern','Écart en minutes, Pilate moins Lucerne')
t('list','Date selection','Datumsauswahl','Sélection des dates')
t('next','Next','Weiter','Suivant')
t('prev','Previous','Zurück','Précédent')
t('dec','21–31 December 2025','21.–31. Dezember 2025','Du 21 au 31 décembre 2025')
t('units','Minutes of sunshine per day','Sonnenminuten pro Tag','Minutes de soleil par jour')
t('episode','25–30 December','25.–30. Dezember','Du 25 au 30 décembre')
t('select','Select a date to inspect both readings.','Wählen Sie einen Tag für beide Messwerte.','Choisissez une date pour lire les deux mesures.')
t('table','Daily values in minutes','Tageswerte in Minuten','Cumuls quotidiens en minutes')
t('chart','Sunshine chart','Diagramm zum Sonnenschein','Graphique de l’ensoleillement')
t('graphic','Graphics for publication','Grafiken zur Veröffentlichung','Graphiques à publier')
t('line','Distance from Lucerne','Entfernung von Luzern','Distance depuis Lucerne')
t('height','Model surface height','Höhe im Oberflächenmodell','Altitude du modèle de surface')
t('profile','Move the marker on the profile or use the arrow keys. The vertical scale is exaggerated.',
  'Verschieben Sie die Markierung im Profil oder nutzen Sie die Pfeiltasten. Die Höhen sind überhöht dargestellt.',
  'Déplacez le repère sur le profil ou utilisez les flèches du clavier. Les hauteurs sont exagérées.')
t('elevation','Station elevation','Stationshöhe','Altitude de la station')
t('credit','Sources and reuse','Quellen und Nutzung','Sources et réutilisation')
t('licence','Licence for the surface model','Lizenz für das Oberflächenmodell','Licence du modèle de surface')
t('cc','The daily and winter tables and the sunshine graphic are available under CC BY 4.0. Taza Research matched the station dates and calculated the differences and counts. Credit both Taza Research and MeteoSwiss.',
  'Für die Tageswerte, die Wintertabelle und die Sonnengrafik gilt CC BY 4.0. Taza Research hat die Werte nach Datum zusammengeführt und Differenzen und Häufigkeiten berechnet. Bitte nennen Sie Taza Research und MeteoSchweiz.',
  'Les tableaux quotidiens et hivernaux et le graphique du soleil sont disponibles sous CC BY 4.0. Taza Research a apparié les dates et calculé les écarts et les effectifs. Citez Taza Research et MétéoSuisse.')
t('mapRights','The relief map, surface heights and profile are subject to separate Copernicus WorldDEM-30 terms. Subsequent users must retain these notices, attribution and licence obligations. No endorsement is implied.',
  'Für Relief, Höhenwerte und Profil gelten gesonderte Bedingungen von Copernicus WorldDEM-30. Bei Weitergabe sind Hinweise, Quellenangaben und Lizenzpflichten beizubehalten. Es liegt keine Empfehlung der Anbieter vor.',
  'La carte du relief, les altitudes de surface et le profil relèvent des conditions particulières de Copernicus WorldDEM-30. Tout utilisateur ultérieur doit conserver ces mentions, les attributions et les obligations de la licence. Aucune approbation des fournisseurs n’est sous-entendue.')
t('ref','Data sources','Datenquellen','Sources des données')
t('dailyFile','902 days','902 Tage','902 jours')
t('winterFile','10 winters','10 Winter','10 hivers')
t('conditions','MeteoSwiss terms','Nutzungsbedingungen von MeteoSchweiz','Conditions de MétéoSuisse')
t('stationFile','Station coordinates','Stationskoordinaten','Coordonnées des stations')
t('paramFile','Parameter definitions','Messgrössen','Définition des paramètres')
t('more','More studies','Weitere Studien','Autres études')
t('munich','How two Munich stations compare after a warm afternoon','Zwei Münchner Stationen nach einem warmen Nachmittag','Deux stations de Munich après un après-midi chaud')
t('english','English','Englisch','Anglais')
t('atTop','Back to top','Nach oben','Retour en haut')
t('sunshine','Sunshine','Sonnenschein','Ensoleillement')
t('reading','Automated access','Automatischer Zugriff','Accès automatisé')
t('open','Listed files only','Nur die aufgeführten Dateien','Fichiers répertoriés uniquement')
t('terms','Terms of use','Nutzungsbedingungen','Conditions d’utilisation')
t('selectedOnly','The two tables and the charts below retain their original settings when you change the filters.',
  'Die beiden Tabellen und die Grafiken unten behalten beim Filtern ihre ursprünglichen Werte.',
  'Les tableaux et les graphiques à télécharger conservent leurs valeurs initiales quand vous modifiez les filtres.')
t('methodNote','A run ends whenever a date is missing from the selection. We counted only consecutive calendar days.',
  'Die Serie endet, sobald ein Kalendertag fehlt. Wir zählen nur direkt aufeinanderfolgende Tage.',
  'Une série prend fin dès qu’un jour manque dans la sélection. Seuls les jours consécutifs du calendrier sont comptés.')
t('longest','Longest run','Längste Serie','Plus longue série')
t('dl','Download selection','Auswahl herunterladen','Télécharger la sélection')
t('trans','Read the graphic','Zur Grafik','Voir le graphique')
t('profileNote','The profile samples a digital surface, including vegetation and buildings.','Das Profil zeigt die Oberfläche inklusive Bewuchs und Gebäuden.','Le profil représente la surface, végétation et bâtiments compris.')
t('dataRules','The fields in the two original tables use the thresholds of zero minutes and six hours. The selected CSV adds the cap, threshold and indicator for the current test.',
  'Die Originaltabellen verwenden die Schwellen null Minuten und sechs Stunden. Die gefilterte CSV enthält zusätzlich die gewählten Grenzwerte und das Testergebnis.',
  'Les tableaux d’origine utilisent les seuils de zéro minute et six heures. Le CSV filtré ajoute les seuils choisis et le résultat du test.')
t('direct','Link to this selection','Link zur Auswahl','Lien vers cette sélection')
t('directNote','Open or copy this link to share the filters and selected date.',
  'Mit diesem Link teilen Sie die Filter und das ausgewählte Datum.',
  'Ouvrez ou copiez ce lien pour partager les filtres et la date sélectionnée.')
t('independent','Taza Research prepared this independent analysis. Naming the data providers does not imply their endorsement.',
  'Diese unabhängige Auswertung stammt von Taza Research. Die Quellenangabe bedeutet keine Empfehlung durch die Datenanbieter.',
  'Cette analyse indépendante est signée Taza Research. La mention des sources n’implique aucune approbation de leur part.')
t('noRun','No dates meet both conditions.','Kein Tag erfüllt beide Bedingungen.','Aucune date ne remplit les deux conditions.')

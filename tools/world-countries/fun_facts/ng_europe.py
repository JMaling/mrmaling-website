# Extra facts for Europe, inspired by National Geographic Kids country profiles but written in our own words.
# Each fact: (code, category, text, factbook_checks, [(wikipedia_title, [checks])]).
# Every fact is confirmed by the CIA Factbook and/or Wikipedia (two independent sources besides NatGeo).
FACTS = [
 # Bosnia and Herzegovina
 ('ba', 'history', "A war in Bosnia and Herzegovina in the 1990s forced more than two million people from their homes. It ended with a peace agreement reached at Dayton, Ohio, in 1995.", ['displaced more than two million people', 'Dayton'], [('Dayton Agreement', ['1995', 'bosnia'])]),
 ('ba', 'government', "Bosnia and Herzegovina has a presidency with three members, one each from the Bosniak, Serb, and Croat communities. The chair of the presidency changes every eight months.", ['rotates every 8 months'], [('Presidency of Bosnia and Herzegovina', ['eight months', 'croat'])]),
 # Belgium
 ('be', 'history', "Belgium became an independent country in 1830, when it broke away from the Netherlands.", ['independent from the Netherlands in 1830'], [('Belgian Revolution', ['1830', 'netherlands'])]),
 ('be', 'government', "Belgium is divided into three regions: Flanders, Wallonia, and the Brussels-Capital Region.", ['Flemish Region (Flanders)', 'Walloon'], [('Regions of Belgium', ['flemish', 'walloon', 'brussels'])]),
 ('be', 'culture', "Two world-famous comic series, Tintin and The Smurfs, were created in Belgium.", [], [('The Adventures of Tintin', ['belgian']), ('The Smurfs', ['belgian'])]),
 # Switzerland
 ('ch', 'history', "Switzerland did not join the United Nations until 2002, even though many UN offices are based there.", ['did not officially become a UN member until 2002'], [('Switzerland', ['2002', 'united nations']), ('Foreign relations of Switzerland', ['united nations'])]),
 ('ch', 'government', "Switzerland is made up of 26 cantons, which are like states. Each canton has its own courts.", ['26 cantons'], [('Cantons of Switzerland', ['26'])]),
 ('ch', 'history', "Switzerland has a long tradition of neutrality and stayed out of both world wars.", ['neutrality', 'not involved in either World War'], [('Swiss neutrality', ['world war'])]),
 ('ch', 'geography', "Most Swiss people live on a central plateau between the high Alps in the south and the Jura mountains in the northwest.", ['Alps in south, Jura in northwest', 'central plateau'], [('Swiss Plateau', ['alps', 'jura'])]),
 # Germany
 ('de', 'geography', "Germany shares borders with nine other countries, including France, Poland, Austria, and Denmark.", ['Austria 801 km', 'Denmark 140 km', 'Poland 447 km', 'Switzerland 348 km'], [('Germany', ['nine']), ('Geography of Germany', ['nine'])]),
 ('de', 'history', "Germany became a united country in 1871 under the leadership of Otto von Bismarck.", ['1871 (establishment of the German Empire)'], [('German Empire', ['1871', 'bismarck'])]),
 ('de', 'history', "East and West Germany were reunited in 1990, ending the split that followed World War II.", ['German reunification to occur in 1990'], [('German reunification', ['1990', 'east germany'])]),
 # Denmark
 ('dk', 'government', "Denmark's parliament, the Folketing, has just one chamber and 179 members.", ['unicameral', '179 (all directly elected)'], [('Folketing', ['179'])]),
 ('dk', 'history', "In 1397, Denmark, Norway, and Sweden were joined together in the Kalmar Union. The union was set up under Queen Margaret.", [], [('Kalmar Union', ['1397', 'margaret']), ('Margaret I of Denmark', ['kalmar'])]),
 ('dk', 'culture', "Smorrebrod is a classic Danish lunch. It is an open-faced sandwich on dark rye bread.", [], [('Smørrebrød', ['rye']), ('Danish cuisine', ['smørrebrød'])]),
 # Spain
 ('es', 'geography', "Spain includes the Balearic and Canary Islands, plus two small cities on the coast of North Africa, Ceuta and Melilla.", ['Ceuta and Melilla', 'Balearic Islands and Canary Islands'], [('Autonomous communities of Spain', ['balearic', 'canary'])]),
 ('es', 'government', "Spain is split into 17 autonomous communities. Each one runs many of its own services, such as schools and hospitals.", ['17 autonomous communities'], [('Autonomous communities of Spain', ['17', 'health', 'education'])]),
 ('es', 'nature', "Doñana National Park is a World Heritage Site in southern Spain. Its marshes and sand dunes shelter rare animals such as the Iberian lynx.", ['Doñana National Park (n)'], [('Doñana National Park', ['lynx', 'guadalquivir'])]),
 # Finland
 ('fi', 'geography', "About three-quarters of Finland is covered by forest.", ['74.2%'], [('Finland', ['forest'])]),
 ('fi', 'nature', "The Saimaa ringed seal lives only in Lake Saimaa in Finland. It is a freshwater seal and is endangered.", ['Saimaa - 1,760 sq km'], [('Saimaa ringed seal', ['endangered', 'saimaa']), ('Lake Saimaa', ['seal'])]),
 ('fi', 'culture', "The Sámi people of northern Finland have traditionally herded reindeer.", ['Sami'], [('Sámi people', ['reindeer', 'finland'])]),
 ('fi', 'history', "Finland became independent from Russia in 1917.", ['complete independence in 1917'], [('Finnish Declaration of Independence', ['1917'])]),
 # France
 ('fr', 'geography', "France has overseas regions far from Europe, such as French Guiana in South America and Martinique and Guadeloupe in the Caribbean.", ['French Guiana, Guadeloupe, Martinique, Mayotte, and Reunion'], [('Overseas France', ['french guiana', 'martinique'])]),
 ('fr', 'geography', "The Massif Central is an area of old mountains and extinct volcanoes in the middle and south of France.", [], [('Massif Central', ['volcan', 'france']), ('Chaîne des Puys', ['volcan', 'massif central'])]),
 # United Kingdom
 ('gb', 'geography', "Lough Neagh in Northern Ireland is the largest lake in the British Isles.", [], [('Lough Neagh', ['largest', 'northern ireland']), ('Northern Ireland', ['lough neagh'])]),
 ('gb', 'history', "The Romans invaded Britain in the year 43.", [], [('Roman conquest of Britain', ['43']), ('Roman Britain', ['43'])]),
 # Greece
 ('gr', 'history', "Greece got rid of its monarchy in 1974 and became a parliamentary republic. It joined what is now the European Union in 1981.", ['abolished the monarchy to become a parliamentary republic', 'In 1981, Greece joined the EC'], [('Greece', ['1974', '1981'])]),
 ('gr', 'economy', "Olive oil is one of Greece's top exports. Olive trees have been grown there for thousands of years.", ['olive oil'], [('Olive oil', ['greece']), ('Economy of Greece', ['olive'])]),
 # Croatia
 ('hr', 'history', "Croatia declared independence from Yugoslavia in 1991. It joined the European Union in 2013 and began using the euro in 2023.", ['independence from Yugoslavia in 1991', 'EU in 2013', 'January 2023'], [('Croatia', ['1991', '2013', 'euro'])]),
 ('hr', 'culture', "The Pula Arena in Croatia is a huge Roman amphitheater that is still standing.", [], [('Pula Arena', ['roman', 'amphitheat']), ('Pula', ['arena'])]),
 # Ireland
 ('ie', 'government', "Ireland's head of government is called the Taoiseach, an Irish word that means chief.", ['Taoiseach'], [('Taoiseach', ['chief'])]),
 ('ie', 'economy', "Ireland's economy grew very fast between about 1995 and 2007. This boom was nicknamed the Celtic Tiger.", ['Celtic Tiger (1995-2007)'], [('Celtic Tiger', ['1990s', 'ireland'])]),
 ('ie', 'history', "Ireland won independence from the United Kingdom in 1921, when the Anglo-Irish Treaty was signed.", ['independence from the UK in 1921', 'Anglo-Irish Treaty'], [('Anglo-Irish Treaty', ['1921'])]),
 ('ie', 'nature', "There are no wild snakes in Ireland.", [], [('Fauna of Ireland', ['snake']), ('Ireland', ['snake'])]),
 # Iceland
 ('is', 'nature', "In 2010, the Eyjafjallajökull volcano in Iceland erupted and sent so much ash into the sky that it disrupted air travel across Europe.", ['Eyjafjallajokull (1,666 m) erupted in 2010'], [('Eyjafjallajökull', ['2010', 'air'])]),
 ('is', 'geography', "Reykjavík, the capital of Iceland, is the northernmost capital of a sovereign country in the world.", [], [('Reykjavík', ['northernmost']), ('Iceland', ['reykjavík'])]),
 # Italy
 ('it', 'history', "At its biggest, in the year 117, the Roman Empire stretched from Britain to North Africa and from Portugal to Syria.", [], [('Roman Empire', ['117']), ('Trajan', ['117'])]),
 ('it', 'geography', "Italy is a peninsula that sticks out into the Mediterranean Sea. The Alps cross its northern edge and the Apennine Mountains run down the length of the peninsula.", ['a peninsula extending into the central Mediterranean Sea'], [('Apennine Mountains', ['peninsula', 'alps'])]),
 # Netherlands
 ('nl', 'history', "The Dutch fought for independence from Spain in the Eighty Years' War. Spain finally recognized the Netherlands as independent in 1648.", ['30 January 1648', 'Spain recognized this independence'], [("Eighty Years' War", ['1648', 'spain'])]),
 ('nl', 'culture', "People often call the Netherlands Holland, but Holland is really just two of its provinces, North Holland and South Holland.", ['Noord-Holland (North Holland)'], [('Holland', ['north holland', 'south holland'])]),
 # Norway
 ('no', 'government', "Norway's parliament, the Storting, has one chamber and 169 members.", ['unicameral', '169 (all directly elected)'], [('Storting', ['169'])]),
 ('no', 'history', "Harald Fairhair is remembered as the first king to unite most of Norway, in about the year 872.", [], [('Harald Fairhair', ['872']), ('Unification of Norway', ['harald'])]),
 ('no', 'nature', "Beerenberg, on Jan Mayen Island in the Norwegian Sea, is an active volcano that is more than 7,000 feet tall.", ['Beerenberg (2,227 m) on Jan Mayen Island'], [('Beerenberg', ['volcano', 'jan mayen'])]),
 # Poland
 ('pl', 'history', "Poland's traditional founding date is 966, when its first ruler, Mieszko I, accepted Christianity.", ['14 April 966'], [('Mieszko I of Poland', ['966', 'christian'])]),
 ('pl', 'history', "In 1795, Russia, Prussia, and Austria divided up Poland. It disappeared from the map until 1918.", ['1795', 'Russia, Prussia, and Austria partitioned Poland'], [('Partitions of Poland', ['1795', '1918'])]),
 ('pl', 'nature', "Białowieża Forest in Poland is home to many wisents, also called European bison.", [], [('Białowieża Forest', ['bison']), ('European bison', ['białowieża'])]),
 # Portugal
 ('pt', 'geography', "Cabo da Roca in Portugal is the westernmost point of mainland Europe.", [], [('Cabo da Roca', ['westernmost', 'continental europe']), ('Sintra', ['roca'])]),
 ('pt', 'culture', "Azulejos are painted ceramic tiles, often blue and white, that decorate buildings all over Portugal.", [], [('Azulejo', ['portug', 'tile']), ('Culture of Portugal', ['azulejo'])]),
 # Russia
 ('ru', 'geography', "Russia has 11 time zones, more than any other country that has its time zones all connected.", ['11 time zones'], [('Time in Russia', ['11'])]),
 ('ru', 'geography', "Lake Ladoga and Lake Onega, in northwestern Russia, are the two biggest lakes in Europe.", ['Lake Ladoga - 18,130 sq km', 'Lake Onega - 9,720 sq km'], [('Lake Ladoga', ['largest lake located entirely in europe']), ('Lake Onega', ['second'])]),
 ('ru', 'geography', "The Volga is the longest river in Europe. It is about 2,260 miles long and flows through western Russia.", ['Volga - 3,645 km'], [('Volga', ['longest river in europe'])]),
 ('ru', 'nature', "The Siberian tiger is one of the two biggest kinds of tigers, which makes it one of the biggest cats in the world. It is endangered and lives in the forests of eastern Russia.", [], [('Siberian tiger', ['russia', 'endangered']), ('Tiger', ['siberian', 'largest'])]),
 # Sweden
 ('se', 'government', "Sweden's parliament, the Riksdag, has one chamber and 349 members.", ['unicameral', '349 (all directly elected)'], [('Riksdag', ['349'])]),
 ('se', 'science', "Carl Linnaeus, a Swedish scientist, created the system of giving each living thing a two-part Latin name, such as Homo sapiens. Scientists still use this system today.", [], [('Carl Linnaeus', ['binomial', 'swed']), ('Binomial nomenclature', ['linnaeus'])]),
 ('se', 'culture', "A Swedish tradition called allemansrätten lets people walk, camp, and pick berries on most land, even if it is not theirs, as long as they respect nature.", [], [('Freedom to roam', ['sweden']), ('Allemansrätten', ['sweden'])]),
 ('se', 'nature', "Sweden set up its first national parks in 1909, the first in Europe.", [], [('National parks of Sweden', ['1909', 'first']), ('Sarek National Park', ['1909'])]),
 # Ukraine
 ('ua', 'culture', "Arsenalna station in Kyiv is one of the deepest subway stations in the world, about 346 feet underground.", [], [('Arsenalna (Kyiv Metro)', ['deepest', '105']), ('Kyiv Metro', ['arsenalna'])]),
 ('ua', 'geography', "The Dnieper River flows through the middle of Ukraine on its way to the Black Sea.", ['Dnieper'], [('Dnieper', ['ukraine', 'black sea'])]),
 ('ua', 'history', "Ukraine voted for independence in 1991, when the Soviet Union broke apart.", ['voted for independence in 1991'], [('Ukraine', ['1991', 'independence'])]),
 ('ua', 'history', "In 1986, a reactor at the Chernobyl power plant in Ukraine exploded in the worst nuclear accident in history.", ['Chernobyl', 'worst nuclear disaster'], [('Chernobyl disaster', ['1986', 'ukrainian'])]),
]

"""Footnote text for the fact cards, as complete sentences in plain words.
Everything here restates what the CIA World Factbook entry says (same facts, same names, same dates); nothing is added.
Common patterns are turned into sentences by rule; the entries that do not fit a pattern are written out below."""
import re

def _ex(s):
    return (s.replace('the UK', 'the United Kingdom').replace('UK-administered', 'United Kingdom-administered')
             .replace('the US', 'the United States').replace('UK ', 'United Kingdom '))

def _when(d):
    return ('in ' if re.match(r'^(Ca\. )?\d', d) and ',' not in d else 'on ') + d

SIMPLE = re.compile(r'^((?:[A-Z][a-z]+ \d+(?:st|nd|rd|th), )?\d{1,4}(?: [AB]\.C\.)?|[A-Z][a-z]+ \d+(?:st|nd|rd|th), \d{3,4}) \((from [^()]+|declared from [^()]+)\)$')

def independence(code, text):
    if code in IND: return IND[code]
    m = SIMPLE.match(text or '')
    if not m: return None
    d, how = m[1], m[2]
    if how.startswith('declared from '):
        return _ex(f'It declared its independence from {how[14:]} {_when(d)}.')
    return _ex(f'It became independent from {how[5:]} {_when(d)}.')

def government(code, text):
    return GOV.get(code)

CR = ' It is a Commonwealth realm.'
PCM = 'Its government is a parliamentary democracy under a constitutional monarchy.'
FPCM = 'Its government is a federal parliamentary democracy under a constitutional monarchy.'
GOV = {
 'af': 'Its government is theocratic. The United States does not recognize the Taliban government.',
 'ad': 'Its government has been a parliamentary democracy since March 1993. It keeps its chiefs of state in the form of a co-principality. The two princes are the President of France and the Bishop of Seu d\'Urgell, Spain.',
 'ag': PCM + CR, 'au': FPCM + CR, 'bs': PCM + CR,
 'bb': 'Its government is a parliamentary republic. It is a Commonwealth realm.',
 'by': 'Its government is a presidential republic in name, although in fact it is a dictatorship.',
 'be': FPCM,
 'bz': PCM + ' Its parliament is called the National Assembly.' + CR,
 'ca': FPCM + ' Its parliament is the Parliament of Canada. It is a Commonwealth realm. The constitution sets out the authorities and responsibilities of the federal and state governments.',
 'cy': 'The Republic of Cyprus has a presidential republic. The self-declared "Turkish Republic of Northern Cyprus" has a parliamentary republic with an enhanced presidency.',
 'gd': PCM + CR, 'jm': PCM + ' Its legislature is the Parliament.' + CR,
 'kw': 'Its government is a constitutional monarchy, specifically an emirate.',
 'my': 'Its government is a federal parliamentary constitutional monarchy.',
 'mh': 'Its government is a mixed presidential-parliamentary system. It is in free association with the United States.',
 'fm': 'Its government is a federal republic. It is in free association with the United States.',
 'nl': 'Its government is a parliamentary constitutional monarchy. It is part of the Kingdom of the Netherlands.',
 'nz': PCM + CR,
 'pw': 'Its government is a presidential republic. It is in free association with the United States.',
 'pg': PCM + CR, 'kn': FPCM + CR, 'lc': PCM + CR, 'vc': PCM + CR, 'sb': PCM + CR,
 'ch': 'Its government is a federal republic. Formally, it is a confederation.',
 'tm': 'Its government is a presidential republic. It is authoritarian.',
 'tv': PCM + CR,
 'gb': 'Its government is a parliamentary constitutional monarchy. It is a Commonwealth realm.',
 'uz': 'Its government is a presidential republic. It is highly authoritarian.',
 'va': 'Its government is an ecclesiastical elective monarchy. It describes itself as an "absolute monarchy."',
 'nf': 'It is administered as an overseas territory of Australia.',
 'mo': 'Its government is an executive-led limited democracy. It is a special administrative region of the People\'s Republic of China.',
 'hk': 'Its government is a presidential limited democracy. It is a special administrative region of the People\'s Republic of China.',
 'gl': 'Its government is a parliamentary democracy. Its parliament is called the Parliament of Greenland, or Inatsisartut.',
 'fo': 'Its government is a parliamentary democracy. Its parliament is called the Faroese Parliament. It is part of the Kingdom of Denmark.',
 'pm': 'Its government is a parliamentary democracy. Its legislature is called the Territorial Council. It is an overseas collectivity of France.',
 'wf': 'Its government is a parliamentary democracy. Its legislature is called the Territorial Assembly. It is an overseas collectivity of France.',
 'mf': 'Its government is a parliamentary democracy. Its legislature is called the Territorial Council. It is an overseas collectivity of France.',
 'bl': 'Its government is a parliamentary democracy. Its legislature is called the Territorial Council. It is an overseas collectivity of France.',
 'pf': 'Its government is a parliamentary democracy. Its legislature is called the Assembly of French Polynesia. It is an overseas collectivity of France.',
 'nc': 'Its government is a parliamentary democracy. Its legislature is called the Territorial Congress. It is an overseas collectivity of France.',
 'aw': 'Its government is a parliamentary democracy. It is part of the Kingdom of the Netherlands.',
 'sx': 'Its government is a parliamentary democracy under a constitutional monarchy.',
 'ai': 'Its government is a parliamentary democracy. Its legislature is called the House of Assembly. It is a self-governing overseas territory of the United Kingdom.',
 'fk': 'Its government is a parliamentary democracy. Its legislature is called the Legislative Assembly. It is a self-governing overseas territory of the United Kingdom.',
 'ky': 'Its government is a parliamentary democracy. It is a self-governing overseas territory of the United Kingdom.',
 'bm': 'It is an overseas territory of the United Kingdom with limited self-government. Its government is a parliamentary democracy.',
 'vg': 'It is an overseas territory of the United Kingdom with limited self-government. Its government is a parliamentary democracy.',
 'ms': 'Its government is a parliamentary democracy. It is a self-governing overseas territory of the United Kingdom.',
 'je': 'Its government is a parliamentary democracy. Its legislature is called the Assembly of the States of Jersey.',
 'gg': 'Its government is a parliamentary democracy. Its legislature is called the States of Deliberation.',
 'im': 'Its government is a parliamentary democracy. Its legislature is called Tynwald.',
 'mp': 'It is a commonwealth in political union with, and under the sovereignty of, the United States. Its government is republican in form, with separate executive, legislative, and judicial branches.',
 'vi': 'It is an unincorporated organized territory of the United States with local self-government. Its territorial government is republican in form, with separate executive, legislative, and judicial branches.',
 'gu': 'It is an unincorporated organized territory of the United States with local self-government. Its territorial government is republican in form, with separate executive, legislative, and judicial branches.',
 'as': 'It is an unincorporated, unorganized territory of the United States with local self-government. Its territorial government is republican in form, with separate executive, legislative, and judicial branches.',
 'pr': 'It is an unincorporated organized territory of the United States with local self-government. Its territorial government is republican in form, with separate executive, legislative, and judicial branches.',
}
IND = {
 'au': 'It became independent on January 1st, 1901, when the colonies of the United Kingdom joined together in a federation.',
 'ad': 'It was formed in 1278 under the joint sovereignty of the French Count of Foix and the Spanish Bishop of Urgell.',
 'am': 'It became independent from the Soviet Union on September 21st, 1991. Earlier important dates are: 321 B.C., when the Kingdom of Armenia was established under the Orontid Dynasty; A.D. 884, when the Armenian Kingdom was reestablished under the Bagratid Dynasty; 1198, when the Cilician Kingdom was established; and May 28th, 1918, when the Democratic Republic of Armenia was declared.',
 'at': 'Austria has no official date of independence. Important dates are: 976, when the Margravate of Austria was established; September 17th, 1156, when the Duchy of Austria was founded; January 6th, 1453, when the Archduchy of Austria was acknowledged; August 11th, 1804, when the Austrian Empire was proclaimed; March 30th, 1867, when the Austro-Hungarian dual monarchy was established; November 12th, 1918, when the First Republic was proclaimed; and April 27th, 1945, when the Second Republic was proclaimed.',
 'az': 'It declared its independence from the Soviet Union on August 30th, 1991. The Supreme Council of Azerbaijan adopted it on October 18th, 1991.',
 'be': 'A provisional government declared independence from the Netherlands on October 4th, 1830. King Leopold I ascended to the throne on July 21st, 1831.',
 'bt': 'Bhutan became a unified kingdom under its first hereditary king on December 17th, 1907. On August 8th, 1949, a Treaty of Friendship with India maintained Bhutanese independence.',
 'bg': 'It became an autonomous principality within the Ottoman Empire on March 3rd, 1878. It gained complete independence from the Ottoman Empire on September 22nd, 1908.',
 'ca': 'The British North American colonies united on July 1st, 1867. The United Kingdom recognized Canada\'s independence on December 11th, 1931, under the Statute of Westminster.',
 'cn': 'The People\'s Republic of China was established on October 1st, 1949. Earlier important dates are: 221 B.C., when China was unified under the Qin Dynasty; and January 1st, 1912, when the Qing Dynasty was replaced by the Republic of China.',
 'hr': 'It became independent from Yugoslavia on June 25th, 1991. Earlier important dates are: about 925, when the Kingdom of Croatia was established; and December 1st, 1918, when the Kingdom of Serbs, Croats, and Slovenes was established. That kingdom later became Yugoslavia.',
 'cu': 'It became independent from United States administration on May 20th, 1902, and from Spain on December 10th, 1898. The Cuban government does not accept these as days of independence.',
 'cz': 'Czechoslovakia split into the Czech Republic and Slovakia on January 1st, 1993.',
 'dk': 'Denmark was unified and Christianized under Harald I Gormsson in about 965. It became a parliamentary constitutional monarchy on June 5th, 1849.',
 'ee': 'It became independent from Soviet Russia on February 24th, 1918. It declared independence from the Soviet Union on August 20th, 1991. The Soviet Union recognized it on September 6th, 1991.',
 'et': 'Ethiopia is the oldest independent country in Africa and one of the oldest in the world, at least 2,000 years old. Its history may be traced to the Aksumite Kingdom, which appeared in the first century B.C.',
 'fr': 'France has no official date of independence. Important dates are: 486, when Frankish tribes were unified under Merovingian kingship; August 10th, 843, when Western Francia was established from the division of the Carolingian Empire; July 14th, 1789, when the French monarchy was overthrown; September 22nd, 1792, when the First French Republic was established; and October 4th, 1958, when the Fifth French Republic was established.',
 'ge': 'It became independent from the Soviet Union on April 9th, 1991. An earlier important date is A.D. 1008, when Georgia was unified under King Bagrat III.',
 'de': 'The German Empire was established on January 18th, 1871. After World War II, Germany was divided into four zones of occupation (United Kingdom, United States, Soviet Union, and France) in 1945. The Federal Republic of Germany (West Germany) was proclaimed on May 23rd, 1949, and included the former United Kingdom, United States, and French zones. The German Democratic Republic (East Germany) was proclaimed on October 7th, 1949, and included the former Soviet zone. West Germany and East Germany were unified on October 3rd, 1990. All four powers formally gave up their rights on March 15th, 1991. Earlier important dates are: August 10th, 843, when Eastern Francia was established from the division of the Carolingian Empire; and February 2nd, 962, when Otto I was crowned and recognized as the first Holy Roman Emperor.',
 'gw': 'It declared its independence on September 24th, 1973. It became independent from Portugal on September 10th, 1974.',
 'hu': 'The republic was proclaimed on November 16th, 1918. Earlier important dates are: December 25th, 1000, when King Stephen I was crowned, which is the traditional founding date; and March 30th, 1867, when the Austro-Hungarian dual monarchy was established.',
 'is': 'Iceland became a sovereign state under the Danish Crown on December 1st, 1918. It became independent from Denmark on June 17th, 1944, the birthday of Jon Sigurdsson, who led Iceland\'s 19th-century independence movement.',
 'id': 'It declared independence from the Netherlands on August 17th, 1945.',
 'ir': 'The Islamic Republic of Iran was proclaimed on April 1st, 1979. Earlier important dates are: about 550 B.C., when the Achaemenid or Persian Empire was established; A.D. 1501, when Iran was reunified under the Safavid dynasty; 1794, when the Qajar dynasty began; and December 12th, 1925, when modern Iran was established under the Pahlavi dynasty.',
 'ie': 'It became independent from the United Kingdom on December 6th, 1921. The Irish Free State was established on December 6th, 1922. The Republic of Ireland Act took effect on April 18th, 1949.',
 'il': 'It became independent on May 14th, 1948, following a League of Nations mandate under British administration.',
 'jp': 'Its current constitution was adopted on May 3rd, 1947, as an amendment to the Meiji Constitution. Earlier important dates are: February 11th, 660 B.C., the mythological date of Emperor Jimmu founding the nation; and November 29th, 1890, when the Meiji Constitution provided for a constitutional monarchy.',
 'la': 'It became independent from France on July 19th, 1949. The Franco-Lao Treaty recognized its full independence on October 22nd, 1953.',
 'lv': 'It became independent from Soviet Russia on November 18th, 1918. It declared independence from the Soviet Union on May 4th, 1990. The Soviet Union recognized it on September 6th, 1991.',
 'li': 'The Principality of Liechtenstein was established on January 23rd, 1719. It became independent from the Holy Roman Empire on July 12th, 1806, and from the German Confederation on August 24th, 1866.',
 'lt': 'It became independent from Soviet Russia and Germany on February 16th, 1918. It declared independence from the Soviet Union on March 11th, 1990. The Soviet Union recognized it on September 6th, 1991. Earlier important dates are: July 6th, 1253, when Mindaugas was crowned, which is the traditional founding date; and July 1st, 1569, when the Polish-Lithuanian Commonwealth was created.',
 'mx': 'It declared independence from Spain on September 16th, 1810. Spain recognized it on September 27th, 1821.',
 'mc': 'Permanent rule by the House of Grimaldi began in 1419.',
 'mn': 'It declared independence from China on December 29th, 1911, although in actuality it gained autonomy. It became independent from China on July 11th, 1921.',
 'me': 'It became independent from the State Union of Serbia and Montenegro on June 3rd, 2006. Earlier important dates are: March 13th, 1852, when the Principality of Montenegro was established; July 13th, 1878, when the Congress of Berlin recognized Montenegrin independence; and August 28th, 1910, when the Kingdom of Montenegro was established.',
 'np': 'Nepal was unified by Prithvi Narayan Shah in 1768.',
 'mk': 'A referendum endorsed independence from Yugoslavia on September 8th, 1991.',
 'no': 'The union with Sweden was declared dissolved on June 7th, 1905. Sweden agreed to the repeal of the union on October 26th, 1905. Earlier important dates are: about 872, the traditional unification of the Norwegian kingdoms by Harald Fairhair; 1397, the Kalmar Union of Denmark, Norway, and Sweden; 1524, Denmark-Norway; May 17th, 1814, when the Norwegian constitution was adopted; and November 4th, 1814, when the Sweden-Norway union was confirmed.',
 'om': 'The Portuguese were expelled in 1650.',
 'pa': 'It became independent from Colombia on November 3rd, 1903, and from Spain on November 28th, 1821.',
 'py': 'It became independent from Spain on May 14th and 15th, 1811.',
 'pl': 'The republic was proclaimed on November 11th, 1918. Earlier important dates are: April 14th, 966, when Poland adopted Christianity, which is the traditional founding date; and July 1st, 1569, when the Polish-Lithuanian Commonwealth was created.',
 'pt': 'The Kingdom of Portugal was recognized in 1143. Independence was reestablished on December 1st, 1640, after 60 years of Spanish rule. The republic was proclaimed on October 5th, 1910.',
 'ro': 'Independence was proclaimed from the Ottoman Empire on May 9th, 1877. It was recognized by the Treaty of Berlin on July 13th, 1878. The kingdom was proclaimed on March 26th, 1881, and the republic on December 30th, 1947.',
 'ru': 'It became independent from the Soviet Union on December 25th, 1991, when the Russian SFSR was renamed the Russian Federation. Earlier important dates are: 1157, when the Principality of Vladimir-Suzdal was created; January 16th, 1547, when the Tsardom of Muscovy was established; October 22nd, 1721, when the Russian Empire was proclaimed; and December 30th, 1922, when the Soviet Union was established.',
 'sm': 'The traditional founding date is September 3rd, 301.',
 'sa': 'The kingdom was unified on September 23rd, 1932.',
 'sn': 'It became independent from France on April 4th, 1960. It gained full independence on August 20th, 1960, after its federation with Mali was dissolved.',
 'rs': 'It became independent from the State Union of Serbia and Montenegro on June 5th, 2006. Earlier important dates are: 1217, when the Serbian Kingdom was established; April 16th, 1346, when the Serbian Empire was established; July 13th, 1878, when the Congress of Berlin recognized Serbian independence; and December 1st, 1918, when the Kingdom of Serbs, Croats, and Slovenes was established. That kingdom was later known as Yugoslavia.',
 'sk': 'Czechoslovakia split into the Czech Republic and Slovakia on January 1st, 1993.',
 'za': 'The Union of South Africa was formed from four British colonies (Cape Colony, Natal, Transvaal, and Orange Free State) on May 31st, 1910. The Status of the Union Act followed on August 22nd, 1934. The republic was declared on May 31st, 1961. Majority rule began on April 27th, 1994.',
 'se': 'Gustav Vasa was elected king of Sweden on June 6th, 1523, which marked the end of the Kalmar Union of Denmark, Norway, and Sweden.',
 'ch': 'The Swiss Confederation was founded on August 1st, 1291.',
 'th': 'Its traditional founding date is 1238. It was never colonized.',
 'tl': 'It became independent from Portugal on November 28th, 1975, and from Indonesia on May 20th, 2002.',
 'tr': 'The republic was proclaimed on October 29th, 1923, succeeding the Ottoman Empire.',
 'ua': 'It became independent from the Soviet Union on August 24th, 1991. Earlier important dates are: about 982, when Volodymyr I consolidated Kyivan Rus; 1199, when the Principality (later Kingdom) of Ruthenia was formed; 1648, when the Cossack Hetmanate was established; and January 22nd, 1918, independence from Soviet Russia.',
 'gb': 'The United Kingdom has no official date of independence. Important dates are: 927, when minor English kingdoms united; March 3rd, 1284, when the Statute of Rhuddlan united England and Wales; 1536, when an Act of Union incorporated England and Wales; May 1st, 1707, when Acts of Union united England, Scotland, and Wales as Great Britain; January 1st, 1801, when Acts of Union united Great Britain and Ireland as the United Kingdom of Great Britain and Ireland; December 6th, 1921, when the Anglo-Irish Treaty formalized the partition of Ireland, and six counties became Northern Ireland and remained part of the United Kingdom; and April 12th, 1927, when the Royal and Parliamentary Titles Act established the current name, the United Kingdom of Great Britain and Northern Ireland.',
 'tz': 'Tanganyika united with Zanzibar to form the United Republic of Tanganyika and Zanzibar on April 26th, 1964. It was renamed the United Republic of Tanzania on October 29th, 1964. Earlier important dates are: December 9th, 1961, when Tanganyika became independent from United Kingdom-administered United Nations trusteeship; and December 10th, 1963, when Zanzibar became independent from the United Kingdom.',
 'us': 'It declared independence from Great Britain on July 4th, 1776. Great Britain recognized it on September 3rd, 1783.',
 'ye': 'The Republic of Yemen was established on May 22nd, 1990, when the Yemen Arab Republic (North Yemen) and the People\'s Democratic Republic of Yemen (South Yemen) merged. Earlier important dates are: November 1st, 1918, when North Yemen became independent from the Ottoman Empire; September 27th, 1962, when North Yemen became a republic; and November 30th, 1967, when South Yemen became independent from the United Kingdom.',
}

# ---- "What this means": short explanations of government terms. Each one is checked against at least two published sources.
# Sources: C = Cambridge Dictionary, W = English Wikipedia, S = Simple English Wikipedia, R = The Royal Household (royal.uk)
GLOSS = {
 'republic': ('Republic', 'A republic is a country that has no king or queen. The people hold the power, usually by electing representatives, and the leader is usually a president.', 'C W S'),
 'presidential': ('Presidential system', 'In a presidential system, a president leads the government. The president\'s job is separate from the legislature, which is the group that makes the laws.', 'W S C'),
 'parliamentary': ('Parliamentary system', 'In a parliamentary system, the leader of the government, often a prime minister, depends on the support of the parliament. The parliament is the group that makes the laws.', 'W S C'),
 'semi': ('Semi-presidential system', 'A semi-presidential system mixes the presidential and parliamentary systems. It has both a president and a prime minister, and the prime minister and cabinet answer to the legislature.', 'W S C'),
 'constitutional monarchy': ('Constitutional monarchy', 'In a constitutional monarchy, a king or queen is the official head of state, but a constitution limits their power. Laws are made by a legislature.', 'C W S'),
 'absolute monarchy': ('Absolute monarchy', 'In an absolute monarchy, one ruler, called a monarch, holds all the power. No constitution or legislature limits that ruler.', 'W S'),
 'democracy': ('Democracy', 'Democracy means the people hold the power. They either decide things directly or vote for representatives who decide for them.', 'C S W'),
 'federal': ('Federal system', 'A federation is a group of states or regions that join together under one central government. Each state or region keeps some powers to govern itself.', 'C W S'),
 'unitary': ('Unitary state', 'A unitary state is governed as one unit. The central government is the highest authority.', 'W S'),
 'communist': ('Communist state', 'A communist state has only one political party, the communist party, and that party leads the government.', 'W S'),
 'theocra': ('Theocracy', 'A theocracy is a country that is ruled by religious leaders, or one whose government is very closely tied to them.', 'C S W'),
 'authoritarian': ('Authoritarian', 'An authoritarian government demands complete obedience from people and does not allow them much freedom.', 'C W S'),
 'dictatorship': ('Dictatorship', 'In a dictatorship, one person, called a dictator, holds almost all the power.', 'C W S'),
 'military regime': ('Military regime', 'A military regime is a government run by military officers, often a group that took power by force instead of by election.', 'C W'),
 'commonwealth realm': ('Commonwealth realm', 'A Commonwealth realm is a country that has the same monarch as its head of state as the other realms. The monarch is currently the King.', 'W R'),
}
ORDER = ['semi', 'presidential', 'parliamentary', 'federal', 'unitary', 'republic', 'constitutional monarchy', 'absolute monarchy', 'democracy',
         'communist', 'theocra', 'authoritarian', 'dictatorship', 'military regime', 'commonwealth realm']

def explain(gov, gov_full):
    """Return [[heading, text, sources], ...] for the government terms found in the Factbook text."""
    s = ((gov or '') + ' ' + (gov_full or '')).lower()
    found = []
    for k in ORDER:
        if k == 'presidential' and re.search(r'semi-presidential', s) and not re.search(r'(?<!semi-)presidential', s): continue
        if k == 'federal' and not re.search(r'\bfederal|federation', s): continue
        if k == 'republic' and 'republic of cyprus' in s and s.count('republic') == 1: continue
        if k == 'semi' and 'semi-presidential' not in s: continue
        if k == 'dictatorship' and 'dictatorship' not in s: continue
        if k in s or (k == 'federal' and 'federation' in s): found.append(k)
    out = []
    for k in found[:5]:
        h, t, src = GLOSS[k]
        out.append([h, t, src.split()])
    return out

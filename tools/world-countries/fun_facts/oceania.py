# Facts for Oceania. Each fact: (code, category, text, factbook_checks, [(wikipedia_title, [checks])]).
# verify.py confirms every check string appears in the cited Factbook entry and in each Wikipedia article.
FB = 'fb'
FACTS = [
 # Australia
 ('au', 'geography', 'Australia is the world\'s smallest continent but the sixth-largest country. It is also the largest country with no land borders.', ["world's smallest continent but sixth-largest country", 'largest country without land borders'], [('Australia', ['smallest continent', 'sixth-largest'])]),
 ('au', 'geography', 'The Great Dividing Range runs along eastern Australia. It is the continent\'s longest mountain range, and all of eastern Australia\'s rivers flow out from it.', ['Great Dividing Range', 'longest mountain range'], [('Great Dividing Range', ['longest', 'watershed'])]),
 ('au', 'geography', 'Mount Kosciuszko is Australia\'s highest point, at about 7,310 feet. The lowest point is Lake Eyre, about 49 feet below sea level.', ['Mount Kosciuszko 2,228 m', 'Lake Eyre -15 m'], [('Mount Kosciuszko', ['highest'])]),
 ('au', 'nature', 'The Great Barrier Reef off Australia\'s coast is a World Heritage Site and is the largest coral reef system on Earth.', ['Great Barrier Reef (n)'], [('Great Barrier Reef', ['world\'s largest coral reef system', 'World Heritage'])]),
 ('au', 'culture', 'Australia has 21 World Heritage Sites. Five are cultural, 12 are natural, and four are mixed. They include the Great Barrier Reef and Fraser Island.', ['21 (5 cultural, 12 natural, 4 mixed)', 'Fraser Island'], [('List of World Heritage Sites in Australia', ['Great Barrier Reef'])]),
 ('au', 'economy', 'Australia is the world\'s largest net exporter of coal. Iron ore, coal, natural gas, and gold are among its top exports.', ["world's largest net exporter of coal", 'iron ore, coal, natural gas, gold'], [('Economy of Australia', ['coal', 'iron ore'])]),
 # Fiji
 ('fj', 'geography', 'Fiji is made up of 332 islands, and about 110 of them have people living on them. It also has more than 500 tiny islets.', ['332 islands, approximately 110 of which are inhabited', 'more than 500 islets'], [('Fiji', ['332 islands'])]),
 ('fj', 'geography', 'Most of Fiji\'s islands are mountainous and were formed by volcanoes. Its highest point, Tomanivi, is about 4,340 feet tall.', ['mostly mountains of volcanic origin', 'Tomanivi 1,324 m'], [('Tomanivi', ['highest'])]),
 ('fj', 'culture', 'Fiji has three official languages: English, iTaukei, and Fiji Hindi.', ['English (official), iTaukei (official), Fiji Hindi (official)'], [('Fiji', ['Fiji Hindi', 'iTaukei'])]),
 ('fj', 'nature', 'Cyclones, which are powerful tropical storms, can hit Fiji between November and January.', ['cyclonic storms can occur from November to January'], [('Fiji', ['cyclone'])]),
 # Kiribati
('ki', 'geography', 'Kiribati is the only country in the world that lies in all four hemispheres: northern, southern, eastern, and western.', ['only country in the world to fall into all four hemispheres'], [('Kiribati', ['eastern and western hemispheres', 'northern and southern hemispheres'])]),
('ki', 'geography', 'Most of Kiribati is made of low coral atolls with an average height of only about 6 feet above sea level. Rising seas are a serious worry for the islands.', ['mostly low-lying coral atolls', 'mean elevation', 'sensitive to changes in sea level'], [('Kiribati', ['atoll', 'sea level'])]),
 ('ki', 'nature', 'Banaba, an island in Kiribati, is one of the three great phosphate rock islands in the Pacific Ocean. Its highest point is only about 266 feet above sea level.', ['one of the three great phosphate rock islands', 'unnamed elevation on Banaba 81 m'], [('Banaba', ['phosphate'])]),
 ('ki', 'geography', 'Kiribati has 33 islands, and 21 of them have people living on them.', ['21 of the 33 islands are inhabited'], [('Kiribati', ['33'])]),
 # Marshall Islands
 ('mh', 'geography', 'Kwajalein Atoll in the Marshall Islands surrounds the largest lagoon in the world.', ["Kwajalein atoll surrounds the world's largest lagoon"], [('Kwajalein Atoll', ['largest lagoon'])]),
('mh', 'geography', 'The Marshall Islands are very low, made of coral limestone and sand. The average height is only about 6 feet above sea level, and the highest point is about 46 feet.', ['low coral limestone and sand islands', 'mean elevation', 'Airik Island, Maloelap Atoll 14 m'], [('Marshall Islands', ['atoll'])]),
 ('mh', 'culture', 'Almost everyone in the Marshall Islands speaks Marshallese, which is the official language. English is also official and is widely spoken as a second language.', ['Marshallese (official) 98.2%', 'English (official), widely spoken as a second language'], [('Marshallese language', ['Marshall Islands'])]),
 ('mh', 'geography', 'Ebeye, in the Marshall Islands, is one of the most crowded places in the Pacific. It is the second-largest settlement in the country.', ['one of the most densely populated locations in the Pacific'], [('Ebeye', ['densely populated'])]),
 # Micronesia
 ('fm', 'geography', 'The Federated States of Micronesia has 607 islands, grouped into four main island groups.', ['composed of four major island groups totaling 607 islands'], [('Federated States of Micronesia', ['607 islands'])]),
('fm', 'geography', 'Some of Micronesia\'s islands are tall and volcanic, and others are low coral atolls. Nanlaud on Pohnpei is the highest point at about 2,570 feet.', ['high mountainous islands to low, coral atolls', 'Nanlaud on Pohnpei 782 m'], [('Federated States of Micronesia', ['atoll', 'pohnpei'])]),
 ('fm', 'culture', 'English is the common language in Micronesia, but people also speak languages such as Chuukese, Pohnpeian, Yapese, and Kosraean.', ['English (official and common language), Chuukese, Kosrean, Pohnpeian, Yapese'], [('Federated States of Micronesia', ['Chuukese', 'Pohnpeian'])]),
('fm', 'culture', 'Nan Madol is an ancient ceremonial center built beside the island of Pohnpei, in the Federated States of Micronesia.', ['Ceremonial Center of Eastern Micronesia'], [('Nan Madol', ['pohnpei', 'ceremonial'])]),
 # Nauru
('nr', 'geography', 'Nauru is the third-smallest country in the world, after Vatican City and Monaco. It is the smallest country in the Pacific Ocean.', ['third-smallest country in the world', 'smallest country in the Pacific Ocean'], [('Nauru', ['third-smallest country in the world'])]),
 ('nr', 'geography', 'Nauru is only about 33 miles south of the equator.', ['situated just 53 km south of the equator'], [('Nauru', ['equator'])]),
 ('nr', 'nature', 'Nauru is one of the three great phosphate rock islands of the Pacific. Phosphate is a mineral used to make fertilizer.', ['one of the three great phosphate rock islands in the Pacific Ocean'], [('Nauru', ['phosphate'])]),
 ('nr', 'culture', 'Most people in Nauru speak Nauruan, a language found nowhere else. English is also widely understood and used by the government.', ['Nauruan 93% (official, a distinct Pacific Island language)', 'English 2% (widely understood'], [('Nauruan language', ['Nauru'])]),
 # New Zealand
 ('nz', 'geography', 'New Zealand has two main islands, the North Island and the South Island. The South Island is the 12th-largest island in the world.', ['consists of two main islands', 'South Island, the larger main island, is the 12th-largest island in the world'], [('South Island', ['12th-largest'])]),
 ('nz', 'geography', 'Aoraki/Mount Cook is the highest mountain in New Zealand, at about 12,220 feet. It lost about 33 feet in 1991 when part of its top fell in an avalanche of rock and ice.', ['Aoraki/Mount Cook 3,724 m', 'lost about 10 m in an avalanche'], [('Aoraki / Mount Cook', ['3,724', '1991'])]),
('nz', 'science', 'New Zealand lies along the Ring of Fire, a belt around the Pacific Ocean where about 90% of the world\'s earthquakes happen. Earthquakes are common in New Zealand, though they are usually not severe.', ['Ring of Fire', 'up to 90% of the world\'s earthquakes', 'earthquakes are common, though usually not severe'], [('Ring of Fire', ['new zealand', '90% of the world'])]),
 ('nz', 'culture', 'New Zealand has three official languages: English, Maori, and New Zealand Sign Language.', ['English (de facto official)', 'Maori (de jure official)', 'New Zealand Sign Language (de jure official)'], [('New Zealand', ['New Zealand Sign Language', 'Māori'])]),
 ('nz', 'geography', 'The Southern Alps run along the length of the South Island and divide it. The North Island has fewer high mountains but has many volcanoes.', ['divided along its length by the Southern Alps', 'North Island'], [('Southern Alps', ['South Island'])]),
 # Palau
('pw', 'geography', 'Palau is a chain of more than 300 islands in six island groups. It includes the world-famous Rock Islands.', ['six island groups totaling more than 300 islands', 'Rock Islands'], [('Palau', ['340 islands', 'rock islands'])]),
 ('pw', 'geography', 'Babeldaob, Palau\'s largest island, is high and mountainous. Many of Palau\'s other islands are low coral islands ringed by large barrier reefs.', ['high, mountainous main island of Babelthuap', 'low, coral islands usually fringed by large barrier reefs'], [('Babeldaob', ['largest island'])]),
('pw', 'nature', 'Palau\'s Rock Islands Southern Lagoon is a World Heritage Site, honored for both its nature and its culture.', ['1 (mixed)', 'Rock Islands Southern Lagoon'], [('Palau', ['world heritage site'])]),
 ('pw', 'culture', 'Palau has two main official languages, Palauan and English. A few small islands have their own official languages too, such as Sonsorolese and Tobian.', ['Palauan (official on most islands)', 'Sonsoralese is official in Sonsoral', 'Tobian is official in Tobi'], [('Palau', ['Palauan', 'Sonsorolese'])]),
 # Papua New Guinea
('pg', 'culture', 'More than 800 living languages are spoken in Papua New Guinea. That is about 12% of all the languages in the world.', ['839 living indigenous languages', 'about 12% of the world\'s total'], [('Languages of Papua New Guinea', ['840 living languages'])]),
 ('pg', 'geography', 'Mount Wilhelm is the highest point in Papua New Guinea, at about 14,790 feet.', ['Mount Wilhelm 4,509 m'], [('Mount Wilhelm', ['highest'])]),
 ('pg', 'geography', 'Papua New Guinea shares the island of New Guinea with Indonesia. One of the world\'s largest swamps lies along the island\'s southwest coast.', ['shares island of New Guinea with Indonesia', "one of world's largest swamps"], [('Papua New Guinea', ['Indonesia'])]),
 ('pg', 'science', 'Papua New Guinea lies on the Ring of Fire, so it has active volcanoes and frequent earthquakes.', ['Ring of Fire', 'active volcanism; frequent and sometimes severe earthquakes'], [('Papua New Guinea', ['Ring of Fire', 'volcano'])]),
 ('pg', 'economy', 'Papua New Guinea has gold, copper, silver, natural gas, timber, and oil.', ['gold, copper, silver, natural gas, timber, oil'], [('Economy of Papua New Guinea', ['gold', 'copper'])]),
 # Samoa
 ('ws', 'geography', 'Samoa has two main islands, Savai\'i and Upolu, plus several smaller islands. Its interior has rugged volcanic mountains.', ['two main islands (Savaii, Upolu)', 'volcanic, rugged mountains in interior'], [('Samoa', ['Savai', 'Upolu'])]),
 ('ws', 'geography', 'Mount Silisili is Samoa\'s highest point, at about 6,090 feet. It is on Savai\'i, which has a volcano that has been active in history.', ['Mount Silisili 1,857 m', 'Savai\'I Island (1,858 m) is historically active'], [('Savai\'i', ['silisili'])]),
 ('ws', 'geography', 'Samoa sits almost in the center of Polynesia, a large region of Pacific islands.', ['occupies an almost central position within Polynesia'], [('Samoa', ['Polynesia'])]),
 ('ws', 'culture', 'Samoan is a Polynesian language, and about 91% of people in Samoa speak it. English is also an official language.', ['Samoan (Polynesian) (official) 91.1%', 'English (official)'], [('Samoan language', ['Polynesian'])]),
 # Solomon Islands
 ('sb', 'nature', 'Lake Tegano, on Rennell Island in the Solomon Islands, is the largest lake in the insular Pacific. It covers about 60 square miles and was once a lagoon.', ['Lake Tegano', 'largest lake in the insular Pacific', '38,300 acres'], [('Lake Tegano', ['largest lake'])]),
 ('sb', 'nature', 'Rennell Island, in the Solomon Islands, is one of the world\'s largest raised coral atolls. A raised atoll is a coral island that was lifted up out of the sea.', ['largest raised coral atolls'], [('Rennell Island', ['raised coral atoll'])]),
 ('sb', 'culture', 'About 120 Indigenous languages are spoken in the Solomon Islands. Many people use Melanesian pidgin to talk with each other, and English is the official language.', ['120 indigenous languages', 'Melanesian pidgin', 'English (official'], [('Solomon Islands', ['Pijin', 'languages'])]),
 ('sb', 'science', 'The Solomon Islands are in a very active part of the Earth. Earthquakes, tremors, volcanic eruptions, and tsunamis happen there often.', ['geologically active region with frequent earthquakes, tremors, and volcanic activity; tsunamis'], [('Solomon Islands', ['earthquake', 'volcan'])]),
 # Tonga
 ('to', 'geography', 'The islands in the western part of Tonga are volcanic. The islands in the east are made of coral limestone and sand.', ['western islands (making up the Tongan Volcanic Arch) are all of volcanic origin', 'eastern islands are nonvolcanic and are composed of coral limestone and sand'], [('Tonga', ['volcanic', 'coral'])]),
 ('to', 'culture', 'About 85% of people in Tonga speak only Tongan at home.', ['Tongan only 85%'], [('Tongan language', ['Tonga'])]),
 ('to', 'nature', 'The volcano on Niuafo\'ou island has erupted often enough to force people to leave their homes. Tonga also has cyclones from October to April.', ["Niuafo'ou (260 m) has forced evacuations", 'cyclones (October to April)'], [('Niuafo\'ou', ['evacuat', 'volcano'])]),
 # Tuvalu
 ('tv', 'geography', 'Tuvalu is one of the smallest and most remote countries on Earth. It is made of nine coral atolls.', ['one of the smallest and most remote countries on earth', 'nine coral atolls'], [('Tuvalu', ['nine', 'atoll'])]),
 ('tv', 'geography', 'Tuvalu\'s islands are very low. The average height is only about 6 feet above sea level, and the highest point is about 16 feet.', ['mean elevation', 'unnamed location 5 m'], [('Tuvalu', ['sea level', 'highest'])]),
 ('tv', 'science', 'Because Tuvalu\'s islands are so low, they are sensitive to changes in sea level. In 1997, three cyclones hit the islands.', ['sensitive to changes in sea level', 'in 1997 there were three cyclones'], [('Tuvalu', ['sea level'])]),
 ('tv', 'culture', 'Tuvalu has two official languages, Tuvaluan and English. On the island of Nui, people also speak a language called Kiribati.', ['Tuvaluan (official), English (official), Samoan, Kiribati (on the island of Nui)'], [('Tuvaluan language', ['Tuvalu'])]),
 # Vanuatu
 ('vu', 'culture', 'Vanuatu has more than 100 Indigenous languages. Its official languages are Bislama, English, and French.', ['indigenous languages (more than 100)', 'Bislama (official', 'French (official)'], [('Languages of Vanuatu', ['Bislama'])]),
 ('vu', 'science', 'Yasur, a volcano in Vanuatu, is one of the most active volcanoes in the world. It has been erupting continuously for centuries.', ["one of the world's most active volcanoes", 'Yasur'], [('Mount Yasur', ['continuous'])]),
 ('vu', 'geography', 'Vanuatu is a Y-shaped chain of four main islands and about 80 smaller islands.', ['Y-shaped chain of four main islands and 80 smaller islands'], [('Vanuatu', ['Y-shaped'])]),
('vu', 'geography', 'Tabwemasana is the highest peak in Vanuatu, at about 6,160 feet.', ['Tabwemasana 1,877 m'], [('Mount Tabwemasana', ['highest'])]),
 ('vu', 'culture', 'Chief Roi Mata\'s Domain in Vanuatu is a World Heritage Site. It is linked to a respected chief who lived long ago.', ['1 (cultural)', 'Chief Roi Mata'], [('Chief Roi Mata\'s Domain', ['world heritage', 'chief'])]),
 # Norfolk Island
 ('nf', 'culture', 'Norfolk Island has two official languages, English and Norfolk. Norfolk is a mix of 1700s English and the Tahitian language.', ['Norfolk (official, a mixture of 18th century English and ancient Tahitian)'], [('Norfolk Island', ['norfuk', 'Tahitian'])]),
 ('nf', 'geography', 'Most of Norfolk Island\'s 20-mile coastline is nearly unreachable cliffs. Boats can reach land at only one small spot in the south, on Sydney Bay.', ['almost inaccessible cliffs', 'Sydney Bay'], [('Norfolk Island', ['cliffs'])]),
 ('nf', 'nature', 'Norfolk Island is a volcanic island. Its highest point, Mount Bates, is about 1,050 feet tall.', ['volcanic island', 'Mount Bates 319 m'], [('Mount Bates', ['highest'])]),
 # Wallis and Futuna
 ('wf', 'geography', 'Wallis and Futuna are two groups of volcanic islands, and both are ringed by coral reefs. Wallis has several crater lakes.', ['both island groups have fringing reefs', 'Wallis contains several prominent crater lakes'], [('Wallis and Futuna', ['crater'])]),
 ('wf', 'culture', 'Most people in Wallis and Futuna speak Wallisian or Futunian, which are Polynesian languages. French is the official language.', ['Wallisian (indigenous Polynesian language)', 'Futunian', 'French (official)'], [('Wallis and Futuna', ['Wallisian', 'Futunian'])]),
 # French Polynesia
 ('pf', 'geography', 'French Polynesia has five island groups. Four are volcanic, and one is made of coral.', ['includes five archipelagoes: four volcanic', 'one coral'], [('French Polynesia', ['five archipelagos'])]),
 ('pf', 'geography', 'The Tuamotu Archipelago in French Polynesia is the largest group of atolls in the world, with 78 atolls.', ['Tuamotu Archipelago forms the largest group of atolls in the world -- 78 in total'], [('Tuamotu', ['largest'])]),
 ('pf', 'geography', 'Mont Orohena on Tahiti is the highest point in French Polynesia, at about 7,350 feet.', ['Mont Orohena 2,241 m'], [('Mount Orohena', ['highest'])]),
 ('pf', 'culture', 'French is the official language of French Polynesia. About 20% of people speak Tahitian.', ['French (official) 73.5%', 'Tahitian 20.1%'], [('Tahitian language', ['French Polynesia'])]),
 # New Caledonia
 ('nc', 'economy', 'New Caledonia has large amounts of nickel in the ground. It also has chrome, iron, cobalt, manganese, gold, and copper.', ['nickel, chrome, iron, cobalt, manganese'], [('New Caledonia', ['nickel'])]),
 ('nc', 'geography', 'The main island of New Caledonia is one of the largest islands in the Pacific Ocean. The territory also includes the Loyalty Islands and many small atolls.', ['one of the largest in the Pacific Ocean', 'archipelago of Iles Loyaut'], [('New Caledonia', ['Loyalty Islands'])]),
 ('nc', 'culture', 'People in New Caledonia speak French, which is the official language, and 33 Melanesian and Polynesian languages.', ['French (official), 33 Melanesian-Polynesian dialects'], [('New Caledonia', ['French', 'Kanak'])]),
 # Niue
 ('nu', 'geography', 'Niue is one of the world\'s largest coral islands. A coral reef surrounds it, with only one major gap.', ["one of world's largest coral islands", 'only major break in the surrounding coral reef'], [('Niue', ['coral'])]),
 ('nu', 'geography', 'Niue has steep limestone cliffs along its coast and a high plateau in the middle.', ['steep limestone cliffs along coast, central plateau'], [('Niue', ['limestone'])]),
 ('nu', 'culture', 'Niuean is a Polynesian language closely related to Tongan and Samoan. It is an official language of Niue, along with English.', ['Niuean 46% (official, a Polynesian language closely related to Tongan and Samoan)'], [('Niuean language', ['Polynesian'])]),
 # Cook Islands
 ('ck', 'geography', 'The Cook Islands have two parts. The northern islands are low coral atolls, and the southern islands are hilly and volcanic.', ['low coral atolls in north; volcanic, hilly islands in south'], [('Cook Islands', ['atoll', 'volcanic'])]),
 ('ck', 'geography', 'Rarotonga is the largest of the Cook Islands, at about 26 square miles. Most people in the Cook Islands live in the southern islands.', ['Rarotonga, at 67 sq km', 'where most of the population lives'], [('Rarotonga', ['largest'])]),
 ('ck', 'culture', 'The Cook Islands have two official languages, English and Cook Islands Maori.', ['English (official)', 'Cook Islands Maori (Rarotongan) (official)'], [('Cook Islands', ['Cook Islands Māori'])]),
 # Pitcairn Islands
 ('pn', 'geography', 'Only one island in the Pitcairn Islands has people living on it. It has no port or natural harbor, so supplies come in by longboat from ships anchored offshore.', ['only the larger island of Pitcairn is inhabited', 'no port or natural harbor', 'longboat'], [('Pitcairn Islands', ['longboat'])]),
 ('pn', 'culture', 'People on the Pitcairn Islands speak English and Pitkern. Pitkern is a mix of an 1700s English dialect and a Tahitian dialect.', ['Pitkern (mixture of an 18th century English dialect and a Tahitian dialect)'], [('Pitkern language', ['Tahitian'])]),
 ('pn', 'nature', 'Pitcairn is a rugged volcanic island with a rocky coast and cliffs. Its people make handicrafts from the wood of the miro tree.', ['rugged volcanic formation; rocky coastline with cliffs', 'miro trees (used for handicrafts)'], [('Pitcairn Islands', ['miro'])]),
 # Northern Mariana Islands
 ('mp', 'science', 'The northern islands of the Northern Mariana Islands are volcanic, and several have active volcanoes. The southern islands are limestone with coral reefs around them.', ['southern islands in this north-south trending archipelago are limestone', 'northern islands are volcanic, with active volcanoes on several islands'], [('Northern Mariana Islands', ['volcan', 'limestone'])]),
 ('mp', 'nature', 'Agrihan Volcano is the highest point in the Northern Mariana Islands, at about 3,170 feet.', ['Agrihan Volcano 965 m'], [('Agrihan', ['highest'])]),
 ('mp', 'culture', 'Chamorro, English, and Carolinian are official languages in the Northern Mariana Islands.', ['Chamorro (official)', 'English (official)', 'Carolinian (official)'], [('Northern Mariana Islands', ['Chamorro', 'Carolinian'])]),
 # Guam
 ('gu', 'geography', 'Guam is the largest island in Micronesia. It is also the largest and southernmost island in the Mariana Islands.', ['largest and southernmost island in the Mariana Islands archipelago and the largest island in Micronesia'], [('Guam', ['largest island in Micronesia'])]),
 ('gu', 'geography', 'Mount Lamlam is the highest point on Guam, at about 1,330 feet. Guam is a volcanic island ringed by coral reefs.', ['Mount Lamlam 406 m', 'volcanic origin, surrounded by coral reefs'], [('Mount Lamlam', ['406 m'])]),
 ('gu', 'culture', 'People on Guam speak English, Filipino, Chamorro, and other languages. Chamorro is the Indigenous language of Guam.', ['English 43.3%, Filipino 24.9%, Chamorro 16%'], [('Guam', ['Chamorro'])]),
 # American Samoa
 ('as', 'geography', 'Pago Pago Harbor in American Samoa is one of the best natural deepwater harbors in the South Pacific. Mountains shield it from strong winds.', ['one of the best natural deepwater harbors in the South Pacific Ocean'], [('Pago Pago Harbor', ['harbor'])]),
 ('as', 'geography', 'American Samoa has five volcanic islands and two coral atolls, Rose Atoll and Swains Island.', ['five volcanic islands with rugged peaks and limited coastal plains, two coral atolls (Rose Atoll, Swains Island)'], [('American Samoa', ['Rose Atoll', 'Swains Island'])]),
 ('as', 'geography', 'Lata Mountain on Ta\'u is the highest point in American Samoa, at about 3,160 feet.', ['Lata Mountain 964 m'], [('Lata Mountain', ['highest'])]),
]

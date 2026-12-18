# Facts for South America. Each fact: (code, category, text, factbook_checks, [(wikipedia_title, [checks])]).
# verify.py confirms every check string appears in the cited Factbook entry and in each cited Wikipedia article.
FB = 'fb'
FACTS = [
 # Argentina
 ('ar', 'geography', 'Cerro Aconcagua in Argentina is the tallest mountain in South America. At more than 22,800 feet, it is also the tallest mountain in the Western Hemisphere.', ['highest point in South America', "Western Hemisphere's tallest mountain"], [('Aconcagua', ['highest mountain outside Asia', '6,96'])]),
 ('ar', 'geography', 'Iguazú Falls, on the border of Argentina and Brazil, is the largest waterfall system in the world.', ["world's largest waterfalls system"], [('Iguazu Falls', ['largest waterfall system'])]),
 ('ar', 'geography', 'Argentina is the second-largest country in South America. Only Brazil is bigger.', ['second-largest country in South America (after Brazil)'], [('Argentina', ['second-largest'])]),
 ('ar', 'culture', 'Spanish is Argentina\'s official language. Some people in Argentina also speak Indigenous languages, including Quechua, Guarani, and Mapudungun.', ['Spanish (official)', 'Quechua, Guarani, Mapudungun'], [('Languages of Argentina', ['Quechua', 'Guaraní'])]),
 ('ar', 'culture', 'Argentina has 12 World Heritage Sites. Seven are cultural and five are natural. They include Iguazú National Park, Los Glaciares National Park, and the Quebrada de Humahuaca.', ['12 (7 cultural, 5 natural)', 'Los Glaciares National Park', 'Quebrada de Humahuaca'], [('List of World Heritage Sites in Argentina', ['12 World Heritage Sites', 'Los Glaciares']), ('Iguazú National Park', ['World Heritage'])]),
 # Bolivia
 ('bo', 'geography', 'Lake Titicaca, which Bolivia shares with Peru, is the world\'s highest navigable lake. It sits about 12,500 feet above sea level.', ["world's highest navigable lake (elevation 3,805 m)"], [('Lake Titicaca', ['highest navigable lake'])]),
 ('bo', 'geography', 'Bolivia is landlocked, which means it has no coast on an ocean.', ['landlocked'], [('Bolivia', ['landlocked'])]),
 ('bo', 'culture', 'Spanish and all of Bolivia\'s Indigenous languages are official languages. Quechua, Aymara, and Guarani are among them.', ['Spanish and all Indigenous languages are official', 'Quechua (official)', 'Aymara (official)', 'Guarani (official)'], [('Languages of Bolivia', ['Quechua', 'Aymara', 'Guaraní'])]),
 ('bo', 'nature', 'Bolivia has lithium, tin, natural gas, zinc, silver, and gold in the ground.', ['lithium, tin, natural gas, petroleum, zinc, tungsten, antimony, silver, iron, lead, gold'], [('Bolivia', ['lithium', 'tin', 'silver'])]),
 ('bo', 'geography', 'Nevado Sajama, at about 21,500 feet, is the highest point in Bolivia.', ['Nevado Sajama 6,542 m'], [('Sajama', ['highest'])]),
 # Brazil
 ('br', 'geography', 'Brazil is the largest country in South America and in the Southern Hemisphere.', ['largest country in South America and in the Southern Hemisphere'], [('Brazil', ['largest country in South America'])]),
 ('br', 'geography', 'The Amazon River flows through Brazil and is about 4,000 miles long.', ['Amazon river mouth', '6,400 km'], [('Amazon River', ['6,400'])]),
 ('br', 'nature', 'The Pantanal, the world\'s largest tropical wetland, stretches across the west-central part of Brazil.', ["Pantanal, the world's largest tropical wetland"], [('Pantanal', ['largest tropical wetland'])]),
 ('br', 'geography', 'Brazil shares a border with every South American country except Chile and Ecuador.', ['shares common boundaries with every South American country except Chile and Ecuador'], [('Brazil', ['Ecuador', 'Chile'])]),
 ('br', 'culture', 'Portuguese is Brazil\'s official language and the language most people speak. Spanish is used in border areas and taught in schools.', ['Portuguese (official and most widely spoken language)', 'Spanish (border areas and schools)'], [('Brazil', ['Portuguese'])]),
 # Chile
 ('cl', 'geography', 'Chile is the longest country from north to south in the world. It stretches across 39 degrees of latitude.', ['longest country north-to-south in the world, extending across 39 degrees of latitude'], [('Chile', ['longest'])]),
 ('cl', 'nature', 'The Atacama Desert in northern Chile is the driest desert in the world.', ['Atacama Desert in the north of Chile is the driest desert in the world'], [('Atacama Desert', ['driest'])]),
 ('cl', 'geography', 'Ojos del Salado, on the border between Chile and Argentina, is the highest volcano in the world. It is about 22,600 feet tall.', ['Nevado Ojos del Salado 6,893 m (highest volcano in the world)'], [('Ojos del Salado', ['highest volcano', 'Argentina'])]),
 ('cl', 'science', 'Chile is part of the Ring of Fire, a belt around the Pacific Ocean. The Ring of Fire has most of the world\'s volcanoes and about 90% of its earthquakes.', ['Ring of Fire', 'up to 90% of the world\'s earthquakes'], [('Ring of Fire', ['90%', 'two-thirds'])]),
 ('cl', 'economy', 'Copper is Chile\'s biggest export. In 2023, copper ore and refined copper were its top two exports by value.', ['copper ore, refined copper'], [('Chile', ['copper'])]),
 # Colombia
 ('co', 'geography', 'Colombia is the only South American country with coastlines on both the Pacific Ocean and the Caribbean Sea.', ['only South American country with coastlines on both the North Pacific Ocean and Caribbean Sea'], [('Colombia', ['Pacific', 'Caribbean'])]),
 ('co', 'economy', 'Coffee is one of Colombia\'s top five exports. The Coffee Cultural Landscape of Colombia is a World Heritage Site.', ['coffee', 'Coffee Cultural Landscape of Colombia'], [('Coffee Cultural Landscape of Colombia', ['World Heritage'])]),
 ('co', 'culture', 'Colombia has 65 Indigenous languages. Almost everyone speaks Spanish, which is the official language.', ['65 indigenous languages exist', 'Spanish (official) 98.9%'], [('Languages of Colombia', ['sixty-five'])]),
 ('co', 'nature', 'Colombia\'s natural resources include petroleum, natural gas, coal, gold, and emeralds.', ['petroleum, natural gas, coal, iron ore, nickel, gold, copper, emeralds'], [('Colombia', ['emerald', 'coal'])]),
 # Ecuador
 ('ec', 'science', 'Because Earth bulges at the equator, the point on Earth\'s surface that is farthest from the center of the Earth is the top of Mount Chimborazo in Ecuador, not Mount Everest. Everest is still the highest peak above sea level.', ['highest point on the planet farthest from its center is Mount Chimborazo', 'Mount Everest, which is merely the highest peak above sea level'], [('Chimborazo', ['farthest'])]),
 ('ec', 'geography', 'Cotopaxi, a volcano in the Andes of Ecuador, is the highest active volcano in the world.', ['Cotopaxi in the Andes is highest active volcano in world'], [('Cotopaxi', ['highest'])]),
 ('ec', 'nature', 'The Galápagos Islands in Ecuador are a World Heritage Site.', ['Galápagos Islands (n)'], [('Galápagos Islands', ['World Heritage'])]),
 ('ec', 'economy', 'Crude petroleum, shellfish, bananas, fish, and gold were Ecuador\'s top five exports by value in 2023.', ['crude petroleum, shellfish, bananas, fish, gold'], [('Economy of Ecuador', ['banana'])]),
 ('ec', 'geography', 'Ecuador\'s climate is tropical along the coast and in the Amazon jungle lowlands. It becomes cooler inland at higher elevations.', ['tropical along coast, becoming cooler inland at higher elevations; tropical in Amazonian jungle lowlands'], [('Ecuador', ['Amazon'])]),
 # Guyana
 ('gy', 'geography', 'Guyana is the third-smallest country in South America, after Suriname and Uruguay. It has some of the largest unspoiled rainforests on the continent.', ['third-smallest country in South America after Suriname and Uruguay', 'largest unspoiled rainforests'], [('Guyana', ['rainforest'])]),
 ('gy', 'culture', 'English is the official language of Guyana. People there also speak Guyanese Creole, Amerindian languages, and Indian languages.', ['English (official)', 'Guyanese Creole', 'Amerindian languages', 'Indian languages'], [('Guyana', ['English'])]),
 ('gy', 'nature', 'The hoatzin, also called the Canje pheasant, is the national bird of Guyana.', ['Canje pheasant (hoatzin)'], [('Guyana', ['hoatzin', 'national bird'])]),
 ('gy', 'history', 'Guyana was a Dutch colony in the 17th century and had become a British possession by 1815. It became independent from the United Kingdom in 1966.', ['Originally a Dutch colony in the 17th century, by 1815 Guyana had become a British possession', 'independence from the UK in 1966'], [('Guyana', ['Dutch', '1966'])]),
 # Paraguay
 ('py', 'geography', 'Paraguay is landlocked. It lies between Argentina, Bolivia, and Brazil.', ['landlocked; lies between Argentina, Bolivia, and Brazil'], [('Paraguay', ['landlocked'])]),
 ('py', 'culture', 'Spanish and Guarani are both official languages in Paraguay. About 46% of people speak both, and about 34% speak only Guarani.', ['Spanish (official) and Guarani (official) 46.3%, only Guarani 34%'], [('Languages of Paraguay', ['Guaraní'])]),
 ('py', 'economy', 'Electricity is one of Paraguay\'s top five exports. The others are soybeans, beef, corn, and soybean meal.', ['soybeans, beef, electricity, corn, soybean meal'], [('Economy of Paraguay', ['electricity'])]),
 ('py', 'history', 'Paraguay became independent from Spain in 1811 with the help of neighboring states.', ['independence from Spain in 1811 with the help of neighboring states'], [('Paraguay', ['1811'])]),
 # Peru
 ('pe', 'geography', 'A remote slope of Nevado Mismi, a peak in Peru that is 17,441 feet tall, is the ultimate source of the Amazon River.', ['Nevado Mismi, a 5,316-m (17,441-ft) peak, is the ultimate source of the Amazon River'], [('Amazon River', ['Mismi'])]),
 ('pe', 'history', 'Peru was the center of several Andean civilizations. The most famous was the Inca. Spanish conquistadors captured the Inca empire in 1533.', ['most notably that of the Incas whose empire was captured by Spanish conquistadors in 1533'], [('Inca Empire', ['1533'])]),
 ('pe', 'culture', 'Peru has 13 World Heritage Sites. They include Machu Picchu, Cuzco, and the Lines and Geoglyphs of Nazca.', ['13 (9 cultural, 2 natural, 2 mixed)', 'Machu Picchu', 'Lines and Geoglyphs of Nazca'], [('Machu Picchu', ['World Heritage']), ('Nazca Lines', ['World Heritage'])]),
 ('pe', 'nature', 'The vicuña, a relative of the llama, is a national symbol of Peru.', ['vicuna (a camelid related to the llama)'], [('Vicuña', ['national animal of Peru'])]),
 ('pe', 'culture', 'Spanish, Quechua, and Aymara are all official languages in Peru.', ['Spanish (official)', 'Quechua (official)', 'Aymara (official)'], [('Languages of Peru', ['Quechua', 'Aymara'])]),
 # Suriname
 ('sr', 'geography', 'Suriname is the smallest independent country on the South American continent. It is mostly tropical rainforest.', ['smallest independent country on the South American continent; mostly tropical rainforest'], [('Suriname', ['smallest'])]),
 ('sr', 'culture', 'Dutch is the official language of Suriname. People there also speak English, Sranang Tongo, Caribbean Hindustani, and Javanese.', ['Dutch (official)', 'Sranang Tongo', 'Caribbean Hindustani', 'Javanese'], [('Suriname', ['Dutch', 'Javanese'])]),
 ('sr', 'history', 'Suriname became a Dutch colony in 1667. After African slavery ended in 1863, workers were brought in from India and Java. The Netherlands granted independence in 1975.', ['Suriname became a Dutch colony in 1667', 'abolition of African slavery in 1863, workers were brought in from India and Java', 'independence in 1975'], [('Suriname', ['1667', '1975'])]),
 ('sr', 'culture', 'The Central Suriname Nature Reserve and the Historic Inner City of Paramaribo are World Heritage Sites.', ['Central Suriname Nature Reserve', 'Historic Inner City of Paramaribo'], [('Paramaribo', ['World Heritage']), ('Central Suriname Nature Reserve', ['World Heritage'])]),
 # Uruguay
 ('uy', 'geography', 'Uruguay is the second-smallest country in South America, after Suriname.', ['second-smallest South American country (after Suriname)'], [('Uruguay', ['second-smallest'])]),
 ('uy', 'history', 'Spain founded Montevideo in 1726 as a military stronghold. It became an important center of trade because it has a natural harbor.', ['founded the city of Montevideo in modern-day Uruguay in 1726 as a military stronghold', 'natural harbor'], [('Montevideo', ['1726'])]),
 ('uy', 'history', 'Uruguay declared its independence in 1825 and won its freedom in 1828 after a three-year struggle.', ['declared its independence in 1825 and secured its freedom in 1828 after a three-year struggle'], [('Uruguay', ['1825', '1828'])]),
 ('uy', 'economy', 'Wood pulp, beef, milk, rice, and wood were Uruguay\'s top five exports by value in 2023.', ['wood pulp, beef, milk, rice, wood'], [('Economy of Uruguay', ['beef'])]),
 # Venezuela
 ('ve', 'nature', 'Tepuis are huge, flat-topped mountains in Venezuela. Because they are so isolated, they are home to plants and animals found nowhere else.', ['tepuis are the massive table-top mountains', 'unique endemic plant and animal species'], [('Tepui', ['endemic', 'table'])]),
 ('ve', 'geography', 'Angel Falls in Venezuela is the world\'s highest waterfall. It drops 3,212 feet from Auyán-tepui.', ["Angel Falls, the world's highest (979 m; 3,212 ft) that drops from Auyan Tepui"], [('Angel Falls', ['979'])]),
 ('ve', 'geography', 'Pico Bolívar, at about 16,300 feet, is the highest point in Venezuela.', ['Pico Bolivar 4,978 m'], [('Pico Bolívar', ['highest'])]),
 ('ve', 'nature', 'Lake Maracaibo, in northwestern Venezuela, covers about 5,000 square miles.', ['Lago de Maracaibo - 13,010 sq km'], [('Lake Maracaibo', ['Venezuela', '13,'])]),
 ('ve', 'economy', 'Venezuela has petroleum, natural gas, iron ore, gold, and bauxite. Crude petroleum was its top export in 2023.', ['petroleum, natural gas, iron ore, gold, bauxite', 'crude petroleum'], [('Economy of Venezuela', ['oil'])]),
 # Falkland Islands
 ('fk', 'history', 'An English navigator first sighted the Falkland Islands in 1592. The first landing was in 1690, and the first settlement, a French one, was founded in 1764.', ['first sighted by an English navigator in 1592', 'first landing (English) did not occur until almost a century later in 1690', 'first settlement (French) was not established until 1764'], [('History of the Falkland Islands', ['1592', '1764']), ('Falkland Islands', ['1690'])]),
 ('fk', 'geography', 'The Falkland Islands have a cold, windy climate. Rain falls on more than half of the days in the year.', ['cold marine; strong westerly winds', 'rain occurs on more than half of days in year'], [('Falkland Islands', ['wind'])]),
 ('fk', 'economy', 'Shellfish, fish, wool, and sheep and goat meat are the Falkland Islands\' main exports.', ['shellfish, fish, wool, sheep and goat meat'], [('Economy of the Falkland Islands', ['wool'])]),
 ('fk', 'geography', 'Mount Usborne, at about 2,300 feet, is the highest point in the Falkland Islands.', ['Mount Usborne 705 m'], [('Mount Usborne', ['highest'])]),
]

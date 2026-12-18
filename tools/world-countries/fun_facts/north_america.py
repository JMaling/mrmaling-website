# Facts for North America. Each fact: (code, category, text, factbook_checks, [(wikipedia_title, [checks])]).
# verify.py confirms every check string appears in the cited Factbook entry and in each cited Wikipedia article.
FB = 'fb'
FACTS = [
 # Antigua and Barbuda
 ('ag', 'history', "Nelson's Dockyard in Antigua is a World Heritage Site. It was once a base for the British Royal Navy.", ['Antigua Naval Dockyard'], [("Nelson's Dockyard", ['World Heritage', 'Royal Navy'])]),
 ('ag', 'geography', 'The highest point in Antigua and Barbuda is Mount Obama, which is about 1,300 feet tall.', ['Mount Obama 402'], [('Boggy Peak', ['Obama', 'highest'])]),
 ('ag', 'science', 'Hurricane season in Antigua and Barbuda runs from July to October. Storms and hurricanes can happen then.', ['hurricanes and tropical storms (July to October)'], [('Antigua and Barbuda', ['hurricane'])]),
 ('ag', 'culture', "English is the official language of Antigua and Barbuda. Many people also speak Antiguan Creole, which is based on English.", ['English (official)', 'Antiguan Creole'], [('Antigua and Barbuda', ['creole'])]),
 # Bahamas
 ('bs', 'history', 'Lucayan Indians lived on the Bahama islands when Christopher Columbus first landed in the New World in 1492.', ['Lucayan Indians inhabited the Bahama islands', 'COLUMBUS'], [('Bahamas', ['Lucayan', 'Columbus'])]),
 ('bs', 'geography', 'The highest point in the Bahamas is on Cat Island and is only about 200 feet above sea level.', ['Cat Island 64 m'], [('Cat Island, Bahamas', ['highest'])]),
 ('bs', 'science', 'The Gulf Stream is a warm ocean current. Its warm water helps keep the weather in the Bahamas mild.', ['moderated by warm waters of Gulf Stream'], [('Bahamas', ['Gulf Stream'])]),
 ('bs', 'nature', 'The Bahamas has natural resources such as salt and aragonite, a mineral found in the sand on the sea floor.', ['salt, aragonite'], [('Aragonite', ['bahamas', 'seabed'])]),
 # Barbados
 ('bb', 'history', 'Historic Bridgetown and its Garrison in Barbados is a World Heritage Site.', ['1 (cultural)', 'Bridgetown', 'Garrison'], [('Bridgetown', ['World Heritage'])]),
 ('bb', 'history', 'Nobody lived on Barbados when the British settled it in 1627. Sugar became the main crop on the island.', ['uninhabited when first settled by the British in 1627', 'sugar'], [('Barbados', ['1627', 'sugar'])]),
 ('bb', 'culture', 'Most people in Barbados speak English. In casual talk, many use Bajan, a language based on English.', ['Bajan'], [('Barbadian Creole', ['Bajan'])]),
 ('bb', 'geography', 'Barbados is mostly flat and rises gently to a central highland. Its highest point, Mount Hillaby, is only about 1,100 feet tall.', ['Mount Hillaby 336', 'rises gently to central highland'], [('Mount Hillaby', ['highest'])]),
 # Belize
 ('bz', 'geography', 'Belize is the only country in Central America with no coastline on the Pacific Ocean.', ['only country in Central America without a coastline on the North Pacific Ocean'], [('Belize', ['Pacific'])]),
 ('bz', 'nature', "Belize has a huge barrier reef along its coast. The Belize Barrier Reef is a natural World Heritage Site.", ['Barrier Reef', '1 (natural)'], [('Belize Barrier Reef', ['World Heritage'])]),
 ('bz', 'culture', 'English is the official language of Belize. Many people also speak Spanish, Creole, Maya languages, German, or Garifuna.', ['English 62.9% (official)', 'Spanish 56.6%', 'Garifuna'], [('Belize', ['Garifuna', 'Spanish'])]),
 ('bz', 'history', 'Several Maya city-states were in Belize until they declined about 1,000 years ago.', ['Mayan city states'], [('Belize', ['Maya'])]),
 ('bz', 'geography', "Doyle's Delight is the highest point in Belize. It is about 3,700 feet tall.", ["Doyle's Delight 1,124"], [("Doyle's Delight", ['highest'])]),
 # Canada
 ('ca', 'geography', 'Canada and the United States share the longest international border in the world.', ["world's longest international border"], [('Canada–United States border', ['longest'])]),
 ('ca', 'geography', 'Canada has the longest coastline of any country, at more than 125,000 miles. Its Arctic islands add a lot to that total, since there are more than 36,000 of them.', ['202,080 km', '36,563 islands'], [('Canada', ['longest coastline'])]),
 ('ca', 'geography', 'Mount Logan, in the Yukon, is the highest mountain in Canada. It is about 19,500 feet tall.', ['Mount Logan 5,959'], [('Mount Logan', ['highest mountain in Canada'])]),
 ('ca', 'culture', 'Canada has two official languages, English and French.', ['English (official)', 'French (official)'], [('Canada', ['official languages'])]),
 ('ca', 'culture', 'The maple leaf and the beaver are national symbols of Canada. A red maple leaf is in the middle of the flag.', ['maple leaf, beaver', 'maple leaf is a national symbol'], [('National symbols of Canada', ['beaver', 'maple leaf'])]),
 # Costa Rica
 ('cr', 'history', "Costa Rica has no army. The country's constitution got rid of its armed forces in 1949.", ['armed forces were constitutionally abolished in 1949'], [('Costa Rica', ['abolished', '1949'])]),
 ('cr', 'geography', 'Cerro Chirripó is the highest mountain in Costa Rica. It is about 12,500 feet tall.', ['Cerro Chirripo 3,819'], [('Chirripó National Park', ['highest'])]),
 ('cr', 'science', 'Costa Rica has more than 100 volcanic cones. Several of them are major active volcanoes.', ['over 100 volcanic cones'], [('Costa Rica', ['volcano'])]),
 ('cr', 'science', 'In 1968, the Arenal volcano erupted and destroyed the town of Tabacón.', ['Arenal', '1968 eruption destroyed the town of Tabacon'], [('Arenal Volcano', ['1968'])]),
 ('cr', 'economy', "Costa Rica's top exports include medical instruments, bananas, and other tropical fruits.", ['medical instruments', 'bananas', 'tropical fruits'], [('Economy of Costa Rica', ['medical', 'banana'])]),
 # Cuba
 ('cu', 'geography', 'Pico Turquino is the highest mountain in Cuba. It is about 6,500 feet tall.', ['Pico Turquino 1,974'], [('Pico Turquino', ['highest'])]),
 ('cu', 'nature', 'Nickel is an important natural resource in Cuba. Nickel products are also one of the things Cuba sells to other countries.', ['cobalt, nickel, iron ore', 'tobacco, nickel'], [('Economy of Cuba', ['nickel'])]),
 ('cu', 'culture', 'Cuba has 9 World Heritage Sites. Seven are cultural and two are natural.', ['9 (7 cultural, 2 natural)'], [('List of World Heritage Sites in Cuba', ['World Heritage'])]),
 ('cu', 'science', 'Cuba gets about one hurricane every other year, on average. The hurricanes usually hit the east coast from August to November.', ['averages about one hurricane every other year'], [('Cuba', ['hurricane'])]),
 # Dominica
 ('dm', 'nature', 'Dominica is known as the "Nature Island" of the Caribbean. It has lush forests and lots of plants and animals, and many of them are protected in parks.', ['The Nature Island of the Caribbean'], [('Dominica', ['Nature Island'])]),
 ('dm', 'geography', 'Boiling Lake in Dominica is in a volcanic area called the Valley of Desolation. Hikers can visit both places.', ['Boiling Lake', 'Valley of Desolation'], [('Boiling Lake', ['Valley of Desolation'])]),
 ('dm', 'history', 'Dominica was the last Caribbean island to be colonized by Europeans. The Kalinago people, also called the Caribs, fiercely resisted them.', ['last of the Caribbean islands to be colonized by Europeans', 'Kalinago'], [('Dominica', ['Kalinago'])]),
 ('dm', 'geography', "Dominica's highest point, Morne Diablotins, is about 4,750 feet tall. The island's mountains are volcanic.", ['Morne Diablotins 1,447', 'mountains of volcanic origin'], [('Morne Diablotins', ['highest'])]),
 # Dominican Republic
 ('do', 'geography', 'The Dominican Republic and Haiti share the island of Hispaniola.', ['Hispaniola'], [('Hispaniola', ['Dominican Republic', 'Haiti'])]),
 ('do', 'geography', 'Pico Duarte is the highest mountain in the Dominican Republic. It is more than 10,000 feet tall.', ['Pico Duarte 3,098'], [('Pico Duarte', ['highest'])]),
 ('do', 'geography', 'Lago Enriquillo is the lowest point in the Dominican Republic. It is more than 100 feet below sea level.', ['Lago Enriquillo -46'], [('Lake Enriquillo', ['below sea level'])]),
 ('do', 'history', 'The Taino people lived on the island of Hispaniola before Europeans arrived. They divided the island into five chiefdoms.', ['Taino', 'five chiefdoms'], [('Taíno', ['Hispaniola', 'chiefdoms'])]),
 ('do', 'culture', 'The Colonial City of Santo Domingo is a World Heritage Site in the Dominican Republic.', ['Colonial City of Santo Domingo'], [('Santo Domingo', ['World Heritage'])]),
 # El Salvador
 ('sv', 'geography', 'El Salvador is the smallest country in Central America. It is also the only one with no coast on the Caribbean Sea.', ['smallest Central American country and only one without a coastline on the Caribbean Sea'], [('El Salvador', ['smallest', 'Caribbean'])]),
 ('sv', 'science', 'El Salvador has many volcanoes, including Izalco and Santa Ana.', ['Izalco', 'Santa Ana'], [('El Salvador', ['volcano']), ('Izalco Volcano', ['Izalco'])]),
 ('sv', 'culture', 'Joya de Cerén in El Salvador is a World Heritage Site. It is an ancient village that was buried by volcanic ash.', ['Joya de Cerén Archaeological Site'], [('Joya de Cerén', ['World Heritage', 'ash'])]),
 ('sv', 'culture', 'Spanish is the official language of El Salvador. Some Indigenous people also speak Nawat.', ['Spanish (official)', 'Nawat'], [('Nawat language', ['El Salvador'])]),
 # Grenada
 ('gd', 'economy', 'Grenada is a major spice exporter, and nutmeg is one of its top exports. It is also known as the Island of Spice.', ['major spice exporter', 'nutmeg'], [('Grenada', ['island of spice', 'nutmeg'])]),
 ('gd', 'science', "Kick 'em Jenny is an active underwater volcano. It sits about 5 miles north of Grenada.", ["Kick 'em Jenny", '5 mi'], [("Kick 'em Jenny", ['submarine volcano'])]),
 ('gd', 'geography', 'Mount Saint Catherine is the highest point in Grenada. It is a volcano about 2,750 feet tall.', ['Mount Saint Catherine (840 m)'], [('Mount St. Catherine', ['highest'])]),
 # Guatemala
 ('gt', 'geography', 'Volcán Tajumulco is the highest point in Central America. It is about 13,800 feet tall.', ['Volcan Tajumulco (highest point in Central America) 4,220'], [('Tajumulco (volcano)', ['highest'])]),
 ('gt', 'history', 'Tikal National Park in Guatemala is a World Heritage Site. It protects the ruins of an ancient Maya city in the rain forest.', ['Tikal National Park (m)'], [('Tikal', ['Maya', 'World Heritage'])]),
 ('gt', 'culture', "About 3 out of every 10 people in Guatemala speak a Maya language, such as Q'eqchi', K'iche', or Mam.", ["Maya languages 29.7%", "Q'eqchi", "K'iche", 'Mam'], [('Languages of Guatemala', ['mayan languages are spoken'])]),
 ('gt', 'economy', "Garments, bananas, and coffee are among Guatemala's top exports.", ['garments, bananas, coffee'], [('Economy of Guatemala', ['coffee', 'banana'])]),
 # Haiti
 ('ht', 'history', 'Haiti was the first country in the world led by former slaves.', ['first country in the world led by former slaves'], [('Haiti', ['first', 'Haitian Revolution'])]),
 ('ht', 'culture', 'Both French and Haitian Creole are official languages in Haiti.', ['French (official)', 'Creole (official)'], [('Haiti', ['Haitian Creole', 'French'])]),
 ('ht', 'geography', 'Pic la Selle is the highest mountain in Haiti. It is about 8,800 feet tall.', ['Pic la Selle 2,674'], [('Pic la Selle', ['highest'])]),
 ('ht', 'history', 'The National History Park in northern Haiti is a World Heritage Site. It includes the Citadel, Sans-Souci Palace, and the Ramiers buildings.', ['National History Park', 'Citadel, Sans Souci, Ramiers'], [('Citadelle Laferrière', ['World Heritage'])]),
 # Honduras
 ('hn', 'history', 'The Maya site of Copán in Honduras is a World Heritage Site.', ['Maya Site of Copan'], [('Copán', ['Maya', 'World Heritage'])]),
 ('hn', 'nature', 'The Río Plátano Biosphere Reserve in Honduras is a natural World Heritage Site.', ['Río Plátano Biosphere Reserve'], [('Río Plátano Biosphere Reserve', ['World Heritage'])]),
 ('hn', 'geography', "Cerro Las Minas is the highest point in Honduras. It is about 9,400 feet tall.", ['Cerro Las Minas 2,870'], [('Celaque National Park', ['Cerro Las Minas'])]),
 ('hn', 'geography', 'Honduras has coastline on the Caribbean Sea and also on the Gulf of Fonseca, which opens to the Pacific Ocean.', ['Gulf of Fonseca', 'Caribbean Sea'], [('Gulf of Fonseca', ['Pacific'])]),
 # Jamaica
 ('jm', 'geography', 'Blue Mountain Peak is the highest point in Jamaica. It is about 7,400 feet tall.', ['Blue Mountain Peak 2,256'], [('Blue Mountain Peak', ['highest'])]),
 ('jm', 'economy', 'Bauxite is a natural resource in Jamaica. It is used to make aluminum, and aluminum oxide is one of Jamaica\'s top exports.', ['bauxite', 'aluminum oxide'], [('Bauxite', ['aluminium']), ('Economy of Jamaica', ['bauxite', 'alumina'])]),
 ('jm', 'nature', 'The Blue and John Crow Mountains in Jamaica are a World Heritage Site for both nature and culture.', ['Blue and John Crow Mountains (m)'], [('Blue and John Crow Mountains National Park', ['World Heritage'])]),
 ('jm', 'culture', 'People in Jamaica speak English and Jamaican Patois, which is a language that grew from English and African languages.', ['English', 'Jamaican patois'], [('Jamaican Patois', ['English', 'African'])]),
 # Mexico
 ('mx', 'geography', 'Pico de Orizaba is the highest mountain in Mexico. This volcano is about 18,500 feet tall.', ['Volcan Pico de Orizaba 5,636'], [('Pico de Orizaba', ['highest', 'volcano'])]),
 ('mx', 'history', 'Many advanced civilizations lived in what is now Mexico before Spain arrived, including the Olmec, Maya, Zapotec, and Aztec.', ['Olmec, Toltec, Teotihuacan, Zapotec, Maya, and Aztec'], [('History of Mexico', ['Olmec', 'Aztec', 'Maya'])]),
 ('mx', 'culture', 'Mexico has 36 World Heritage Sites. They include Teotihuacan and Historic Mexico City.', ['36 (28 cultural, 6 natural, 2 mixed)', 'Teotihuacan', 'Historic Mexico City'], [('Teotihuacan', ['World Heritage'])]),
 ('mx', 'nature', 'Monarch butterflies spend the winter in the Monarch Butterfly Biosphere Reserve in Mexico. It is a natural World Heritage Site.', ['Monarch Butterfly Biosphere Reserve (n)'], [('Monarch Butterfly Biosphere Reserve', ['World Heritage', 'monarch'])]),
 ('mx', 'culture', 'Most people in Mexico speak Spanish. Some also speak Indigenous languages such as Nahuatl and Mayan languages.', ['Nahuatl', 'Mayan'], [('Nahuatl', ['Mexico'])]),
 # Nicaragua
 ('ni', 'geography', 'Nicaragua is the largest country in Central America.', ['largest country in Central America'], [('Nicaragua', ['largest by area in all of central america'])]),
 ('ni', 'geography', 'Lake Nicaragua, called Lago de Nicaragua in Spanish, is the largest freshwater lake in Central America.', ['largest freshwater body in Central America, Lago de Nicaragua'], [('Lake Nicaragua', ['largest'])]),
 ('ni', 'science', 'Nicaragua has many active volcanoes, including Cerro Negro, Momotombo, and Masaya. Ash and lava from Cerro Negro have damaged farmland and buildings before.', ['Cerro Negro', 'Momotombo', 'Masaya'], [('Cerro Negro', ['active'])]),
 ('ni', 'geography', 'Mogotón is the highest point in Nicaragua. It is about 6,800 feet tall.', ['Mogoton 2,085'], [('Mogotón', ['highest'])]),
 # Panama
 ('pa', 'history', 'The Panama Canal lets ships cross between the Atlantic and Pacific oceans. The US Army Corps of Engineers built it between 1904 and 1914.', ['Panama Canal', 'between 1904 and 1914'], [('Panama Canal', ['Atlantic', 'Pacific', '1914'])]),
 ('pa', 'geography', 'Volcán Barú is the highest point in Panama. It is about 11,400 feet tall.', ['Volcan Baru 3,475'], [('Volcán Barú', ['highest'])]),
 ('pa', 'nature', 'Panama has 6 World Heritage Sites. Three are natural, including Coiba National Park and Darién National Park.', ['6 (3 cultural, 3 natural)', 'Coiba National Park', 'Darien National Park'], [('Coiba National Park', ['World Heritage']), ('Darién National Park', ['World Heritage'])]),
 ('pa', 'culture', 'Spanish is the official language of Panama. Indigenous groups also speak languages such as Guna and Emberá.', ['Spanish (official)', 'Kuna', 'Embera'], [('Languages of Panama', ['guna', 'embera'])]),
 # Saint Kitts and Nevis
 ('kn', 'geography', 'Saint Kitts and Nevis is the smallest country in the Western Hemisphere by both area and population.', ['smallest country in the Western Hemisphere in terms of both area and population'], [('Saint Kitts and Nevis', ['smallest'])]),
 ('kn', 'science', 'Mount Liamuiga, a volcano on Saint Kitts, is the highest point in the country. It is about 3,800 feet tall.', ['Mount Liamuiga (1,156 m)'], [('Mount Liamuiga', ['volcano'])]),
 ('kn', 'history', 'Brimstone Hill Fortress National Park in Saint Kitts is a World Heritage Site.', ['Brimstone Hill Fortress National Park'], [('Brimstone Hill Fortress National Park', ['World Heritage'])]),
 # Saint Lucia
 ('lc', 'nature', 'The Pitons are two tall, pointed peaks in Saint Lucia. Gros Piton is about 2,530 feet tall and Petit Piton is about 2,440 feet tall.', ['Gros Piton (771 m)', 'Petit Piton (743 m)'], [('Pitons', ['Gros Piton', 'Petit Piton'])]),
 ('lc', 'science', 'The Pitons are hardened volcanic remains that are linked to the Soufrière volcano.', ['lava-dome remnants', 'Soufrière volcano'], [('Pitons', ['volcanic plugs'])]),
 ('lc', 'geography', 'Mount Gimie is the highest point in Saint Lucia. It is about 3,100 feet tall.', ['Mount Gimie 948'], [('Mount Gimie', ['tallest mountain'])]),
 ('lc', 'history', 'England and France fought over Saint Lucia. They wanted its natural harbor at Castries and its growing sugar industry.', ['England and France contested Saint Lucia', 'Castries'], [('Saint Lucia', ['France', 'Castries'])]),
 # Saint Vincent and the Grenadines
 ('vc', 'science', 'La Soufrière is an active volcano on Saint Vincent. At about 4,050 feet, it is the highest point on the island.', ['La Soufriere 1,234'], [('La Soufrière (Saint Vincent)', ['active', 'highest'])]),
 ('vc', 'history', 'Native Caribs kept Europeans from colonizing Saint Vincent until 1719.', ['native Caribs prevented colonization on Saint Vincent until 1719'], [('Saint Vincent and the Grenadines', ['Carib', '1719'])]),
 ('vc', 'science', 'Saint Vincent is part of the Lesser Antilles, a chain of volcanic islands that stretches from Saba in the north to Grenada in the south.', ['volcanic-island arc of the Lesser Antilles', 'Saba in the north to Grenada in the south'], [('Lesser Antilles', ['volcanic', 'Saba', 'Grenada'])]),
 # Trinidad and Tobago
 ('tt', 'nature', 'Pitch Lake in Trinidad is the largest natural deposit of bitumen in the world.', ['asphalt'], [('Pitch Lake', ['largest natural deposit of bitumen', 'asphalt'])]),
 ('tt', 'science', 'Trinidad and Tobago is outside the usual path of hurricanes and other tropical storms.', ['outside usual path of hurricanes and other tropical storms'], [('Trinidad and Tobago', ['hurricane'])]),
 ('tt', 'economy', "Natural gas and petroleum are among Trinidad and Tobago's top natural resources and exports.", ['petroleum, natural gas, asphalt', 'natural gas, alcohols, ammonia, crude petroleum'], [('Economy of Trinidad and Tobago', ['natural gas', 'petroleum'])]),
 ('tt', 'geography', 'El Cerro del Aripo is the highest point in Trinidad and Tobago. It is about 3,100 feet tall.', ['El Cerro del Aripo 940'], [('El Cerro del Aripo', ['highest'])]),
 # United States
 ('us', 'geography', 'Denali, in Alaska, is the highest mountain in North America. It is about 20,300 feet tall.', ['Mount McKinley 6,190 m (highest point in North America)'], [('Denali', ['highest'])]),
 ('us', 'geography', 'Death Valley, in California, is the lowest point in North America. It is about 282 feet below sea level.', ['Death Valley (lowest point in North America) -86'], [('Badwater Basin', ['282'])]),
 ('us', 'geography', 'The Great Lakes sit along the border of the United States and Canada. Together they are the largest group of freshwater lakes in the world by total area.', ['Great Lakes'], [('Great Lakes', ['largest group of freshwater lakes'])]),
 ('us', 'culture', 'The United States has 26 World Heritage Sites. They include Yellowstone National Park, the Grand Canyon, and the Statue of Liberty.', ['26 (13 cultural, 12 natural, 1 mixed)', 'Yellowstone National Park', 'Grand Canyon National Park', 'Statue of Liberty'], [('List of World Heritage Sites in the United States', ['Yellowstone'])]),
 ('us', 'economy', 'The United States has the largest economy in the world, measured by the value of everything it produces in a year.', ['world’s largest economy by nominal GDP'], [('Economy of the United States', ['largest economy'])]),
 # Greenland
 ('gl', 'geography', 'Greenland is the largest island in the world, and about 80 percent of it is covered in ice.', ["Greenland, the world's largest island, is about 80% ice capped"], [('Greenland', ['largest island', 'ice sheet'])]),
 ('gl', 'nature', "Greenland's ice sheet is the second largest in the world, after Antarctica's. It covers about 660,000 square miles.", ["world's second largest ice sheet after that of Antarctica", '660,000 sq mi'], [('Greenland ice sheet', ['second'])]),
 ('gl', 'geography', 'Gunnbjørn Fjeld is the highest point in Greenland. It is about 12,100 feet tall.', ['Gunnbjorn Fjeld 3,694'], [('Gunnbjørn Fjeld', ['highest'])]),
 ('gl', 'history', 'The Inuit came to Greenland from North America in several waves of migration. Vikings from Iceland reached the island in the 10th century.', ['Inuit came to Greenland from North America in a series of migrations', 'Vikings reached the island in the 10th century'], [('Greenland', ['Inuit', 'Norse'])]),
 # Saint Pierre and Miquelon
 ('pm', 'history', "Saint Pierre and Miquelon are the last remaining part of France's once huge North American territory.", ["sole remaining vestige of France's once vast North American possessions"], [('Saint Pierre and Miquelon', ['France', 'North America'])]),
 ('pm', 'science', 'Fog is common all year in Saint Pierre and Miquelon. The weather is cold and wet, with a lot of mist and fog.', ['considerable mist and fog'], [('Saint Pierre and Miquelon', ['fog'])]),
 ('pm', 'economy', 'Fish and shellfish are important natural resources and exports for Saint Pierre and Miquelon.', ['fish, deepwater ports', 'shellfish'], [('Saint Pierre and Miquelon', ['fishing'])]),
 # Saint Martin
 ('mf', 'history', 'The island of Saint Martin is shared by France and the Netherlands. The Dutch first settled there in 1631 to collect salt.', ['Dutch who occupied the island in 1631 to exploit its salt deposits'], [('Saint Martin (island)', ['salt', 'Dutch'])]),
 ('mf', 'geography', 'The highest point on Saint Martin is Pic du Paradis. It is about 1,390 feet tall.', ['Pic du Paradis 424'], [('Saint Martin (island)', ['pic paradis'])]),
 # Saint Barthélemy
 ('bl', 'history', 'France sold Saint Barthélemy to Sweden in 1784. The Swedes named the largest town, Gustavia, after their king, Gustav III.', ['In 1784, France sold the island to Sweden', 'Gustavia after the Swedish King GUSTAV III'], [('Saint Barthélemy', ['Sweden', 'Gustavia'])]),
 ('bl', 'nature', 'Saint Barthélemy is hilly, and shallow reefs almost completely surround it. It also has plenty of beaches.', ['hilly, almost completely surrounded by shallow-water reefs, with plentiful beaches'], [('Saint Barthélemy', ['reef', 'beach'])]),
 # Aruba
 ('aw', 'culture', 'Papiamento is a language that mixes Portuguese, Spanish, Dutch, English, and other languages. It is one of the official languages of Aruba.', ['Papiamento (official)', 'Portuguese, Spanish, Dutch, English'], [('Papiamento', ['Aruba', 'Portuguese'])]),
 ('aw', 'science', 'Aruba lies outside the Caribbean hurricane belt, so hurricanes rarely hit it.', ['lies outside the Caribbean hurricane belt and is rarely threatened'], [('Aruba', ['hurricane'])]),
 ('aw', 'economy', "Tourism boomed in Aruba in the late 1900s. Its white, sandy beaches help bring in visitors.", ['boom in the tourism industry', 'white sandy beaches foster tourism'], [('Aruba', ['tourism', 'beach'])]),
 # Curaçao
 ('cw', 'history', 'The Dutch took Curaçao from the Spanish in 1634.', ['The Dutch seized Curaçao from the Spanish in 1634'], [('Curaçao', ['1634', 'Dutch'])]),
 ('cw', 'culture', 'The historic center of Willemstad in Curaçao is a World Heritage Site.', ['1 (cultural)', 'Willemstad'], [('Willemstad', ['World Heritage'])]),
 ('cw', 'culture', 'Papiamento, a language that mixes Portuguese, Spanish, Dutch, English, and other languages, is spoken by about 8 out of every 10 people in Curaçao.', ['Papiamento (official)', '80%'], [('Papiamento', ['Curaçao'])]),
 # Sint Maarten
 ('sx', 'geography', 'Sint Maarten is the Dutch part of the island of Saint Martin. The other part of the island is French.', ['Dutch'], [('Sint Maarten', ['Dutch', 'French'])]),
 ('sx', 'culture', 'English and Dutch are the official languages of Sint Maarten. Many people also speak Spanish.', ['English (official)', 'Dutch (official)', 'Spanish'], [('Sint Maarten', ['English', 'Dutch'])]),
 # Anguilla
 ('ai', 'geography', 'Anguilla is a flat, low island made of coral and limestone. Its highest point, Crocus Hill, is only about 240 feet tall.', ['flat and low-lying island of coral and limestone', 'Crocus Hill 73'], [('Anguilla', ['coral', 'limestone'])]),
 ('ai', 'nature', "Salt, fish, and lobster are Anguilla's natural resources.", ['salt, fish, lobster'], [('Anguilla', ['lobster'])]),
 # Cayman Islands
 ('ky', 'geography', 'The Cayman Islands are a group of three islands. They are Grand Cayman, Cayman Brac, and Little Cayman.', ['Grand Cayman, Cayman Brac, Little Cayman'], [('Cayman Islands', ['Grand Cayman', 'Cayman Brac', 'Little Cayman'])]),
 ('ky', 'economy', 'The Cayman Islands are an important center for banking and finance.', ['significant offshore financial center'], [('Cayman Islands', ['financial'])]),
 ('ky', 'culture', 'The flag of the Cayman Islands has a pineapple and a turtle on its coat of arms.', ['pineapple', 'turtle'], [('Flag of the Cayman Islands', ['pineapple', 'turtle'])]),
 # Bermuda
 ('bm', 'history', 'Bermuda was first settled in 1609, when English colonists heading for Virginia were shipwrecked there.', ['first settled in 1609 by shipwrecked English colonists heading for Virginia'], [('Bermuda', ['1609', 'Virginia'])]),
 ('bm', 'history', 'Bermuda is the oldest and most populous of the British Overseas Territories. It has governed itself since 1620.', ['oldest and most populous of the British Overseas Territories', 'Self-governing since 1620'], [('Bermuda', ['oldest', '1620'])]),
 ('bm', 'culture', 'The Historic Town of St. George and Related Fortifications in Bermuda is a World Heritage Site.', ['Historic Town of St. George and Related Fortifications'], [('Historic Town of St George and Related Fortifications, Bermuda', ['World Heritage'])]),
 # British Virgin Islands
 ('vg', 'geography', 'Some of the British Virgin Islands are flat coral islands. Others are steep, hilly volcanic islands.', ['coral islands relatively flat; volcanic islands steep, hilly'], [('British Virgin Islands', ['coral', 'volcanic'])]),
 ('vg', 'geography', 'Mount Sage is the highest point in the British Virgin Islands. It is about 1,700 feet tall.', ['Mount Sage 521'], [('Mount Sage National Park', ['highest'])]),
 # Turks and Caicos Islands
 ('tc', 'nature', 'Spiny lobster and conch are important natural resources in the Turks and Caicos Islands.', ['spiny lobster, conch'], [('Turks and Caicos Islands', ['conch', 'lobster'])]),
 ('tc', 'geography', 'The Turks and Caicos Islands are low, flat limestone islands with marshes and mangrove swamps. The highest point is only about 160 feet above sea level.', ['low, flat limestone; extensive marshes and mangrove swamps', '48 m'], [('Turks and Caicos Islands', ['limestone', 'mangrove'])]),
 ('tc', 'history', "The Turks and Caicos Islands were part of Jamaica's British colony until 1962.", ["part of the UK's Jamaican colony until 1962"], [('Turks and Caicos Islands', ['Jamaica', '1962'])]),
 # Montserrat
 ('ms', 'science', 'The Soufrière Hills volcano on Montserrat began erupting in 1995. A huge eruption in 1997 destroyed the capital, Plymouth, and made about half of the island unsafe to live on.', ['erupted continuously since 1995', 'destroyed most of the capital, Plymouth', 'about half of the island uninhabitable'], [('Soufrière Hills', ['1995', 'Plymouth'])]),
 ('ms', 'history', 'English and Irish settlers from Saint Kitts first settled on Montserrat in 1632.', ['English and Irish colonists from St. Kitts first settled on Montserrat in 1632'], [('Montserrat', ['Irish', '1632'])]),
 # U.S. Virgin Islands
 ('vi', 'geography', 'The three main islands of the U.S. Virgin Islands are Saint Thomas, Saint Croix, and Saint John.', ['Saint Thomas', 'Saint Croix', 'Saint John'], [('United States Virgin Islands', ['Saint Thomas', 'Saint Croix', 'Saint John'])]),
 ('vi', 'history', 'The United States bought the Danish Virgin Islands from Denmark in 1917.', ['In 1917, the US purchased the Danish holdings'], [('United States Virgin Islands', ['1917', 'Denmark'])]),
 # Puerto Rico
 ('pr', 'culture', 'Spanish and English are both official languages in Puerto Rico.', ['Spanish, English'], [('Puerto Rico', ['Spanish', 'English'])]),
 ('pr', 'geography', 'Cerro de Punta is the highest point in Puerto Rico. It is about 4,390 feet tall.', ['Cerro de Punta 1,338'], [('Cerro de Punta', ['highest'])]),
 ('pr', 'history', 'La Fortaleza and the San Juan National Historic Site in Puerto Rico is a World Heritage Site.', ['1 (cultural)', 'San Juan'], [('La Fortaleza and San Juan National Historic Site in Puerto Rico', ['World Heritage'])]),
 ('pr', 'history', 'Puerto Rico became a US territory in 1898, after the Spanish-American War.', ['1898'], [('Puerto Rico', ['1898', 'Spanish–American War'])]),
]

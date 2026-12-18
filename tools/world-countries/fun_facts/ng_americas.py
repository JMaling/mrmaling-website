# Extra facts for South and North America, written in our own words. Topics were suggested by National Geographic Kids
# country pages, but every claim is confirmed by the CIA World Factbook and/or Wikipedia (see check strings).
# Each fact: (code, category, text, factbook_checks, [(wikipedia_title, [checks])]).
FACTS = [
 # Argentina
 ('ar', 'geography', 'The northern half of Argentina is covered by the Pampas, a huge region of rich, flat grassland. It is the heartland of Argentine farming and cattle ranching. The southern half is a windy plateau called Patagonia.', ['rich plains of the Pampas', 'plateau of Patagonia'], [('Pampas', ['grassland', 'argentina'])]),
 ('ar', 'culture', 'Gauchos are skilled horseback riders who herd cattle on the Pampas. They are much like cowboys in the United States, and they are a symbol of Argentine country life.', ['Pampas'], [('Gaucho', ['pampas', 'horse'])]),
 ('ar', 'history', 'Argentina declared independence from Spain on July 9, 1816. A giant boulevard in Buenos Aires, the Avenida 9 de Julio, is named after that date.', ['9 July 1816'], [('Avenida 9 de Julio', ['independence', 'buenos aires'])]),
 # Bolivia
 ('bo', 'geography', 'Bolivia has the Salar de Uyuni, the largest salt flat in the world. It is a bright white plain in the southwest of the country.', [], [('Salar de Uyuni', ['largest salt flat', 'bolivia']), ('Bolivia', ['salar de uyuni', 'salt flat'])]),
 ('bo', 'history', 'Bolivia has two capital cities. La Paz is where the government works, and Sucre is the constitutional capital.', ['LA PAZ (capital)', 'Sucre (constitutional capital)'], [('Bolivia', ['sucre', 'la paz'])]),
 ('bo', 'history', 'Bolivia is named after Simón Bolívar, a leader of South America\'s fight for independence from Spain. The country broke away from Spanish rule in 1825.', ['named after independence fighter Simón BOLÍVAR', '1825'], [('Bolivia', ['simón bolívar', '1825'])]),
 # Brazil
 ('br', 'history', 'Brazil declared independence from Portugal in 1822. It ended slavery in 1888 and became a republic the next year.', ['independence in 1822', 'abolition of slavery in 1888'], [('Brazil', ['1822', '1888'])]),
 ('br', 'economy', 'Brazil\'s farms grow huge amounts of sugarcane, soybeans, corn, and oranges.', ['sugarcane, soybeans, maize'], [('Agriculture in Brazil', ['sugarcane', 'soybean'])]),
 ('br', 'nature', 'The boto, or Amazon river dolphin, lives in the Amazon River system in Brazil. It is also called the pink river dolphin because adults can turn pink.', ['Amazon'], [('Amazon river dolphin', ['pink', 'brazil'])]),
 # Chile
 ('cl', 'science', 'A magnitude 8.8 earthquake hit Chile in February 2010. It was one of the strongest earthquakes ever recorded.', ['severe earthquakes'], [('2010 Chile earthquake', ['8.8', 'february 2010'])]),
 ('cl', 'history', 'Chile declared independence from Spain in 1810. Before the Spanish arrived, the Mapuche people lived in the central and southern parts of what is now Chile.', ['independence in 1810', 'Mapuche'], [('Mapuche', ['chile', 'spanish'])]),
 ('cl', 'geography', 'Most Chileans live in the middle third of the country around the capital, Santiago. The far north and the far south have fewer people.', ['middle third of the country around the capital of Santiago'], [('Chile', ['santiago'])]),
 ('cl', 'economy', 'Grapes are Chile\'s top crop by weight, and the country is known for its wine.', ['grapes, milk, apples'], [('Chilean wine', ['chile', 'wine'])]),
 # Colombia
 ('co', 'geography', 'Los Llanos is a huge area of grassland plains in eastern Colombia. It stretches into Venezuela.', ['eastern lowland plains (Llanos)'], [('Llanos', ['colombia', 'venezuela'])]),
 ('co', 'history', 'After Simón Bolívar\'s forces defeated the Spanish in 1819, Colombia, Venezuela, and Quito (now Ecuador) formed a country called Gran Colombia. It broke apart in 1830.', ['dissolution of Gran Colombia in 1830'], [('Gran Colombia', ['bolívar', '1830'])]),
 # Ecuador
 ('ec', 'geography', 'Ecuador is named after the Equator, which runs through the northern part of the country.', ['Republic of the Equator'], [('Ecuador', ['equator', 'named'])]),
 ('ec', 'economy', 'Ecuador uses the United States dollar as its money. It switched from its own currency in the year 2000.', ['USD currency user'], [('Economy of Ecuador', ['2000', 'dollar'])]),
 ('ec', 'geography', 'Ecuador has three mainland regions. They are the coastal plain, called the Costa, the Andes highlands, called the Sierra, and the eastern jungle, called the Oriente.', ['coastal plain (costa)', 'sierra', 'oriente'], [('Ecuador', ['costa', 'sierra', 'oriente'])]),
 # Peru
 ('pe', 'geography', 'Peru\'s highest peak is Huascarán, which rises more than 22,000 feet in the Andes.', ['Nevado Huascaran'], [('Huascarán', ['highest', 'peru'])]),
 ('pe', 'history', 'Peru declared independence from Spain in 1821. The last Spanish forces were defeated in 1824.', ['independence in 1821', 'defeated in 1824'], [('Peru', ['1821', '1824'])]),
 ('pe', 'science', 'The cold Humboldt Current, also called the Peru Current, runs along the coast of Peru. It brings up nutrients that feed huge numbers of small fish, such as anchovies.', [], [('Humboldt Current', ['peru', 'anchov']), ('Peruvian anchoveta', ['humboldt', 'peru'])]),
 # Uruguay
 ('uy', 'geography', 'Uruguay\'s highest point is Cerro Catedral. It is only about 1,700 feet tall, and most of the country is gently rolling land.', ['Cerro Catedral 514 m', 'rolling plains and low hills'], [('Cerro Catedral (Uruguay)', ['1,685'])]),
 ('uy', 'culture', 'Carnival in Montevideo has drumming parades, costumes, and street theater. Many of the drummers play candombe, a rhythm from Afro-Uruguayan culture.', [], [('Uruguayan Carnival', ['montevideo', 'candombe']), ('Candombe', ['montevideo', 'drum'])]),
 # Bahamas
 ('bs', 'history', 'The Bahamas gained independence from the United Kingdom in 1973. Today tourism and banking make up most of its economy.', ['independence from the UK in 1973', 'tourism'], [('The Bahamas', ['1973', 'tourism'])]),
 ('bs', 'culture', 'Junkanoo is a street festival in the Bahamas held after Christmas, on December 26. People dance in colorful costumes to horns, drums, and cowbells.', [], [('Junkanoo', ['bahamas', 'festival']), ('The Bahamas', ['junkanoo'])]),
 ('bs', 'history', 'In the early 1700s, Nassau in the Bahamas was a base for pirates, including the famous Blackbeard.', [], [('Republic of Pirates', ['nassau', 'blackbeard']), ('Blackbeard', ['nassau'])]),
 # Canada
 ('ca', 'history', 'Canada became a self-governing country in 1867, when Ontario, Quebec, Nova Scotia, and New Brunswick joined together. Today it has ten provinces and three territories.', ['self-governing dominion in 1867'], [('Canadian Confederation', ['ontario', 'quebec', 'nova scotia', 'new brunswick'])]),
 ('ca', 'history', 'L\'Anse aux Meadows in Newfoundland is a World Heritage Site. It is the remains of a Viking camp from about 1,000 years ago.', ["L'Anse aux Meadows"], [("L'Anse aux Meadows", ['norse', 'newfoundland'])]),
 # Costa Rica
 ('cr', 'history', 'Costa Rica declared independence from Spain in 1821, together with several other Central American provinces.', ['jointly declared independence from Spain'], [('Costa Rica', ['1821'])]),
 ('cr', 'nature', 'The resplendent quetzal is a bird with shimmering green feathers and a very long tail. It lives in the misty cloud forests of Costa Rica, such as Monteverde.', [], [('Resplendent quetzal', ['costa rica', 'cloud forest']), ('Monteverde Cloud Forest Reserve', ['quetzal'])]),
 ('cr', 'culture', 'Costa Ricans often call themselves Ticos.', [], [('Costa Rica', ['ticos']), ('Costa Ricans', ['tico'])]),
 # Cuba
 ('cu', 'geography', 'Cuba is the largest island in the Caribbean. It is part of the Greater Antilles, a chain of large islands.', ['westernmost island of the Greater Antilles'], [('Cuba', ['largest island', 'caribbean']), ('Greater Antilles', ['cuba', 'jamaica'])]),
 ('cu', 'nature', 'The bee hummingbird lives in Cuba and is the smallest bird in the world. An adult is only about 2 inches long.', [], [('Bee hummingbird', ['smallest', 'cuba']), ('Cuba', ['bee hummingbird'])]),
 ('cu', 'culture', 'Baseball is the most popular sport in Cuba, not soccer. It came to the island in the 1860s.', [], [('Baseball in Cuba', ['1860s']), ('Cuba', ['baseball'])]),
 # Greenland
 ('gl', 'geography', 'Northeast Greenland National Park is the biggest national park in the world. It covers a large part of the northeastern coast, and almost nobody lives there.', ['Northeast Greenland National Park'], [('Northeast Greenland National Park', ['largest national park', 'greenland'])]),
 ('gl', 'culture', 'Close to one-quarter of the people in Greenland live in the capital, Nuuk, on the southwest coast.', ['one-quarter of the population lives in the capital, Nuuk'], [('Nuuk', ['capital', 'west'])]),
 ('gl', 'culture', 'The kayak was first developed by Arctic peoples such as the Inuit, who call it a qajaq. Hunters used it to travel quietly on the sea.', [], [('Kayak', ['inuit', 'qajaq']), ('Inuit', ['kayak'])]),
 # Guatemala
 ('gt', 'geography', 'Lake Atitlán in Guatemala sits in a giant volcanic crater. The lake is about 1,000 feet deep, and volcanoes rise along its shores.', ['Atitlan'], [('Lake Atitlán', ['caldera', 'deepest'])]),
 ('gt', 'history', 'Guatemala had a 36-year civil war. A peace agreement ended it in 1996.', ['36-year guerrilla war', 'In 1996'], [('Guatemalan Civil War', ['1996', '36'])]),
 ('gt', 'nature', 'The resplendent quetzal is a national symbol of Guatemala. It is pictured on the flag and coat of arms, and the country\'s money is named after it.', [], [('Resplendent quetzal', ['flag and coat of arms', 'currency']), ('Guatemalan quetzal', ['bird', 'guatemala'])]),
 # Honduras
 ('hn', 'nature', 'The island of Roatán, off the coast of Honduras, sits on the Mesoamerican Barrier Reef. Divers come to see the coral and the fish.', [], [('Roatán', ['reef', 'honduras']), ('Mesoamerican Barrier Reef', ['honduras'])]),
 ('hn', 'science', 'Hurricane Mitch hit Honduras in 1998. It killed about 5,600 people and caused about $2 billion in damage.', ['Hurricane Mitch devastated the country in 1998', '5,600'], [('Hurricane Mitch', ['honduras', '1998'])]),
 # Haiti
 ('ht', 'geography', 'Haiti takes up the western part of the island of Hispaniola. The Dominican Republic is on the eastern part. Most of Haiti is rough and mountainous.', ['mostly rough and mountainous', 'Hispaniola'], [('Haiti', ['hispaniola', 'dominican republic'])]),
 ('ht', 'nature', 'Trees in Haiti have been cleared for farming and cut for fuel. With fewer trees, heavy rains cause more flooding and soil erosion.', ['trees cleared for agriculture and used as fuel', 'soil erosion'], [('Deforestation in Haiti', ['fuel', 'erosion'])]),
 ('ht', 'history', 'Enslaved people in the French colony of Saint-Domingue began a revolt in 1791. It led to independence in 1804, and the country took the name Haiti.', ['1804'], [('Haitian Revolution', ['1791', '1804'])]),
 # Jamaica
 ('jm', 'culture', 'Reggae music began in Jamaica in the late 1960s. It grew out of earlier Jamaican styles such as ska and rocksteady, and Bob Marley became its most famous star.', [], [('Reggae', ['1960s', 'ska', 'rocksteady']), ('Bob Marley', ['reggae', 'jamaica'])]),
 ('jm', 'nature', 'The Homerus swallowtail, a butterfly found only in Jamaica, is the largest butterfly in the Western Hemisphere. Its wingspan can reach 6 inches.', [], [('Papilio homerus', ['jamaica', 'largest butterfly'])]),
 ('jm', 'history', 'Jamaica was a British colony from 1655 until it became independent in 1962.', ['independence in 1962'], [('Jamaica', ['1655', '1962'])]),
 # Mexico
 ('mx', 'history', 'The Aztec capital, Tenochtitlán, was built on an island in a lake. Mexico City stands on that spot today.', ['Aztec'], [('Tenochtitlan', ['island', 'lake texcoco']), ('Mexico City', ['tenochtitlan'])]),
 ('mx', 'culture', 'Mexico\'s flag shows an eagle on a cactus eating a snake. The image comes from an Aztec legend about where to build their capital.', [], [('Flag of Mexico', ['eagle', 'snake', 'cactus']), ('Tenochtitlan', ['eagle', 'snake'])]),
 ('mx', 'geography', 'Mexico\'s center is a high plateau between two mountain ranges, the Sierra Madre Occidental on the west and the Sierra Madre Oriental on the east.', ['high plateaus'], [('Sierra Madre Occidental', ['plateau']), ('Sierra Madre Oriental', ['plateau'])]),
 ('mx', 'nature', 'Gray whales swim thousands of miles from Alaska to the warm lagoons of Baja California in Mexico, where they give birth to their calves.', [], [('Gray whale', ['baja california', 'alaska']), ('Baja California Peninsula', ['gray whale'])]),
 # Nicaragua
 ('ni', 'nature', 'Bull sharks can swim up the San Juan River into Lake Nicaragua. This is a freshwater lake, but the sharks can live in fresh water.', [], [('Lake Nicaragua', ['bull shark']), ('Bull shark', ['lake nicaragua'])]),
 ('ni', 'geography', 'Ometepe is an island in Lake Nicaragua made of two volcanoes, Concepción and Maderas.', [], [('Ometepe', ['concepción', 'maderas', 'lake nicaragua'])]),
 ('ni', 'history', 'Nicaragua declared independence from Spain in 1821 and became a fully independent republic in 1838.', ['1821', '1838'], [('Nicaragua', ['1821', '1838'])]),
 # Panama
 ('pa', 'history', 'Panama separated from Colombia in 1903. The United States took control of the Panama Canal area, and Panama took over the canal in 1999.', ['seceded from Colombia in 1903', 'end of 1999'], [('Panama Canal', ['1999', 'panama'])]),
 ('pa', 'culture', 'The pollera is Panama\'s national dress for women. It is a long white cotton dress with colorful embroidery.', [], [('Pollera', ['panama', 'embroider']), ('Panama', ['pollera'])]),
 ('pa', 'geography', 'The Darién Gap is a wild region of rain forest and swamp between Panama and Colombia. The Pan-American Highway has a break there.', ['Darien'], [('Darién Gap', ['pan-american highway', 'panama', 'colombia'])]),
 # El Salvador
 ('sv', 'economy', 'El Salvador uses the United States dollar as its money.', ['dollarized'], [('El Salvador', ['united states dollar'])]),
 ('sv', 'history', 'El Salvador had a 12-year civil war that ended in 1992 with a peace treaty. About 75,000 people died.', ['12-year civil war', '75,000 lives', '1992'], [('Salvadoran Civil War', ['1992', '75,000'])]),
 # United States
 ('us', 'history', 'The bald eagle became the national bird of the United States when it was put on the Great Seal in 1782.', [], [('Bald eagle', ['1782', 'great seal']), ('Great Seal of the United States', ['1782', 'bald eagle'])]),
 ('us', 'culture', 'The United States Supreme Court has nine justices, one chief justice and eight associate justices.', ['consists of 9 justices'], [('Supreme Court of the United States', ['nine', 'chief justice'])]),
 ('us', 'history', 'St. Augustine, Florida, was founded by Spain in 1565. It is the oldest continuously inhabited European-founded city in the continental United States.', [], [('St. Augustine, Florida', ['1565', 'oldest']), ('Spanish Florida', ['st. augustine', '1565'])]),
]

# Facts for Africa. Each fact: (code, category, text, factbook_checks, [(wikipedia_title, [checks])]).
# verify.py confirms every check string appears in the cited Factbook entry and in each Wikipedia article.
FB = 'fb'
FACTS = [
 # Algeria
 ('dz', 'geography', 'Algeria is the largest country in Africa, but about 80 percent of it is desert.', ['largest country in Africa', '80% desert'], [('Algeria', ['largest country in africa', 'sahara'])]),
 ('dz', 'history', 'Caves and canyons in the Tassili n\'Ajjer area of Algeria hold ancient rock paintings of elephants, giraffes, and cattle. They show that the Sahara was green and full of life about 5,000 to 11,000 years ago.', ["Tassili n'Ajjer", 'African Humid Period'], [("Tassili n'Ajjer", ['rock art'])]),
 ('dz', 'geography', 'Algeria\'s highest peak, Tahat, rises about 9,500 feet in the Hoggar Mountains of the Sahara.', ['Tahat 2,908 m', 'Hoggar Mountains'], [('Hoggar Mountains', ['tahat', 'sahara'])]),
 ('dz', 'geography', 'The lowest spot in Algeria is a salt lake basin called Chott Melrhir. It sits about 130 feet below sea level.', ['Chott Melrhir -40 m'], [('Chott Melrhir', ['below sea level'])]),
 ('dz', 'economy', 'Algeria earns much of its money from petroleum and natural gas that come out of the Sahara.', ['petroleum, natural gas'], [('Economy of Algeria', ['natural gas', 'petroleum'])]),
 # Angola
 ('ao', 'geography', 'Cabinda, a province of Angola, is cut off from the rest of the country by a strip of the Democratic Republic of the Congo. A piece of a country that is separated like this is called an exclave.', ['exclave', 'Democratic Republic of the Congo'], [('Cabinda Province', ['exclave', 'democratic republic of the congo'])]),
 ('ao', 'history', 'The Kingdom of Kongo once stretched from northern Angola across parts of central Africa. It traded a lot with the Portuguese, who arrived in the 1500s.', ['Kingdom of Kongo', 'Portuguese'], [('Kingdom of Kongo', ['angola', 'portuguese'])]),
 ('ao', 'geography', 'Angola\'s tallest mountain is Moco, which is about 8,600 feet high. Most of the country is a huge plateau that rises sharply from a narrow coastal plain.', ['Moco 2,620 m', 'narrow coastal plain rises abruptly'], [('Mount Moco', ['highest'])]),
 ('ao', 'economy', 'Angola has valuable petroleum and diamonds. Selling oil is a big part of its economy.', ['petroleum, diamonds'], [('Economy of Angola', ['oil', 'diamond'])]),
 # Benin
 ('bj', 'history', 'The Kingdom of Dahomey rose up on the Abomey plateau in what is now Benin. It was a powerful kingdom in West Africa.', ['Kingdom of Dahomey', 'Abomey'], [('Dahomey', ['abomey'])]),
 ('bj', 'culture', 'About 42 different ethnic groups live in Benin, including the Yoruba, Fon, Bariba, and Dendi.', ['42 ethnic groups', 'Yoruba', 'Fon'], [('Benin', ['yoruba', 'fon'])]),
 ('bj', 'geography', 'Benin\'s coast has no natural harbors. Sandbanks make it hard for ships to reach the shore.', ['no natural harbors'], [('Benin', ['gulf of guinea', 'coast'])]),
 ('bj', 'geography', 'Benin\'s highest point is about 2,200 feet above sea level, but most of the country is a flat to gently rolling plain.', ['mostly flat to undulating plain', 'unnamed elevation 675 m'], [('Benin', ['atakora'])]),
 # Botswana
 ('bw', 'geography', 'The Kalahari Desert covers about 70 percent of Botswana.', ['Kalahari Desert', '70%'], [('Kalahari Desert', ['botswana'])]),
 ('bw', 'nature', 'The Okavango Delta in Botswana is one of the largest inland deltas in the world. Instead of flowing into the ocean, its river spreads out across the desert and supports a huge amount of wildlife.', ['Okavango Delta', 'inland deltas'], [('Okavango Delta', ['inland delta', 'wildlife'])]),
 ('bw', 'geography', 'Botswana is landlocked, which means it has no coast on the ocean. Most people live in the southern and eastern parts of the country.', ['landlocked', 'southern and eastern'], [('Botswana', ['landlocked'])]),
 ('bw', 'economy', 'Botswana is rich in diamonds, which are a major part of its economy. It also has copper, nickel, and coal.', ['diamonds, copper, nickel'], [('Economy of Botswana', ['diamond'])]),
 # Burkina Faso
 ('bf', 'geography', 'Burkina Faso is a landlocked savanna crossed by three main rivers: the Black, Red, and White Voltas.', ['landlocked savanna', 'Black, Red, and White Voltas'], [('Volta River', ['black volta', 'white volta'])]),
 ('bf', 'history', 'The Mossi people built powerful kingdoms in what is now Burkina Faso. Their armies used warriors on horseback.', ['Mossi', 'horse-mounted warriors'], [('Mossi Kingdoms', ['mossi'])]),
 ('bf', 'economy', 'Gold is one of Burkina Faso\'s most important natural resources and exports.', ['gold, manganese'], [('Economy of Burkina Faso', ['gold'])]),
 ('bf', 'geography', 'Burkina Faso has three climate zones. The south has a short rainy season, and the north is dry and hot.', ['three climate zones'], [('Burkina Faso', ['sahel'])]),
 # Burundi
 ('bi', 'geography', 'Burundi sits along the divide between the Nile and Congo river basins. A river called the Kagera, which flows into Lake Victoria, is the most remote starting stream of the White Nile.', ['Nile-Congo watershed', 'Kagera'], [('Kagera River', ['nile', 'burundi'])]),
 ('bi', 'geography', 'Lake Tanganyika forms part of Burundi\'s border. It is one of the deepest lakes in the world.', ['Lake Tanganyika'], [('Lake Tanganyika', ['burundi', 'deepest'])]),
 ('bi', 'culture', 'Burundi has three official languages: Kirundi, French, and English.', ['Kirundi (official)', 'French (official)', 'English (official'], [('Languages of Burundi', ['kirundi', 'french'])]),
 ('bi', 'economy', 'Burundi earns money by selling coffee and tea to other countries.', ['gold, coffee, tea'], [('Economy of Burundi', ['coffee', 'tea'])]),
 # Cabo Verde
 ('cv', 'geography', 'Cabo Verde is a group of volcanic islands in the Atlantic Ocean, about 310 miles off the coast of West Africa.', ['500 km from west coast of Africa', 'volcanic'], [('Cape Verde', ['archipelago', 'volcanic'])]),
 ('cv', 'nature', 'Cabo Verde belongs to a set of island groups called Macaronesia. The others are the Azores, the Canary Islands, and Madeira.', ['Macaronesia', 'Azores', 'Canary Islands'], [('Macaronesia', ['cape verde', 'azores'])]),
 ('cv', 'geography', 'Mount Fogo, an active volcano on Fogo Island, is the highest point in Cabo Verde at about 9,300 feet.', ['Mt. Fogo', '2,829 m'], [('Pico do Fogo', ['2,829'])]),
 ('cv', 'culture', 'Cabo Verde\'s Crioulo language blends Portuguese and African languages. It reflects the mixing of European and African cultures on the islands.', ['Crioulo', 'European and various African cultural traditions'], [('Cape Verdean Creole', ['portuguese'])]),
 # Cameroon
 ('cm', 'geography', 'Cameroon is sometimes called the hinge of Africa because of its central location on the continent.', ['hinge of Africa'], [('Cameroon', ['gulf of guinea'])]),
 ('cm', 'geography', 'Mount Cameroon is an active volcano. At about 13,300 feet, it is the highest mountain in sub-Saharan West Africa.', ['Mount Cameroon', 'Fako on Mont Cameroun 4,045 m'], [('Mount Cameroon', ['active volcano'])]),
 ('cm', 'culture', 'Cameroon has 24 major African language groups. English and French are both official languages.', ['24 major African language groups', 'English (official)', 'French (official)'], [('Cameroon', ['english', 'french', 'official languages'])]),
 ('cm', 'nature', 'Cameroon has a very wide range of land types. They include a coastal plain, a central plateau, mountains in the west, and plains in the north.', ['coastal plain in southwest', 'dissected plateau'], [('Geography of Cameroon', ['plateau', 'mountain'])]),
 # Central African Republic
 ('cf', 'geography', 'The Central African Republic sits almost exactly in the center of Africa.', ['almost the precise center of Africa'], [('Central African Republic', ['landlocked'])]),
 ('cf', 'economy', 'The Central African Republic has diamonds, gold, timber, and uranium.', ['diamonds, uranium, timber, gold'], [('Economy of the Central African Republic', ['diamond', 'timber'])]),
 ('cf', 'geography', 'Most of the country is a flat to gently rolling plateau. The Oubangui River marks its lowest point.', ['vast, flat to rolling plateau', 'Oubangui River'], [('Ubangi River', ['central african republic'])]),
 # Chad
 ('td', 'geography', 'Chad is the largest of Africa\'s 16 landlocked countries.', ["largest of Africa's 16 landlocked countries"], [('Chad', ['landlocked'])]),
 ('td', 'history', 'About 5,000 to 11,000 years ago, the Sahara was green and full of elephants, giraffes, and hippos. The Lakes of Ounianga in northern Chad are what is left of that "Green Sahara."', ['Green Sahara', 'Lakes of Ounianga'], [('Lakes of Ounianga', ['sahara', 'world heritage'])]),
 ('td', 'geography', 'Lake Chad is what remains of a huge ancient inland sea. The lake is still an important water source in the Sahel region.', ['Lake Chad', 'remnant of a former inland sea'], [('Lake Chad', ['sahel', 'shrunk'])]),
 ('td', 'geography', 'Emi Koussi, a volcano in the Tibesti Mountains, is Chad\'s highest point at about 11,300 feet.', ['Emi Koussi 3,445 m'], [('Emi Koussi', ['tibesti', 'volcano'])]),
 ('td', 'culture', 'More than 120 languages and dialects are spoken in Chad. French and Arabic are the official languages.', ['more than 120 languages', 'French (official)', 'Arabic (official)'], [('Chad', ['french', 'arabic'])]),
 # Comoros
 ('km', 'geography', 'Comoros is the only Arab League country that lies entirely south of the equator.', ['only Arab League country that lies entirely in the Southern Hemisphere'], [('Comoros', ['arab league', 'southern hemisphere'])]),
 ('km', 'nature', 'The Comoros islands were formed by volcanoes. Mount Karthala on Grande Comore is an active volcano about 7,700 feet high.', ['Karthala 2,360 m', 'volcanic islands'], [('Mount Karthala', ['active volcano', '2,361'])]),
 ('km', 'economy', 'Comoros sells cloves and vanilla to other countries.', ['cloves, ships, essential oils, vanilla'], [('Economy of the Comoros', ['vanilla', 'clove'])]),
 ('km', 'history', 'For hundreds of years, the Comoros islands were a stop on trade routes linking the Middle East, India, and eastern Africa.', ['maritime trade networks'], [('Comoros', ['trade', 'swahili'])]),
 # Republic of the Congo
 ('cg', 'geography', 'About 70 percent of people in the Republic of the Congo live in the cities of Brazzaville and Pointe-Noire or along the railroad between them.', ['70% of the population', 'Brazzaville, Pointe-Noire'], [('Republic of the Congo', ['brazzaville', 'pointe-noire'])]),
 ('cg', 'culture', 'French is the official language, but many people also speak Lingala, Monokutuba, and Kikongo.', ['French (official)', 'Lingala', 'Kikongo'], [('Languages of the Republic of the Congo', ['lingala', 'kikongo'])]),
 ('cg', 'economy', 'Petroleum is a major export of the Republic of the Congo. The country also has timber, potash, and copper.', ['petroleum, timber, potash'], [('Economy of the Republic of the Congo', ['oil'])]),
 ('cg', 'geography', 'The country has four main land zones. They are a coastal plain, a southern basin, a central plateau, and a northern basin.', ['coastal plain, southern basin, central plateau, northern basin'], [('Republic of the Congo', ['geography'])]),
 # Cote d'Ivoire
 ('ci', 'economy', 'Côte d\'Ivoire grows more cocoa beans than any other country. Cocoa beans are used to make chocolate.', ['cocoa beans'], [('Cocoa bean', ['ivory coast leading']), ('Economy of Ivory Coast', ['cocoa'])]),
 ('ci', 'geography', 'Mount Nimba, on the border with Guinea, is the highest point in Côte d\'Ivoire at about 5,700 feet.', ['Monts Nimba 1,752 m'], [('Mount Nimba', ['guinea', 'ivory coast'])]),
 ('ci', 'culture', 'Côte d\'Ivoire has about 60 native dialects. French is the official language, and Dioula is the most widely spoken dialect.', ['60 native dialects', 'Dioula', 'French (official)'], [('Languages of Ivory Coast', ['dioula', 'french'])]),
 ('ci', 'culture', 'Côte d\'Ivoire has five World Heritage Sites, including Comoé National Park.', ['5 (2 cultural, 3 natural)', 'Comoé National Park'], [('List of World Heritage Sites in Ivory Coast', ['comoé national park'])]),
 # DR Congo
 ('cd', 'geography', 'The Congo River has never been fully measured, but experts think it is the deepest river in the world. Most of it flows through the Democratic Republic of the Congo.', ['deepest river in the world', 'never been accurately measured'], [('Congo River', ['deepest river'])]),
 ('cd', 'geography', 'The Democratic Republic of the Congo is the second-largest country in Africa and the largest in sub-Saharan Africa. The equator runs right through it.', ['second-largest country in Africa', 'straddles the equator'], [('Democratic Republic of the Congo', ['second-largest country in africa', 'equator'])]),
 ('cd', 'nature', 'Virunga National Park, Salonga National Park, and the Okapi Wildlife Reserve are World Heritage Sites in the Democratic Republic of the Congo. Okapi are forest animals related to giraffes.', ['okapi wildlife reserve', 'Virunga National Park', 'Salonga National Park'], [('Okapi', ['giraffe']), ('Virunga National Park', ['world heritage'])]),
 ('cd', 'geography', 'The Democratic Republic of the Congo has only a narrow strip of coast on the Atlantic Ocean. It is the country\'s only outlet to the sea.', ['only outlet to the South Atlantic Ocean'], [('Democratic Republic of the Congo', ['atlantic ocean'])]),
 ('cd', 'economy', 'The Democratic Republic of the Congo has huge amounts of cobalt and copper. Cobalt is used in rechargeable batteries.', ['cobalt, copper'], [('Economy of the Democratic Republic of the Congo', ['cobalt', 'copper'])]),
 # Djibouti
 ('dj', 'geography', 'Lake Assal in Djibouti is the lowest point in Africa, about 510 feet below sea level. It is also a very salty lake.', ['Lac Assal', '-155 m', 'saltiest lake'], [('Lake Assal (Djibouti)', ['lowest point', 'saline'])]),
 ('dj', 'geography', 'Djibouti sits near some of the busiest shipping lanes in the world and close to the oil fields of Arabia. Its location makes its ports important.', ["world's busiest shipping lanes"], [('Djibouti', ['bab-el-mandeb', 'port'])]),
 ('dj', 'geography', 'Djibouti has a desert climate that is very hot and dry.', ['desert; torrid, dry'], [('Djibouti', ['hot', 'desert'])]),
 ('dj', 'geography', 'Mount Moussa Ali, on the border with Eritrea and Ethiopia, is Djibouti\'s highest point at about 6,600 feet.', ['Moussa Ali 2,021 m'], [('Moussa Ali', ['2,021', 'djibouti'])]),
 # Egypt
 ('eg', 'geography', 'Egypt controls the Suez Canal, a human-made waterway that connects the Mediterranean Sea to the Indian Ocean. Ships use it as a shortcut between Europe and Asia.', ['Suez Canal', 'Indian Ocean and Mediterranean Sea'], [('Suez Canal', ['mediterranean', 'red sea'])]),
 ('eg', 'geography', 'Most of Egypt is a huge desert plateau. The Nile River valley and delta cut through it and are where most people live.', ['vast desert plateau interrupted by Nile valley and delta'], [('Geography of Egypt', ['nile', 'desert'])]),
 ('eg', 'geography', 'The Qattara Depression in Egypt\'s desert drops about 430 feet below sea level. It is one of the lowest places in Africa.', ['Qattara Depression -133 m'], [('Qattara Depression', ['below sea level', 'egypt'])]),
 ('eg', 'geography', 'Egypt\'s Sinai Peninsula is the only land bridge between Africa and the rest of the Eastern Hemisphere. Egypt\'s highest point, Mount Catherine, is on the Sinai Peninsula.', ['only land bridge between Africa', 'Mount Catherine 2,629 m'], [('Sinai Peninsula', ['mount catherine', 'africa'])]),
 ('eg', 'history', 'Egypt has Arabic as its official language, but its history goes back thousands of years. The Suez Canal opened in 1869 and made Egypt an important center of world trade.', ['completion of the Suez Canal in 1869', 'Arabic (official)'], [('Suez Canal', ['1869'])]),
 # Equatorial Guinea
 ('gq', 'geography', 'Even with its name, no part of the equator crosses Equatorial Guinea. The mainland part of the country sits just north of the equator.', ['no part of the equator passes through Equatorial Guinea'], [('Equatorial Guinea', ['equator'])]),
 ('gq', 'geography', 'Equatorial Guinea has two parts that are far apart. One is on the mainland, and the other is a group of volcanic islands.', ['insular and continental regions widely separated', 'islands are volcanic'], [('Equatorial Guinea', ['bioko', 'annobón'])]),
 ('gq', 'geography', 'Pico Basile, a volcano on the island of Bioko, is the country\'s highest point at about 9,900 feet.', ['Pico Basile 3,008 m'], [('Pico Basile', ['3,011', 'bioko'])]),
 ('gq', 'culture', 'Equatorial Guinea is the only country in Africa where Spanish is an official language.', ['Spanish (official)'], [('Equatorial Guinea', ['only', 'spanish'])]),
 # Eritrea
 ('er', 'geography', 'Part of Eritrea lies in the Danakil Depression, which is about 250 feet below sea level. It is one of the hottest places on Earth.', ['Danakil Depression -75 m'], [('Danakil Depression', ['hottest', 'below sea level'])]),
 ('er', 'geography', 'Eritrea sits along one of the world\'s busiest shipping routes, on the Red Sea.', ["world's busiest shipping lanes"], [('Eritrea', ['red sea'])]),
 ('er', 'culture', 'Asmara, the capital, is a World Heritage Site because of its early 1900s buildings. UNESCO calls it "a modernist African city."', ['Asmara: a modernist African city'], [('Asmara', ['modernist', 'world heritage'])]),
 ('er', 'geography', 'Eritrea has a hot desert strip along the Red Sea coast and cooler, wetter highlands in the middle of the country.', ['hot, dry desert strip along Red Sea coast', 'cooler and wetter in the central highlands'], [('Eritrea', ['highlands'])]),
 # Eswatini
 ('sz', 'geography', 'Eswatini is landlocked and almost completely surrounded by South Africa.', ['almost completely surrounded by South Africa'], [('Eswatini', ['landlocked', 'south africa'])]),
 ('sz', 'geography', 'Mount Emlembe is the highest point in Eswatini at about 6,100 feet.', ['Emlembe 1,862 m'], [('Emlembe', ['highest'])]),
 ('sz', 'geography', 'Eswatini\'s landscape is mostly mountains and hills, and its climate ranges from tropical to nearly temperate.', ['mostly mountains and hills', 'varies from tropical to near temperate'], [('Eswatini', ['highveld'])]),
 # Ethiopia
 ('et', 'geography', 'Ethiopia is the most populous landlocked country in the world.', ['most populous landlocked country'], [('Ethiopia', ['landlocked'])]),
 ('et', 'geography', 'The Blue Nile starts at Lake Tana in northwest Ethiopia. It carries more water than any other main stream of the Nile.', ['Blue Nile', "T'ana Hayk (Lake Tana)"], [('Lake Tana', ['blue nile'])]),
 ('et', 'culture', 'Rock-hewn churches in Lalibela are carved down into solid rock. They are among Ethiopia\'s World Heritage Sites.', ['rock-hewn churches, Lalibela', '12 (10 cultural, 2 natural)'], [('Lalibela', ['rock-hewn', 'world heritage'])]),
 ('et', 'geography', 'Ethiopia\'s highest peak, Ras Dejen, is about 14,900 feet high. A giant crack in the land called the Great Rift Valley splits the country\'s highlands.', ['Ras Dejen 4,550 m', 'Great Rift Valley'], [('Ras Dashen', ['4,550'])]),
 ('et', 'economy', 'Ethiopia\'s top export is coffee. The word coffee may come from Kaffa, a region of Ethiopia.', ['coffee, garments'], [('Coffee', ['kaffa region of ethiopia'])]),
 # Gabon
 ('ga', 'nature', 'Gabon has kept much of its rain forest in a natural state. It is home to a rich variety of plants and animals.', ['pristine rain forest and rich biodiversity'], [('Gabon', ['rainforest', 'national parks'])]),
 ('ga', 'geography', 'Gabon is hot and humid all year because it lies right on the equator.', ['always hot, humid'], [('Gabon', ['equator'])]),
 ('ga', 'geography', 'Gabon\'s land is a narrow coastal plain, a hilly interior, and savanna in the east and south. Its highest point, Mont Bengoué, is about 3,400 feet.', ['narrow coastal plain; hilly interior', 'Mont Bengoue 1,050 m'], [('Gabon', ['coastal plain'])]),
 ('ga', 'economy', 'Gabon has petroleum, manganese, timber, and gold. Oil has been a big part of its economy.', ['petroleum, natural gas, diamond, niobium, manganese'], [('Economy of Gabon', ['oil', 'timber'])]),
 # Gambia
 ('gm', 'geography', 'The Gambia is the smallest country on the African mainland.', ['smallest country on the African mainland'], [('The Gambia', ['smallest country'])]),
 ('gm', 'geography', 'The Gambia is almost an enclave of Senegal. It is a long, thin strip of land on both sides of the Gambia River.', ['almost an enclave of Senegal', 'flood plain of the Gambia River'], [('The Gambia', ['gambia river', 'senegal'])]),
 ('gm', 'economy', 'Groundnuts, which are also called peanuts, are one of the main crops in The Gambia.', ['groundnuts'], [('Agriculture in the Gambia', ['groundnut'])]),
 ('gm', 'geography', 'The Gambia\'s highest point is only about 200 feet above sea level, so the land is very flat.', ['unnamed elevation 63 m'], [('The Gambia', ['gambia river'])]),
 # Ghana
 ('gh', 'geography', 'Lake Volta is the largest human-made lake in the world by surface area. It covers about 3,275 square miles.', ['Lake Volta is the world\'s largest artificial lake', '3,275 sq mi'], [('Lake Volta', ['largest', 'surface area'])]),
 ('gh', 'history', 'Lake Volta formed after the Akosombo Dam was finished in 1965. The dam produces electricity for Ghana.', ['Akosombo Dam was completed in 1965'], [('Akosombo Dam', ['1965', 'hydroelectric'])]),
 ('gh', 'economy', 'Ghana sells gold, oil, and cocoa to other countries.', ['major gold, oil and cocoa exporter'], [('Economy of Ghana', ['gold', 'cocoa'])]),
 ('gh', 'geography', 'Mount Afadjato is the highest point in Ghana at about 2,900 feet. Most of the country is low plains.', ['Mount Afadjato 885 m', 'mostly low plains'], [('Mount Afadjato', ['885'])]),
 # Guinea
 ('gn', 'geography', 'The Niger River and its tributary, the Milo River, both start in the highlands of Guinea.', ['Niger and its important tributary, the Milo River'], [('Niger River', ['guinea'])]),
 ('gn', 'economy', 'Guinea has about one quarter of the world\'s known bauxite, the ore used to make aluminum.', ['bauxite'], [('Economy of Guinea', ['quarter of the world'])]),
 ('gn', 'geography', 'Mount Nimba, on the border with Liberia and Côte d\'Ivoire, is Guinea\'s highest point at about 5,700 feet.', ['Mont Nimba 1,752 m'], [('Mount Nimba', ['1,752', 'guinea'])]),
 ('gn', 'geography', 'Guinea has a flat coastal plain and a hilly to mountainous interior. The rainy season lasts from June to November.', ['generally flat coastal plain, hilly to mountainous interior', 'June to November'], [('Guinea', ['rainy season'])]),
 # Guinea-Bissau
 ('gw', 'geography', 'Guinea-Bissau is swampy along its west coast and low-lying inland.', ['swampy along its western coast and is low-lying inland'], [('Guinea-Bissau', ['swamps'])]),
 ('gw', 'geography', 'The Bijagós Archipelago off the coast of Guinea-Bissau has 18 main islands and many small islets.', ['Bijagos consisting of 18 main islands'], [('Bijagós Archipelago', ['18', 'islands'])]),
 ('gw', 'economy', 'Guinea-Bissau is a major exporter of cashew nuts.', ['major cashew exporter'], [('Economy of Guinea-Bissau', ['cashew'])]),
 ('gw', 'culture', 'Portuguese is the official language of Guinea-Bissau. Most people also speak a Portuguese-based creole language.', ['Portuguese'], [('Guinea-Bissau', ['portuguese', 'creole'])]),
 # Kenya
 ('ke', 'geography', 'Mount Kenya is the second-highest peak in Africa at about 17,000 feet. It still has glaciers even though it sits near the equator.', ['Mount Kenya 5,199 m', 'glaciers are found on Mount Kenya'], [('Mount Kenya', ['glacier', 'second highest mountain in africa'])]),
 ('ke', 'geography', 'Kenya shares Lake Victoria with Tanzania and Uganda. It is the largest tropical lake in the world and the second-largest freshwater lake.', ["world's largest tropical lake", 'second-largest freshwater lake'], [('Lake Victoria', ['largest tropical lake', 'second-largest'])]),
 ('ke', 'geography', 'The Great Rift Valley, a giant crack in the earth\'s surface, runs through the middle of Kenya\'s highlands.', ['Great Rift Valley'], [('Great Rift Valley', ['kenya'])]),
 ('ke', 'economy', 'The Kenyan Highlands are one of the most successful farming regions in Africa. Tea is one of Kenya\'s big exports.', ['Kenyan Highlands comprise one of the most successful agricultural production regions in Africa', 'tea'], [('Economy of Kenya', ['tea'])]),
 ('ke', 'nature', 'Kenya\'s wildlife is valuable to science and also to the country\'s economy. Many tourists visit to see animals in their natural homes.', ['abundant and varied wildlife of scientific and economic value'], [('Wildlife of Kenya', ['elephant'])]),
 # Lesotho
 ('ls', 'geography', 'Lesotho is completely surrounded by South Africa.', ['surrounded by South Africa'], [('Lesotho', ['enclave', 'south africa'])]),
 ('ls', 'geography', 'More than 80 percent of Lesotho is higher than 5,900 feet above sea level. Its lowest point is still about 4,600 feet high.', ['more than 80% of the country is 1,800 m', 'junction of the Orange and Makhaleng Rivers 1,400 m'], [('Lesotho', ['1,400', 'lowest'])]),
 ('ls', 'geography', 'Thabana Ntlenyana is the highest mountain in Lesotho. It rises about 11,400 feet.', ['Thabana Ntlenyana 3,482 m'], [('Thabana Ntlenyana', ['3,482', 'highest'])]),
 ('ls', 'nature', 'Lesotho has cool to cold dry winters and hot, wet summers, so snow can fall on its mountains.', ['cool to cold, dry winters; hot, wet summers'], [('Lesotho', ['snow'])]),
 # Liberia
 ('lr', 'geography', 'Liberia\'s Atlantic coast has lagoons, mangrove swamps, and sandbars that rivers have left behind.', ['lagoons, mangrove swamps, and river-deposited sandbars'], [('Liberia', ['mangrove', 'coast'])]),
 ('lr', 'history', 'Liberia was settled in the early 1800s by formerly enslaved people and other people of color who came from the United States. It was never ruled by a European colonial power.', ['freed enslaved people', 'did not fall under European colonial rule'], [('Liberia', ['american colonization society', 'freed'])]),
 ('lr', 'economy', 'Rubber, iron ore, timber, and diamonds are important products in Liberia.', ['iron ore, timber, diamonds'], [('Economy of Liberia', ['rubber', 'iron ore'])]),
 ('lr', 'geography', 'Mount Wuteve is the highest point in Liberia at about 4,700 feet.', ['Mount Wuteve 1,447 m'], [('Mount Wuteve', ['1,447'])]),
 # Libya
 ('ly', 'geography', 'More than 90 percent of Libya is desert or semidesert.', ['more than 90% of the country is desert or semidesert'], [('Libya', ['sahara'])]),
 ('ly', 'nature', 'Waw an Namus is a volcano in the middle of the Sahara in Libya. Its crater holds an oasis with small lakes, and its name means "oasis of mosquitoes."', ['Waw an Namus', 'oasis of mosquitoes'], [('Waw an Namus', ['oasis', 'mosquitoes'])]),
 ('ly', 'geography', 'Libya\'s highest point, Bikku Bitti, is about 7,400 feet high. Its lowest point is a salt flat about 150 feet below sea level.', ['Bikku Bitti 2,267 m', 'Sabkhat Ghuzayyil -47 m'], [('Bikku Bitti', ['2,267'])]),
 ('ly', 'economy', 'Libya has large amounts of petroleum and natural gas.', ['petroleum, natural gas'], [('Economy of Libya', ['oil'])]),
 # Madagascar
 ('mg', 'geography', 'Madagascar is the world\'s fourth-largest island.', ["world's fourth-largest island"], [('Madagascar', ['fourth-largest island'])]),
 ('mg', 'nature', 'About 90 percent of Madagascar\'s plants and animals are found nowhere else in the world. Ocean currents keep the island isolated from the African continent.', ['approximately 90% of the flora and fauna'], [('Madagascar', ['lemur', 'endemic'])]),
 ('mg', 'economy', 'Madagascar is a leading producer of vanilla.', ['leading vanilla producer'], [('Economy of Madagascar', ['vanilla'])]),
 ('mg', 'geography', 'Maromokotro is Madagascar\'s highest mountain at about 9,400 feet. A high plateau and mountains fill the center of the island.', ['Maromokotro 2,876 m', 'high plateau and mountains in center'], [('Maromokotro', ['2,876'])]),
 # Malawi
 ('mw', 'geography', 'Lake Malawi, also called Lake Nyasa, is about 360 miles long. It is the most prominent natural feature of Malawi.', ['Lake Nyasa, about 580 km (360 mi) long'], [('Lake Malawi', ['360 mi', 'cichlid'])]),
 ('mw', 'nature', 'Lake Malawi has more kinds of fish than any other lake on Earth.', ['more fish species than any other lake on earth'], [('Lake Malawi', ['more species of fish than any other lake'])]),
 ('mw', 'geography', 'Mount Mulanje, also called Sapitwa, is the highest point in Malawi at about 9,800 feet.', ['Sapitwa (Mount Mlanje) 3,002 m'], [('Mount Mulanje', ['3,002'])]),
 ('mw', 'history', 'The name Malawi may come from the Chewa word for "flames." The Maravi people started a powerful kingdom there around 1500.', ['Chewa word for flames', 'Maravi'], [('Malawi', ['maravi', 'flames'])]),
 # Mali
 ('ml', 'geography', 'Mali has three natural zones. The south is farmland, the middle is a dry region called the Sahel, and the north is the Sahara.', ['southern, cultivated Sudanese', 'Sahelian', 'northern, arid Saharan'], [('Mali', ['sahel', 'sahara'])]),
 ('ml', 'history', 'Timbuktu, in Mali, became a large trading center well known for its scholarship under the Songhai Empire.', ['Timbuktu', 'Songhai Empire'], [('Timbuktu', ['manuscripts', 'songhai'])]),
 ('ml', 'geography', 'Mali is landlocked. Its highest point is Hombori Tondo, a rocky peak about 3,800 feet high.', ['landlocked', 'Hombori Tondo 1,155 m'], [('Hombori Tondo', ['1,155'])]),
 ('ml', 'economy', 'Gold is one of Mali\'s most important natural resources and exports.', ['gold, phosphates'], [('Economy of Mali', ['gold'])]),
 # Mauritania
 ('mr', 'geography', 'Mauritania is part of both the Maghreb region of North Africa and the Sahel region of West Africa.', ['Maghreb', 'Sahel'], [('Mauritania', ['maghreb', 'sahel'])]),
 ('mr', 'geography', 'Most of Mauritania is flat, barren Sahara. Most people live in the cities of Nouakchott and Nouadhibou or along the Senegal River.', ['barren, flat plains of the Sahara', 'Nouakchott and Nouadhibou'], [('Mauritania', ['sahara', 'nouakchott'])]),
 ('mr', 'economy', 'Iron ore is one of the most important exports of Mauritania.', ['iron ore'], [('Mauritania Railway', ['iron ore'])]),
 ('mr', 'culture', 'Arabic is Mauritania\'s official language. Pular, Soninke, and Wolof are recognized as national languages.', ['Arabic (official and national)', 'Pular, Soninke, Wolof'], [('Mauritania', ['pulaar', 'wolof'])]),
 # Mauritius
 ('mu', 'nature', 'Mauritius was once home to the dodo, a large flightless bird related to pigeons. The dodo is now extinct.', ['dodo', 'extinct'], [('Dodo', ['mauritius', 'extinct'])]),
 ('mu', 'geography', 'Mauritius is a volcanic island that is almost completely surrounded by coral reefs.', ['volcanic origin', 'coral reefs'], [('Mauritius', ['volcanic', 'coral reef'])]),
 ('mu', 'economy', 'Sugar cane plantations began on Mauritius in the 1700s. Sugar has long been a big part of the economy.', ['sugar cane'], [('Economy of Mauritius', ['sugar'])]),
 ('mu', 'geography', 'The highest point in Mauritius is Mont Piton at about 2,700 feet. A ring of mountains surrounds a central plateau.', ['Mont Piton 828 m', 'central plateau'], [('Mauritius', ['piton de la petite rivière noire'])]),
 # Morocco
 ('ma', 'geography', 'Morocco is the only African country with coastlines on both the Atlantic Ocean and the Mediterranean Sea.', ['only African nation to have both Atlantic and Mediterranean coastlines'], [('Morocco', ['atlantic', 'mediterranean'])]),
 ('ma', 'geography', 'Jebel Toubkal in the Atlas Mountains is Morocco\'s highest peak at about 13,700 feet.', ['Jebel Toubkal 4,165 m', 'Atlas Mountains'], [('Toubkal', ['4,167', 'atlas'])]),
 ('ma', 'economy', 'Morocco is one of the world\'s biggest producers of phosphate, which is used to make fertilizer.', ['phosphates'], [('Economy of Morocco', ['third-largest producer of phosphates'])]),
 ('ma', 'culture', 'Arabic and Tamazight are Morocco\'s official languages. French is often used for business and government.', ['Arabic (official)', 'Tamazight (official)', 'French (often the language of business'], [('Languages of Morocco', ['arabic', 'berber'])]),
 ('ma', 'geography', 'The waters off Morocco\'s Atlantic coast are rich fishing areas.', ['waters off the Atlantic coast are particularly rich fishing areas'], [('Fishing industry in Morocco', ['sardine'])]),
 # Mozambique
 ('mz', 'geography', 'The Zambezi River flows through the north-central part of Mozambique, which is also its most fertile land.', ['Zambezi River flows through the north-central'], [('Zambezi', ['mozambique', 'indian ocean'])]),
 ('mz', 'geography', 'Monte Binga is the highest mountain in Mozambique at about 8,000 feet.', ['Monte Binga 2,436 m'], [('Monte Binga', ['highest'])]),
 ('mz', 'geography', 'Mozambique has a long coast on the Indian Ocean. Most of its land is coastal lowlands.', ['mostly coastal lowlands', 'Indian Ocean'], [('Mozambique', ['indian ocean', 'coast'])]),
 ('mz', 'economy', 'Mozambique has coal, natural gas, and titanium. It also makes electricity from water power.', ['coal, titanium, natural gas, hydropower'], [('Economy of Mozambique', ['coal', 'natural gas'])]),
 # Namibia
 ('na', 'geography', 'Namibia is named after the Namib Desert, which is thought to be the oldest desert in the world.', ['Namib Desert, after which the country is named', 'oldest desert in the world'], [('Namib', ['oldest desert'])]),
 ('na', 'nature', 'About 14 percent of Namibia\'s land is protected. That includes nearly the whole Namib Desert coastal strip.', ['14% of the land is protected'], [('Namib-Naukluft National Park', ['namib'])]),
 ('na', 'geography', 'Namibia has two deserts. The Namib runs along the Atlantic coast, and the Kalahari lies in the east.', ['Namib Desert along coast', 'Kalahari Desert in east'], [('Namibia', ['namib', 'kalahari'])]),
 ('na', 'economy', 'Namibia has diamonds, copper, and uranium.', ['diamonds, copper, uranium'], [('Economy of Namibia', ['diamond', 'uranium'])]),
 ('na', 'geography', 'The highest point in Namibia is Königstein, in the Brandberg massif. It is about 8,400 feet high.', ['Konigstein on Brandberg 2,573 m'], [('Brandberg Mountain', ['2,573'])]),
 # Niger
 ('ne', 'geography', 'Niger is one of the hottest countries in the world. About four-fifths of it is desert.', ['one of the hottest countries in the world', 'northern four-fifths is desert'], [('Niger', ['hot season', 'sahara'])]),
 ('ne', 'geography', 'The Niger River flows through the southwest of the country. Most people live in the southern savanna near the river.', ['Niger River', 'savanna'], [('Niger River', ['niger'])]),
 ('ne', 'economy', 'Niger has some of the world\'s large uranium deposits. Uranium is used as fuel in nuclear power plants.', ['uranium, coal, iron ore'], [('Uranium mining in Niger', ['uranium'])]),
 ('ne', 'culture', 'The Tuareg people have lived in the Sahara region of Niger for centuries.', ['Tuareg'], [('Tuareg people', ['niger', 'sahara'])]),
 # Nigeria
 ('ng', 'culture', 'People in Nigeria speak more than 500 different Indigenous languages. English is the official language, and Hausa, Yoruba, and Igbo are widely spoken.', ['over 500 additional indigenous languages', 'English (official)', 'Hausa, Yoruba, Igbo'], [('Languages of Nigeria', ['over 520', 'hausa'])]),
 ('ng', 'geography', 'The Niger River enters Nigeria in the northwest and flows south through rainforests and swamps. It ends in a big delta on the Gulf of Guinea.', ['Niger River enters the country in the northwest', 'delta in the Gulf of Guinea'], [('Niger Delta', ['delta', 'gulf of guinea'])]),
 ('ng', 'geography', 'Nigeria\'s tallest mountain is Chappal Waddi at about 7,900 feet.', ['Chappal Waddi 2,419 m'], [('Chappal Waddi', ['2,419'])]),
 ('ng', 'economy', 'Petroleum and natural gas are major natural resources in Nigeria.', ['natural gas, petroleum'], [('Economy of Nigeria', ['oil', 'petroleum'])]),
 ('ng', 'culture', 'More than 250 ethnic groups live in Nigeria.', ['250 ethnic groups'], [('Nigeria', ['ethnic groups', '250'])]),
 # Rwanda
 ('rw', 'geography', 'Rwanda is a rugged, hilly country. Its land slopes from mountains in the west down toward the east.', ['altitude declining from west to east', 'mountainous'], [('Rwanda', ['hills', 'mountain'])]),
 ('rw', 'geography', 'Volcan Karisimbi is Rwanda\'s highest point at about 14,800 feet. Snow and frost can sometimes happen on high mountains there.', ['Volcan Karisimbi 4,519 m', 'frost and snow possible'], [('Mount Karisimbi', ['4,507', 'volcano'])]),
 ('rw', 'culture', 'Kinyarwanda is spoken by about 93 percent of Rwandans. Kinyarwanda, French, English, and Swahili are all official languages.', ['Kinyarwanda (official', '93.2%'], [('Kinyarwanda', ['rwanda', 'official'])]),
 ('rw', 'nature', 'Rwanda has two rainy seasons each year, from February to April and from November to January.', ['two rainy seasons (February to April, November to January)'], [('Rwanda', ['two rainy seasons'])]),
 # Sao Tome and Principe
 ('st', 'geography', 'Sao Tome and Principe is the second-smallest country in Africa. Only Seychelles is smaller.', ['second-smallest African country'], [('São Tomé and Príncipe', ['second-smallest'])]),
 ('st', 'nature', 'The two main islands are part of a chain of extinct volcanoes, and both are mountainous.', ['chain of extinct volcanoes'], [('São Tomé and Príncipe', ['volcan'])]),
 ('st', 'geography', 'Pico de São Tomé, the country\'s highest point, rises about 6,600 feet.', ['Pico de Sao Tome 2,024 m'], [('Pico de São Tomé', ['2,024'])]),
 ('st', 'economy', 'Cocoa became an important crop on the islands in the 1800s. Cocoa is still a main export today.', ['coffee and cocoa in the 19th century'], [('Economy of São Tomé and Príncipe', ['cocoa'])]),
 # Senegal
 ('sn', 'geography', 'Senegal is the westernmost country on the African mainland.', ['westernmost country on the African continent'], [('Senegal', ['westernmost'])]),
 ('sn', 'geography', 'The Gambia is almost surrounded by Senegal. It looks like a long finger of land pushed into Senegal.', ['The Gambia is almost an enclave within Senegal'], [('Senegal', ['gambia'])]),
 ('sn', 'history', 'Gorée Island, off the coast of Senegal, was once used by European powers as a base for the slave trade. Today it is remembered with a memorial and a museum.', ['Goree'], [('Gorée', ['slave', 'world heritage'])]),
 ('sn', 'economy', 'Fish and phosphates are important resources in Senegal.', ['fish, phosphates'], [('Economy of Senegal', ['fish', 'phosphate'])]),
 # Seychelles
 ('sc', 'geography', 'Seychelles is the smallest country in Africa in both area and population.', ['smallest African country in terms of both area and population'], [('Seychelles', ['smallest'])]),
 ('sc', 'geography', 'Seychelles has 155 islands. 42 are made of granite, and 113 are made of coral.', ['155 islands', '42 granitic and 113 coralline'], [('Seychelles', ['155', 'granitic'])]),
 ('sc', 'geography', 'About 90 percent of the people in Seychelles live on one island, Mahé. Mahé is also home to the capital city, Victoria.', ['Mahe', 'about 90% of the population'], [('Mahé, Seychelles', ['victoria'])]),
 ('sc', 'nature', 'Seychelles has two World Heritage Sites, Aldabra Atoll and the Vallée de Mai Nature Reserve. Both are protected for their nature.', ['2 (both natural)', 'Aldabra Atoll', 'Vallée de Mai'], [('Aldabra', ['world heritage', 'giant tortoise']), ('Vallée de Mai Nature Reserve', ['coco de mer'])]),
 # Sierra Leone
 ('sl', 'nature', 'The coast of Sierra Leone can get about 195 inches of rain in a year. That makes it one of the wettest places on the coast of West Africa.', ['rainfall along the coast can reach 495 cm (195 in)'], [('Sierra Leone', ['rainy season', 'tropical'])]),
 ('sl', 'geography', 'Loma Mansa, also called Bintumani, is Sierra Leone\'s highest peak at about 6,400 feet.', ['Loma Mansa (Bintimani) 1,948 m'], [('Bintumani', ['highest'])]),
 ('sl', 'economy', 'Sierra Leone has valuable diamonds, bauxite, and iron ore.', ['diamonds, titanium ore, bauxite'], [('Economy of Sierra Leone', ['diamond'])]),
 ('sl', 'geography', 'The land in Sierra Leone includes mangrove swamps on the coast, wooded hills, an upland plateau, and mountains in the east.', ['coastal belt of mangrove swamps'], [('Sierra Leone', ['mangrove'])]),
 # Somalia
 ('so', 'geography', 'Somalia has the longest coastline on the African mainland, about 1,900 miles.', ['3,025 km'], [('Somalia', ['longest coastline'])]),
 ('so', 'geography', 'Somalia lies on the Horn of Africa near the Red Sea route. This puts it close to the Bab-el-Mandeb waterway.', ['Horn of Africa', 'Bab el Mandeb'], [('Horn of Africa', ['somalia'])]),
 ('so', 'geography', 'Mount Shimbiris, about 8,100 feet high, is the highest point in Somalia.', ['Mount Shimbiris 2,460 m'], [('Shimbiris', ['2,460'])]),
 ('so', 'culture', 'Somali and Arabic are Somalia\'s official languages.', ['Somali (official)', 'Arabic (official)'], [('Somali language', ['somalia', 'official'])]),
 # South Africa
 ('za', 'geography', 'Cape Agulhas, not the Cape of Good Hope, is the southernmost point of Africa. It is where the Atlantic and Indian Oceans meet.', ['is the southernmost point of the African continent'], [('Cape Agulhas', ['southernmost', 'indian ocean'])]),
 ('za', 'geography', 'South Africa completely surrounds Lesotho and almost completely surrounds Eswatini.', ['South Africa completely surrounds Lesotho'], [('South Africa', ['lesotho', 'eswatini'])]),
 ('za', 'culture', 'South Africa has many official languages. Zulu, Xhosa, Afrikaans, and English are four of them.', ['isiZulu or Zulu (official)', 'isiXhosa or Xhosa (official)', 'Afrikaans (official)', 'English (official)'], [('Languages of South Africa', ['zulu', 'xhosa', 'afrikaans', 'official languages'])]),
 ('za', 'economy', 'South Africa has huge amounts of gold, platinum, and diamonds.', ['gold, chromium', 'platinum', 'gem diamonds'], [('Economy of South Africa', ['gold', 'platinum'])]),
 ('za', 'geography', 'The highest point in South Africa is Ntheledi, also called Mafadi, at about 11,300 feet. It is on the border with Lesotho.', ['Ntheledi (Mafadi) 3,450 m'], [('Mafadi', ['highest mountain in the nation of south africa'])]),
 # South Sudan
 ('ss', 'nature', 'The Sudd is a huge swamp in South Sudan formed by the White Nile. It is one of the largest wetlands in the world.', ['The Sudd is a vast swamp', 'one of the world\'s largest wetlands'], [('Sudd', ['wetland', 'white nile'])]),
 ('ss', 'geography', 'South Sudan is landlocked. Its highest point is Kinyeti at about 10,500 feet, near the border with Uganda.', ['landlocked', 'Kinyeti 3,187 m'], [('Mount Kinyeti', ['3,187', 'uganda'])]),
 ('ss', 'culture', 'English is the official language of South Sudan. People also speak Arabic and many African languages, including Dinka, Nuer, Bari, Zande, and Shilluk.', ['English (official)', 'Dinka, Nuer, Bari, Zande, Shilluk'], [('Languages of South Sudan', ['dinka', 'nuer'])]),
 ('ss', 'economy', 'South Sudan has petroleum, gold, diamonds, and hardwood trees.', ['gold, diamonds, petroleum, hardwoods'], [('Economy of South Sudan', ['oil'])]),
 # Sudan
 ('sd', 'geography', 'The White Nile and the Blue Nile meet at Khartoum in Sudan. Together they form the River Nile.', ['White Nile and the Blue Nile, meet at Khartoum'], [('Khartoum', ['white nile', 'blue nile'])]),
 ('sd', 'history', 'The Island of Meroe in Sudan is a World Heritage Site. It holds ruins of the ancient Kingdom of Kush, including many pyramids.', ['archaeological sites of the island of Meroe'], [('Meroë', ['pyramid', 'kush'])]),
 ('sd', 'geography', 'Jabal Marrah, a volcanic mountain, is the highest point in Sudan at about 10,000 feet.', ['Jabal Marrah 3,042 m'], [('Jebel Marra', ['3,042'])]),
 ('sd', 'geography', 'Most of northern Sudan is desert. The rest is mostly a flat, featureless plain.', ['generally flat, featureless plain; desert dominates the north'], [('Sudan', ['nubian desert', 'sahara'])]),
 # Togo
 ('tg', 'geography', 'Togo is a narrow country, but it has six different land regions.', ['six distinct geographic regions'], [('Togo', ['savanna', 'plateau'])]),
 ('tg', 'economy', 'Phosphates are one of Togo\'s main natural resources and exports.', ['phosphates, limestone'], [('Economy of Togo', ['phosphate'])]),
 ('tg', 'geography', 'Mount Agou is the highest point in Togo at about 3,200 feet.', ['Mont Agou 986 m'], [('Mont Agou', ['986'])]),
 ('tg', 'geography', 'Togo\'s coast is a low plain with lagoons and marshes. The climate is hot and humid in the south and drier in the north.', ['low coastal plain with extensive lagoons and marshes'], [('Togo', ['lagoon'])]),
 # Tunisia
 ('tn', 'geography', 'Tunisia has mountains in the north, a hot, dry central plain, and the edge of the Sahara in the south.', ['mountains in north', 'merges into the Sahara'], [('Tunisia', ['sahara', 'atlas'])]),
 ('tn', 'history', 'The ancient city of Carthage was built on the coast of what is now Tunisia. It was a rival of Rome.', ['Carthage'], [('Carthage', ['tunis', 'rome'])]),
 ('tn', 'geography', 'Jebel ech Chambi is the highest point in Tunisia at about 5,100 feet.', ['Jebel ech Chambi 1,544 m'], [('Jebel ech Chambi', ['1,544'])]),
 ('tn', 'economy', 'Tunisia grows many olives and exports olive oil.', ['olive'], [('Olive oil', ['tunisia'])]),
 # Uganda
 ('ug', 'geography', 'Lake Victoria is shared by Uganda, Kenya, and Tanzania. It is the largest tropical lake in the world.', ["world's largest tropical lake", 'Kenya, Tanzania, and Uganda'], [('Lake Victoria', ['largest tropical lake', 'uganda'])]),
 ('ug', 'geography', 'Margherita Peak on Mount Stanley is Uganda\'s highest point at about 16,800 feet. It is in the Rwenzori Mountains.', ['Margherita Peak on Mount Stanley 5,110 m'], [('Margherita Peak', ['5,109', 'rwenzori'])]),
 ('ug', 'history', 'In the 1860s, British explorers came to Uganda looking for the source of the Nile River.', ['source of the Nile'], [('Source of the Nile', ['uganda', 'lake victoria'])]),
 ('ug', 'geography', 'Uganda has many lakes and rivers and is fertile and well watered.', ['fertile, well-watered country with many lakes and rivers'], [('Uganda', ['lakes', 'rivers'])]),
 # Tanzania
 ('tz', 'geography', 'Mount Kilimanjaro is the highest mountain in Africa at about 19,300 feet. It is also one of only three places in Africa that has glaciers.', ['Kilimanjaro (highest point in Africa) 5,895 m', 'one of only three mountain ranges on the continent that has glaciers'], [('Mount Kilimanjaro', ['highest mountain in africa', 'glacier'])]),
 ('tz', 'geography', 'Tanzania is bordered by three of the biggest lakes in Africa: Lake Victoria, Lake Tanganyika, and Lake Malawi. Tanganyika is the second-deepest lake in the world.', ['Lake Victoria', 'Lake Tanganyika', 'second-deepest'], [('Lake Tanganyika', ['second deepest', 'tanzania'])]),
 ('tz', 'nature', 'Serengeti National Park, Ngorongoro Conservation Area, and Selous Game Reserve are World Heritage Sites in Tanzania.', ['Serengeti National Park', 'Ngorongoro Conservation Area', 'Selous Game Reserve'], [('Serengeti', ['wildebeest', 'tanzania'])]),
 ('tz', 'science', 'Tanzanite is a blue-purple gemstone found only in Tanzania.', ['tanzanite, found only in Tanzania'], [('Tanzanite', ['tanzania', 'blue'])]),
 ('tz', 'culture', 'Kiswahili, also called Swahili, is Tanzania\'s official language. English is used for business and higher education.', ['Kiswahili or Swahili (official)', 'English (official'], [('Swahili language', ['tanzania'])]),
 # Zambia
 ('zm', 'geography', 'Lake Kariba, on the border of Zambia and Zimbabwe, holds more water than any other human-made lake. It holds about 43 cubic miles.', ['largest reservoir by volume', '43 cu mi'], [('Lake Kariba', ['largest', 'volume'])]),
 ('zm', 'geography', 'Victoria Falls, on the Zambezi River, is one of the biggest waterfalls on Earth. Zambia and Zimbabwe share it. Its local name, Mosi-oa-Tunya, is a World Heritage Site.', ['Mosi-oa-Tunya/Victoria Falls'], [('Victoria Falls', ['mosi-oa-tunya', 'zambezi'])]),
 ('zm', 'economy', 'Copper is a major export of Zambia. Zambia also has cobalt.', ['copper, cobalt'], [('Copperbelt Province', ['copper'])]),
 ('zm', 'geography', 'Zambia is landlocked. Most of the country is a high plateau with some hills and mountains.', ['landlocked', 'mostly high plateau'], [('Zambia', ['plateau', 'landlocked'])]),
 # Zimbabwe
 ('zw', 'geography', 'In full flood, Victoria Falls forms the world\'s biggest curtain of falling water. It lies on the border of Zimbabwe and Zambia.', ['Victoria Falls', 'world\'s largest curtain of falling water'], [('Victoria Falls', ['largest'])]),
 ('zw', 'history', 'Zimbabwe is named after Great Zimbabwe, a medieval stone city. The name means "houses of stones."', ['Great Zimbabwe', 'houses of stones'], [('Great Zimbabwe', ['stone', 'zimbabwe'])]),
 ('zw', 'geography', 'Mount Inyangani is Zimbabwe\'s highest point at about 8,500 feet.', ['Inyangani 2,592 m'], [('Mount Nyangani', ['2,592'])]),
 ('zw', 'geography', 'Lake Kariba, shared with Zambia, is the largest human-made lake in the world by volume.', ['Lake Kariba'], [('Lake Kariba', ['zimbabwe', 'largest'])]),
 # Saint Helena
 ('sh', 'nature', 'Saint Helena has at least 40 kinds of plants that grow nowhere else in the world.', ['at least 40 species of plants unknown elsewhere'], [('Saint Helena', ['endemic'])]),
 ('sh', 'history', 'Napoleon Bonaparte, the French emperor, was sent to live on Saint Helena from 1815 until he died in 1821.', ["Napoleon Bonaparte's exile from 1815"], [('Napoleon', ['saint helena', '1821'])]),
 ('sh', 'nature', 'Ascension Island is a breeding ground for sea turtles and sooty terns.', ['breeding ground for sea turtles and sooty terns'], [('Ascension Island', ['turtle'])]),
 ('sh', 'geography', 'Queen Mary\'s Peak on Tristan da Cunha is the highest island mountain in the South Atlantic, about 6,800 feet high.', ["Queen Mary's Peak on Tristan da Cunha 2,060 m"], [('Queen Mary\'s Peak', ['2,062'])]),
]

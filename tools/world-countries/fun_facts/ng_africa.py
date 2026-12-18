# Extra facts for Africa, written in our own words. Topics were suggested by National Geographic Kids country pages,
# but every claim is confirmed by the CIA World Factbook and/or Wikipedia (see check strings).
# Each fact: (code, category, text, factbook_checks, [(wikipedia_title, [checks])]).
FACTS = [
 # Botswana
 ('bw', 'history', 'Botswana became independent from Britain in 1966, when its old name, Bechuanaland, was changed. Botswana means "land of the Tswana."', ['independence in 1966', 'land of the Tswana'], [('Botswana', ['1966', 'bechuanaland'])]),
 ('bw', 'economy', 'Diamonds were found at Orapa in 1967, just a year after independence. Diamond mining helped Botswana\'s economy grow quickly.', ['diamonds'], [('Orapa diamond mine', ['1967', 'botswana'])]),
 ('bw', 'culture', 'The pula, Botswana\'s money, is named for the Setswana word for rain. Rain is very valuable in a dry country.', ['pula'], [('Botswana pula', ['rain', 'setswana'])]),
 # Cameroon
 ('cm', 'history', 'Germany took over the area in 1884 and called it Kamerun. After World War I, France and the United Kingdom divided it. French Cameroon became independent in 1960.', ['German colony known as Kamerun in 1884', 'divided between France and the UK'], [('Cameroon', ['kamerun', '1884', '1960'])]),
 ('cm', 'history', 'The name Cameroon comes from the Portuguese word for shrimp. Portuguese sailors named the Wouri River the "River of Prawns."', [], [('Cameroon', ['shrimp', 'wouri']), ('Wouri River', ['camarões'])]),
 ('cm', 'economy', 'Crude oil, natural gas, gold, cocoa beans, and wood were Cameroon\'s top exports in 2023.', ['crude petroleum, natural gas, gold, cocoa beans, wood'], [('Economy of Cameroon', ['cocoa', 'oil'])]),
 # Egypt
 ('eg', 'geography', 'Egypt is split into Upper Egypt in the south and Lower Egypt in the north. The names are based on the Nile, which flows from the higher south to the lower north.', ['Nile'], [('Upper Egypt', ['south', 'nile']), ('Lower Egypt', ['north', 'nile'])]),
 ('eg', 'history', 'Egypt\'s first united kingdom arose more than 5,000 years ago. Pharaohs then ruled for about three thousand years.', ['unified kingdom arose circa 3200 B.C.', 'three millennia'], [('Ancient Egypt', ['unif', 'pharaoh'])]),
 ('eg', 'culture', 'About one in ten Egyptians is Christian, and most of them belong to the Coptic Orthodox Church. The Copts are one of the oldest Christian communities in the world.', ['Coptic Orthodox', 'Christian'], [('Copts', ['christian', 'egypt'])]),
 # Ghana
 ('gh', 'history', 'In 1957, Ghana became the first country in Sub-Saharan Africa to gain independence from colonial rule. Its first leader was Kwame Nkrumah.', ['first Sub-Saharan country in colonial Africa to gain its independence', 'Kwame NKRUMAH'], [('Ghana', ['1957', 'nkrumah'])]),
 ('gh', 'culture', 'Kente is a colorful woven cloth made by the Asante and Ewe peoples of Ghana. People wear it for special occasions.', [], [('Kente cloth', ['ghana', 'asante', 'ewe'])]),
 ('gh', 'history', 'Portuguese traders arrived on the coast of Ghana in the 1400s. They came for gold, and the area later became known as the Gold Coast.', ['Portuguese'], [('Gold Coast (region)', ['portuguese', 'gold'])]),
 ('gh', 'nature', 'Kakum National Park in Ghana has a canopy walkway, a series of rope bridges high in the trees of the rain forest.', [], [('Kakum National Park', ['canopy walkway']), ('Canopy walkway', ['kakum'])]),
 # Kenya
 ('ke', 'geography', 'Lake Turkana in northern Kenya is the largest desert lake in the world. Its water sometimes looks jade green, so it is nicknamed the Jade Sea.', ['Lake Turkana'], [('Lake Turkana', ['jade', 'desert'])]),
 ('ke', 'history', 'Kenya\'s Turkana Basin is one of the places where scientists have found some of the oldest fossils of human ancestors.', ['Turkana'], [('Turkana Basin', ['hominin', 'fossil']), ('Turkana Boy', ['kenya', 'homo erectus'])]),
 ('ke', 'history', 'Kenya became independent from Britain in 1963. Jomo Kenyatta was its first president.', ['independence in 1963', 'Jomo KENYATTA'], [('Kenya', ['1963', 'kenyatta'])]),
 # Libya
 ('ly', 'geography', 'Most of Libya\'s people live along the Mediterranean coast, because the rest of the country is mostly desert.', ['coast'], [('Libya', ['desert'])]),
 ('ly', 'science', 'The Great Man-Made River is a huge system of underground pipes that carries water from deep under the Sahara to Libya\'s cities.', [], [('Great Man-Made River', ['pipeline', 'aquifer']), ('Libya', ['man-made river'])]),
 ('ly', 'history', 'Italy took control of Libya in 1911 and held it until 1943. Libya became independent in 1951.', ['Italians supplanted the Ottoman Turks', 'independence in 1951'], [('Libya', ['1911', '1951'])]),
 # Morocco
 ('ma', 'history', 'Morocco won its independence from France in 1956. It sits just across the Strait of Gibraltar from Spain.', ['independence struggle with France ended successfully in 1956'], [('Morocco', ['1956', 'strait of gibraltar'])]),
 ('ma', 'culture', 'Morocco is one of only three kingdoms in Africa. The other two are Lesotho and Eswatini.', [], [('Morocco', ['monarchy']), ('List of current monarchies', ['lesotho', 'eswatini', 'morocco'])]),
 ('ma', 'geography', 'The Atlas Mountains run through Morocco. They separate the cooler coast from the Sahara Desert.', ['Atlas Mountains'], [('Atlas Mountains', ['morocco', 'sahara'])]),
 ('ma', 'nature', 'The Barbary macaque, a tailless monkey, lives in the mountain forests of Morocco.', [], [('Barbary macaque', ['morocco', 'atlas']), ('Morocco', ['barbary macaque'])]),
 # Madagascar
 ('mg', 'history', 'People first settled Madagascar between about A.D. 350 and 550. The first settlers came from Indonesia, across the Indian Ocean.', ['between A.D. 350 and 550 with settlers from present-day Indonesia'], [('Madagascar', ['indonesia', 'austronesian'])]),
 ('mg', 'history', 'France made Madagascar a colony in 1896. The island became independent again in 1960.', ['French conquered the island in 1896', 'independence was regained in 1960'], [('Madagascar', ['1896', '1960'])]),
 ('mg', 'nature', 'Lemurs live naturally only on Madagascar. They come in many sizes, and many are in danger of dying out.', [], [('Lemur', ['madagascar', 'endangered']), ('Madagascar', ['lemur'])]),
 ('mg', 'culture', 'The valiha is a Malagasy instrument made from a bamboo tube with strings. It is considered a national instrument of Madagascar.', [], [('Valiha', ['madagascar', 'bamboo']), ('Music of Madagascar', ['valiha'])]),
 # Nigeria
 ('ng', 'history', 'Nigeria became independent from Britain in 1960. It held its first lasting civilian government and wrote a new constitution in 1999.', ['independence from Britain in 1960', 'new constitution in 1999'], [('Nigeria', ['1960', '1999'])]),
 ('ng', 'history', 'The Nok culture lived in central Nigeria more than 2,000 years ago. Its people made clay sculptures that are some of the oldest in West Africa.', [], [('Nok culture', ['terracotta', 'nigeria']), ('Nigeria', ['nok'])]),
 ('ng', 'geography', 'Abuja became Nigeria\'s capital in 1991. It replaced Lagos, which is still the biggest city.', ['ABUJA (capital)', 'Lagos'], [('Abuja', ['1991', 'lagos'])]),
 # Rwanda
 ('rw', 'history', 'Rwanda became independent in 1962. Before that, Germany ruled it first, and then Belgium took over after World War I.', ['1 July 1962', 'Belgium'], [('Rwanda', ['german', 'belgium', '1962'])]),
 ('rw', 'nature', 'Volcanoes National Park in Rwanda protects mountain gorillas. Visitors who hike there to see the gorillas bring in a lot of money for the country.', [], [('Volcanoes National Park', ['mountain gorilla', 'tourism'])]),
 ('rw', 'culture', 'The intore is a traditional Rwandan dance performed by men. Its name means "chosen ones," and it is often performed with drumming.', [], [('Intore', ['dance', 'rwanda']), ('Culture of Rwanda', ['intore'])]),
 # Tanzania
 ('tz', 'history', 'Tanganyika and Zanzibar joined in 1964 to form Tanzania. The name blends the two names.', ['1964'], [('Tanzania', ['1964', 'tanganyika', 'zanzibar'])]),
 ('tz', 'history', 'Olduvai Gorge in Tanzania is a famous place for finding fossils of early humans. Louis and Mary Leakey made major discoveries there.', [], [('Olduvai Gorge', ['leakey', 'fossil']), ('Louis Leakey', ['olduvai'])]),
 ('tz', 'nature', 'Gombe Stream National Park in Tanzania is where Jane Goodall began her famous study of wild chimpanzees in 1960.', [], [('Gombe Stream National Park', ['jane goodall', 'chimpanzee']), ('Jane Goodall', ['gombe', '1960'])]),
 ('tz', 'geography', 'Tanzania\'s official capital is Dodoma, but Dar es Salaam is the biggest city and handles much of the government.', ['DODOMA (legislative capital)', 'DAR ES SALAAM (administrative capital)'], [('Dodoma', ['capital', 'dar es salaam'])]),
 # South Africa
 ('za', 'geography', 'The Drakensberg is a mountain range in eastern South Africa. Its name means "Dragon Mountains" in Afrikaans.', ['Maloti-Drakensberg Park'], [('Drakensberg', ['dragon', 'afrikaans'])]),
 ('za', 'history', 'The Sterkfontein caves near Johannesburg have produced some of the oldest human-ancestor fossils ever found. The area is called the Cradle of Humankind.', ['Fossil Hominid Sites of South Africa'], [('Sterkfontein', ['fossil', 'cradle of humankind'])]),
 ('za', 'history', 'Nelson Mandela spent 27 years in prison for fighting apartheid. He was freed in 1990 and became South Africa\'s president in 1994.', ['Nelson MANDELA spent decades'], [('Nelson Mandela', ['27 years', '1990', '1994'])]),
 ('za', 'nature', 'Boulders Beach near Cape Town has a protected colony of African penguins.', [], [('Boulders Beach', ['african penguin', 'cape town']), ('African penguin', ['south africa', 'boulders'])]),
 ('za', 'history', 'The Dutch founded Cape Town in 1652 as a supply stop for ships sailing between the Netherlands and Asia.', ['founding the city of Cape Town', '1652'], [('Cape Town', ['1652', 'dutch'])]),
]

# Extra Asia/Oceania facts drawn from National Geographic Kids pages, each re-confirmed against the CIA Factbook and/or Wikipedia.
# Each fact: (code, category, text, factbook_checks, [(wikipedia_title, [checks])]).
FACTS = [
 # Afghanistan
 ('af', 'geography', 'Afghanistan has no coastline at all. It is landlocked, so its neighbors include Iran, Pakistan, and three countries to the north.', ['0 km (landlocked)', 'Tajikistan', 'Uzbekistan'], [('Afghanistan', ['landlocked'])]),
 ('af', 'nature', 'Afghanistan is famous for lapis lazuli, a deep blue stone. People have dug it from mines there for thousands of years and used it in jewelry and art.', [], [('Lapis lazuli', ['Afghanistan']), ('Afghanistan', ['lapis lazuli'])]),
 # Azerbaijan
 ('az', 'nature', 'At Yanar Dag in Azerbaijan, a hillside has been burning for decades. Natural gas leaks out of the ground and keeps the flames going.', [], [('Yanar Dag', ['natural gas']), ('Azerbaijan', ['yanar dag'])]),
 ('az', 'geography', 'Azerbaijan has hundreds of mud volcanoes. Instead of lava, they bubble up mud and gas.', [], [('Mud volcano', ['Azerbaijan']), ('Azerbaijan', ['mud volcano'])]),
 # China
 ('cn', 'geography', 'The Yangtze is China\'s longest river. At about 3,900 miles long, it is also the third-longest river in the world.', ['Yangtze - 6,300 km'], [('Yangtze', ['third-longest'])]),
 ('cn', 'history', 'The Qin dynasty began in 221 B.C. and was the first to unite China into one empire.', [], [('Qin dynasty', ['221 bc', 'first']), ('History of China', ['qin'])]),
 ('cn', 'history', 'Ancient China gave the world paper, printing, gunpowder, and the compass. People call these the Four Great Inventions.', [], [('Four Great Inventions', ['paper', 'printing', 'gunpowder', 'compass'])]),
 ('cn', 'nature', 'Wild giant pandas live in the mountains of central China, where they eat mostly bamboo.', [], [('Giant panda', ['bamboo', 'sichuan']), ('China', ['giant panda'])]),
 # Israel
 ('il', 'government', 'Israel\'s parliament is called the Knesset. It has 120 members who are chosen in national elections.', ['120 (all directly elected)'], [('Knesset', ['120'])]),
 ('il', 'nature', 'A coral reef grows along the coast near the Israeli city of Eilat on the Red Sea. Turtles and many kinds of fish live there.', [], [('Eilat', ['coral']), ('Gulf of Aqaba', ['coral'])]),
 # India
 ('in', 'history', 'About 5,000 years ago, a civilization grew up along the Indus River. Its cities, such as Harappa and Mohenjo-daro, had brick buildings and drainage systems.', [], [('Indus Valley Civilisation', ['harappa', 'mohenjo-daro', 'brick', 'drainage'])]),
 ('in', 'culture', 'Buddhism, Sikhism, and Jainism all began in India.', ['Sikh 1.7%'], [('Buddhism', ['india']), ('Sikhism', ['punjab']), ('Jainism', ['india'])]),
 ('in', 'nature', 'The Sundarbans, on the coast of the Bay of Bengal, is a huge mangrove forest. Tigers live there and swim in its waterways.', [], [('Sundarbans', ['mangrove', 'tiger', 'bay of bengal'])]),
 # Iraq
 ('iq', 'history', 'Iraq\'s name probably comes from Uruk, a city built by the ancient Sumerians. Uruk is also where an early form of writing called cuneiform was developed.', ['derives from Uruk'], [('Uruk', ['cuneiform', 'sumer'])]),
 ('iq', 'history', 'About 3,700 years ago, the Babylonian king Hammurabi had a list of laws carved into stone in what is now Iraq. It is one of the oldest known sets of written laws.', [], [('Code of Hammurabi', ['babylon', 'laws']), ('Hammurabi', ['babylon'])]),
 # Iran
 ('ir', 'history', 'Iran was known as Persia until 1935. Many people still call its language Persian.', ['Known as Persia until 1935'], [('Iran', ['persia']), ('Name of Iran', ['1935'])]),
 ('ir', 'geography', 'Iran has coasts on two different bodies of water, the Persian Gulf in the south and the Caspian Sea in the north.', ['bordering the Gulf of Oman, the Persian Gulf, and the Caspian Sea'], [('Geography of Iran', ['caspian', 'persian gulf'])]),
 # Japan
 ('jp', 'science', 'Japan has about 1,500 earthquakes and tremors every year. Most are too small to cause damage, but a few are strong.', ['about 1,500 seismic occurrences'], [('Japan', ['earthquake']), ('Geology of Japan', ['earthquake'])]),
 ('jp', 'government', 'Japan\'s emperor is a symbol of the nation and does not run the government. Elected leaders make the decisions.', ['symbol of national unity'], [('Emperor of Japan', ['symbol'])]),
 ('jp', 'geography', 'The Japanese Alps run down the middle of Honshu, Japan\'s biggest island.', [], [('Japanese Alps', ['honshu']), ('Honshu', ['japanese alps'])]),
 # North Korea
 ('kp', 'geography', 'A buffer strip called the Demilitarized Zone, or DMZ, separates North Korea from South Korea. It is about 155 miles long and about 2.5 miles wide.', [], [('Korean Demilitarized Zone', ['250 km', '4 km']), ('Korean Armistice Agreement', ['demilitarized zone'])]),
 ('kp', 'geography', 'The Yalu River begins on Paektu-san and forms much of the border between North Korea and China.', [], [('Yalu River', ['paektu mountain', 'china–north korea']), ('Paektu Mountain', ['yalu'])]),
 # South Korea
 ('kr', 'geography', 'The Han River flows through Seoul, the capital of South Korea.', ['SEOUL'], [('Han River (Korea)', ['seoul'])]),
 ('kr', 'nature', 'Jeju Island, off the southern coast of South Korea, was formed by volcanoes.', [], [('Jeju Island', ['volcan']), ('Hallasan', ['volcano'])]),
 # Laos
 ('la', 'nature', 'Laos has a rainy season from May to November and a dry season from December to April.', ['rainy season (May to November); dry season (December to April)'], [('Laos', ['monsoon'])]),
 ('la', 'geography', 'The Bolaven Plateau in southern Laos has rich soil and a cool climate. Coffee is a major crop there.', [], [('Bolaven Plateau', ['coffee']), ('Laos', ['coffee'])]),
 # Mongolia
 ('mn', 'culture', 'Naadam is Mongolia\'s biggest summer festival. The main events are wrestling, archery, and horse racing.', [], [('Naadam', ['wrestling', 'archery', 'horse']), ('Mongolia', ['naadam'])]),
 ('mn', 'culture', 'Many Mongolian families live in gers, round tents that can be taken down and moved. People who move with their herds have used them for centuries.', [], [('Ger', ['mongolia']), ('Yurt', ['mongolia'])]),
 ('mn', 'science', 'The first dinosaur eggs ever identified were found in the Gobi Desert in the 1920s.', [], [('Gobi Desert', ['dinosaur egg']), ('Roy Chapman Andrews', ['dinosaur egg', 'gobi'])]),
 # Malaysia
 ('my', 'geography', 'Malaysia is split into two parts, Peninsular Malaysia and East Malaysia on the island of Borneo. The South China Sea lies between them.', ['Peninsular Malaysia 2,068 km; East Malaysia 2,607 km'], [('Malaysia', ['east malaysia', 'south china sea', 'borneo'])]),
 ('my', 'government', 'Malaysia has 13 states and 3 federal territories. Kuala Lumpur, the capital, is one of the federal territories.', ['13 states', 'Kuala Lumpur'], [('States and federal territories of Malaysia', ['13 states', 'three federal territories', 'kuala lumpur'])]),
 # Nepal
 ('np', 'history', 'In 2008, Nepal ended its monarchy and became a republic. Its first president was chosen soon after.', ['abolished the monarchy', 'first president'], [('Nepal', ['2008', 'monarchy', 'republic'])]),
 ('np', 'science', 'The Himalayas formed over millions of years as the landmass that is now India crashed into the rest of Asia and pushed the land upward.', [], [('Himalayas', ['collision', 'india']), ('Geology of the Himalayas', ['collision'])]),
 # Philippines
 ('ph', 'science', 'The Philippines lies along the Ring of Fire, so it has many volcanoes and earthquakes.', ['Ring of Fire'], [('Philippines', ['ring of fire'])]),
 ('ph', 'government', 'Filipinos vote for their president, who serves a single six-year term and cannot run again.', ['single 6-year term'], [('President of the Philippines', ['six-year'])]),
 ('ph', 'nature', 'The tamaraw is a small wild buffalo found only on the island of Mindoro in the Philippines.', [], [('Tamaraw', ['mindoro']), ('Mindoro', ['tamaraw'])]),
 ('ph', 'nature', 'The Philippine eagle, the national bird, is one of the largest eagles in the world. It hunts monkeys and other animals in the rainforest.', [], [('Philippine eagle', ['national bird', 'monkey']), ('National symbols of the Philippines', ['philippine eagle'])]),
 # Singapore
 ('sg', 'culture', 'About three out of four people in Singapore are of Chinese descent. Malay and Indian people make up most of the rest.', ['Chinese 74.2%, Malay 13.7%, Indian 8.9%'], [('Demographics of Singapore', ['chinese', 'malay', 'indian'])]),
 ('sg', 'government', 'In 2017, Halimah Yacob became the first woman to serve as Singapore\'s president.', ['HALIMAH Yacob declared president on 13 September 2017'], [('Halimah Yacob', ['first female president'])]),
 # Syria
 ('sy', 'geography', 'Lake Assad is Syria\'s largest lake. It formed behind the Tabqa Dam, which was built across the Euphrates River.', ['Euphrates'], [('Lake Assad', ['tabqa', 'euphrates']), ('Tabqa Dam', ['euphrates'])]),
 ('sy', 'geography', 'Much of Syria is desert or dry plateau, with a narrow coastal plain along the Mediterranean Sea.', ['primarily semiarid and desert plateau; narrow coastal plain'], [('Syrian Desert', ['syria'])]),
 ('sy', 'culture', 'Jasmine is a beloved flower in Syria, and Damascus is sometimes called the City of Jasmine.', [], [('Damascus', ['jasmine'])]),
 # Thailand
 ('th', 'history', 'Thailand was called Siam until 1939.', ['Siamese'], [('Thailand', ['siam', '1939'])]),
 ('th', 'culture', 'Bangkok has so many canals that it was once nicknamed the Venice of the East. Floating markets still sell fruit and food from boats.', [], [('Bangkok', ['canal', 'venice']), ('Floating market', ['thailand'])]),
 # Vietnam
 ('vn', 'geography', 'The Mekong River ends in southern Vietnam, where it splits into many channels and spreads out into a huge delta.', ['Mekong Delta'], [('Mekong Delta', ['vietnam']), ('Mekong', ['delta'])]),
 ('vn', 'geography', 'The Red River Delta in the north is one of Vietnam\'s main rice-growing regions. Hanoi, the capital, is also there.', ['HANOI'], [('Red River Delta', ['rice', 'hanoi'])]),
 ('vn', 'history', 'Ho Chi Minh City, the biggest city in Vietnam, used to be called Saigon.', ['9.321 million Ho Chi Minh City', 'Saigon'], [('Ho Chi Minh City', ['saigon'])]),
 # Yemen
 ('ye', 'geography', 'Part of the Rub\' al Khali, also called the Empty Quarter, is in Yemen. It is one of the largest sand deserts in the world.', [], [('Rub\' al Khali', ['sand desert', 'yemen']), ('Arabian Desert', ['rub'])]),
 ('ye', 'culture', 'The old walled city of Shibam in Yemen is known for tall mud-brick buildings that are hundreds of years old. It is a UNESCO World Heritage Site.', ['Old Walled City of Shibam'], [('Shibam', ['mud', 'unesco'])]),
 ('ye', 'geography', 'Yemen has dry riverbeds called wadis. They fill with water only after heavy rain.', [], [('Wadi', ['ephemeral']), ('Geography of Yemen', ['wadi'])]),
 # Australia
 ('au', 'geography', 'Uluru, a giant sandstone rock in the middle of Australia, is about 1,140 feet tall. It is sacred to the Aboriginal people of the area.', ['Uluṟu-Kata Tjuṯa National Park'], [('Uluru', ['348', 'sandstone', 'sacred'])]),
 ('au', 'geography', 'The Great Artesian Basin under eastern Australia is a giant underground store of water. It is one of the largest in the world.', ['Great Artesian Basin'], [('Great Artesian Basin', ['underground', 'largest'])]),
 ('au', 'culture', 'Australian rules football was invented in Australia, in the 1850s. It is played on a big oval field.', [], [('Australian rules football', ['oval', 'victoria']), ('Australia', ['australian rules'])]),
 ('au', 'nature', 'The platypus and the echidna are mammals that lay eggs, and they live in Australia. Few other mammals do this.', [], [('Monotreme', ['platypus', 'echidna', 'eggs']), ('Platypus', ['australia', 'eggs'])]),
 # New Zealand
 ('nz', 'geography', 'The Cook Strait separates New Zealand\'s North Island from its South Island.', [], [('Cook Strait', ['north island', 'south island']), ('New Zealand', ['cook strait'])]),
 ('nz', 'history', 'The Maori name for New Zealand is Aotearoa, which is often translated as Land of the Long White Cloud.', ['Aotearoa'], [('New Zealand', ['aotearoa', 'long white cloud'])]),
 ('nz', 'nature', 'The kiwi is a bird that cannot fly. It is a national symbol of New Zealand.', ['kiwi (bird)'], [('Kiwi', ['flightless'])]),
 ('nz', 'nature', 'Before people arrived, bats were the only land mammals in New Zealand. Birds and insects filled the roles that mammals have in many other places.', [], [('Fauna of New Zealand', ['bat', 'mammal']), ('New Zealand', ['bat'])]),
]

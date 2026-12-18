# Facts for Asia. Each fact: (code, category, text, factbook_checks, [(wikipedia_title, [checks])]).
# verify.py confirms every check string appears in the cited Factbook entry and in each Wikipedia article.
FB = 'fb'
FACTS = [
 # Afghanistan
 ('af', 'geography', 'The Hindu Kush mountains run across Afghanistan from the northeast to the southwest. They separate the northern provinces from the rest of the country.', ['Hindu Kush mountains that run northeast to southwest divide the northern provinces'], [('Hindu Kush', ['Afghanistan'])]),
 ('af', 'geography', 'Noshak, on the border with Pakistan, is the highest point in Afghanistan. It is about 24,600 feet tall.', ['Noshak 7,492 m'], [('Noshak', ['highest'])]),
 ('af', 'culture', 'Afghanistan has two official languages, Dari and Pashto. Dari is the language that people from different regions most often use to talk to each other.', ['Dari (official, lingua franca)', 'Pashto (official)'], [('Languages of Afghanistan', ['Dari', 'Pashto'])]),
 ('af', 'economy', 'Coal, grapes, and nuts are among the top things Afghanistan sells to other countries.', ['coal, grapes, tropical fruits, gum resins, other nuts'], [('Economy of Afghanistan', ['grapes'])]),
 # Armenia
 ('am', 'geography', 'Lake Sevan is the largest lake in Armenia. It is also the largest lake in the Lesser Caucasus mountain range.', ['Lake Sevan) is the largest lake in this mountain range'], [('Lake Sevan', ['largest body of water in armenia'])]),
 ('am', 'geography', 'Mount Aragats is the highest point in Armenia. It stands about 13,400 feet tall.', ["Aragats Lerrnagagat' 4,090 m"], [('Mount Aragats', ['highest'])]),
 ('am', 'geography', 'Armenia sits on the Armenian Highland, a mountainous region with fast-flowing rivers and very little forest.', ['Armenian Highland with mountains; little forest land; fast flowing rivers'], [('Armenian Highlands', ['Armenia'])]),
 ('am', 'economy', 'Gold, diamonds, and copper ore are among Armenia\'s top exports.', ['gold, diamonds, copper ore'], [('Economy of Armenia', ['diamond'])]),
 # Azerbaijan
 ('az', 'geography', 'Baku, the capital of Azerbaijan, sits on the Absheron Peninsula. This long piece of land sticks out into the Caspian Sea.', ['Baku lies on Abseron Yasaqligi (Apsheron Peninsula) that juts into Caspian Sea'], [('Absheron Peninsula', ['Baku'])]),
 ('az', 'geography', 'The Caspian Sea is the lowest point in Azerbaijan. It is about 92 feet below sea level.', ['Caspian Sea -28 m'], [('Caspian Sea', ['below sea level'])]),
 ('az', 'geography', 'Bazarduzu Dagi, in the Greater Caucasus mountains, is Azerbaijan\'s highest point at about 14,700 feet.', ['Bazarduzu Dagi 4,466 m'], [('Bazardüzü', ['highest'])]),
 ('az', 'geography', 'Azerbaijan has a separate region called Nakhchivan that does not touch the rest of the country. A piece of land like this is called an exclave.', ['Naxcivan exclave'], [('Nakhchivan Autonomous Republic', ['exclave'])]),
 ('az', 'economy', 'Crude oil and natural gas are Azerbaijan\'s biggest exports.', ['crude petroleum, natural gas'], [('Economy of Azerbaijan', ['petroleum'])]),
 # Bahrain
 ('bh', 'geography', 'Bahrain sits in the Persian Gulf, a waterway that much of the world\'s oil must pass through to reach the open ocean.', ['through which much of the Western world\'s petroleum must transit'], [('Persian Gulf', ['oil'])]),
 ('bh', 'nature', 'Pearls are one of Bahrain\'s natural resources. Pearl diving was once a major way for people there to earn a living.', ['pearls'], [('Bahrain', ['pearl'])]),
 ('bh', 'geography', 'Bahrain is very flat. Its highest point, Jabal ad Dukhan, is only about 440 feet above sea level.', ['Jabal ad Dukhan 135 m', 'low desert plain'], [('Jebel Dukhan', ['highest'])]),
 ('bh', 'economy', 'Aluminum is one of Bahrain\'s top exports, along with refined petroleum.', ['refined petroleum, aluminum'], [('Economy of Bahrain', ['aluminum'])]),
 # Bangladesh
 ('bd', 'geography', 'Most of Bangladesh sits on the deltas of huge rivers that flow down from the Himalayas, including the Ganges and the Brahmaputra.', ['deltas of large rivers flowing from the Himalayas'], [('Bangladesh', ['delta'])]),
 ('bd', 'economy', 'Clothing is Bangladesh\'s biggest export. Garments, footwear, and fabric are all among its top five exports.', ['garments, footwear, fabric, textiles'], [('Economy of Bangladesh', ['garment'])]),
 ('bd', 'nature', 'Jute is one of the main crops grown in Bangladesh. This plant is used to make rope and burlap sacks.', ['jute'], [('Jute', ['Bangladesh'])]),
 ('bd', 'geography', 'Bangladesh has a rainy monsoon season from June to October. It is humid and warm, and heavy rain falls.', ['rainy monsoon (June to October)'], [('Climate of Bangladesh', ['monsoon'])]),
 # Bhutan
 ('bt', 'geography', 'Gangkar Puensum is the highest point in Bhutan at about 24,800 feet. It is one of the tallest mountains in the world.', ['Gangkar Puensum 7,570 m'], [('Gangkar Puensum', ['highest'])]),
 ('bt', 'geography', 'Bhutan is landlocked and sits between China and India. It controls several key mountain passes in the Himalayas.', ['landlocked; strategic location between China and India; controls several key Himalayan mountain passes'], [('Bhutan', ['landlocked'])]),
 ('bt', 'nature', 'Bhutan\'s fast-flowing mountain rivers give it a lot of hydropower, which is electricity made from moving water.', ['hydropower'], [('Bhutan', ['hydropower'])]),
 ('bt', 'culture', 'Dzongkha is the official language of Bhutan. Other languages, such as Sharchopkha and Lhotshamkha, are also spoken.', ['Dzongkha (official)', 'Sharchopkha', 'Lhotshamkha'], [('Dzongkha', ['Bhutan'])]),
 # Brunei
 ('bn', 'geography', 'Brunei is split into two parts that Malaysia separates. The eastern part, called Temburong, is almost completely surrounded by Malaysia.', ['two parts physically separated by Malaysia', 'Temburong district'], [('Temburong District', ['exclave'])]),
 ('bn', 'economy', 'Oil and natural gas are the main things Brunei sells to other countries.', ['refined petroleum, natural gas, crude petroleum'], [('Economy of Brunei', ['natural gas'])]),
 ('bn', 'geography', 'Bukit Pagon is the highest point in Brunei. It rises about 6,100 feet above sea level.', ['Bukit Pagon 1,850 m'], [('Bukit Pagon', ['highest'])]),
 ('bn', 'culture', 'Malay is the official language of Brunei. Many people also speak English and Chinese dialects.', ['Malay (Bahasa Melayu) (official), English, Chinese dialects'], [('Languages of Brunei', ['Malay', 'English'])]),
 # Cambodia
 ('kh', 'geography', 'Tonle Sap in Cambodia is the largest freshwater lake in Southeast Asia.', ["Southeast Asia's largest freshwater lake"], [('Tonlé Sap', ['largest freshwater lake'])]),
 ('kh', 'geography', 'Cambodia has a rainy monsoon season from May to November and a dry season from December to April.', ['rainy, monsoon season (May to November); dry season (December to April)'], [('Cambodia', ['monsoon'])]),
 ('kh', 'economy', 'Clothing is Cambodia\'s top export. Garments, computer chips, and footwear are among the main things it sells abroad.', ['garments, semiconductors, trunks and cases, footwear'], [('Economy of Cambodia', ['garment'])]),
 ('kh', 'geography', 'Phnum Aoral is the highest point in Cambodia at about 5,900 feet.', ['Phnum Aoral 1,810 m'], [('Phnom Aural', ['tallest peak in cambodia'])]),
 # China
 ('cn', 'geography', 'Mount Everest, on the border between China and Nepal, is the tallest mountain above sea level. It is about 29,000 feet tall.', ['Mount Everest, on the border with Nepal, is the world\'s tallest peak above sea level'], [('Mount Everest', ['China', 'Nepal'])]),
 ('cn', 'geography', 'The Turpan Depression in China is about 500 feet below sea level. It is the lowest point in the country.', ['Turpan Pendi (Turfan Depression) -154 m'], [('Turpan Depression', ['below sea level'])]),
 ('cn', 'nature', 'The Miao Room in China\'s Gebihe cave system is the largest cave chamber in the world.', ["the largest cave chamber in the world is the Miao Room"], [('Miao Room', ['largest'])]),
 ('cn', 'culture', 'China\'s official language is Mandarin. People in different parts of the country also speak other kinds of Chinese, such as Cantonese and Shanghainese.', ['Standard Chinese or Mandarin (official', 'Yue (Cantonese)', 'Wu (Shanghainese)'], [('Varieties of Chinese', ['Mandarin', 'Cantonese', 'Wu'])]),
 # Cyprus
 ('cy', 'geography', 'Cyprus is the third-largest island in the Mediterranean Sea. Only Sicily and Sardinia are bigger.', ['third largest island in the Mediterranean Sea (after Sicily and Sardinia)'], [('Cyprus', ['third largest'])]),
 ('cy', 'geography', 'Mount Olympus, in the Troodos Mountains, is the highest point in Cyprus. It is about 6,400 feet tall.', ['Mount Olympus 1,951 m'], [('Troodos Mountains', ['Olympus'])]),
 ('cy', 'culture', 'Greek and Turkish are the official languages of Cyprus.', ['Greek (official)', 'Turkish (official)'], [('Cyprus', ['Greek', 'Turkish'])]),
 ('cy', 'economy', 'Cheese is one of Cyprus\'s top exports. Halloumi, a firm cheese often grilled, is a famous cheese from Cyprus.', ['cheese'], [('Halloumi', ['Cyprus'])]),
 # North Korea
 ('kp', 'geography', 'Paektu-san is the highest point in North Korea. It is about 9,000 feet tall.', ['Paektu-san 2,744 m'], [('Paektu Mountain', ['highest'])]),
 ('kp', 'geography', 'Most of North Korea is hills and mountains that are split up by deep, narrow valleys. The mountains in the middle of the country have few people.', ['mostly hills and mountains separated by deep, narrow valleys', 'mountainous interior is isolated and sparsely populated'], [('Geography of North Korea', ['mountain'])]),
 ('kp', 'culture', 'Korean is the language of North Korea. It is also the language of South Korea.', ['Korean'], [('Korean language', ['North Korea', 'South Korea'])]),
 ('kp', 'nature', 'North Korea has coal, iron ore, limestone, and other minerals in the ground.', ['coal, iron ore, limestone, magnesite, graphite'], [('Geography of North Korea', ['coal', 'iron'])]),
 # Georgia
 ('ge', 'nature', 'The four deepest known caves in the world are all in Georgia. Veryovkina Cave is the deepest, at about 7,250 feet down.', ["the world's four deepest caves are all in Georgia", 'Veryovkina Cave at -2,212 (-7,257 ft'], [('Veryovkina Cave', ['deepest'])]),
 ('ge', 'geography', 'Mount Shkhara is the highest point in Georgia. It rises about 17,000 feet in the Caucasus Mountains.', ["Mt'a Shkhara 5,193 m"], [('Shkhara', ['highest'])]),
 ('ge', 'economy', 'Wine is one of Georgia\'s top exports. People there have made wine for thousands of years, often in large clay jars called qvevri.', ['cars, copper ore, electricity, garments, wine'], [('Georgian wine', ['qvevri', 'thousand'])]),
 ('ge', 'nature', 'Georgia\'s warm coastal climate along the Black Sea lets farmers grow tea and citrus fruit.', ['coastal climate and soils allow for important tea and citrus growth'], [('Economy of Georgia (country)', ['tea', 'citrus'])]),
 # India
 ('in', 'geography', 'Kanchenjunga, on the border between India and Nepal, is the third-tallest mountain in the world at about 28,200 feet.', ['Kanchenjunga, third tallest mountain in the world'], [('Kangchenjunga', ['third'])]),
 ('in', 'geography', 'India has many kinds of land. There is the Deccan Plateau in the south, a flat plain along the Ganges River, deserts in the west, and the Himalayas in the north.', ['upland plain (Deccan Plateau) in south, flat to rolling plain along the Ganges, deserts in west, Himalayas in north'], [('India', ['Deccan', 'Himalaya'])]),
 ('in', 'culture', 'Hindi is the most common language in India, spoken by about 44 out of every 100 people. Bengali, Marathi, Telugu, and Tamil are also spoken by millions.', ['Hindi 43.6%', 'Bengali 8%', 'Telugu 6.7%', 'Tamil 5.7%'], [('Languages of India', ['Hindi', 'Bengali', 'Telugu'])]),
 ('in', 'economy', 'Packaged medicine is one of India\'s top five exports.', ['packaged medicine'], [('Pharmaceutical industry in India', ['medicine'])]),
 ('in', 'geography', 'India has a tropical monsoon climate in the south and a cooler, temperate climate in the north.', ['varies from tropical monsoon in south to temperate in north'], [('Monsoon of India', ['monsoon'])]),
 # Indonesia
 ('id', 'geography', 'Indonesia is made of more than 13,000 islands, but only about 900 of them have people living on them permanently.', ['13,466 islands are in the archipelago, of which 922 are permanently inhabited'], [('Indonesia', ['archipelag'])]),
 ('id', 'geography', 'Indonesia is the world\'s largest country made up only of islands. It crosses the equator.', ["Indonesia is the world's largest country composed solely of islands", 'straddles the equator'], [('Indonesia', ['equator'])]),
 ('id', 'geography', 'Puncak Jaya, at about 16,000 feet, is the highest point in Indonesia.', ['Puncak Jaya 4,884 m'], [('Puncak Jaya', ['highest'])]),
 ('id', 'culture', 'More than 700 languages are spoken in Indonesia. The official language, Bahasa Indonesia, is a form of Malay.', ['more than 700 languages are used in Indonesia', 'Bahasa Indonesia (official, modified form of Malay)'], [('Languages of Indonesia', ['700'])]),
 ('id', 'economy', 'Indonesia is the world\'s leading producer of nickel, a metal used to make stainless steel and batteries.', ["Indonesia is the World's leading producer of nickel"], [('Nickel', ['Indonesia'])]),
 # Iran
 ('ir', 'geography', 'Mount Damavand is the highest point in Iran at about 18,500 feet.', ['Kuh-e Damavand 5,625 m'], [('Mount Damavand', ['highest'])]),
 ('ir', 'geography', 'Iran is next to the Strait of Hormuz, a narrow waterway that links the Persian Gulf to the open ocean.', ['strategic location on the Persian Gulf and Strait of Hormuz'], [('Strait of Hormuz', ['Persian Gulf', 'Iran'])]),
 ('ir', 'culture', 'Persian, also called Farsi, is the official language of Iran. Many people also speak Azeri, Kurdish, and other languages.', ['Persian Farsi (official)', 'Azeri and other Turkic dialects, Kurdish'], [('Languages of Iran', ['Persian', 'Kurdish'])]),
 ('ir', 'geography', 'Iran has a ring of tall mountains around the edges and a high basin in the middle that holds deserts.', ['rugged, mountainous rim; high, central basin with deserts, mountains'], [('Geography of Iran', ['desert'])]),
 # Iraq
 ('iq', 'geography', 'The Shatt al Arab is a waterway in Iraq where the Tigris and Euphrates rivers meet. It flows into the Persian Gulf.', ['Shatt al Arab waterway'], [('Shatt al-Arab', ['Tigris', 'Euphrates'])]),
 ('iq', 'nature', 'Southern Iraq has large reedy marshes. They are fed by the Tigris and Euphrates rivers.', ['reedy marshes along Iranian border in south'], [('Mesopotamian Marshes', ['Iraq', 'Tigris'])]),
 ('iq', 'geography', 'Cheekha Dar is the highest point in Iraq at about 11,800 feet. Its name means Black Tent in Kurdish.', ['Black Tent', '3,611 m'], [('Cheekha Dar', ['highest'])]),
 ('iq', 'culture', 'Arabic and Kurdish are both official languages in Iraq.', ['Arabic (official)', 'Kurdish (official)'], [('Languages of Iraq', ['Arabic', 'Kurdish'])]),
 # Israel
 ('il', 'geography', 'The Dead Sea in Israel is about 1,400 feet below sea level. The Dead Sea is so salty that people float easily in it.', ['Dead Sea -431 m'], [('Dead Sea', ['lowest', 'float'])]),
 ('il', 'geography', 'The Sea of Galilee, also called Lake Tiberias, is an important source of fresh water in Israel.', ['Lake Tiberias (Sea of Galilee) is an important freshwater source'], [('Sea of Galilee', ['freshwater'])]),
 ('il', 'geography', 'The Negev is a desert that covers the southern part of Israel.', ['Negev desert in the south'], [('Negev', ['desert'])]),
 ('il', 'economy', 'Computer chips, diamonds, and medical instruments are among Israel\'s top exports.', ['integrated circuits, diamonds, broadcasting equipment, medical instruments'], [('Economy of Israel', ['diamond'])]),
 # Japan
 ('jp', 'geography', 'Japan is made up of four main islands. They are Hokkaido, Honshu, Shikoku, and Kyushu. Honshu is the largest.', ['Hokkaido, Honshu (the largest, most populous', 'Shikoku, and Kyushu'], [('Japan', ['Hokkaido', 'Honshu', 'Shikoku', 'Kyushu'])]),
 ('jp', 'geography', 'Mount Fuji is the highest point in Japan at about 12,400 feet.', ['Mount Fuji 3,776 m'], [('Mount Fuji', ['highest'])]),
 ('jp', 'geography', 'Most of Japan is rugged and mountainous.', ['mostly rugged and mountainous'], [('Geography of Japan', ['mountain'])]),
 ('jp', 'economy', 'Japan has almost no oil, gas, or coal of its own. It depends on other countries for nearly all of its energy.', ['almost totally dependent on imported sources of energy'], [('Energy in Japan', ['import'])]),
 ('jp', 'economy', 'Cars are Japan\'s biggest export, followed by computer chips and machinery.', ['cars, integrated circuits, machinery'], [('Economy of Japan', ['automobile'])]),
 # Jordan
 ('jo', 'geography', 'The Dead Sea, which touches Jordan, is the lowest point in Asia. It is also one of the saltiest bodies of water on Earth.', ['the lowest point in Asia'], [('Dead Sea', ['lowest', 'salt'])]),
 ('jo', 'geography', 'A huge crack in Earth\'s crust called a rift runs north to south along western Jordan. It includes the Jordan River Valley and the Dead Sea.', ['great north-south geological rift along the west of the country'], [('Jordan Rift Valley', ['Dead Sea'])]),
 ('jo', 'economy', 'Phosphates and fertilizers are among Jordan\'s top exports.', ['fertilizers, garments, phosphates'], [('Economy of Jordan', ['phosphate'])]),
 ('jo', 'geography', 'Jordan\'s only seaport is on the Gulf of Aqaba, an arm of the Red Sea.', ['head of the Gulf of Aqaba'], [('Gulf of Aqaba', ['Jordan'])]),
 # Kazakhstan
 ('kz', 'geography', 'Kazakhstan is the largest landlocked country in the world. A landlocked country has no coast on an ocean.', ["world's largest landlocked country"], [('Kazakhstan', ['largest landlocked'])]),
 ('kz', 'history', 'The Baikonur Cosmodrome, a famous spaceport, is in Kazakhstan. Russia rents the land around it.', ['Russia leases approximately 6,000 sq km', 'Baikonur Cosmodrome'], [('Baikonur Cosmodrome', ['lease', 'Kazakhstan'])]),
 ('kz', 'geography', 'Much of Kazakhstan is a vast, flat grassland called the steppe. It stretches from the Volga River in the west to the Altai Mountains in the east.', ['vast flat steppe extending from the Volga in the west to the Altai Mountains in the east'], [('Kazakh Steppe', ['steppe'])]),
 ('kz', 'geography', 'Khan Tengri, on the border of Kazakhstan, is about 23,000 feet tall. It is the northernmost mountain in the world that is more than 22,900 feet tall.', ['northern most 7,000 meter peak in the World'], [('Khan Tengri', ['most northern 7,000'])]),
 # Kuwait
 ('kw', 'geography', 'Kuwait sits at the top of the Persian Gulf.', ['head of Persian Gulf'], [('Kuwait', ['Persian Gulf'])]),
 ('kw', 'geography', 'Kuwait is mostly a flat desert. Its highest point is only about 980 feet above sea level.', ['flat to slightly undulating desert plain', '300 m'], [('Geography of Kuwait', ['desert'])]),
 ('kw', 'economy', 'Crude oil and refined oil are Kuwait\'s biggest exports.', ['crude petroleum, refined petroleum'], [('Economy of Kuwait', ['petroleum'])]),
 ('kw', 'nature', 'Kuwait has very hot summers and short, cool winters.', ['intensely hot summers; short, cool winters'], [('Climate of Kuwait', ['summer'])]),
 # Kyrgyzstan
 ('kg', 'geography', 'Kyrgyzstan is almost entirely mountains. About 94 percent of the country is higher than 3,200 feet above sea level.', ['94% of the country is 1,000 m above sea level'], [('Kyrgyzstan', ['mountain'])]),
 ('kg', 'geography', 'Jengish Chokusu, on the border with China, is the highest point in Kyrgyzstan at about 24,400 feet.', ['Jengish Chokusu (Pik Pobedy) 7,439 m'], [('Jengish Chokusu', ['highest'])]),
 ('kg', 'nature', 'Kyrgyzstan is full of glaciers and high mountain lakes. It also has a lot of hydropower, or electricity made from moving water.', ['many tall peaks, glaciers, and high-altitude lakes', 'abundant hydropower'], [('Kyrgyzstan', ['glacier'])]),
 ('kg', 'culture', 'Kyrgyz is the state language of Kyrgyzstan, and Russian is also an official language.', ['Kyrgyz (state language)', 'Russian (official language)'], [('Languages of Kyrgyzstan', ['Kyrgyz', 'Russian'])]),
 # Laos
 ('la', 'geography', 'Laos is landlocked, and most of it is mountains covered with thick forest.', ['landlocked; most of the country is mountainous and thickly forested'], [('Laos', ['landlocked'])]),
 ('la', 'geography', 'The Mekong River forms much of the border between Laos and Thailand.', ['Mekong River forms a large part of the western boundary with Thailand'], [('Mekong', ['Laos', 'Thailand'])]),
 ('la', 'economy', 'Electricity is Laos\'s top export. Much of it is made from hydropower, which uses moving river water.', ['electricity, fertilizers, gold', 'hydropower'], [('Laos', ['hydroelectric'])]),
 ('la', 'geography', 'Phu Bia is the highest point in Laos at about 9,200 feet.', ['Phu Bia 2,817 m'], [('Phou Bia', ['highest'])]),
 # Lebanon
 ('lb', 'geography', 'The Litani River is the only major river in the Near East that does not cross a border into another country.', ['Nahr el Litani is the only major river in Near East not crossing an international boundary'], [('Litani River', ['Lebanon'])]),
 ('lb', 'geography', 'Qornet es Saouda is the highest point in Lebanon at about 10,100 feet. The Lebanon Mountains get heavy snow in winter.', ['Qornet es Saouda 3,088 m', 'Lebanon Mountains experience heavy winter snows'], [('Qurnat as Sawda\'', ['highest'])]),
 ('lb', 'geography', 'The Bekaa Valley lies between two mountain ranges in Lebanon, the Lebanon Mountains and the Anti-Lebanon Mountains.', ['El Beqaa (Bekaa Valley) separates Lebanon and Anti-Lebanon Mountains'], [('Beqaa Valley', ['Lebanon', 'Anti-Lebanon'])]),
 # Malaysia
 ('my', 'geography', 'Mount Kinabalu is the highest point in Malaysia at about 13,400 feet.', ['Gunung Kinabalu 4,095 m'], [('Mount Kinabalu', ['highest'])]),
 ('my', 'geography', 'Malaysia sits along the Strait of Malacca, one of the busiest shipping routes in the world.', ['strategic location along Strait of Malacca'], [('Strait of Malacca', ['shipping'])]),
 ('my', 'nature', 'Malaysia has two monsoon seasons each year. The southwest monsoon lasts from April to October, and the northeast monsoon lasts from October to February.', ['annual southwest (April to October) and northeast (October to February) monsoons'], [('Malaysia', ['monsoon'])]),
 ('my', 'economy', 'Palm oil is one of Malaysia\'s top exports. It comes from the fruit of oil palm trees.', ['palm oil'], [('Palm oil', ['Malaysia'])]),
 # Maldives
 ('mv', 'geography', 'The Maldives is the smallest country in Asia. It is a chain of 1,190 coral islands grouped into 26 rings of coral called atolls.', ['smallest Asian country; archipelago of 1,190 coral islands grouped into 26 atolls'], [('Maldives', ['smallest', 'atoll'])]),
 ('mv', 'geography', 'The Maldives is extremely low and flat. Its average height above sea level is only about 7 feet.', ['flat coral atolls', 'Villingi Island 5 m'], [('Maldives', ['lowest'])]),
 ('mv', 'economy', 'Fish is the Maldives\' top export and one of its main natural resources.', ['fish'], [('Economy of Maldives', ['fish'])]),
 ('mv', 'culture', 'Dhivehi is the official language of the Maldives. It is closely related to Sinhala, the main language of Sri Lanka.', ['Dhivehi (official, closely related to Sinhala'], [('Dhivehi language', ['Sinhala'])]),
 # Mongolia
 ('mn', 'geography', 'The Gobi Desert stretches across the south of Mongolia.', ['Gobi Desert in south-central'], [('Gobi Desert', ['Mongolia'])]),
 ('mn', 'geography', 'Mongolia is landlocked and sits between China and Russia.', ['landlocked; strategic location between China and Russia'], [('Mongolia', ['landlocked'])]),
 ('mn', 'geography', 'Khuiten Peak is the highest point in Mongolia at about 14,350 feet.', ['Khuiten Peak) 4,374 m'], [('Khüiten Peak', ['highest'])]),
 ('mn', 'economy', 'Coal, copper, and gold are among Mongolia\'s top exports.', ['coal, copper ore, gold'], [('Mining in Mongolia', ['copper'])]),
 # Myanmar
 ('mm', 'geography', 'The Irrawaddy River flows from north to south through Myanmar. It is the country\'s most important waterway for trade.', ['Irrawaddy River is the country\'s largest and most important commercial waterway'], [('Irrawaddy River', ['Myanmar'])]),
 ('mm', 'geography', 'Gamlang Razi is the highest point in Myanmar at about 19,300 feet.', ['Gamlang Razi 5,870 m'], [('Gamlang Razi', ['highest'])]),
 ('mm', 'nature', 'Myanmar has a tropical monsoon climate. Summers are hot, rainy, and humid, and winters are milder and drier.', ['tropical monsoon; cloudy, rainy, hot, humid summers'], [('Myanmar', ['monsoon'])]),
 ('mm', 'culture', 'Burmese is the official language of Myanmar. Many ethnic groups there also use their own languages.', ['Burmese (official)', 'minority ethnic groups use their own languages'], [('Burmese language', ['Myanmar'])]),
 # Nepal
 ('np', 'geography', 'Nepal has eight of the 10 tallest mountains in the world, including Mount Everest.', ['contains eight of world\'s 10 highest peaks'], [('Nepal', ['eight'])]),
 ('np', 'geography', 'Mount Everest, on the border between Nepal and China, is about 29,000 feet tall.', ['Mount Everest (highest peak in Asia and highest point on earth above sea level) 8,849 m'], [('Mount Everest', ['Nepal'])]),
 ('np', 'geography', 'Southern Nepal has a flat plain called the Terai. Northern Nepal has the rugged Himalayas.', ['Tarai or flat river plain of the Ganges in south'], [('Terai', ['Nepal'])]),
 ('np', 'nature', 'Nepal\'s rivers give it a lot of hydropower. Its scenic beauty is also counted as a natural resource.', ['hydropower, scenic beauty'], [('Electricity sector in Nepal', ['hydro'])]),
 ('np', 'economy', 'Knotted carpets are one of Nepal\'s top exports.', ['knotted carpets'], [('Economy of Nepal', ['carpet'])]),
 # Oman
 ('om', 'geography', 'Oman has a northern piece called Musandam that is separated from the rest of the country. It sticks out next to the Strait of Hormuz.', ['two northern exclaves, Musandam and Al Madhah', 'adjacent to the Strait of Hormuz'], [('Musandam Peninsula', ['Strait of Hormuz'])]),
 ('om', 'geography', 'Jabal Shams is the highest point in Oman at about 9,900 feet.', ['Jabal Shams 3,004 m'], [('Jabal Shams', ['highest'])]),
 ('om', 'nature', 'Far southern Oman gets a strong summer monsoon from May to September, even though most of the country is desert.', ['strong southwest summer monsoon (May to September) in far south'], [('Dhofar', ['monsoon', 'khareef'])]),
 ('om', 'economy', 'Crude oil, refined oil, and natural gas are Oman\'s biggest exports.', ['crude petroleum, refined petroleum, natural gas'], [('Economy of Oman', ['petroleum'])]),
 # Pakistan
 ('pk', 'geography', 'K2 is the highest point in Pakistan at about 28,250 feet. It is the second-tallest mountain in the world.', ['K2 (Mt. Godwin-Austen) 8,611 m'], [('K2', ['second-highest'])]),
 ('pk', 'geography', 'The Khyber Pass and Bolan Pass are mountain routes in Pakistan. They have long been paths between Central Asia and India.', ['controls Khyber Pass and Bolan Pass, traditional invasion routes between Central Asia and India'], [('Khyber Pass', ['Pakistan', 'Afghanistan'])]),
 ('pk', 'geography', 'Pakistan has three main land areas. They are the northern highlands, the Indus River plain, and the Balochistan Plateau.', ['northern highlands, the Indus River plain in the center and east, and the Balochistan Plateau'], [('Geography of Pakistan', ['Indus', 'Balochistan'])]),
 ('pk', 'culture', 'Punjabi is the most common first language in Pakistan, followed by Pashto, Sindhi, and Saraiki. Urdu is the national language.', ['Punjabi 38.8%', 'Pashto (alternate name, Pashtu) 18.2%', 'Sindhi 14.6%'], [('Languages of Pakistan', ['Punjabi', 'Urdu'])]),
 ('pk', 'economy', 'Clothing and cloth are Pakistan\'s top exports. Cotton is one of its main crops.', ['garments, fabric, refined petroleum, rice, cotton fabric', 'cotton'], [('Economy of Pakistan', ['textile', 'cotton'])]),
 # Philippines
 ('ph', 'geography', 'The Philippines has 7,641 islands, according to its national mapping authority.', ['in 2016, the national mapping authority reported that hundreds of new islands had been discovered and increased the number of islands to 7,641'], [('Philippines', ['7,641'])]),
 ('ph', 'geography', 'Mount Apo is the highest point in the Philippines at about 9,700 feet.', ['Mount Apo 2,954 m'], [('Mount Apo', ['highest'])]),
 ('ph', 'culture', 'Tagalog is the most commonly spoken language in the Philippines. Many other languages, such as Cebuano and Ilocano, are also widely spoken.', ['Tagalog 39.9%', 'Ilocano 7.1%', 'Cebuano 6.5%'], [('Languages of the Philippines', ['Tagalog', 'Cebuano', 'Ilocano'])]),
 ('ph', 'economy', 'Coconuts and bananas are among the Philippines\' top crops.', ['coconuts', 'bananas'], [('Agriculture in the Philippines', ['coconut', 'banana'])]),
 # Qatar
 ('qa', 'geography', 'Qatar is a peninsula that sticks out into the Persian Gulf, near some of the world\'s largest oil deposits.', ['the peninsula occupies a strategic location in the central Persian Gulf near major petroleum deposits'], [('Qatar', ['peninsula'])]),
 ('qa', 'geography', 'Qatar is very flat. Its highest point is only about 340 feet above sea level.', ['Tuwayyir al Hamir 103 m', 'mostly flat and barren desert'], [('Geography of Qatar', ['highest'])]),
 ('qa', 'economy', 'Natural gas is Qatar\'s top export.', ['natural gas, crude petroleum, refined petroleum'], [('Economy of Qatar', ['natural gas'])]),
 ('qa', 'culture', 'Arabic is the official language of Qatar, and many people also use English as a second language.', ['Arabic (official), English commonly used as a second language'], [('Qatar', ['Arabic', 'English'])]),
 # South Korea
 ('kr', 'geography', 'About 3,000 small islands, most of them uninhabited, lie off the western and southern coasts of South Korea.', ['about 3,000 mostly small and uninhabited islands lie off the western and southern coasts'], [('South Korea', ['islands'])]),
 ('kr', 'geography', 'Halla-san, a mountain on Jeju Island, is the highest point in South Korea at about 6,400 feet.', ['Halla-san 1,950 m'], [('Hallasan', ['highest'])]),
 ('kr', 'economy', 'Computer chips are South Korea\'s top export, followed by cars.', ['integrated circuits, cars'], [('Economy of South Korea', ['semiconductor'])]),
 ('kr', 'economy', 'Cabbage is one of South Korea\'s main crops. It is used to make kimchi, a famous spicy dish of fermented vegetables.', ['cabbages'], [('Kimchi', ['cabbage'])]),
 # Saudi Arabia
 ('sa', 'geography', 'Saudi Arabia is the largest country in the world that has no permanent river.', ['largest country in the world without a river'], [('Saudi Arabia', ['without permanent rivers'])]),
 ('sa', 'geography', 'Saudi Arabia has coasts on both the Persian Gulf and the Red Sea, so ships can carry its oil through the Suez Canal.', ['extensive coastlines on the Persian Gulf and Red Sea', 'Suez Canal'], [('Saudi Arabia', ['Red Sea', 'Persian Gulf'])]),
 ('sa', 'geography', 'Most of Saudi Arabia is sandy desert. The Rub al Khali, or Empty Quarter, is one of the largest sand deserts on Earth.', ['mostly sandy desert'], [('Rub\' al Khali', ['Saudi Arabia', 'sand desert'])]),
 ('sa', 'economy', 'Crude oil is Saudi Arabia\'s biggest export.', ['crude petroleum, refined petroleum'], [('Economy of Saudi Arabia', ['petroleum'])]),
 # Singapore
 ('sg', 'geography', 'Singapore is made up of about 60 islands. By far the biggest is Pulau Ujong. People have built new land along the coast to make Singapore larger.', ['about 60 islands, the largest of which by far is Pulau Ujong', 'land reclamation'], [('Singapore', ['reclamation'])]),
 ('sg', 'culture', 'Singapore has four official languages. They are English, Mandarin, Malay, and Tamil.', ['English (official)', 'Mandarin (official)', 'Malay (official)', 'Tamil (official)'], [('Languages of Singapore', ['English', 'Mandarin', 'Malay', 'Tamil'])]),
 ('sg', 'geography', 'Bukit Timah Hill is the highest point in Singapore. It is only about 545 feet tall.', ['Bukit Timah 166 m'], [('Bukit Timah Hill', ['highest'])]),
 ('sg', 'nature', 'Singapore is hot, humid, and rainy, with frequent afternoon thunderstorms.', ['hot, humid, rainy', 'frequent afternoon and early evening thunderstorms'], [('Climate of Singapore', ['humidity', 'rainfall'])]),
 # Sri Lanka
 ('lk', 'geography', 'Adam\'s Bridge is a chain of limestone shoals about 31 miles long between India and Sri Lanka. Scientists think the two lands were once connected.', ['Adam\'s Bridge is a chain of limestone shoals', '(31-mi)'], [('Adam\'s Bridge', ['limestone'])]),
 ('lk', 'economy', 'Tea is one of Sri Lanka\'s top exports. Sri Lankan tea is often called Ceylon tea.', ['tea'], [('Tea production in Sri Lanka', ['Ceylon'])]),
 ('lk', 'culture', 'Sinhala and Tamil are both official languages of Sri Lanka.', ['Sinhala (official)', 'Tamil (official)'], [('Languages of Sri Lanka', ['Sinhala', 'Tamil'])]),
 ('lk', 'geography', 'Pidurutalagala is the highest point in Sri Lanka at about 8,300 feet.', ['Pidurutalagala 2,524 m'], [('Pidurutalagala', ['highest'])]),
 # Syria
 ('sy', 'history', 'Damascus, the capital of Syria, is thought to be one of the oldest cities in the world that people have lived in without a break.', ['one of the world\'s oldest continuously inhabited cities'], [('Damascus', ['oldest continuously inhabited'])]),
 ('sy', 'geography', 'Damascus was built at an oasis that is fed by the Barada River.', ['oasis fed by the Barada River'], [('Barada', ['Damascus'])]),
 ('sy', 'geography', 'Mount Hermon, on the border of Syria, is the highest point in the country at about 9,200 feet.', ['Mount Hermon (Jabal a-Shayk) 2,814 m'], [('Mount Hermon', ['highest'])]),
 ('sy', 'economy', 'Olive oil is one of Syria\'s top exports.', ['olive oil'], [('Olive oil', ['Syria'])]),
 # Tajikistan
 ('tj', 'geography', 'Qullai Ismoili Somoni, at about 24,600 feet, is the highest point in Tajikistan. It used to be called Communism Peak.', ['Qullai Ismoili Somoni (formerly Communism Peak)', '7,495 m'], [('Ismoil Somoni Peak', ['Communism Peak'])]),
 ('tj', 'geography', 'Tajikistan is mountainous. The Pamir Mountains cover the southeast, and the average height of the land is about 10,500 feet above sea level.', ['Pamirs in the southeast', '3,186 m'], [('Pamir Mountains', ['Tajikistan'])]),
 ('tj', 'nature', 'Tajikistan has a lot of hydropower, which is electricity made from moving water.', ['hydropower'], [('Tajikistan', ['hydro'])]),
 ('tj', 'culture', 'Tajik is the official language of Tajikistan. Russian is also widely used in government and business.', ['Tajik (official) 84.4%', 'Russian widely used in government and business'], [('Tajikistan', ['Tajik', 'Russian'])]),
 # Thailand
 ('th', 'geography', 'Thailand has the only land route from the rest of Asia to Malaysia and Singapore.', ['controls only land route from Asia to Malaysia and Singapore'], [('Malay Peninsula', ['Thailand'])]),
 ('th', 'economy', 'Rice is one of Thailand\'s most important crops.', ['rice'], [('Agriculture in Thailand', ['rice'])]),
 ('th', 'geography', 'Doi Inthanon is the highest point in Thailand at about 8,400 feet.', ['Doi Inthanon 2,565 m'], [('Doi Inthanon', ['highest'])]),
 ('th', 'nature', 'Thailand has a rainy southwest monsoon from mid-May to September and a cooler, dry northeast monsoon from November to mid-March.', ['rainy, warm, cloudy southwest monsoon (mid-May to September)'], [('Thailand', ['monsoon'])]),
 # Timor-Leste
 ('tl', 'geography', 'Timor-Leste is the only country in Asia that lies completely in the Southern Hemisphere.', ['only Asian country located completely in the Southern Hemisphere'], [('Southern Hemisphere', ['Timor'])]),
 ('tl', 'geography', 'Timor-Leste has an exclave called Oecusse. Indonesia separates it from the rest of the country.', ['district of Oecussi is an exclave separated from Timor-Leste proper by Indonesia'], [('Oecusse', ['exclave'])]),
 ('tl', 'geography', 'Foho Tatamailau, also called Mount Ramelau, is the highest point in Timor-Leste at about 9,700 feet.', ['Foho Tatamailau 2,963 m'], [('Mount Ramelau', ['highest'])]),
 ('tl', 'economy', 'Coffee is one of Timor-Leste\'s top exports.', ['coffee'], [('East Timor', ['coffee'])]),
 # Turkiye
 ('tr', 'geography', 'Türkiye is in two continents. About 97 percent of its land is in Asia and about 3 percent is in Europe.', ['3% of Turkish territory north of the Straits lies in Europe', '97% of the country in Asia'], [('Turkey', ['97% of its surface'])]),
 ('tr', 'geography', 'The Bosporus, the Sea of Marmara, and the Dardanelles are called the Turkish Straits. They link the Black Sea and the Aegean Sea.', ['Turkish Straits (Bosporus, Sea of Marmara, Dardanelles) that link the Black and Aegean Seas'], [('Turkish Straits', ['Bosporus', 'Dardanelles'])]),
 ('tr', 'geography', 'Mount Ararat is the highest point in Türkiye at about 16,900 feet.', ['Mount Ararat 5,137 m'], [('Mount Ararat', ['highest'])]),
 ('tr', 'geography', 'Central Türkiye is a high plateau called Anatolia.', ['high central plateau (Anatolia)'], [('Anatolia', ['Turkey'])]),
 # Turkmenistan
 ('tm', 'geography', 'The Garagum, or Kara-Kum, desert covers more than 80 percent of Turkmenistan.', ['Garagum (Kara-Kum) desert, which occupies over 80% of the country'], [('Karakum Desert', ['Turkmenistan'])]),
 ('tm', 'economy', 'Natural gas is Turkmenistan\'s top export.', ['natural gas, refined petroleum'], [('Economy of Turkmenistan', ['natural gas'])]),
 ('tm', 'geography', 'Gora Ayribaba is the highest point in Turkmenistan at about 10,300 feet.', ['Gora Ayribaba 3,139 m'], [('Ayrybaba', ['highest'])]),
 ('tm', 'economy', 'Cotton is one of Turkmenistan\'s main crops.', ['cotton'], [('Economy of Turkmenistan', ['cotton'])]),
 # UAE
 ('ae', 'geography', 'Abu Dhabi and Dubai together make up more than 90 percent of the land of the United Arab Emirates.', ['Abu Zaby (Abu Dhabi) and Dubayy (Dubai) together account for over 90% of UAE\'s area'], [('United Arab Emirates', ['Abu Dhabi', 'Dubai'])]),
 ('ae', 'geography', 'The United Arab Emirates sits near the Strait of Hormuz, a narrow waterway that a lot of the world\'s crude oil ships through.', ['southern approaches to Strait of Hormuz, a transit point for crude oil'], [('Strait of Hormuz', ['United Arab Emirates'])]),
 ('ae', 'geography', 'The UAE is mostly flat desert with sand dunes, but it has mountains in the east.', ['flat, barren coastal plain merging into rolling sand dunes of vast desert; mountains in east'], [('United Arab Emirates', ['dunes', 'mountain'])]),
 ('ae', 'culture', 'Arabic is the official language of the United Arab Emirates, but many people there also speak Hindi, Urdu, Malayalam, and other languages.', ['Arabic (official)', 'Hindi, Malayalam, Urdu'], [('Demographics of the United Arab Emirates', ['Hindi'])]),
 # Uzbekistan
 ('uz', 'geography', 'Uzbekistan is doubly landlocked. That means every country around it is also landlocked. Liechtenstein is the only other one.', ['one of the only two doubly landlocked countries in the world'], [('Doubly landlocked country', ['Uzbekistan', 'Liechtenstein'])]),
 ('uz', 'geography', 'The Aral Sea in western Uzbekistan has been shrinking.', ['shrinking Aral Sea in west'], [('Aral Sea', ['Uzbekistan', 'shrink'])]),
 ('uz', 'geography', 'The Fergana Valley is in eastern Uzbekistan. It is surrounded by the mountains of Tajikistan and Kyrgyzstan.', ['Fergana Valley in east surrounded by mountainous Tajikistan and Kyrgyzstan'], [('Fergana Valley', ['Uzbekistan'])]),
 ('uz', 'economy', 'Cotton is one of Uzbekistan\'s main crops. Cotton yarn is one of its top exports.', ['cotton yarn'], [('Uzbekistan', ['cotton'])]),
 # Vietnam
 ('vn', 'geography', 'Vietnam stretches about 1,025 miles from north to south, but it is only about 31 miles wide at its narrowest point.', ['1,650 km (1,025 mi) north to south', '31 mi) across at its narrowest point'], [('Vietnam', ['narrow'])]),
 ('vn', 'nature', 'Son Doong Cave in Vietnam is the largest known cave passage in the world.', ['Son Doong in Phong Nha-Ke Bang National Park is the world\'s largest cave'], [('Hang Sơn Đoòng', ['largest cave'])]),
 ('vn', 'geography', 'Fan Si Pan is the highest point in Vietnam at about 10,300 feet.', ['Fan Si Pan 3,144 m'], [('Fansipan', ['highest'])]),
 ('vn', 'economy', 'Rice and coffee are two of Vietnam\'s major crops.', ['rice', 'coffee'], [('Agriculture in Vietnam', ['rice', 'coffee'])]),
 # Yemen
 ('ye', 'geography', 'Yemen sits next to the Bab el Mandeb, a narrow strait that links the Red Sea and the Gulf of Aden. It is one of the world\'s busiest shipping lanes.', ['Bab el Mandeb, the strait linking the Red Sea and the Gulf of Aden and one of world\'s most active shipping lanes'], [('Bab-el-Mandeb', ['Red Sea', 'Gulf of Aden'])]),
 ('ye', 'geography', 'Jabal an Nabi Shu\'ayb is the highest point in Yemen at about 12,000 feet.', ['Jabal an Nabi Shu\'ayb 3,666 m'], [('Jabal An-Nabi Shu\'ayb', ['highest'])]),
 ('ye', 'culture', 'People on Socotra Island, which belongs to Yemen, widely speak a language called Socotri.', ['distinct Socotri language is widely used on Socotra Island'], [('Socotra', ['soqotri'])]),
 ('ye', 'economy', 'Fish and shellfish are among Yemen\'s top exports.', ['gold, fish, scrap iron, shellfish'], [('Economy of Yemen', ['fish'])]),
 # Macao
 ('mo', 'geography', 'Cotai is a strip of land built out of the sea that joins the islands of Coloane and Taipa in Macao.', ['known as Cotai now connects the islands of Coloane and Taipa'], [('Cotai', ['reclaimed', 'Taipa', 'Coloane'])]),
 ('mo', 'culture', 'Chinese and Portuguese are the official languages of Macao, though most people speak Cantonese.', ['Chinese and Portuguese are official languages', 'Cantonese 81%'], [('Macau', ['Cantonese', 'Portuguese'])]),
 # Hong Kong
 ('hk', 'geography', 'Hong Kong includes a mainland area called the New Territories and more than 200 islands.', ['mainland area (the New Territories) and over 200 islands'], [('Hong Kong', ['New Territories', 'islands'])]),
 ('hk', 'geography', 'Tai Mo Shan is the highest point in Hong Kong at about 3,140 feet.', ['Tai Mo Shan 958 m'], [('Tai Mo Shan', ['highest'])]),
 ('hk', 'geography', 'Hong Kong has an outstanding deepwater harbor.', ['outstanding deepwater harbor'], [('Victoria Harbour', ['deep'])]),
]

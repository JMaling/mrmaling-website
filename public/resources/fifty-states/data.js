// Shared state data and source list for the game and the sources page
const RAW = [
["Alabama","AL","Montgomery",1819,22,"Yellowhammer State",5024279,"Cheaha Mountain",2407,"South",[
 ["Rosa Parks refused to give up her bus seat in Montgomery in 1955, which started the Montgomery Bus Boycott.","b"],
 ["Huntsville is home to NASA's Marshall Space Flight Center, where the Saturn V rockets for the Apollo Moon missions were developed.","b"],
 ["Alabama's capitol in Montgomery served as the first capitol of the Confederacy in 1861.", "b"],
 ["The Selma to Montgomery marches of 1965 helped lead to the Voting Rights Act.", "n:semo"],
 ["Mobile, on Mobile Bay, is Alabama's only seaport.", "b"]]],
["Alaska","AK","Juneau",1959,49,"The Last Frontier",733391,"Denali",20310,"West",[
 ["Alaska is the largest state by area, more than twice the size of Texas.","area"],
 ["The United States bought Alaska from Russia in 1867 for $7.2 million.","b"],
 ["Denali is the tallest mountain in North America.","n:dena"],
 ["Alaska has more coastline than all the other states combined.", "b"],
 ["In far northern Alaska, the sun does not set for weeks around midsummer.", "b"],
 ["Juneau, the capital, cannot be reached by road from the rest of North America. People arrive by plane or boat.", "b"]]],
["Arizona","AZ","Phoenix",1912,48,"Grand Canyon State",7151502,"Humphreys Peak",12633,"West",[
 ["The Grand Canyon, carved by the Colorado River, is more than a mile deep in places.","n:grca"],
 ["Much of northeastern Arizona is part of the Navajo Nation, the largest Native American reservation in the United States.","b"],
 ["Most of Arizona does not switch to daylight saving time, but the Navajo Nation does.", "b"],
 ["Saguaro cacti, which grow naturally in Arizona's Sonoran Desert, can grow more than 40 feet tall.", "n:sagu"],
 ["Petrified Forest National Park has logs that turned to stone more than 200 million years ago.", "n:pefo"]]],
["Arkansas","AR","Little Rock",1836,25,"The Natural State",3011524,"Mount Magazine",2753,"South",[
 ["At Crater of Diamonds State Park, visitors can dig for real diamonds and keep what they find.","b"],
 ["Hot Springs National Park protects natural hot springs that people have bathed in for centuries.","n:hosp"],
 ["Arkansas grows more rice than any other state.", "b"],
 ["In 1957, nine Black students, known as the Little Rock Nine, integrated Central High School in Little Rock.", "n:chsc"],
 ["The Buffalo River became the first national river in the United States in 1972.", "n:buff"]]],
["California","CA","Sacramento",1850,31,"Golden State",39538223,"Mount Whitney",14494,"West",[
 ["California has more people than any other state: about 39.5 million in 2020.","pop"],
 ["Badwater Basin in Death Valley, 282 feet below sea level, is the lowest point in North America.","n:deva"],
 ["The Gold Rush that began in 1848 brought hundreds of thousands of people to California.","b"],
 ["The redwood trees along California's northern coast are the tallest trees on Earth.", "n:redw"],
 ["Yosemite Valley was set aside for protection in 1864, an early step toward the idea of national parks.", "n:yose"],
 ["Mount Whitney, the highest point in the lower 48 states, is less than 100 miles from Badwater Basin, the lowest point.", "b"]]],
["Colorado","CO","Denver",1876,38,"Centennial State",5773714,"Mount Elbert",14433,"West",[
 ["Denver is nicknamed the \"Mile High City\" because it sits about one mile (5,280 feet) above sea level.","b"],
 ["Mesa Verde National Park protects cliff dwellings built by Ancestral Pueblo people more than 700 years ago.","n:meve"],
 ["Colorado has more than 50 mountain peaks over 14,000 feet tall, which hikers call \"fourteeners.\"", "b"],
 ["Great Sand Dunes National Park has the tallest sand dunes in North America.", "n:grsa"],
 ["The Colorado River begins in Rocky Mountain National Park.", "n:romo"]]],
["Connecticut","CT","Hartford",1788,5,"Constitution State",3605944,"Mount Frissell (south slope)",2380,"Northeast",[
 ["The nickname \"Constitution State\" comes from the Fundamental Orders of 1638–39, one of the first written plans of government in the colonies.","b"],
 ["The Connecticut River, the longest river in New England, flows through the state to Long Island Sound.","b"],
 ["Yale University in New Haven was founded in 1701.", "b"],
 ["The world's first nuclear-powered submarine, USS Nautilus, was built in Groton, Connecticut.", "b"],
 ["Mark Twain wrote The Adventures of Tom Sawyer while living in Hartford.", "b"]]],
["Delaware","DE","Dover",1787,1,"The First State",989948,"Ebright Azimuth",448,"South",[
 ["Delaware was the first state to approve the U.S. Constitution, on December 7, 1787.","b"],
 ["It is the second-smallest state by area. Only Rhode Island is smaller.","area"],
 ["Delaware has only three counties, the fewest of any state.", "b"],
 ["Many large companies are officially incorporated in Delaware because of its business laws.", "b"],
 ["First State National Historical Park preserves places from Delaware's colonial past.", "n:frst"]]],
["Florida","FL","Tallahassee",1845,27,"Sunshine State",21538187,"Britton Hill",345,"South",[
 ["The Everglades is the largest subtropical wilderness in the United States, home to alligators and manatees.","n:ever"],
 ["St. Augustine, founded by Spain in 1565, is the oldest continuously settled European city in the continental U.S.","n:casa"],
 ["Florida's highest point, Britton Hill, is the lowest state high point in the country.","elev"],
 ["Rockets for the Apollo Moon missions launched from Kennedy Space Center on Florida's Atlantic coast.", "b"],
 ["Key West is the southernmost city in the 48 contiguous states.", "b"],
 ["Dry Tortugas National Park, about 70 miles west of Key West, is almost all open water.", "n:drto"]]],
["Georgia","GA","Atlanta",1788,4,"Peach State",10711908,"Brasstown Bald",4784,"South",[
 ["Georgia has the most land area of any state east of the Mississippi River.","area"],
 ["Dr. Martin Luther King Jr. was born in Atlanta in 1929. His birth home is part of a national historical park.","n:malu"],
 ["Savannah, founded in 1733, was the first city in the Georgia colony.", "b"],
 ["Georgia is one of the nation's top producers of peanuts and pecans.", "b"],
 ["President Jimmy Carter was born and lived most of his life in Plains, Georgia.", "n:jica"]]],
["Hawaii","HI","Honolulu",1959,50,"Aloha State",1455271,"Mauna Kea",13796,"West",[
 ["Hawaii is the only state made up entirely of islands.","b"],
 ["Kīlauea, on the island of Hawaiʻi, is one of the most active volcanoes on Earth.","n:havo"],
 ["Hawaiian is an official state language, along with English.","b"],
 ["Hawaii was an independent kingdom until 1893. ʻIolani Palace in Honolulu was home to its last monarchs.", "b"],
 ["The Japanese attack on Pearl Harbor on December 7, 1941, brought the United States into World War II.", "n:valr"],
 ["Measured from its base on the ocean floor, Mauna Kea is taller than Mount Everest.", "b"]]],
["Idaho","ID","Boise",1890,43,"Gem State",1839106,"Borah Peak",12662,"West",[
 ["Hells Canyon, on the Idaho–Oregon border, is the deepest river gorge in North America, deeper than the Grand Canyon.","b"],
 ["Idaho grows more potatoes than any other state.","b"],
 ["The lava fields at Craters of the Moon look so much like the Moon that Apollo astronauts trained there.", "n:crmo"],
 ["Shoshone Falls on the Snake River is taller than Niagara Falls.", "b"],
 ["Star garnets, Idaho's state gem, are found in only a few places in the world.", "b"]]],
["Illinois","IL","Springfield",1818,21,"Prairie State",12812508,"Charles Mound",1235,"Midwest",[
 ["Chicago is the third most populous city in the United States.","pop"],
 ["Abraham Lincoln's house in Springfield is the only home he ever owned.","n:liho"],
 ["The Home Insurance Building, built in Chicago in 1885, is often called the world's first skyscraper.", "b"],
 ["Ronald Reagan is the only U.S. president who was born in Illinois.", "b"],
 ["Around the year 1100, Cahokia, near today's Collinsville, was the largest city north of Mexico.", "b"]]],
["Indiana","IN","Indianapolis",1816,19,"Hoosier State",6785528,"Hoosier Hill",1257,"Midwest",[
 ["Nobody knows for sure where the word \"Hoosier\" comes from!","b"],
 ["The Indianapolis 500 car race was first held in 1911.","b"],
 ["Indiana Dunes National Park stretches along the southern shore of Lake Michigan.","n:indu"],
 ["Indiana is one of the top popcorn-growing states.", "b"],
 ["Abraham Lincoln spent his boyhood, from age 7 to 21, on a farm in southern Indiana.", "n:libo"]]],
["Iowa","IA","Des Moines",1846,29,"Hawkeye State",3190369,"Hawkeye Point",1670,"Midwest",[
 ["Iowa's eastern border is the Mississippi River and most of its western border is the Missouri River.","b"],
 ["Iowa is one of the nation's top producers of corn and hogs.","b"],
 ["Effigy Mounds National Monument protects more than 200 mounds, some shaped like bears and birds.", "n:efmo"],
 ["Herbert Hoover, the 31st president, was born in West Branch, Iowa.", "n:heho"]]],
["Kansas","KS","Topeka",1861,34,"Sunflower State",2937880,"Mount Sunflower",4039,"Midwest",[
 ["The geographic center of the 48 contiguous states is near Lebanon, Kansas.","b"],
 ["Amelia Earhart, the pilot who flew solo across the Atlantic, was born in Atchison, Kansas, in 1897.","b"],
 ["Kansas grows more wheat than almost any other state.", "b"],
 ["Brown v. Board of Education, the 1954 case that ended legal segregation in public schools, began in Topeka.", "n:brvb"],
 ["President Dwight D. Eisenhower grew up in Abilene, Kansas.", "b"]]],
["Kentucky","KY","Frankfort",1792,15,"Bluegrass State",4505836,"Black Mountain",4139,"South",[
 ["Mammoth Cave is the longest known cave system in the world, with more than 400 miles explored.","n:maca"],
 ["Abraham Lincoln was born in a log cabin in Kentucky in 1809.","b"],
 ["The Kentucky Derby horse race has been run in Louisville every year since 1875.","b"],
 ["Fort Knox stores a large part of the U.S. government's gold.", "b"],
 ["The nickname \"Bluegrass State\" comes from a grass whose flowers look bluish in spring.", "b"],
 ["Cumberland Gap was the main pass pioneers used to cross the Appalachian Mountains into Kentucky.", "n:cuga"]]],
["Louisiana","LA","Baton Rouge",1812,18,"Pelican State",4657757,"Driskill Mountain",535,"South",[
 ["Louisiana is divided into parishes instead of counties.","b"],
 ["New Orleans is known as a birthplace of jazz.","n:jazz"],
 ["The Mississippi River reaches the sea in southern Louisiana, where its delta is built from soil carried downstream.","b"],
 ["Louisiana's laws are based partly on French and Spanish civil law, unlike every other state.", "b"],
 ["Louisiana was part of the Louisiana Purchase of 1803, which doubled the size of the United States.", "b"],
 ["Cajun culture comes from French-speaking Acadians who were forced out of Canada in the 1700s and settled in Louisiana.", "n:jela"]]],
["Maine","ME","Augusta",1820,23,"Pine Tree State",1362359,"Mount Katahdin",5267,"Northeast",[
 ["Maine is the only state that borders exactly one other state: New Hampshire.","b"],
 ["Cadillac Mountain in Acadia National Park is one of the first places in the U.S. to see the sunrise for part of the year.","n:acad"],
 ["Maine catches more lobster than any other state.", "b"],
 ["More than 60 lighthouses stand along Maine's rocky coast.", "b"],
 ["West Quoddy Head in Lubec is the easternmost point in the 48 contiguous states.", "b"]]],
["Maryland","MD","Annapolis",1788,7,"Old Line State",6177224,"Backbone Mountain",3360,"South",[
 ["Francis Scott Key wrote \"The Star-Spangled Banner\" after watching the British attack Fort McHenry in Baltimore in 1814.","n:fomc"],
 ["The Chesapeake Bay, the largest estuary in the United States, nearly splits Maryland in two.","b"],
 ["The U.S. Naval Academy in Annapolis was founded in 1845.", "b"],
 ["Harriet Tubman was born into slavery on Maryland's Eastern Shore and later led others to freedom on the Underground Railroad.", "n:hatu"],
 ["Maryland gave the land that became Washington, D.C.", "b"]]],
["Massachusetts","MA","Boston",1788,6,"Bay State",7029917,"Mount Greylock",3487,"Northeast",[
 ["The Pilgrims arrived at Plymouth on the Mayflower in 1620.","b"],
 ["The first battles of the American Revolution were fought at Lexington and Concord in April 1775.","n:mima"],
 ["Boston Latin School, founded in 1635, is the oldest public school in the United States.", "b"],
 ["Harvard, founded in 1636, is the oldest college in the United States.", "b"],
 ["James Naismith invented basketball in Springfield, Massachusetts, in 1891.", "b"]]],
["Michigan","MI","Lansing",1837,26,"Great Lakes State",10077331,"Mount Arvon",1979,"Midwest",[
 ["Michigan is made of two peninsulas, joined by the five-mile-long Mackinac Bridge.","b"],
 ["Michigan touches four of the five Great Lakes.","b"],
 ["Detroit is nicknamed the \"Motor City\" for its role in building cars.","b"],
 ["Michigan has the longest freshwater shoreline of any state.", "b"],
 ["The bluffs at Sleeping Bear Dunes rise as high as 450 feet above Lake Michigan.", "n:slbe"],
 ["Scientists have studied the wolves and moose of Isle Royale, an island in Lake Superior, since 1958.", "n:isro"]]],
["Minnesota","MN","Saint Paul",1858,32,"North Star State",5706494,"Eagle Mountain",2301,"Midwest",[
 ["Minnesota calls itself the \"Land of 10,000 Lakes,\" but it actually has more than 11,000.","b"],
 ["The Mississippi River begins as a small stream flowing out of Lake Itasca in northern Minnesota.","b"],
 ["Voyageurs National Park is named for French-Canadian fur traders who paddled canoes through its lakes.", "n:voya"],
 ["Duluth, on Lake Superior, is the farthest-west port that ships can reach from the Atlantic Ocean through the Great Lakes.", "b"]]],
["Mississippi","MS","Jackson",1817,20,"Magnolia State",2961279,"Woodall Mountain",806,"South",[
 ["The state is named for the Mississippi River, which forms most of its western border.","b"],
 ["The Mississippi Delta region is famous as a birthplace of the blues.","b"],
 ["Elvis Presley was born in Tupelo, Mississippi, in 1935.","b"],
 ["The Natchez Trace Parkway follows an old trail that ran from Natchez, Mississippi, to Nashville, Tennessee.", "n:natr"],
 ["When Vicksburg surrendered in 1863, the Union gained control of the Mississippi River.", "n:vick"],
 ["The author William Faulkner lived and wrote in Oxford, Mississippi.", "b"]]],
["Missouri","MO","Jefferson City",1821,24,"Show-Me State",6154913,"Taum Sauk Mountain",1772,"Midwest",[
 ["The Gateway Arch in St. Louis is 630 feet tall, the tallest human-made monument in the United States.","n:jeff"],
 ["Author Mark Twain grew up in Hannibal, Missouri, on the Mississippi River.","b"],
 ["President Harry S. Truman lived in Independence, Missouri.", "n:hstr"],
 ["Missouri borders eight other states, tied with Tennessee for the most.", "b"],
 ["The Oregon Trail began in Independence, Missouri.", "n:oreg"]]],
["Montana","MT","Helena",1889,41,"Treasure State",1084225,"Granite Peak",12799,"West",[
 ["Glacier National Park has more than 700 miles of hiking trails.","n:glac"],
 ["Part of Yellowstone, the world's first national park, lies in Montana.","n:yell"],
 ["The Battle of the Little Bighorn was fought in southeastern Montana in 1876.", "n:libi"],
 ["Montana is the fourth-largest state by area.", "area"],
 ["Glacier National Park and Canada's Waterton Lakes together became the world's first International Peace Park in 1932.", "n:glac"]]],
["Nebraska","NE","Lincoln",1867,37,"Cornhusker State",1961504,"Panorama Point",5424,"Midwest",[
 ["Nebraska is the only state with a one-house (unicameral) legislature.","b"],
 ["Chimney Rock was a famous landmark for pioneers traveling the Oregon Trail.","n:oreg"],
 ["Arbor Day, a holiday for planting trees, began in Nebraska in 1872.", "b"],
 ["Nebraska's Sandhills are the largest area of grass-covered sand dunes in the Western Hemisphere.", "b"],
 ["Scotts Bluff rises about 800 feet above the North Platte River and guided travelers on the Oregon Trail.", "n:scbl"]]],
["Nevada","NV","Carson City",1864,36,"Silver State",3104614,"Boundary Peak",13140,"West",[
 ["Nevada is the driest state in the country.","b"],
 ["Hoover Dam, on the Colorado River, holds back Lake Mead.","n:lake"],
 ["Some bristlecone pines in Great Basin National Park are more than 4,000 years old.", "n:grba"],
 ["Nevada became a state during the Civil War, which is why its motto is \"Battle Born.\"", "b"],
 ["Las Vegas is the largest city in Nevada.", "b"]]],
["New Hampshire","NH","Concord",1788,9,"Granite State",1377529,"Mount Washington",6288,"Northeast",[
 ["The state motto is \"Live Free or Die.\"","b"],
 ["In 1934, a wind gust of 231 miles per hour was measured on Mount Washington, a world record at the time.","b"],
 ["New Hampshire traditionally holds the first presidential primary election.","b"],
 ["New Hampshire has the shortest ocean coastline of any coastal state, about 18 miles.", "b"],
 ["The Old Man of the Mountain, a famous rock face on Cannon Mountain, fell in 2003 but still appears on the state's quarter.", "b"],
 ["Saint-Gaudens National Historical Park in Cornish preserves the home and studio of the sculptor Augustus Saint-Gaudens.", "n:saga"]]],
["New Jersey","NJ","Trenton",1787,3,"Garden State",9288994,"High Point",1803,"Northeast",[
 ["New Jersey has more people per square mile than any other state.","pop"],
 ["Thomas Edison's labs in New Jersey produced inventions like the phonograph and the motion-picture camera.","n:edis"],
 ["One of the first baseball games played under modern rules took place in Hoboken in 1846.", "b"],
 ["George Washington's army camped at Morristown during the hard winter of 1779–80.", "n:morr"]]],
["New Mexico","NM","Santa Fe",1912,47,"Land of Enchantment",2117522,"Wheeler Peak",13161,"West",[
 ["White Sands National Park holds the world's largest gypsum dunefield.","n:whsa"],
 ["Santa Fe, founded around 1610, is the oldest state capital city in the United States.","b"],
 ["The Big Room at Carlsbad Caverns is the largest single cave chamber by volume in North America.", "n:cave"],
 ["Taos Pueblo has been lived in for about 1,000 years.", "b"],
 ["The world's first atomic bomb was tested in the New Mexico desert in 1945.", "b"]]],
["New York","NY","Albany",1788,11,"Empire State",20201249,"Mount Marcy",5344,"Northeast",[
 ["New York City is the most populous city in the United States.","pop"],
 ["The Statue of Liberty, a gift from the people of France, was dedicated in New York Harbor in 1886.","n:stli"],
 ["Niagara Falls sits on New York's border with Canada.","b"],
 ["More than 12 million immigrants passed through Ellis Island between 1892 and 1954.", "n:elis"],
 ["New York City was the first capital under the Constitution. George Washington took office at Federal Hall in 1789.", "n:feha"],
 ["The Erie Canal, finished in 1825, connected the Hudson River to the Great Lakes.", "b"]]],
["North Carolina","NC","Raleigh",1789,12,"Tar Heel State",10439388,"Mount Mitchell",6684,"South",[
 ["The Wright brothers made the first successful powered airplane flights near Kitty Hawk in 1903.","n:wrbr"],
 ["Mount Mitchell is the highest peak east of the Mississippi River.","elev"],
 ["Roanoke Island was home to England's \"Lost Colony,\" which vanished after 1587.", "n:fora"],
 ["Cape Hatteras Lighthouse is the tallest brick lighthouse in the United States.", "n:caha"],
 ["North Carolina grows more sweet potatoes than any other state.", "b"]]],
["North Dakota","ND","Bismarck",1889,39,"Peace Garden State",779094,"White Butte",3506,"Midwest",[
 ["Rugby, North Dakota, is often called the geographic center of North America.","b"],
 ["Theodore Roosevelt ranched in the North Dakota Badlands. The national park there is named for him.","n:thro"],
 ["North Dakota grows more spring wheat than any other state.", "b"],
 ["Lewis and Clark spent the winter of 1804–05 at Fort Mandan in North Dakota, where they met Sacagawea.", "b"],
 ["The International Peace Garden on the Canadian border gives North Dakota its nickname.", "b"]]],
["Ohio","OH","Columbus",1803,17,"Buckeye State",11799448,"Campbell Hill",1549,"Midwest",[
 ["Seven U.S. presidents were born in Ohio.","b"],
 ["Neil Armstrong, the first person to walk on the Moon, grew up in Wapakoneta, Ohio.","b"],
 ["Lake Erie forms much of Ohio's northern border.","b"],
 ["The Wright brothers built their first airplanes in their bicycle shop in Dayton, Ohio.", "n:daav"],
 ["Cuyahoga Valley National Park lies between Cleveland and Akron.", "n:cuva"],
 ["The Rock and Roll Hall of Fame is in Cleveland.", "b"]]],
["Oklahoma","OK","Oklahoma City",1907,46,"Sooner State",3959353,"Black Mesa",4973,"South",[
 ["The name Oklahoma comes from two Choctaw words meaning \"red people.\"","b"],
 ["In the 1830s, the U.S. government forced Cherokee and other Native nations to move to Indian Territory, now Oklahoma, on the Trail of Tears.","n:trte"],
 ["The nickname \"Sooner\" comes from settlers who sneaked in before the official start of the 1889 Land Run.", "b"],
 ["Dozens of Native nations have their governments in Oklahoma today.", "b"],
 ["The Oklahoma City National Memorial honors the 168 people killed in the 1995 bombing there.", "n:okci"]]],
["Oregon","OR","Salem",1859,33,"Beaver State",4237256,"Mount Hood",11239,"West",[
 ["Crater Lake, which fills the collapsed top of an ancient volcano, is the deepest lake in the United States at 1,943 feet.","n:crla"],
 ["In the 1800s, many thousands of settlers traveled the Oregon Trail to reach the Willamette Valley.","n:oreg"],
 ["Oregon has no sales tax.", "b"],
 ["Lewis and Clark reached the Pacific Ocean and spent the winter of 1805–06 at Fort Clatsop, near Astoria.", "n:lewi"],
 ["Multnomah Falls in the Columbia River Gorge drops about 620 feet.", "b"]]],
["Pennsylvania","PA","Harrisburg",1787,2,"Keystone State",13002700,"Mount Davis",3213,"Northeast",[
 ["Both the Declaration of Independence and the U.S. Constitution were signed at Independence Hall in Philadelphia.","n:inde"],
 ["The Battle of Gettysburg in 1863 was a turning point of the Civil War.","n:gett"],
 ["The Liberty Bell, with its famous crack, is on display in Philadelphia.", "n:inde"],
 ["George Washington's army survived the winter of 1777–78 at Valley Forge.", "n:vafo"],
 ["William Penn founded Pennsylvania as a place of religious freedom, especially for Quakers.", "b"]]],
["Rhode Island","RI","Providence",1790,13,"Ocean State",1097379,"Jerimoth Hill",812,"Northeast",[
 ["Rhode Island is the smallest state by area.","area"],
 ["Rhode Island was the last of the original 13 colonies to approve the Constitution.","b"],
 ["Even though it is tiny, Narragansett Bay gives it about 400 miles of coastline.","b"],
 ["Roger Williams founded Providence in 1636 as a place of religious freedom.", "n:rowi"],
 ["Slater Mill in Pawtucket, built in the 1790s, helped start the American Industrial Revolution.", "n:blrv"],
 ["Newport is famous for the huge mansions wealthy families built as summer homes in the late 1800s.", "b"]]],
["South Carolina","SC","Columbia",1788,8,"Palmetto State",5118425,"Sassafras Mountain",3560,"South",[
 ["The first shots of the Civil War were fired at Fort Sumter in Charleston Harbor in April 1861.","n:fosu"],
 ["The Gullah Geechee people of the coastal Sea Islands have kept many West African traditions, foods, and words alive.","n:guge"],
 ["Congaree National Park protects the largest old-growth bottomland hardwood forest left in the southeastern United States.", "n:cong"],
 ["South Carolina was the first state to secede from the Union, in December 1860.", "b"],
 ["Charleston, founded in 1670, is one of the oldest cities in the South.", "b"]]],
["South Dakota","SD","Pierre",1889,40,"Mount Rushmore State",886667,"Black Elk Peak",7242,"Midwest",[
 ["Mount Rushmore shows the faces of four presidents: Washington, Jefferson, Theodore Roosevelt, and Lincoln.","n:moru"],
 ["The Black Hills are sacred to the Lakota people.","b"],
 ["Badlands National Park has striped rock formations and one of the world's richest fossil beds.","n:badl"],
 ["Wind Cave became the first cave in the world to be made a national park, in 1903.", "n:wica"],
 ["The Crazy Horse Memorial, still being carved in the Black Hills, honors the Lakota leader Crazy Horse.", "b"],
 ["Pierre is one of the smallest state capitals by population.", "b"]]],
["Tennessee","TN","Nashville",1796,16,"Volunteer State",6910840,"Clingmans Dome",6643,"South",[
 ["Great Smoky Mountains National Park, shared with North Carolina, is the most visited national park in the country.","n:grsm"],
 ["Nashville is called \"Music City\" and is the center of country music.","b"],
 ["Memphis is famous for the blues music of Beale Street and for Graceland, Elvis Presley's home.", "b"],
 ["The Battle of Shiloh, fought in Tennessee in 1862, was one of the bloodiest early battles of the Civil War.", "n:shil"],
 ["In 1866, Tennessee became the first Confederate state to be readmitted to the Union.", "b"]]],
["Texas","TX","Austin",1845,28,"Lone Star State",29145505,"Guadalupe Peak",8749,"South",[
 ["Texas is the second-largest state in both area and population.","area"],
 ["Texas was an independent country, the Republic of Texas, from 1836 to 1845.","b"],
 ["The Alamo in San Antonio was the site of a famous battle in the Texas Revolution in 1836.", "b"],
 ["Big Bend National Park sits in a great bend of the Rio Grande, the river that forms the border with Mexico.", "n:bibe"],
 ["Mission Control for NASA's human spaceflights is at the Johnson Space Center in Houston.", "b"]]],
["Utah","UT","Salt Lake City",1896,45,"Beehive State",3271616,"Kings Peak",13528,"West",[
 ["The Great Salt Lake is the largest saltwater lake in the Western Hemisphere.","b"],
 ["The first transcontinental railroad was completed at Promontory Summit, Utah, in 1869.","n:gosp"],
 ["Arches National Park has more than 2,000 natural stone arches.", "n:arch"],
 ["Bryce Canyon is famous for hoodoos, tall and thin spires of rock.", "n:brca"],
 ["The beehive on Utah's flag and seal stands for hard work and working together.", "b"]]],
["Vermont","VT","Montpelier",1791,14,"Green Mountain State",643077,"Mount Mansfield",4393,"Northeast",[
 ["Vermont makes more maple syrup than any other state.","b"],
 ["Montpelier is the smallest state capital by population.","b"],
 ["Vermont was an independent republic from 1777 to 1791, before it joined the United States.", "b"],
 ["Vermont's 1777 constitution was the first in America to ban adult slavery.", "b"],
 ["Marsh-Billings-Rockefeller National Historical Park in Woodstock tells the story of conservation in America.", "n:mabi"]]],
["Virginia","VA","Richmond",1788,10,"Old Dominion",8631393,"Mount Rogers",5729,"South",[
 ["Jamestown, founded in 1607, was the first permanent English settlement in North America.","n:jame"],
 ["Eight U.S. presidents were born in Virginia, more than in any other state.","b"],
 ["Thomas Jefferson designed and lived at Monticello, near Charlottesville.", "b"],
 ["Robert E. Lee surrendered to Ulysses S. Grant at Appomattox Court House in 1865, which led to the end of the Civil War.", "n:apco"],
 ["Skyline Drive runs 105 miles along the Blue Ridge Mountains in Shenandoah National Park.", "n:shen"]]],
["Washington","WA","Olympia",1889,42,"Evergreen State",7705281,"Mount Rainier",14411,"West",[
 ["Washington is the only state named after a U.S. president.","b"],
 ["Mount St. Helens erupted on May 18, 1980, the deadliest volcanic eruption in U.S. history.","usgs:msh"],
 ["Olympic National Park includes a temperate rainforest, one of the wettest places in the lower 48 states.", "n:olym"],
 ["Washington grows more apples than any other state.", "b"],
 ["Seattle's Space Needle was built for the 1962 World's Fair.", "b"]]],
["West Virginia","WV","Charleston",1863,35,"Mountain State",1793716,"Spruce Knob",4863,"South",[
 ["West Virginia is the only state that lies completely within the Appalachian Mountains region.","b"],
 ["It broke away from Virginia during the Civil War and became a state in 1863.","b"],
 ["New River Gorge is one of the newest national parks, named in 2020.","n:neri"],
 ["John Brown's raid on Harpers Ferry in 1859 raised tensions before the Civil War.", "n:hafe"],
 ["Coal mining has long been a big part of West Virginia's economy and history.", "b"]]],
["Wisconsin","WI","Madison",1848,30,"Badger State",5893718,"Timms Hill",1951,"Midwest",[
 ["Wisconsin produces more cheese than any other state.","b"],
 ["The nickname \"Badger State\" comes from 1800s lead miners who dug homes into hillsides, like badgers.","b"],
 ["Wisconsin has more than 15,000 lakes.", "b"],
 ["The Apostle Islands in Lake Superior are known for their sea caves.", "n:apis"],
 ["The first kindergarten in the United States opened in Watertown, Wisconsin, in 1856.", "b"]]],
["Wyoming","WY","Cheyenne",1890,44,"Equality State",576851,"Gannett Peak",13804,"West",[
 ["Wyoming has the fewest people of any state.","pop"],
 ["In 1869, Wyoming Territory became the first place in the U.S. to give women the right to vote.","b"],
 ["Most of Yellowstone, the world's first national park (1872), is in Wyoming.","n:yell"],
 ["Devils Tower became the first national monument in the United States in 1906.", "n:deto"],
 ["Old Faithful geyser in Yellowstone erupts about every 90 minutes.", "n:yell"],
 ["The peaks of Grand Teton National Park rise more than 7,000 feet above the valley of Jackson Hole.", "n:grte"]]]
];

const NPS = {dena:"Denali National Park & Preserve",grca:"Grand Canyon National Park",hosp:"Hot Springs National Park",deva:"Death Valley National Park",meve:"Mesa Verde National Park",ever:"Everglades National Park",casa:"Castillo de San Marcos National Monument",malu:"Martin Luther King Jr. National Historical Park",havo:"Hawaiʻi Volcanoes National Park",liho:"Lincoln Home National Historic Site",indu:"Indiana Dunes National Park",maca:"Mammoth Cave National Park",jazz:"New Orleans Jazz National Historical Park",acad:"Acadia National Park",fomc:"Fort McHenry National Monument and Historic Shrine",mima:"Minute Man National Historical Park",jeff:"Gateway Arch National Park",glac:"Glacier National Park",yell:"Yellowstone National Park",oreg:"Oregon National Historic Trail",lake:"Lake Mead National Recreation Area",edis:"Thomas Edison National Historical Park",whsa:"White Sands National Park",stli:"Statue of Liberty National Monument",wrbr:"Wright Brothers National Memorial",thro:"Theodore Roosevelt National Park",trte:"Trail of Tears National Historic Trail",crla:"Crater Lake National Park",inde:"Independence National Historical Park",gett:"Gettysburg National Military Park",fosu:"Fort Sumter and Fort Moultrie National Historical Park",guge:"Gullah Geechee Cultural Heritage Corridor",moru:"Mount Rushmore National Memorial",badl:"Badlands National Park",grsm:"Great Smoky Mountains National Park",gosp:"Golden Spike National Historical Park",jame:"Historic Jamestowne (Colonial National Historical Park)",neri:"New River Gorge National Park and Preserve",semo:"Selma to Montgomery National Historic Trail",sagu:"Saguaro National Park",pefo:"Petrified Forest National Park",chsc:"Little Rock Central High School National Historic Site",buff:"Buffalo National River",redw:"Redwood National and State Parks",yose:"Yosemite National Park",grsa:"Great Sand Dunes National Park & Preserve",romo:"Rocky Mountain National Park",frst:"First State National Historical Park",drto:"Dry Tortugas National Park",jica:"Jimmy Carter National Historical Park",valr:"Pearl Harbor National Memorial",crmo:"Craters of the Moon National Monument & Preserve",libo:"Lincoln Boyhood National Memorial",efmo:"Effigy Mounds National Monument",heho:"Herbert Hoover National Historic Site",brvb:"Brown v. Board of Education National Historical Park",cuga:"Cumberland Gap National Historical Park",jela:"Jean Lafitte National Historical Park and Preserve",hatu:"Harriet Tubman Underground Railroad National Historical Park",slbe:"Sleeping Bear Dunes National Lakeshore",isro:"Isle Royale National Park",voya:"Voyageurs National Park",natr:"Natchez Trace Parkway",vick:"Vicksburg National Military Park",hstr:"Harry S Truman National Historic Site",libi:"Little Bighorn Battlefield National Monument",scbl:"Scotts Bluff National Monument",grba:"Great Basin National Park",saga:"Saint-Gaudens National Historical Park",morr:"Morristown National Historical Park",cave:"Carlsbad Caverns National Park",elis:"Ellis Island (Statue of Liberty National Monument)",feha:"Federal Hall National Memorial",fora:"Fort Raleigh National Historic Site",caha:"Cape Hatteras National Seashore",daav:"Dayton Aviation Heritage National Historical Park",cuva:"Cuyahoga Valley National Park",okci:"Oklahoma City National Memorial",lewi:"Lewis and Clark National Historical Park",vafo:"Valley Forge National Historical Park",rowi:"Roger Williams National Memorial",blrv:"Blackstone River Valley National Historical Park",cong:"Congaree National Park",wica:"Wind Cave National Park",shil:"Shiloh National Military Park",bibe:"Big Bend National Park",arch:"Arches National Park",brca:"Bryce Canyon National Park",mabi:"Marsh-Billings-Rockefeller National Historical Park",apco:"Appomattox Court House National Historical Park",shen:"Shenandoah National Park",olym:"Olympic National Park",hafe:"Harpers Ferry National Historical Park",apis:"Apostle Islands National Lakeshore",deto:"Devils Tower National Monument",grte:"Grand Teton National Park"};
const NPSURL = {jame:"https://www.nps.gov/jame/"};

// ---------- Sources ----------
const SRC = [
 {k:"pop",t:"U.S. Census Bureau. \"2020 Census Apportionment Results\" (resident population by state), April 2021. City rankings from the Bureau's 2020 Census city and town counts.",u:"https://www.census.gov/data/tables/2020/dec/2020-apportionment-data.html"},
 {k:"area",t:"U.S. Census Bureau. \"State Area Measurements and Internal Point Coordinates.\"",u:"https://www.census.gov/geographies/reference-files/2010/geo/state-area.html"},
 {k:"reg",t:"U.S. Census Bureau. \"Census Regions and Divisions of the United States\" (map).",u:"https://www2.census.gov/geo/pdfs/maps-data/maps/reference/us_regdiv.pdf"},
 {k:"elev",t:"U.S. Geological Survey. \"Elevations and Distances in the United States.\"",u:"https://pubs.usgs.gov/gip/Elevations-Distances/elvadist.html"},
 {k:"map",t:"Bostock, Mike. \"us-atlas\" (TopoJSON state boundaries, Albers USA projection), version 3.",u:"https://github.com/topojson/us-atlas"},
 {k:"bnd",t:"U.S. Census Bureau. \"Cartographic Boundary Files\" (source data for the map shapes).",u:"https://www.census.gov/geographies/mapping-files/time-series/geo/carto-boundary-file.html"},
 {k:"symb",t:"Statehood dates, order of admission, capitals and nicknames: Encyclopaedia Britannica state articles (listed below by state).",u:"https://www.britannica.com/topic/list-of-U-S-states-by-date-of-admission-to-the-Union-2130032"},
 {k:"usgs:msh",t:"U.S. Geological Survey. \"Mount St. Helens\" (Cascades Volcano Observatory).",u:"https://www.usgs.gov/volcanoes/mount-st.-helens"}
];
const S = RAW.map(r=>({name:r[0],ab:r[1],cap:r[2],year:r[3],ord:r[4],nick:r[5],pop:r[6],peak:r[7],ft:r[8],reg:r[9],facts:r[10]}));
const byName = Object.fromEntries(S.map(s=>[s.name,s]));
S.forEach(s=>SRC.push({k:"b:"+s.name,t:`Encyclopaedia Britannica. "${s.name}."`,u:`https://www.britannica.com/place/${s.name.replace(/ /g,"-")}-state`}));
const seenN=new Set();
S.forEach(s=>s.facts.forEach(f=>{if(f[1].startsWith("n:")){const c=f[1].slice(2);if(!seenN.has(c)){seenN.add(c);SRC.push({k:f[1],t:`National Park Service. "${NPS[c]}."`,u:NPSURL[c]||`https://www.nps.gov/${c}/`})}}}));
const NUM={};SRC.forEach((s,i)=>NUM[s.k]=i+1);
const esc=t=>String(t).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));

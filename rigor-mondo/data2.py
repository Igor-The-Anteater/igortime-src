import data as D
A,B,H='Archipelagia','Abyssia','Hyperurania'
OLD=[x['w'] for x in D.N]
N=[]
def n(c,en,kind,theme,lang,sym,x,y,size,shape,words,first,cities,keep=0):
  i=len(N); w=list(dict.fromkeys(OLD[i][:keep]+words.split()))
  N.append(dict(c=c,it=en,kind=kind,theme=theme,lang=lang,sym=sym,x=x,y=y,g=size,shape=shape,w=w,f=first.split() if first else None,t=[a.split(':') for a in cities.split(';')]))
n(A,'Tofuland','arc of islands','tofu, soy, Japanese kitchen','Japanese','tofu cube with a leaf',88,36,'small','curved row of thin islands, north to south','',
'Yuki Aiko Taro Suki Hana Ren Emi Kenji Mio Sora Haru Nao Rin Jun Kiko Maki Yuna Goro Shin Toma Aki Mei Riku Saki',
'Misoyama:steaming tofu cube;Kinuzawa:ribbon of white silk;Shisoka:shiso leaf;Mochiura:two stacked mochi;Dashiko:ladle;Norimura:nori roll;Yuzuhama:yuzu with leaf;Azukita:three red beans;Tamariki:drop of soy sauce;Gomazaki:sesame jar;Udonoka:bowl with chopsticks;Sobamori:temple bell',99)
n(A,'Antaria','large island','ants, insects, life in the anthill','Swahili and English','ant carrying a crumb',48,46,'very large','the largest one: wide, rounded to the west, smooth coast without deep gulfs',
'Siafu Chungu Nyuki Asali Kipepeo Panzi Buibui Mchwa Sukari Mbegu Jani Udongo Nzige Nyasi Mzinga Mtama Unga Tunda Kiota Mizizi Kokoto Vumbi Mbawa Dudu Jongoo Konokono Malkia Ant Crumb Beetle Cricket Ladybug Mantis Cicada Hornet Bumble Pollen Nectar Honey Hive Tunnel Mound Antenna Scarab',
'Zuri Jabari Amani Imani Juma Neema Baraka Asha Tumaini Rehema Simba Zawadi Kito Subira Pendo Sanaa Tatu Faraji Nia Bahati Ayo Kesi Dalila Azizi',
'Siafuni:marching ant;Asalini:honey drop;Crumbasa:golden breadcrumb;Kiotani:nest;Nyukiro:bee;Mzingani:honeycomb cell;Panzira:jumping grasshopper;Sukarini:sugar cube;Mbeguni:sprouting seed;Udongani:mound with an entrance;Malkiani:queen ant with leaf crown;Scarabu:scarab')
n(A,'Kalimbia','wedge-shaped island','instruments and rhythm','names of African instruments','kalimba',53,68,'large','a wedge narrowing to the south, close to Antaria',
'Kalimba Mbira Ngoni Shekere Axatse Dundun Sabar Atumpan Valiha Krar Masenko Ngoma Likembe Sanza Akonting Bolon Inanga Gankogui Caxixi Marimba Bongo Conga Djembe Udu Balafon Kora Clave Shaker Rattle Gong Chime Cowbell Tambour Groove Riff Echo Beat Chant Tempo Offbeat Handclap Sway',
'Thabo Lindi Sipho Zola Tendai Rudo Chipo Themba Ayanda Lebo Kagiso Naledi Tariro Farai Nandi Bongi Kofi Ama Kwame Efua Abena Yaw Esi Kojo',
'Mbirani:thumb piano keys;Bongola:pair of bongos;Marimbe:marimba bars;Claveni:two crossed claves;Gongara:gong;Djembara:djembe with a spark;Koraleni:kora strings;Shekerani:beaded gourd;Balafo:two mallets;Ngomeni:big drum;Uduma:clay pot drum;Caxira:woven rattle')
n(A,'Tubaland','jagged islands','brass bands and marches','German and Italian music words','tuba',49,24,'small','small and jagged, full of gulfs and peninsulas',
'Tuba Blech Horn Posaune Trommel Pauke Marsch Walzer Kapelle Takt Klang Geige Oboe Pikkolo Klarinet Becken Glocke Orgel Polka Jodel Choral Ventil Pfeife Zither Tromba Corno Allegro Presto Vivace Andante Largo Forte Piano Rondo Scherzo Coda Tutti Banda Fanfara Maestro Cadenza Fuga Toccata Sonata Grave',
'Otto Greta Hansi Lotte Fritz Heidi Karl Uschi Emil Romy Anton Liesl Gino Pia Elio Dora Nino Rosa Beppe Ada Tito Lia Rocco Mina',
'Trombach:trumpet;Hornwald:french horn;Blechdorf:tuba bell;Paukstein:kettledrum;Walzerau:pair of dancing shoes;Marschheim:marching boot;Tubarino:tuba with three valves;Fanfarella:bandstand flag;Allegrano:quaver note;Cornobach:cornet;Orgelbach:organ pipes;Codamare:coda sign')
n(A,'Shroomland','woodland island','mushrooms, forest, moss','English','mushroom with three rings',19,27,'large','wide in the north, narrowing south, with big lakes','',
'Woody Hazel Rowan Fern Ash Robin Wren Jay Moss Ivy Willow Reed Brook Finn Tess Gus Poppy Birdie Buck Dusty Rusty Maple Scout Bo',
'Morelwood:morel;Trufflebury:sliced truffle;Mossbank:cushion of moss;Puffball Hill:puffball puffing;Fernhollow:curled fern;Sporeford:cloud of spores;Inkcap Mill:inkcap mushroom;Acornley:acorn;Toadstoolby:red and white toadstool;Lichen Rock:stone with lichen;Snailwick:snail on a leaf;Pinecone End:pine cone',99)
n(A,'Fireflia','scattered islands','fireflies, night, lanterns','Hawaiian and English','glowing firefly',90,74,'medium','one round island with many islets around it',
'Mahina Hoku Ahi Lani Moana Nalu Makani Kukui Honu Palila Pueo Nene Wiliwili Koa Ohia Lehua Maile Pikake Hala Niu Kapa Lei Uila Lamalama Anuenue Pua Manu Firefly Glowworm Lantern Candle Wick Flicker Twinkle Ember Dusk Moth Owl Dream Torch Beacon Lull',
'Kai Leilani Keoni Malia Nohea Kalani Alana Ikaika Mele Kimo Noa Keala Lono Hina Makoa Kiele Nani Pono Olina Kahiau Iolana Akamu Luana Hoku',
'Hokunui:big star;Mahinalei:moon with a lei;Kukuiloa:candlenut torch;Pueokai:owl;Laniwick:candle wick;Glowmoana:glowing wave;Lanternahi:paper lantern;Mothaloa:moth;Emberkoa:ember;Niukea:palm at night;Lullapua:sleeping flower;Uilani:lightning')
n(A,'Frostland','icy island','snow, ice, ice cream','Swedish and English','penguin with a scarf',36,8,'small','up north, white, NOT enlarged as on classic maps',
'Vinter Frost Fjall Skida Vante Halsduk Istapp Kyla Dimma Norrsken Lodjur Varg Bjork Gran Tall Lingon Hjortron Kanel Kakao Glogg Pulka Skridsko Raggsock Stuga Brasa Fika Strut Yeti Husky Puffin Igloo Sled Floe Icicle Blizzard Glacier Sorbet Snowdrop Flake Sleet Hail Rime',
'Sven Astrid Olle Maja Nils Elsa Lasse Freja Sixten Tuva Gustav Ebba Ove Signe Bjorn Alva Ulf Kerstin Rune Tove Arvid Saga Lova Knut',
'Frostvik:snowflake;Isborg:ice castle;Snoberga:snowy mountain;Pulkaby:sled;Vantholm:mitten;Fikastad:steaming cup and bun;Glogghamn:hot cup with a star;Renhornsby:reindeer antlers;Yetifors:yeti footprint;Iglosund:igloo;Lingonas:red berries under snow;Strutmala:ice cream cone')
n(A,'Radishia','narrow island','vegetables and corn','Nahuatl and Mexican food words','smiling radish',25,49,'small','a thin strip almost joining Shroomland and Lemonia',
'Tomatl Ahuacatl Xocolatl Elotl Ayotl Nopal Chia Epazote Jicama Chayote Camote Mezquite Pozole Tamal Atole Mole Tlayuda Guaje Quelite Cacao Chipotle Ancho Pasilla Poblano Habanero Tomatillo Romerito Zapote Tejocote Nanche Pitaya Achiote Esquite Totopo Molcajete Comal Metate Radish Carrot Pumpkin Pepper Beet',
'Xochi Citla Nelli Itzel Yoli Lupe Beto Memo Pancho Lalo Paco Chela Nacho Toño Meche Quique Lola Tavo Pepe Rosita Chabela Neto Tere Izel',
'Tomatlan:tomato;Elotepec:corn cob;Nopaltla:cactus paddle;Xocotepec:cocoa pod;Ayoxtla:squash flower;Camotla:sweet potato;Chayotepec:chayote;Molcaxtla:stone mortar;Radixtla:radish;Pitayatlan:dragon fruit;Chipotla:smoked chilli;Totopan:corn chip triangle')
n(A,'Gingera','triangular island','spices and herbs','Hindi','ginger root',69,46,'medium','a triangle pointing south',
'Adrak Haldi Jeera Elaichi Dhania Methi Masala Tulsi Pudina Kesar Imli Laung Ajwain Hing Saunf Rai Mirchi Dalchini Javitri Jaiphal Kalonji Amchur Til Chai Lassi Paneer Chutney Pakora Samosa Biryani Dosa Idli Raita Ladoo Barfi Jalebi Kheer Halwa Poha Sabzi Ginger Clove',
'Ravi Anu Mira Arjun Tara Dev Leela Kiran Rohan Asha Vikram Neel Priya Jai Uma Nikhil Sunita Gopi Rani Amit Lata Bala Chandu Meena',
'Haldigar:turmeric root;Kesarabad:saffron flower;Masalagar:spice box;Elaichipur:cardamom pods;Mirchigar:red chilli;Imlinagar:tamarind pod;Chaibad:tea glass;Pudinapur:mint sprig;Laungnagar:clove;Ladoogar:round sweet;Jalebinagar:orange spiral;Tulsiganj:basil leaf')
n(A,'Pistachia','huge island','nuts, sweets, biscuits','Persian, Turkish and Russian sweets','open pistachio',70,24,'very large','the widest one: the whole north-east, with steppes and mountains',
'Pesteh Badam Halva Lokum Baklava Zefir Blini Pryanik Medovik Vatrushka Pastila Varenye Kulich Syrnik Baranki Kompot Kisel Samovar Chakchak Baursak Navat Pashmak Sohan Nougat Kunafa Kadayif Sutlac Revani Tulumba Kozinaki Fistik Findik Ceviz Kestane Susam Orekh Mindal Sakhar Pistachio Almond Walnut Hazelnut',
'Dara Shirin Cem Leyla Emre Defne Misha Sasha Olya Katya Boris Dasha Ilya Vanya Nadia Omid Parisa Kaveh Mina Timur Aigul Bolat Yasmin Deniz',
'Pestehan:pistachio;Badamsk:almond;Halvagrad:halva block;Lokumbul:cube with powdered sugar;Zefirsk:pink meringue;Samovarsk:samovar;Baklavar:layered diamond;Fistikoy:nut on a leaf;Pryanikov:gingerbread star;Navatkand:sugar crystal;Blinovo:stack of pancakes;Orekhgrad:walnut')
n(A,'Lemonia','long island','fruit and citrus','Spanish, Portuguese, Quechua and Tupi fruit names','lemon with a leaf',29,68,'large','wide at the top right, long and pointed to the south',
'Lucuma Palta Chirimoya Maracuya Guayaba Acai Caju Jabuticaba Cupuacu Pitanga Umbu Camu Aguaymanto Tumbo Granadilla Naranjilla Feijoa Guarana Mamey Papaya Limon Naranja Mango Sandia Melon Ciruela Cereza Durazno Pera Uva Mora Frutilla Banana Ananas Coco Toronja Lima Cidra Tamarindo Guanabana',
'Tula Inti Nayra Rafa Caio Bia Davi Luan Iara Raoni Cauã Joao Nando Tati Zeca Dudu Lucho Pili Nico Sol Mateo Luz Paz Chico',
'Limonaya:lemon slice;Lucumaya:golden fruit;Maracuyo:passion fruit;Acaizal:purple berries;Naranjero:orange segment;Pitangal:red pitanga;Cajueiral:cashew fruit;Ananasu:pineapple;Papayal:open papaya;Cocobana:coconut;Chirimo:green heart-shaped fruit;Guaranalto:guarana berry like an eye')
n(A,'Riceland','islands and peninsulas','rice, noodles, terraces','Indonesian and Malay','steaming rice bowl',82,56,'small','a handful of green, terraced islands',
'Nasi Padi Beras Ketan Lontong Sawah Roti Bubur Ketupat Tepung Jagung Sagu Lemper Klepon Cendol Getuk Serabi Martabak Bakmi Bihun Kwetiau Lumpia Pisang Kelapa Pandan Tempe Tahu Sambal Sate Rendang Gado Kecap Krupuk Onde Risoles Dadar Apem Wajik Talam Lupis Noodle Dumpling',
'Budi Sari Wayan Dewi Agus Putu Made Rini Joko Ayu Bayu Intan Eko Wati Adi Lestari Hadi Nur Tuti Raka Gita Yanti Bima Sinta',
'Nasiraya:rice bowl;Padigede:rice stalk;Sawahlaut:rice terraces;Ketupatan:woven rice parcel;Lontonga:banana leaf roll;Kleponan:three green balls;Bakmiraya:noodles on chopsticks;Lumpiara:spring roll;Tempeluhur:tempeh block;Sambalrejo:mortar with chilli;Pandanraya:pandan leaf;Krupukan:prawn cracker')
S='scientific Latin and Greek, and English'
n(B,'Corallia','coral reef','corals and reef fish',S,'fan-shaped coral branch',78,62,'large','a long reef broken into rings',
'Porites Fungia Favia Tubipora Montipora Scarus Naso Zanclus Zebrasoma Chaetodon Balistes Labrus Pterois Heliopora Millepora Dascyllus','',
'Acropora Reef:branching coral;Fungia Flats:mushroom coral;Porites Point:coral dome;Zanclus:moorish idol fish;Scarus Cove:parrotfish;Pterois:lionfish;Tubipora:red organ-pipe coral;Labrus Gate:wrasse;Anemonia:anemone;Gorgonis:sea fan;Naso Ridge:unicornfish;Atollum:ring of coral',30)
n(B,'Kelpia','kelp forest','seaweed and sea plants',S,'two entwined kelp blades',16,34,'medium','dense vertical strips, like a wood',
'Laminaria Alaria Ecklonia Caulerpa Padina Gelidium Porphyra Chondrus Palmaria Zostera Halimeda Enhydra Dictyota Undaria Lessonia Cystoseira','',
'Laminara:kelp ribbon;Alaria Wood:winged frond;Ulvaria:sea lettuce leaf;Chondrus:curly red seaweed;Zostera Bay:seagrass tuft;Enhydra:otter on its back;Padina Fan:fan seaweed;Fucus Head:bladder wrack;Undaria:wavy leaf;Halimeda:chain of green discs;Diatoma:geometric diatom;Sargasso Nova:raft of weed',30)
n(B,'Pearlia','lagoon','shells, pearls, sea snails',S,'shell with a pearl',50,52,'medium','a round lagoon with a single entrance',
'Pinctada Ostrea Mytilus Pecten Cardium Haliotis Patella Conus Cypraea Strombus Tridacna Natica Cerithium Littorina Ensis Pinna Tonna','',
'Pinctada:pearl in its shell;Pecten Cove:scallop;Ostrea:closed oyster;Mytilus:three mussels;Haliotis:abalone;Cypraea:cowrie;Conus Point:cone shell;Strombus:conch horn;Tridacna:giant clam;Murex Rock:spiny murex;Nautila:nautilus;Nacre Lagoon:iridescent disc',30)
n(B,'Lanternia','deep trench','glowing deep-sea fish',S,'anglerfish with its lamp',86,30,'small','a narrow, very long, very dark crack',
'Chauliodus Stomias Regalecus Ceratias Linophryne Gigantura Cyclothone Gonostoma Myctophum Diaphus Sternoptyx Omosudis Winteria Macropinna Bathos','',
'Ceratias:angler lamp;Stomias:dragonfish;Chaulion:open fangs;Bathos:bathyscaphe;Regalecus:ribbon fish;Winteria:tube-shaped eyes;Myctophia:lanternfish;Hadalis:three lights in the dark;Abyssopolis:deep-sea dome;Sonaris:sonar rings;Sternoptyx:hatchetfish;Nyx Trench:glowing eye',30)
n(B,'Medusia','open sea','jellyfish and transparent creatures',S,'jellyfish',34,62,'large','a big circle with threads of islands below it',
'Aequorea Chrysaora Physalia Rhizostoma Mnemiopsis Beroe Carybdea Mastigias Obelia Sarsia Thalia Doliolum Pyrosoma Olindias Cestum Nanomia','',
'Aequorea:crystal jelly;Physalia:blue float;Velella Bay:blue sail;Aurelis:jelly with four petals;Chrysaora:striped bell;Hydra Heads:three-headed hydra;Salpa:chain of salps;Beroe:rainbow comb jelly;Pyrosoma:glowing tube;Obelia:round bell;Cestum:ribbon of light;Rhizostoma:frilly arms',30)
n(B,'Tentacula','underwater caves','octopuses, cuttlefish, squid',S,'eight-armed octopus',22,72,'medium','eight arms of rock around a cave',
'Loligo Sepia Eledone Illex Sepiola Spirula Argonauta Dosidicus Cranchia Taonius Rossia Euprymna Onykia Todarodes Ocythoe Octopoda','',
'Octopolis:octopus;Sepia Hollow:cuttlefish;Loligo:squid;Eledone:curled octopus;Argonauta:paper nautilus;Spirula:small spiral shell;Krakenport:tentacle round an anchor;Ammonis:ammonite;Dosidicus:two crossed squid;Inkwell:ink blot;Illex:arrow squid;Knossia:sailor knot',30)
n(B,'Whalia','deep ocean','whales, dolphins, seals',S,'whale tail',58,78,'very large','the largest one: a smooth mass shaped like a back',
'Balaena Megaptera Physeter Orcinus Delphinus Tursiops Monodon Grampus Phocoena Ziphius Kogia Stenella Phoca Odobenus Mirounga Zalophus','',
'Megaptera:humpback tail;Physeter:sperm whale;Orcinus:orca;Delphinia:leaping dolphin;Monodon:narwhal;Balaena:baleen comb;Odobenus:two tusks;Phoca Rock:seal with a ball;Beluga Song:singing beluga;Krillmouth:krill;Trichechus:manatee;Spoutholm:water spout',30)
n(B,'Sharkonia','sandbank','sharks and rays',S,'shark fin',42,24,'medium','a sharp triangle, like a fin',
'Isurus Lamna Sphyrna Alopias Prionace Galeocerdo Mustelus Squalus Cetorhinus Rhincodon Raja Mobula Aetobatus Pristis Squatina Triakis','',
'Sphyrna:hammerhead;Isurus:fast shark;Mobula:manta ray;Pristis:sawfish;Alopias:long-tailed shark;Prionace:blue shark;Raja Sands:diamond-shaped ray;Galeo Bank:tiger stripes;Rhincodon:spotted whale shark;Finpoint:fin cutting a wave;Echeneis:remora;Torpedo Bay:ray with lightning',30)
n(B,'Crabia','rocky cliff','crabs, prawns, lobsters',S,'crab with raised claws',66,18,'small','a zigzag coast full of rock pools',
'Homarus Palinurus Carcinus Pagurus Maja Nephrops Penaeus Palaemon Grapsus Calappa Dromia Squilla Necora Galathea Birgus Limulus','',
'Homarus:lobster;Pagurus:hermit crab;Palinurus:spiny lobster;Limulus:horseshoe crab;Squilla:mantis shrimp;Maja Rock:spider crab;Penaeus:prawn;Clawhaven:open claw;Balanus:three barnacles;Calappa:shy crab;Fiddler Cliff:crab with a violin;Zigzag Cove:zigzag line',30)
n(B,'Ventia','volcanic ridge','undersea volcanoes, minerals, tube worms','scientific Latin and Greek, metals','underwater volcano',10,58,'medium','a crest of volcanoes in a row',
'Riftia Alvinella Kiwa Rimicaris Tevnia Pyrolobus Aquifex Sulfolobus Ignis Lapis Ferrum Cuprum Aurum Argentum Plumbum Zincum Fumus Pyros Lithos','',
'Riftia:tube worms;Pyropolis:flame in a bubble;Ferrum Forge:anvil;Aurum Ridge:gold crystal;Basaltis:hexagonal columns;Obsidia:black shard;Fumus:smoking chimney;Magma Gate:drop of magma;Kiwa:hairy crab;Sulphuris:sulphur crystal;Lithos:stone tower;Geyseris:vertical jet',30)
n(B,'Anchovia','great current','shoals of fish',S,'three anchovies in a circle',90,82,'medium','a trail of islets all facing the same way',
'Engraulis Sardina Clupea Scomber Thunnus Sarda Gadus Solea Mullus Sparus Salmo Esox Anguilla Xiphias Makaira Belone Trachurus Perca Tinca','',
'Engraulis:anchovy;Clupea:three herrings;Scomber:striped mackerel;Thunnus:tuna;Xiphias:swordfish;Salmo Falls:leaping salmon;Eelstream:S-shaped eel;Solea Flats:flat sole;Gadus:cod;Exocoetus:flying fish;Tinhaven:sardine tin;Shoalgate:shoal shaped like an arrow',30)
n(B,'Seahorsia','sea meadow','seahorses, starfish, small creatures',S,'seahorse',72,42,'small','a soft S shape',
'Syngnathus Nerophis Asterias Ophiura Echinus Holothuria Luidia Henricia Linckia Doris Aplysia Elysia Glaucus Cuthona Solaster Pisaster Antedon Cidaris','',
'Hippocampa:seahorse;Asterias:starfish;Posidonia Mead:seagrass tuft;Ophiura:brittle star;Echinus:sea urchin;Glaucus:blue sea dragon slug;Elysia Green:leaf-shaped slug;Doris Cove:sea slug with ruffles;Tritonis:trident;Nereidia:siren tail;Holothuria:sea cucumber;Bubblemane:three bubbles and a mane',30)
n(H,'Photonia','river of light','light, colour, optics','Latin and English','prism with a rainbow',50,48,'large','a ray opening like a fan',
'Lucis Fulgor Candor Nitor Splendor Fulmen Flamma Albus Ruber Viridis Flavus Aureus Lucerna Speculum Clarus Vitrum Jubar','',
'Prismata:prism;Fulgor:crown of rays;Lumen Gate:light bulb;Spectra:seven colour stripes;Lentis:lens;Speculum:mirror;Laseria:straight beam;Violaris:violet wave;Reflexa:bouncing arrow;Irida:rainbow;Focalis:rays meeting at a point;Neonis:neon tube',30)
n(H,'Quarkia','quantum field','particles and quantum physics','Greek and physics words','three spheres joined by springs',20,24,'medium','islets that seem to appear and vanish',
'Atomos Baros Leptos Hadros Mikron Kinesis Dynamis Energeia Chroma Stasis Protos Barys Ergon Physis Hyle Tomos Genesis','',
'Bosonis:sphere with a wave;Gluonia:three linked balls;Muonis:curved track;Protonia:nucleus;Elektron:electron orbits;Neutrinos:dot with a trail;Leptonis:double circle;Charmhaven:heart with an arrow;Spinopolis:spinning top;Qubitos:two-faced coin;Kollidia:two arrows colliding;Boxcat:cat in a box',30)
n(H,'Gravitonia','gravitational waves','gravity, relativity, space-time','German and physics words','two circular waves crossing',78,56,'medium','concentric circles, like in water',
'Raum Zeit Welle Kraft Masse Feder Kugel Schwung Pendel Gewicht Bogen Kreis Bahn Sprung Stille Zwilling Weite','',
'Raumzeit:bending grid;Pendelburg:pendulum;Kreisbahn:ellipse with a planet;Doppelwelle:double wave;Zwillingen:two orbiting stars;Zeitglas:hourglass;Schwerkraft:heavy sphere;Apfelfall:falling apple;Chirpstadt:rising wave;Kreiselau:tilted top;Umlauf:arrow going round;Waagental:scales',30)
n(H,'Cometia','swarm of comets','comets, meteors, asteroids','Finnish and comet names','comet with its tail',12,56,'small','a trail of islands with a head and a long tail',
'Komeetta Salama Tuli Valo Savu Kivi Rauta Taivas Kipina Liekki Tuuli Lento Nopea Kulkuri Avaruus Kaari Nuotio','',
'Komeettala:comet;Tulipallo:fireball;Salamala:lightning trail;Kivikehto:cratered rock;Liekkila:flame;Rautakivi:split iron meteorite;Kipinala:sparks;Perseidia:rays from one point;Valovirta:stream of light;Kulkurila:bundle on a stick with a star;Oortila:cloud of stones;Kaarisilta:arching trail',30)
n(H,'Nebulia','nebula','clouds of gas, birth of stars','Latin and English','cloud with a newborn star',34,38,'very large','the largest one: a soft cloud without sharp edges',
'Nubes Caligo Aether Pulvis Velum Mollis Lenis Rosa Cunae Nidus Spuma Lana Pluma Levis Tenuis Natalis Purpura','',
'Nubila:cloud with a star;Pillaris:three pillars of gas;Rosaria:rose of gas;Cunabula:cradle with a star;Hydrogenia:light sphere;Heliona:balloon;Caligo:bands of fog;Nidus:glowing cocoon;Papilio:gas butterfly;Pastellum:pastel circles;Velaria:veil;Globula:dark drop',30)
n(H,'Pulsaria','pulsar','signals, rhythm, radio waves','Esperanto and radio words','star with two beams',64,22,'small','a small star with two opposite beams',
'Signalo Ritmo Ondo Pulso Steleto Takto Sono Horlogo Fulmo Voko Rapida Turno Cirklo Lumo Batado Minuto Sekundo','',
'Pulsurbo:heartbeat line;Signalejo:antenna with waves;Magnetio:magnet;Kvazaro:disc with a jet;Radioplaco:radio dish;Morsia:dots and dashes;Rotoro:rotor;Tiktako:cogwheel;Ehourbo:three arcs;Fulmotondro:lightning bolt;Lumturo:double lighthouse;Agordo:tuning knob',30)
n(H,'Stellaria','constellation','real star names','Arabic, Greek and Latin star names','football-shaped constellation',48,72,'large','star-islands joined by thin lines','','',
'Najmara:bright star;Alcorak:horse and rider stars;Mizaria:big dipper;Rigelis:hunter with a belt;Altaira:star eagle;Denebia:lion head in stars;Vegara:lyre;Algolia:winking star;Fomalia:star fish;Aldebara:bull head in stars;Mintakar:three stars in a row;Betelga:giant orange star',99)
n(H,'Eclipsia','orbit of sun and moon','sun, moon, eclipses','Quechua and English','overlapping sun and moon',84,34,'medium','one circle covering another',
'Killa Quyllur Chaska Wayra Punchaw Tuta Qori Qollqe Llanthu Illari Willka Hanan Qucha Kuychi Phuyu Rumi Tika','',
'Intikilla:sun and moon face to face;Killamarka:crescent moon;Quyllurpata:star on a step;Chaskawasi:morning star;Qorillaqta:golden sun;Qollqepampa:silver moon;Llanthumarka:half-shadowed circle;Illaripata:rising sun;Tutapampa:night hill;Kuychipata:rainbow;Phuyupampa:cloud over the moon;Coronis:solar corona',30)
n(H,'Auroria','aurora','northern lights, solar wind, high sky','Icelandic and English','wavy curtain of light',50,10,'medium','wavy curtains at the top',
'Himinn Vindur Stormur Eldur Litur Dans Bogi Skuggi Silki Bifrost Nott Dagur Regn Thoka Vetur Skin Alda','',
'Ljosavik:green curtain;Himinborg:castle in the clouds;Vindheim:gust of wind;Bifrostad:bridge of light;Skuggafell:shadow mountain;Stormanes:vortex;Dansavollur:dancer of light;Silkifoss:silky waterfall;Eldingar:thunderbolt;Solvindar:sun blowing;Norduros:pole star;Litadalur:colour bands',30)
n(H,'Ringia','ringed planets','planets and moons','Greek and Roman myth','planet with rings',24,72,'medium','a round island with a ring of islets','','',
'Saturnalis:ringed planet;Jovia:striped planet;Titanis:orange moon;Martialis:red planet with canals;Enceladia:moon with jets;Annularia:three interlaced rings;Plutonis:small planet with a heart;Mercuria:winged planet;Neptunis:blue planet with a storm;Ganymedia:moon with a cup;Venusia:shell and planet;Callistia:cratered moon',99)
n(H,'Singularia','black hole','black holes and cosmic mysteries','Latin and English','black circle with a glowing rim',72,82,'small','a thin disc around a round void',
'Nihil Vacuum Tenebra Silentium Arcanum Finis Limes Vorago Nox Obscurus Profundus Occultus Ignotus Secretum Aeternum Aevum Ultra Porta','',
'Horizonta:black circle with a golden rim;Vortexa:black spiral;Vorago:funnel;Porta Nova:round door;Aenigma:question mark;Infinitas:infinity sign;Nihilia:zero;Spaghettia:stretched little man;Materia:dotted sphere;Twinjets:two opposite jets;Paradoxa:impossible staircase;Silentia:finger on lips',30)
n(H,'Ideonia','sky of ideas','geometry, numbers, pure ideas','ancient Greek','cube inside a sphere',30,10,'small','perfect floating solids',
'Kyklos Sphaira Kybos Trigonos Pentas Monas Dyas Trias Tetras Dekas Metron Arithmos Gnomon Morphe Symmetria Harmonia Aletheia Kanon','',
'Kybopolis:cube;Sphairos:sphere;Trigonia:triangle;Tetrapolis:tetrahedron;Chrysalogos:golden spiral;Fraktalis:fractal;Moebion:Moebius strip;Kompassos:compass;Pentagramma:five-pointed star;Spelaion:cave with shadows;Theorema:set square and ruler;Torosia:doughnut',32)
FB='Nemo Coral Marina Finn Moby Ula Naia Dory Gil Wade Brook Reef Misty Bay Nerea Doris Thetis Proteo Triton Galene Kymo Psamo Ondine Nixie Pelia Lyra Aqua Tethys Kelda Dylan Morgan Lir Muriel Ran Aegir Calyp Nile Sandy Koi Bora Delphi Otis Polo Remy Marlow Pearl Skip Drift Bubbles Splash Pip Foss Gale Rip Eddy Tide Surf Storm Haven Isla Port Harbor Nautis Anchor Zephy Umbra Lumo Plink Dip Glub Glaucus Thalas Pontus Ligea Actea Eudora Panope Amphi Melite'.split()
FH='Lux Nova Ziggy Astra Neo Cosmo Luna Stella Orion Vex Quo Zed Ari Eos Nyx Rey Sola Kip Mira Tau Fay Zoe Ion Pax Lyra Cass Ulla Zeno Ypsi Kiro Omi Vero Ludo Iva Halo Phil Thea Rho Psi Xeno Elio Selene Phos Alba Clio Aethra Aura Noe Vio Zan Tibo Lumi Eon Dax Jyn Cosma Leto Wes Yara Zoltan Hebe Phoebe Iris Ares Uri Atlas Gem Leda Pollux Andro Cepheo Perse Dana Tycho Calyx Hyp Sago Vera Nyssa Nik'.split()

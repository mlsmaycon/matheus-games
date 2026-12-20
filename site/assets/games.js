/*
  My Craft Games – game registry.
  Every game MUST have:
    - games/<slug>/de/index.html and games/<slug>/en/index.html
    - an FSK age rating (0, 6, 12, 16 or 18) with a short reason in both languages
    - a cover image at games/<slug>/cover.svg (or .png/.webp)
  See CONTRIBUTING.md for the full checklist.
*/
window.MW_GAMES = [
  {
    slug: 'brainrot-raub',
    fsk: 6,
    added: '2026-10-31',
    cover: 'games/brainrot-raub/cover.svg',
    title: { de: 'Brainrot-Raub', en: 'Brainrot Heist' },
    tagline: { de: 'Kaufen, kassieren, klauen.', en: 'Buy, cash in, steal.' },
    desc: {
      de: 'Kauf verrückte Figuren vom Fließband, lass sie Geld verdienen und schnapp dir die besten aus den Basen deiner Rivalen. Es gibt über 10 Septilliarden (eine 1 mit 46 Stellen) verschiedene Brainrots zu sammeln – jeder hat seine eigene Nummer. Aber pass auf: Die klauen zurück.',
      en: 'Buy wacky creatures off the conveyor belt, let them earn money and grab the best ones from your rivals’ bases. There are more than 10 quattuordecillion (a 1 followed by 46 digits) different brainrots to collect – each one has its own number. But watch out: they steal back.'
    },
    tags: { de: ['3D', 'Sammeln', 'Handy & PC'], en: ['3D', 'Collecting', 'Phone & PC'] },
    fskReason: {
      de: 'Comic-Figuren klauen sich gegenseitig Sachen. Keine Gewalt, kein Blut.',
      en: 'Cartoon characters steal things from each other. No violence, no blood.'
    }
  },
  {
    slug: 'versteck-alarm',
    fsk: 0,
    added: '2026-10-31',
    cover: 'games/versteck-alarm/cover.svg',
    title: { de: 'Versteck-Alarm', en: 'Hide Alarm' },
    tagline: { de: 'Verstecken oder suchen – im ganzen Haus.', en: 'Hide or seek – all over the house.' },
    desc: {
      de: 'Versteck dich mit drei Kindern vor dem Sucher mit Taschenlampe oder such sie selbst. 22 Verstecke in Haus, Garten und Garage.',
      en: 'Hide from the seeker and his flashlight together with three kids, or be the seeker yourself. 22 hiding spots across house, garden and garage.'
    },
    tags: { de: ['3D', 'Verstecken', 'Ton an'], en: ['3D', 'Hide & seek', 'Sound on'] },
    fskReason: {
      de: 'Ein klassisches Versteckspiel mit etwas Spannung beim Gesucht-Werden.',
      en: 'A classic hide-and-seek game with a little tension while being searched for.'
    }
  },
  {
    slug: 'kuerbisnacht',
    fsk: 6,
    added: '2026-10-31',
    cover: 'games/kuerbisnacht/cover.svg',
    title: { de: 'Kürbisnacht', en: 'Pumpkin Night' },
    tagline: { de: 'Süßes oder Saures – bis Mitternacht!', en: 'Trick or treat – until midnight!' },
    desc: {
      de: 'Zieh im Kostüm durch die Nachbarschaft, klingel an beleuchteten Türen und sammle Süßigkeiten, bevor es Mitternacht schlägt. Geister geistern durch die Straßen, nur unter den Laternen bist du sicher.',
      en: 'Roam the neighbourhood in costume, ring at lit doors and collect candy before the clock strikes midnight. Ghosts haunt the streets, and you are only safe under the street lamps.'
    },
    tags: { de: ['3D', 'Halloween', 'Ton an'], en: ['3D', 'Halloween', 'Sound on'] },
    fskReason: {
      de: 'Freundliche Geister und kleine Schreckmomente (Spinne, Glibber). Nichts Gruseliges im Detail.',
      en: 'Friendly ghosts and small scares (a spider, slime). Nothing frightening in detail.'
    }
  },
  {
    slug: 'huehnerchaos',
    fsk: 0,
    added: '2026-11-01',
    cover: 'games/huehnerchaos/cover.svg',
    title: { de: 'Hühnerchaos', en: 'Chicken Chaos' },
    tagline: { de: 'Fang die Hühner – aber pass auf den Stapel auf!', en: 'Catch the chickens – but mind the stack!' },
    desc: {
      de: 'Die Hühner sind ausgebüxt! Fang sie ein, stapel sie auf deinem Kopf und bring sie in den Stall. Je höher der Turm, desto mehr Punkte – aber in scharfen Kurven fliegen sie gackernd davon. Und die Gans ist sauer.',
      en: 'The chickens have escaped! Catch them, stack them on your head and bring them back to the coop. The higher the tower, the more points – but sharp turns send them flying. And the goose is angry.'
    },
    tags: { de: ['3D', 'Lustig', 'Ton an'], en: ['3D', 'Funny', 'Sound on'] },
    fskReason: {
      de: 'Lustiger Bauernhof-Spaß ohne Gewalt. Die Gans schubst dich nur um.',
      en: 'Funny farmyard fun without violence. The goose only knocks you over.'
    }
  },
  {
    slug: 'nachtburg',
    fsk: 6,
    added: '2026-11-01',
    cover: 'games/nachtburg/cover.svg',
    title: { de: 'Nachtburg', en: 'Night Fort' },
    tagline: { de: 'Bau tagsüber, verteidige nachts.', en: 'Build by day, defend by night.' },
    desc: {
      de: 'Sammle Holz und Stein, bau dein Haus bis zu drei Etagen hoch und richte es ein. Beschütz nachts Haus und Farm vor Monstern, zusammen mit Hund Bello, Bauer Ben und den Computer-Spielern Lena, Tom und Ali. Entdecke die Höhle mit Gold und die große Burg mit dem Schatz im Turm. Zu zweit an einer Tastatur spielbar.',
      en: 'Gather wood and stone, build your house up to three floors and furnish it. At night, protect your house and farm from monsters together with Bello the dog, Farmer Ben and the computer players Lena, Tom and Ali. Explore the cave full of gold and the big castle with treasure at the top of the tower. Two players can share one keyboard.'
    },
    tags: { de: ['3D', 'Bauen', 'Farm', '2 Spieler', 'Computer-Spieler'], en: ['3D', 'Building', 'Farm', '2 players', 'Computer players'] },
    fskReason: {
      de: 'Comic-Monster und Wildtiere werden mit Hammer, Schwert oder Bogen besiegt und verschwinden in einer Rauchwolke. Kein Blut. Die eigenen Haus- und Farmtiere kann man nicht angreifen.',
      en: 'Cartoon monsters and wild animals are defeated with a hammer, sword or bow and vanish in a puff of smoke. No blood. Your own pets and farm animals can’t be attacked.'
    }
  },
  {
    slug: 'sternen-einhorn',
    fsk: 0,
    added: '2026-11-06',
    cover: 'games/sternen-einhorn/cover.svg',
    title: { de: 'Sternen-Einhorn', en: 'Star Unicorn' },
    tagline: { de: 'Sterne fangen, Regenbogen wachsen lassen!', en: 'Catch the stars, grow the rainbow!' },
    desc: {
      de: 'Flieg mit deinem Einhorn durchs Weltall, fang Sterne und Münzen und weich den Meteoren aus. Mit genug Sternen fliegt es nach Hause und der Regenbogen bekommt eine neue Farbe – nach sieben Flügen ist er fertig. Im Einhorn-Laden kaufst du Farben, Mähnen, Hörner, Flügel, Kleider, Hüte, Schuhe, Inlineskates und Kuscheltiere, die mitfliegen.',
      en: 'Fly your unicorn through space, catch stars and coins and dodge the meteors. With enough stars it flies home and the rainbow gets a new colour – after seven trips it is complete. In the Unicorn Shop you buy colours, manes, horns, wings, dresses, hats, shoes, roller blades and cuddly buddies that ride along.'
    },
    tags: { de: ['2D', 'Einhorn', 'Anziehen', 'Ton an'], en: ['2D', 'Unicorn', 'Dress-up', 'Sound on'] },
    fskReason: {
      de: 'Fröhliches Sammelspiel ohne Gewalt. Meteore stoßen nur ein paar Sterne weg.',
      en: 'Cheerful collecting game without violence. Meteors only knock a few stars away.'
    }
  },
  {
    slug: 'tsunami-flucht',
    fsk: 6,
    added: '2026-11-07',
    cover: 'games/tsunami-flucht/cover.svg',
    title: { de: 'Tsunami-Flucht', en: 'Tsunami Escape' },
    tagline: { de: 'Schnapp dir Brainrots – bevor die Welle kommt!', en: 'Grab the brainrots – before the wave hits!' },
    desc: {
      de: 'Lauf eine lange Strandbahn entlang, schnapp dir Brainrots und bring sie in deine Basis, wo sie jede Sekunde Geld verdienen. Je weiter weg, desto seltener: 138 Zonen von gewöhnlich bis ultimativ. Immer wieder rollt eine riesige Welle heran – versteck dich in einem Graben oder renn zurück. Deine Basis hat einen Schutzschild, niemand kann dir etwas stehlen. Mit dem Geld kaufst du mehr Tempo und mehr Tragen.',
      en: 'Run along a long beach runway, grab brainrots and bring them to your base, where they earn money every second. The farther out, the rarer they are: 138 zones from common to ultimate. Again and again a giant wave rolls in – hide in a trench or run back. Your base has a shield, so nobody can steal from you. Spend your money on more speed and more carrying.'
    },
    tags: { de: ['3D', 'Brainrot', 'Sammeln', 'Ton an'], en: ['3D', 'Brainrot', 'Collecting', 'Sound on'] },
    fskReason: {
      de: 'Spannende Wellen mit Warnsirene, aber keine Gewalt. Wer von der Welle erwischt wird, landet nur wieder in seiner Basis.',
      en: 'Exciting waves with a warning siren, but no violence. Anyone caught by a wave just ends up back at their base.'
    }
  },
  {
    slug: 'bauernhof',
    fsk: 0,
    added: '2026-11-08',
    cover: 'games/bauernhof/cover.svg',
    title: { de: 'Mein Bauernhof', en: 'My Farm' },
    tagline: { de: 'Kauf Tiere, füttere sie und verkaufe, was sie machen!', en: 'Buy animals, feed them and sell what they make!' },
    desc: {
      de: 'Du hast einen eigenen Bauernhof, aber noch keine Tiere. Kauf beim Tierhändler Hühner, Enten, Schafe, Kaninchen, Schweine, Ziegen, Bienen, Kühe, Alpakas, Pferde, Pfauen und sogar ein Einhorn – bis zu 10 in jedem Stall. Füll ihre Tröge mit Futter und Wasser, sammle Eier, Wolle, Trüffel, Käse und Milch ein und verkaufe sie im Hofladen. Mit den Münzen baust du neue Gehege, säst Weizen und verbesserst deinen Hof: besserer Hofladen, größeres Feld, größeres Haus mit Morgen-Bonus und eine Wasserleitung. Besucher kommen auf deinen Hof, schauen sich die Tiere an und bezahlen dafür. Zwei satte Tiere bekommen Babys, wenn im Stall noch Platz ist.',
      en: 'You have your own farm, but no animals yet. Buy chickens, ducks, sheep, rabbits, pigs, goats, bees, cows, alpacas, horses, peacocks and even a unicorn – up to 10 in each pen – from the animal trader. Fill their troughs with food and water, collect eggs, wool, truffles, cheese and milk and sell them at the farm shop. Use your coins to build new pens, sow wheat and improve your farm: a better farm shop, a bigger field, a bigger house with a morning bonus and a water pipe. Visitors come to your farm, look at the animals and pay for it. Two well-fed animals have babies when there is room in the pen.'
    },
    tags: { de: ['3D', 'Tiere', 'Bauernhof', 'Ton an'], en: ['3D', 'Animals', 'Farm', 'Sound on'] },
    fskReason: {
      de: 'Friedliches Bauernhof-Spiel ohne Gewalt und ohne Zeitdruck.',
      en: 'Peaceful farm game with no violence and no time pressure.'
    }
  },
  {
    slug: 'pixel-blaster',
    fsk: 6,
    added: '2026-11-11',
    cover: 'games/pixel-blaster/cover.svg',
    title: { de: 'Pixel-Blaster', en: 'Pixel Blaster' },
    tagline: { de: 'Pixel-Monster greifen an – halte die Wellen auf!', en: 'Pixel monsters attack – hold off the waves!' },
    desc: {
      de: 'Ein Pixel-Abenteuer aus der Ich-Sicht, inspiriert von Pixel Gun 3D: In einer Arena aus Pixel-Blöcken kommen Welle für Welle Schleime, Fledermäuse, Roboter und ab und zu ein riesiger Pixel-Golem aus den Portalen. Triff sie mit deinem Blaster, dann zerfallen sie in bunte Würfel und lassen Münzen fallen. Spring auf Kisten und Türme, sammle Herzen ein und kauf nach jeder Welle im Shop neue Waffen – von der Block-Schrotflinte bis zur Regenbogen-Minigun – und Verbesserungen.',
      en: 'A first-person pixel adventure inspired by Pixel Gun 3D: in an arena made of pixel blocks, wave after wave of slimes, bats, robots and now and then a giant pixel golem come out of the portals. Hit them with your blaster and they break into colourful cubes and drop coins. Jump onto crates and towers, pick up hearts and after every wave buy new weapons in the shop – from the block shotgun to the rainbow minigun – and upgrades.'
    },
    tags: { de: ['3D', 'Pixel', 'Action', 'Ton an'], en: ['3D', 'Pixel', 'Action', 'Sound on'] },
    fskReason: {
      de: 'Comic-Kämpfe gegen Pixel-Fantasiemonster mit Spielzeug-Blastern. Kein Blut: Getroffene Monster zerfallen in bunte Würfel. Keine Kämpfe gegen Menschen.',
      en: 'Cartoon fights against pixel fantasy monsters with toy blasters. No blood: monsters break into colourful cubes. No fighting against people.'
    }
  },
  {
    slug: 'boese-katze',
    fsk: 0,
    added: '2026-11-11',
    cover: 'games/boese-katze/cover.svg',
    title: { de: 'Böse Katze', en: 'Bad Cat' },
    tagline: { de: 'Schubs alles runter – aber lass dich nicht erwischen!', en: 'Knock everything down – but don’t get caught!' },
    desc: {
      de: 'Du bist eine freche Katze in einem 3D-Haus mit Wohnzimmer, Küche, Schlafzimmer und Badezimmer. Spring aufs Sofa, ins Bücherregal, aufs Bett, auf den Kleiderschrank, die Küchentheke und sogar auf den Kühlschrank und schubs mit der Pfote Tassen, Vasen, Teller, Eier und Blumentöpfe runter – je mehr schnell hintereinander kaputtgeht, desto größer die Combo. Aber das Herrchen kommt immer wieder ins Zimmer: Sieht es dich beim Schubsen oder auf dem Tisch, ruft es „Böse Katze!“ und du verlierst ein Herz. Ein gelber Fleck auf dem Boden zeigt, wohin es schaut. Versteck dich geduckt unter dem Tisch, unter dem Bett, im Karton oder in der Badewanne! Durch die Katzenklappe kommst du raus in die Stadt: Garten, Straße mit Autos, Läden und ein Park mit Brunnen und Tauben – dort sind Fische versteckt. Bei „Frei spielen“ gibt es keine Aufgabe und keine Zeit. Am Anfang suchst du dir eine von sieben Katzen aus.',
      en: 'You are a cheeky cat in a 3D house with a living room, kitchen, bedroom and bathroom. Jump onto the sofa, the bookshelf, the bed, the wardrobe, the kitchen counter and even the fridge and swat cups, vases, plates, eggs and flower pots down with your paw – the more you break in a row, the bigger the combo. But your owner keeps coming into the room: if they see you swatting things or standing on the table, they shout “Bad cat!” and you lose a heart. A yellow patch on the floor shows where they are looking. Crouch under the table, under the bed, in the box or in the bathtub to hide! The cat flap leads out into the town: a garden, a street with cars, shops and a park with a fountain and pigeons – fish are hidden there. In “Free play” there is no task and no timer. At the start you pick one of seven cats.'
    },
    tags: { de: ['3D', 'Katze', 'Schleichen', 'Erkunden', 'Ton an'], en: ['3D', 'Cat', 'Sneaking', 'Exploring', 'Sound on'] },
    fskReason: {
      de: 'Lustiges Katzen-Chaos ohne Gewalt: Nur Geschirr geht kaputt, und das Herrchen schimpft bloß.',
      en: 'Funny cat chaos without violence: only dishes break, and the owner just tells the cat off.'
    }
  },
  {
    slug: 'futter-werfen',
    fsk: 0,
    added: '2026-11-18',
    cover: 'games/futter-werfen/cover.svg',
    title: { de: 'Futter werfen', en: 'Throw Food for Animals' },
    tagline: { de: 'Wirf jedem Tier sein Lieblingsfutter zu!', en: 'Throw every animal its favourite food!' },
    desc: {
      de: 'Du stehst auf einer Plattform über einem riesigen Tiertal und wirfst Futter: Körner für die Hühner, Karotten für die Kaninchen, Fisch für die Pinguine, Bananen für die Affen, Bambus für die Pandas und Regenbogen-Kekse für das Einhorn und den Drachen. Jedes Tier frisst nur, was es mag. Satte Tiere wachsen und bringen Münzen. Damit kaufst du neues Futter, einen größeren Futtersack und mehr Wurfweite, bis du die Regenbogeninsel ganz hinten erreichst.',
      en: 'You stand on a platform above a huge animal valley and throw food: seeds for the chickens, carrots for the rabbits, fish for the penguins, bananas for the monkeys, bamboo for the pandas and rainbow cookies for the unicorn and the dragon. Every animal only eats what it likes. Full animals grow and bring coins. Use them to buy new food, a bigger food bag and more throw range until you reach the rainbow island at the very back.'
    },
    tags: { de: ['3D', 'Tiere', 'Zielen', 'Ton an'], en: ['3D', 'Animals', 'Aiming', 'Sound on'] },
    fskReason: {
      de: 'Friedliches Tierspiel ohne Gewalt: Du wirfst nur Futter, und die Tiere freuen sich.',
      en: 'Peaceful animal game without violence: you only throw food, and the animals are happy.'
    }
  },
  {
    slug: 'dorf-zur-stadt',
    fsk: 0,
    added: '2026-12-17',
    cover: 'games/dorf-zur-stadt/cover.svg',
    title: { de: 'Vom Dorf zur Stadt', en: 'Village to City' },
    tagline: { de: 'Bau ein Dorf, dann eine Kleinstadt – und am Ende eine große Stadt!', en: 'Build a village, then a town – and finally a big city!' },
    desc: {
      de: 'Ein 3D-Aufbauspiel: Auf einer grünen Wiese baust du zuerst deine Burg (4 × 4 Felder), dann Hütten, einen Holzfäller, Felder und einen Brunnen. Leute ziehen ein und zahlen Steuern. Mit einem Wachturm und dem Rathaus wird dein Dorf zur Kleinstadt mit Stadthäusern, Bäckerei, Markt, Schule, Park und Feuerwehr. Mit dem Großen Rathaus wird daraus eine Stadt mit Hochhäusern, Wolkenkratzern, Fabrik, Krankenhaus, Bahnhof und Stadion – und bei 600 Einwohnern bist du Bürgermeister einer Großstadt. Manche Gebäude brauchen vorher ein bestimmtes anderes – die Bäckerei zum Beispiel ein Feld. Je zufriedener deine Leute sind, desto schneller wächst dein Ort – und mit Münzen kaufst du mehr Bauplatz.',
      en: 'A 3D building game: on a green meadow you first build your castle (4 × 4 tiles), then huts, a lumberjack, fields and a well. People move in and pay taxes. With a watchtower and the town hall your village becomes a town with town houses, a bakery, a market, a school, a park and a fire station. With the grand town hall it turns into a city with high-rises, skyscrapers, a factory, a hospital, a station and a stadium – and at 600 residents you are the mayor of a big city. Some buildings need a certain other one first – the bakery needs a field, for example. The happier your people are, the faster your place grows – and coins buy more building land.'
    },
    tags: { de: ['3D', 'Bauen', 'Stadt', 'Ton an'], en: ['3D', 'Building', 'City', 'Sound on'] },
    fskReason: {
      de: 'Friedliches Aufbauspiel ohne Gewalt und ohne Zeitdruck.',
      en: 'Peaceful building game with no violence and no time pressure.'
    }
  },
  {
    slug: 'zauberlehrling',
    fsk: 0,
    added: '2026-12-18',
    cover: 'games/zauberlehrling/cover.svg',
    title: { de: 'Zauberlehrling', en: 'Wizard Apprentice' },
    tagline: { de: 'Lerne Zauber, indem du magische Zeichen malst!', en: 'Learn spells by drawing magic signs!' },
    desc: {
      de: 'In der Zauberschule bringt dir Professorin Eule acht Zauber bei. Jeder Zauber hat ein magisches Zeichen, das du mit der Maus oder dem Finger malst: Ein Kreis zündet Kerzen an, ein Dach heizt den Zauberkessel, ein Strich nach oben lässt Federn schweben, ein Z friert Wasser ein, ein W lässt es regnen, ein S lässt Blumen wachsen, ein U öffnet Schatztruhen und ein Stern verwandelt Frösche in Schmetterlinge. Übe jedes Zeichen im Unterricht, besteh zwei Prüfungen gegen die Uhr, steig vom Neuling zum Erzmagier auf und zaubere im Spielzimmer nach Herzenslust.',
      en: 'At the magic school Professor Owl teaches you eight spells. Every spell has a magic sign that you draw with the mouse or your finger: a circle lights candles, a roof heats the cauldron, a line upwards makes feathers float, a Z freezes water, a W makes it rain, an S makes flowers grow, a U opens treasure chests and a star turns frogs into butterflies. Practise every sign in class, pass two exams against the clock, rise from newcomer to archmage and cast to your heart’s content in the playroom.'
    },
    tags: { de: ['Zaubern', 'Malen', 'Lernen', 'Ton an'], en: ['Magic', 'Drawing', 'Learning', 'Sound on'] },
    fskReason: {
      de: 'Friedliches Zauberspiel ohne Kämpfe: Du zündest Kerzen an, lässt Blumen wachsen und verwandelst Frösche in Schmetterlinge.',
      en: 'Peaceful magic game without fighting: you light candles, grow flowers and turn frogs into butterflies.'
    }
  },
  {
    slug: 'gestrandet',
    fsk: 0,
    added: '2026-12-19',
    cover: 'games/gestrandet/cover.svg',
    title: { de: 'Gestrandet', en: 'Stranded' },
    tagline: { de: 'Für immer auf einer riesigen Insel – überlebe und bau ein Dorf, eine Kleinstadt und eine Stadt!', en: 'Forever on a huge island – survive and build a village, a town and a city!' },
    desc: {
      de: 'Ein 3D-Überlebens- und Aufbauspiel: Nach einem Sturm wachst du am Strand einer riesigen Insel auf – und du bleibst für immer. Achte auf Hunger, Durst und Wärme, sammle Äste, Steine, Palmblätter, Beeren und Kokosnüsse, trink an der Quelle, bau eine Steinaxt, eine Angel und ein Lagerfeuer gegen die kalten Nächte. Baust du Hütten und Häuser, kommen andere Gestrandete und ziehen ein. Mit genug Einwohnern wird aus deinem Lager ein Dorf (Dorfplatz mit Maibaum), dann eine Kleinstadt (Marktplatz) und eine Stadt (Rathaus). Im Berg gibt es eine Höhle mit Riesenpilzen und Kristallen – dort baust du eine Steinmine und ein Holzwerk. Deine Bewohner bekommen Jobs (Holzfäller, Bergmann, Fischer, Bauer, Bäcker …), die du selbst verteilen kannst – und in der Jobbörse warten 100.000.000 echte Stellen in 100 Berufen, von der Bäckerin bis zum Feuerwehrmann, deren Arbeiter dir ihren Lohn bringen, und bringen dir jeden Morgen Sachen, ein Hafen bringt mehr neue Bewohner, und in der Stadt baust du Hochhäuser, einen Park, einen Leuchtturm und ein Schloss. Jeden Morgen ist die Insel ein Stück größer, mit neuen Bäumen und Palmen.',
      en: 'A 3D survival and building game: after a storm you wake up on the beach of a huge island – and you stay forever. Keep an eye on hunger, thirst and warmth, collect sticks, stones, palm leaves, berries and coconuts, drink at the spring, make a stone axe, a fishing rod and a campfire against the cold nights. When you build huts and houses, other castaways come and move in. With enough people your camp becomes a village (village square with a maypole), then a town (market square) and a city (town hall). Inside the mountain there is a cave with giant mushrooms and crystals – there you build a stone mine and a woodworks. Your people get jobs (lumberjack, miner, fisher, farmer, baker …) that you can hand out yourself – and the job board has 100,000,000 real jobs in 100 professions, from baker to firefighter, whose workers bring you their pay, and bring you things every morning, a harbour brings more new people, and in the city you build tower blocks, a park, a lighthouse and a castle. Every morning the island is a little bigger, with new trees and palms.'
    },
    tags: { de: ['3D', 'Überleben', 'Aufbauen', 'Insel', 'Höhle', 'Ton an'], en: ['3D', 'Survival', 'Building', 'Island', 'Cave', 'Sound on'] },
    fskReason: {
      de: 'Friedliches Überlebensspiel ohne Monster und ohne Kämpfe. Wer Hunger, Durst oder Kälte nicht beachtet, wird nur ohnmächtig, verliert die Hälfte seiner Sachen und wacht wieder auf.',
      en: 'Peaceful survival game with no monsters and no fighting. Ignoring hunger, thirst or cold only makes you faint, lose half of your things and wake up again.'
    }
  },
  {
    slug: 'squishy',
    fsk: 0,
    added: '2026-12-19',
    cover: 'games/squishy/cover.svg',
    title: { de: 'Squishy-Spaß', en: 'Squishy Fun' },
    tagline: { de: 'Such dir ein Squishy aus und quetsch es!', en: 'Pick a squishy and squish it!' },
    desc: {
      de: '40 weiche 3D-Squishys zum Sammeln – von Katze, Panda, Hase und Pinguin über Erdbeere, Donut, Cupcake und Eis bis zu Herz und Stern – in Originalfarbe oder in Pastellfarben. Am Anfang hast du drei, die anderen tauschst du im Laden gegen Sterne, die du beim Quetschen sammelst – auch Hund, Fuchs, Koala, Eule, Tiger, Löwe, Elefant, Krake, Wal, Schildkröte, Dino, Keks und Pilz. Drück mit der Maus oder dem Finger drauf: Das Squishy quetscht sich genau da ein, wo du drückst, kneift die Augen zu und kommt ganz langsam wieder hoch. Lang drücken macht einen Super-Quetsch, auf dem Handy geht es sogar mit zwei Fingern. Ein Zähler merkt sich, wie oft du schon gequetscht hast.',
      en: '40 soft 3D squishies to collect – from cat, panda, bunny and penguin to strawberry, doughnut, cupcake and ice cream, all the way to heart and star – in their own colour or in pastel colours. You start with three and trade the stars you collect by squishing for the others in the shop – including dog, fox, koala, owl, tiger, lion, elephant, octopus, whale, turtle, dino, cookie and mushroom. Press with your mouse or finger: the squishy squishes in exactly where you press, squeezes its eyes shut and rises back up very slowly. A long press makes a super squish, and on a phone you can even use two fingers. A counter remembers how often you have squished.'
    },
    tags: { de: ['3D', 'Entspannen', 'Squishy', 'Ton an'], en: ['3D', 'Relaxing', 'Squishy', 'Sound on'] },
    fskReason: {
      de: 'Ein ruhiges Spielzeug-Spiel ohne Gewalt und ohne Zeitdruck.',
      en: 'A calm toy game without violence and without time pressure.'
    }
  },
  {
    slug: 'klotzland',
    fsk: 6,
    added: '2026-12-20',
    cover: 'games/klotzland/cover.svg',
    title: { de: 'Klotzland', en: 'Blockland' },
    tagline: { de: 'Eine 3D-Welt aus Blöcken: abbauen, bauen, basteln – und nachts aufpassen!', en: 'A 3D world of blocks: mine, build, craft – and watch out at night!' },
    desc: {
      de: 'Ein 3D-Blockspiel wie Minecraft, mit eigenen Augen gesehen: Die Welt hört nie auf, mit Wiesen, Wäldern, Wüsten, Schneebergen, Seen und Höhlen voller Kohle, Eisen, Gold und Diamanten. Schau einen Block an und halt die Maus gedrückt, um ihn abzubauen – mit der rechten Maustaste (am Handy: kurz tippen) baust du den Block aus deiner Hand daran. Aus Holz werden Bretter, Stöcke und eine Werkbank, an der Werkbank bastelst du Spitzhacken, Äxte, Schaufeln und Schwerter aus Holz, Stein, Eisen und Diamant – bessere Spitzhacken bauen härtere Erze ab. Außerdem gibt es Fackeln, Glas, Ziegel, Sandstein, Gold- und Diamantblöcke, bunte Wolle von den Schafen und Schleimblöcke, auf denen man hoch hüpft. Tag und Nacht wechseln sich ab: Nachts hüpfen Schleime herum, die man mit dem Schwert zerplatzen lässt, nachts wird es dunkel, Fackeln machen hell. Häuser kannst du Block für Block bauen – oder du bastelst an der Werkbank einen Bausatz für eine Holzhütte, ein Steinhaus oder eine Burg, und mit einem Klick steht das ganze 3D-Haus da, mit Tür, Fenstern, Bett, Fackeln und Leiter – die Tür schaut zu dir. Türen gehen auf, wenn du dagegen läufst. Im Bett schläfst du durch die Nacht. In der Welt gibt es Dörfer mit Häusern, Brunnen, Laternen und Marktständen – mit den Dorfbewohnern kannst du tauschen. Im Kreativ-Modus hast du alle Blöcke und kannst fliegen. Die Welt wird gespeichert.',
      en: 'A 3D block game like Minecraft, seen through your own eyes: the world never ends, with meadows, forests, deserts, snowy mountains, lakes and caves full of coal, iron, gold and diamonds. Look at a block and hold the mouse to mine it – the right mouse button (a short tap on a phone) builds the block in your hand onto it. Wood turns into planks, sticks and a crafting table, and at the crafting table you craft pickaxes, axes, shovels and swords from wood, stone, iron and diamond – better pickaxes mine harder ores. There are also torches, glass, bricks, sandstone, gold and diamond blocks, colourful wool from the sheep and slime blocks you bounce high on. Day and night take turns: at night slimes hop around that you can pop with a sword, it gets dark at night, and torches make light. You can build houses block by block – or craft a kit for a wooden hut, a stone house or a castle at the crafting table, and with one click the whole 3D house stands there, with door, windows, bed, torches and ladder – the door faces you. Doors open when you walk into them. In a bed you sleep through the night. The world has villages with houses, wells, lanterns and market stalls – you can trade with the villagers. In creative mode you have every block and can fly. The world is saved.'
    },
    tags: { de: ['3D', 'Bauen', 'Abbauen', 'Basteln', 'Ton an'], en: ['3D', 'Building', 'Mining', 'Crafting', 'Sound on'] },
    fskReason: {
      de: 'Nachts hüpfen Schleime herum, die dich anstupsen und die man mit dem Schwert zerplatzen lassen kann. Kein Blut, keine Tiere werden verletzt, und wer umfällt, steht mit allen Sachen wieder auf.',
      en: 'At night slimes hop around that bump into you and that you can pop with a sword. No blood, no animals get hurt, and if you fall over you get back up with all your things.'
    }
  }
];

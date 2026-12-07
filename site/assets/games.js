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
      de: 'Du bist eine freche Katze in einem 3D-Haus mit Wohnzimmer, Küche, Schlafzimmer und Badezimmer. Spring aufs Sofa, ins Bücherregal, aufs Bett, auf den Kleiderschrank, die Küchentheke und sogar auf den Kühlschrank und schubs mit der Pfote Tassen, Vasen, Teller, Eier und Blumentöpfe runter – je mehr schnell hintereinander kaputtgeht, desto größer die Combo. Aber das Herrchen kommt immer wieder ins Zimmer: Sieht es dich beim Schubsen oder auf dem Tisch, ruft es „Böse Katze!“ und du verlierst ein Herz. Ein gelber Fleck auf dem Boden zeigt, wohin es schaut. Versteck dich geduckt unter dem Tisch, unter dem Bett, im Karton oder in der Badewanne! Durch die Katzenklappe kommst du raus in die Stadt: Garten, Straße mit Autos, Läden und ein Park mit Brunnen und Tauben – dort sind Fische versteckt. Bei „Frei spielen“ gibt es keine Aufgabe und keine Zeit.',
      en: 'You are a cheeky cat in a 3D house with a living room, kitchen, bedroom and bathroom. Jump onto the sofa, the bookshelf, the bed, the wardrobe, the kitchen counter and even the fridge and swat cups, vases, plates, eggs and flower pots down with your paw – the more you break in a row, the bigger the combo. But your owner keeps coming into the room: if they see you swatting things or standing on the table, they shout “Bad cat!” and you lose a heart. A yellow patch on the floor shows where they are looking. Crouch under the table, under the bed, in the box or in the bathtub to hide! The cat flap leads out into the town: a garden, a street with cars, shops and a park with a fountain and pigeons – fish are hidden there. In “Free play” there is no task and no timer.'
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
    slug: 'blockwelt',
    fsk: 6,
    added: '2026-12-06',
    cover: 'games/blockwelt/cover.svg',
    title: { de: 'Blockwelt', en: 'Block World' },
    tagline: { de: 'Bau, was du willst – Block für Block!', en: 'Build whatever you like – block by block!' },
    desc: {
      de: 'Eine Welt aus Blöcken wie in Minecraft: Wiesen, Wälder, Berge mit Schnee, Seen und Strände. Bau Blöcke ab, sammle Holz, Stein und Sand und bau daraus Häuser, Türme oder Burgen. Tief im Stein findest du Kohle, Eisen, Gold und Diamanten. An der Werkbank machst du Bretter, Glas, Ziegel und glänzende Blöcke. Im Kreativ-Modus hast du alle Blöcke und kannst fliegen, im Überleben-Modus baust du mit dem, was du abgebaut hast. Überall laufen Monster herum – 100 Septillionen verschiedene –, die du fangen und in deinem Monster-Buch sammeln kannst. Nachts kommen böse Monster und eines von 7 starken Nachtmonstern – wehr dich, dann werden sie gezähmt. Tag und Nacht wechseln sich ab, und deine Welt wird gespeichert.',
      en: 'A world made of blocks like Minecraft: meadows, forests, snowy mountains, lakes and beaches. Mine blocks, collect wood, stone and sand and build houses, towers or castles from them. Deep in the stone you find coal, iron, gold and diamonds. At the crafting table you make planks, glass, bricks and shiny blocks. In creative mode you have every block and can fly; in survival mode you build with what you mined. Monsters roam everywhere – 100 tredecillion different ones – that you can catch and collect in your monster book. At night evil monsters and one of 7 strong night monsters come – fight back and they are tamed. Day and night take turns, and your world is saved.'
    },
    tags: { de: ['3D', 'Bauen', 'Entdecken', 'Ton an'], en: ['3D', 'Building', 'Exploring', 'Sound on'] },
    fskReason: {
      de: 'Nachts kommen böse Fantasie-Monster, gegen die man sich mit Schlägen wehrt – wie in Minecraft. Kein Blut: Besiegte Monster werden gezähmt und gesammelt. Im Kreativ-Modus gibt es keinen Schaden.',
      en: 'At night evil fantasy monsters appear and you fight them off – like in Minecraft. No blood: beaten monsters are tamed and collected. Creative mode has no damage.'
    }
  }
];

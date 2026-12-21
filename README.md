# My Craft Games

Free 3D browser games by Matheus, in German and English. A static website on GitHub Pages: no server, and no outside requests unless a visitor opts in to Google Analytics. This repository holds the sources; GitHub Actions builds, tests and publishes the site.

**Live:** https://mycraftgames.com/

> **Working on this project (people or AI agents)?** Read [AGENTS.md](AGENTS.md) first – it lists which files to update together for every kind of change.

## Project layout

| Folder | What it is |
|---|---|
| `src/` | Game sources (one HTML file per game) |
| `site/` | Hand-written website: start page, legal pages, assets, covers, `CNAME` |
| `tools/` | `build.py` (builds everything into `dist/`), `seo.py` (SEO + AI files), `qr.py` |
| `tests/` | pytest + Playwright tests |
| `.github/workflows/pages.yml` | CI: build → test → deploy to GitHub Pages (deploy only from `main`) |
| `dist/` | Generated site (git-ignored) – exactly what is published |

```
pip install -r requirements-dev.txt && python3 -m playwright install chromium   # once
python3 tools/build.py                    # build the site into dist/
python3 -m pytest -q tests                # run all tests
cd dist && python3 -m http.server 8000    # play at http://localhost:8000
```

## Games

| Game | German | English | FSK |
|---|---|---|---|
| Brainrot-Raub / Brainrot Heist | [de](https://mycraftgames.com/games/brainrot-raub/de/) | [en](https://mycraftgames.com/games/brainrot-raub/en/) | 6 |
| Versteck-Alarm / Hide Alarm | [de](https://mycraftgames.com/games/versteck-alarm/de/) | [en](https://mycraftgames.com/games/versteck-alarm/en/) | 0 |
| Kürbisnacht / Pumpkin Night | [de](https://mycraftgames.com/games/kuerbisnacht/de/) | [en](https://mycraftgames.com/games/kuerbisnacht/en/) | 6 |
| Hühnerchaos / Chicken Chaos | [de](https://mycraftgames.com/games/huehnerchaos/de/) | [en](https://mycraftgames.com/games/huehnerchaos/en/) | 0 |
| Nachtburg / Night Fort | [de](https://mycraftgames.com/games/nachtburg/de/) | [en](https://mycraftgames.com/games/nachtburg/en/) | 6 |
| Sternen-Einhorn / Star Unicorn | [de](https://mycraftgames.com/games/sternen-einhorn/de/) | [en](https://mycraftgames.com/games/sternen-einhorn/en/) | 0 |
| Tsunami-Flucht / Tsunami Escape | [de](https://mycraftgames.com/games/tsunami-flucht/de/) | [en](https://mycraftgames.com/games/tsunami-flucht/en/) | 6 |
| Mein Bauernhof / My Farm | [de](https://mycraftgames.com/games/bauernhof/de/) | [en](https://mycraftgames.com/games/bauernhof/en/) | 0 |
| Pixel-Blaster / Pixel Blaster | [de](https://mycraftgames.com/games/pixel-blaster/de/) | [en](https://mycraftgames.com/games/pixel-blaster/en/) | 6 |
| Böse Katze / Bad Cat | [de](https://mycraftgames.com/games/boese-katze/de/) | [en](https://mycraftgames.com/games/boese-katze/en/) | 0 |
| Futter werfen / Throw Food for Animals | [de](https://mycraftgames.com/games/futter-werfen/de/) | [en](https://mycraftgames.com/games/futter-werfen/en/) | 0 |
| Vom Dorf zur Stadt / Village to City | [de](https://mycraftgames.com/games/dorf-zur-stadt/de/) | [en](https://mycraftgames.com/games/dorf-zur-stadt/en/) | 0 |
| Zauberlehrling / Wizard Apprentice | [de](https://mycraftgames.com/games/zauberlehrling/de/) | [en](https://mycraftgames.com/games/zauberlehrling/en/) | 0 |
| Gestrandet / Stranded | [de](https://mycraftgames.com/games/gestrandet/de/) | [en](https://mycraftgames.com/games/gestrandet/en/) | 0 |
| Squishy-Spaß / Squishy Fun | [de](https://mycraftgames.com/games/squishy/de/) | [en](https://mycraftgames.com/games/squishy/en/) | 0 |
| Klotzland / Blockland | [de](https://mycraftgames.com/games/klotzland/de/) | [en](https://mycraftgames.com/games/klotzland/en/) | 6 |

**Brainrot-Raub:** buy creatures (14 body shapes: blob, pill, box, drop, star, donut, mushroom, snowman, diamond, cat, UFO, cupcake, banana, pyramid; 28 hand-made, 1000 assembled with a fixed seed, plus 10^46 more generated on demand from a 46-digit code (older saves may still hold 16-digit codes, which keep working) – the code is hashed into name, rarity, price, colours, shape and hat, so the same code always gives the same brainrot and saves store just the code) off a conveyor belt, collect the money they earn, steal from three rival bases and defend yours with a laser shield.

**Versteck-Alarm:** hide-and-seek in a house with garden and garage. Hide with three AI kids from a seeker with a flashlight, or seek four kids yourself using only giggle sounds as hints.

**Kürbisnacht:** Halloween trick-or-treating in a spooky neighbourhood. Choose a costume, ring at lit doors for candy (or a trick), avoid the ghosts, and stay safe in the light of the street lamps until midnight.

**Hühnerchaos:** catch escaped chickens on a farm and stack them on your head. Bigger stacks score more but wobble more, and sharp turns, mud or an angry goose send them flying.

**Nachtburg:** gather wood and stone, build your house first (foundation, walls, roof), walk inside to furnish it (bed needs wool from sheep; table, fireplace, chest with full inventory, rug, and an arcade machine with two mini-games), gather food (berries, apples, eggs) to restore hearts, befriend Bello the dog with a bone and build him a dog house, hunt rabbits and boars for meat, sleep in the bed, add a second floor with a ladder, upgrade weapons with monster loot (slime, crystals), then build walls, torches and arrow towers around your house, then defend it at night against slimes, grumbles and wall-flying bats with a hammer, sword or bow. Bello the dog helps fight once you befriend him, and hens lay eggs that heal you. Monsters find the weakest path with a flow field and break through walls. Local co-op: press P for a second player (arrow keys + Enter). Three computer players (Lena, Tom, Ali) walk on their own with grid pathfinding: by day they gather wood, stone and food, at night they fight monsters (toggle with C). A travelling merchant sometimes visits by day with random trade offers. Campfires (fuelled with sticks or coal) cook meat and eggs into better food; felled trees drop saplings you can plant; big rocks need a pickaxe; a cave in the forest holds stone, coal, gold and crystals (refilled each day), used for gold armour (+2 hearts) and gold weapon level 4. An old castle (bottom right) has a separate hall with ghost and armour guards; once they are defeated the treasure chests open (refilled each day). The house can grow to three floors (second ladder on floor 2); floor 2 has a kitchen where Chef Karl cooks stew and all raw food for 1 wool, floor 3 has beds for the computer players (+1 heart, faster respawn, and they wake up in their own bed after being knocked down). A crystal blaster (magic ranged weapon, 6 crystals + 2 gold) and a backpack (5 gold + 2 wool: more loot per harvest, faster walking) are available. Top right: a broken shop (repair with 10 wood + 6 stone) and a restaurant; both swap 1 gold for 5 coins, the shop sells food and materials, the restaurant serves burger, pizza (all hearts for everyone), ice cream (speed boost) and stew to go. Press G ("Follow me") and the computer players follow you, also into the cave and the castle, where they fight the guards. Days get longer the more nights you survive (up to 3 minutes). The world is 64×48 tiles; the cave and the castle sit in far corners. The castle has three floors (stairs open once a floor's guards are defeated) with a boss knight and five treasure chests in the tower room. A fenced farm next to the house holds hens, ducks, sheep, pigs and cows: about a third of night monsters go for the farm animals, which run away when hurt and return next morning; animals still on the farm at dawn give eggs, milk and carrots. Cows can be milked and pigs dig up carrots. Farmer Ben walks around the farm, gives you a gift once per day and fights monsters that come near the farm with his pitchfork. Computer players sometimes shear sheep or hunt wild animals. Chef Karl gets a bed on floor 2 and cooks a stew every morning.

**Sternen-Einhorn:** a 2D canvas game (no three.js). Fly a unicorn through space with mouse, finger or arrow keys, catch stars and coins and dodge meteors (a hit only knocks two stars away). With enough stars the unicorn flies home and the rainbow grows one band; seven trips complete it. Coins buy dress-up items in the Unicorn Shop (8 tabs: body colours, manes, horns, wings, outfits including tutu and dresses, hats, shoes including roller blades, and stuffed-animal buddies that ride on the unicorn's back), with a try-on preview. Coins and items are saved in `sternen-einhorn-v1`.

**Tsunami-Flucht:** inspired by "Escape Tsunami for Brainrots". Run down a 13.9 km beach runway with 138 rarity zones (the last 100 are Super/Hyper/Turbo/Giga/Max tiers of 20 themes; only the stretch around the player is drawn) (common to ultimate; five zones beyond Infinity; the last zone only spawns a brainrot now and then), grab brainrots and carry them back to your base, where each one earns money per second (also while away, at half rate for up to 2 hours). Waves of five speeds roll in regularly after a siren, starting 400 m beyond the farthest runner; hide in the trenches every 36 m or get washed back to base and lose what you carry. Money buys speed and carrying capacity, with no upper limit. Brainrots in the base can be sold (press E twice next to the pedestal). Hideout holes between the trenches also protect you, and sometimes a second wave follows the first without a siren. The base has a shield: nobody can steal your brainrots. Two computer players (Lena and Tom) collect for their own bases. Saved in `tsunami-flucht-v1`.

**Mein Bauernhof:** farm game. Start with 30 coins and no animals; buy chickens, sheep, pigs, goats, cows and a unicorn at the animal trader, build and enlarge their pens, fill troughs with food (bought or grown in the wheat field) and water (from the well), collect what the animals make and sell it at the farm shop. Farm improvements: shop level (+25 % price each), bigger wheat field, bigger house (morning coin bonus), water pipe; plus bigger basket and bucket and a pony for speed. Day/night cycle. Saved in `bauernhof-v1`. Visitors walk in during the day, look at the pens and pay more when the animals are fed. Two fed adults in a pen with free room have babies that grow up in 90 s.

**Pixel-Blaster:** first-person pixel arena inspired by Pixel Gun 3D. Waves of slimes, bats, robots and (every 5th wave) a pixel golem come out of four portals; monsters break into cubes and drop coins, sometimes hearts. You start with 200 health, heal slowly after 4 s without being hit, and hearts give +50. Six weapons (pistol, shotgun, laser rifle, sniper blaster, confetti rocket launcher, rainbow minigun) and upgrades are bought in the shop between waves. Mouse look with pointer lock (drag fallback), touch controls on phones. Saved in `pixel-blaster-v1`.

**Böse Katze:** a 3D third-person game (three.js). The house has four rooms (living room, kitchen, bedroom, bathroom) with furniture to jump on (cat tree, sofa, shelves, coffee table, bookshelf, bed, dresser, wardrobe, counter, fridge, bathtub, sink, …); the cat swats or pushes cups, vases, plates, piggy banks and more onto the floor, where breakable things shatter; quick breaks build a combo. The owner enters through one of four doors (warning shown first), walks around with a yellow view patch on the floor and comes running when something breaks; being seen swatting or on a forbidden surface costs one of three hearts. Crouching under the tables or the bed, in the box or in the bathtub hides the cat. A cat flap leads out into a town (garden with fence, street with parked cars, shops with window sills and an awning, a park with trees, benches, a fountain and pigeons that fly away) with 8 hidden fish to find; the owner cannot see outside. Two modes: the task mode (each day has a goal and a 4-minute timer, the remaining time becomes a bonus) and Free play (no goal, no timer, no hearts, broken things come back after 30 s). On the title screen the player picks one of seven cats (Tiger, Midnight, Snowflake, Cloud, Patches, Siamese, Candyfloss; arrow keys or buttons, live 3D preview). Mouse drag turns the camera; joystick and buttons on touch devices. Best score and the chosen cat saved in `boese-katze-v1`.

**Futter werfen:** inspired by the Roblox idea "Throw Food for Animals". From a platform you aim with the mouse (a ring and arc show the landing spot) and throw food into a valley with five zones by distance. 13 animal kinds each eat only their favourite foods (8 foods); every bite gives coins, 5 bites make the animal kind full, grow a level and pay a bonus. The shop sells foods, throw range, a bigger food bag, faster refill and a double throw. Touch: drag to aim, release to throw. Saved in `futter-werfen-v1`.

**Vom Dorf zur Stadt:** a 3D builder (three.js). Pick a building in the palette and click a tile of the fenced area; drag pans, wheel/pinch zooms, Q/E rotates. A 4×4 castle comes first (it can't be torn down while anything else stands; the 1-tile house from older saves still counts as the start building); many buildings need another one first (e.g. well needs a hut, bakery a field, market a bakery, the grand town hall a school and a market, skyscraper a high-rise), shown with a lock on the card. 23 buildings in three stages: village (path, hut, lumberjack, field, well, quarry, watchtower, town hall – the town hall needs the watchtower and a well), town (town house, bakery, market, school, park, fire station, sawmill, grand town hall) and city (high-rise, skyscraper, factory, hospital, station, fountain, stadium). Resources are coins, wood and stone; houses give room, residents move in over time and pay taxes scaled by happiness (parks, wells, schools raise it, crowding and factories lower it). The town hall needs 25 residents and the grand town hall 120, each unlocking the next stage and a bigger area; 600 residents in the city make it a big city. The Look tool shows a building and can tear it down for half the cost. The 📐 button buys more building land (radius +1 per purchase, up to 8, price doubles from 80 coins). Saved in `dorf-zur-stadt-v1`.

**Gestrandet:** 3D island survival and city building (three.js), endless – no rescue. Hunger, thirst and warmth drop over time (warmth only at night, away from a fire or house); an empty bar makes you faint, lose half of your things and wake up at home next morning. Collect sticks, stones, palm leaves, berries, coconuts and fish, drink at the spring or a well, craft rope, stone axe, fishing rod, campfire and buildings. Houses have beds; each morning new settlers arrive for free beds (more with each level and every harbour), workplaces (lumberjack, quarry, fisher hut, berry field, bakery, rope maker, and in the cave a stone mine and a woodworks) have job slots and deliver per worker; settlers take free jobs automatically and the jobs screen (J) moves them; the job board on that screen has exactly 100,000,000 real job places (100 real professions × 500 island towns × 40 streets × 50 house numbers; each profession pays a fitting product, 1–5 per worker), and every job house holds 3 of them with 2 places each, sticks and stones respawn and the island grows by 6 m (from 110 m up to 100000000000000000000000 m = 10^23 m). Nature on the starting island has fixed places; new land is split into 10 m cells whose content is rolled from the seed, and only cells within ~95 m of the player exist (refreshed as you walk), so the size never costs speed; beyond 20 km the grass simply follows the player. Levels: camp → village (village square, 3 people) → town (market square, 12) → city (town hall, 30), each unlocking new buildings (tower block, park, lighthouse, castle in the city). A cave door in the mountain leads to a cave (a separate place far away in world space) with giant mushrooms (wood, needs the axe), crystal rocks (stones), a pond to drink from and no cold; only the stone mine and the woodworks can be built there. Days are 150 s. Saved in `gestrandet-v1`.

**Zauberlehrling:** a 2D canvas magic school. Eight spells, each with a one-stroke sign (circle, roof, line up, Z, W, S, U, five-point star) recognised by a small template matcher (resample to 40 points, centre, scale by the longer side, mean point distance against both drawing directions; no rotation, so a Z is not an N). A lesson shows the sign in gold with a moving dot, you trace it three times, then use it alone on four objects (candles, cauldrons, feathers, water bowls, plants, flower pots, chests, frogs). Two exams mix the spells against a 75-second clock (1–3 stars), the playroom respawns objects. Magic points raise the rank from newcomer to archmage and change the wand's colour. Saved in `zauberlehrling-v1`.

**Squishy-Spaß:** a 3D toy (three.js) with 40 squishies (cat, panda, strawberry, avocado, bun, peach, unicorn, cloud, bunny, bear, frog, penguin, doughnut, cupcake, ice cream, pig, chick, watermelon, heart, star, dog, fox, koala, hamster, owl, mouse, sheep, apple, tiger, lion, monkey, cow, elephant, octopus, whale, turtle, dino, cookie, orange, mushroom) and colours. You start with cat, panda and strawberry; every squish gives a star (super squish 3) and the shop trades stars for the others (10–40 stars). Each squishy is one deformable sphere mesh shaped per type with a painted face texture. Pressing dents the surface exactly where you press (deeper the longer you hold), the dent rises back slowly like slow-rise foam, the face squints while squished, a long press squeezes the whole squishy (super squish), several fingers work at once, and dragging next to it turns it. Squishing makes a layered wet squish sound (bandpass sweep, low wobble, bubble pops) and an airy hiss when it rises back. Squish counter, stars, owned squishies, chosen squishy and colour saved in `squishy-v1`. It can be added to a phone's home screen as an app (iPhone: Safari → Share → “Add to Home Screen”): app icon, `manifest-<lang>.webmanifest` and the Apple meta tags come from `APPS` in `tools/build.py`.

**Klotzland:** a 3D first-person block game like Minecraft (three.js). Endless world in 16×16×64 chunks streamed around the player and generated from a seed (value noise): plains, forest, desert (sand, sandstone, cactus), snow, mountains, lakes, caves, ores by depth (coal, iron, gold, diamond), trees; only edits are saved per chunk. One mesh per chunk with only visible faces, 36 block types painted into a 16×16 pixel atlas at start (doors are thin two-part panels with a window on top and a handle below, beds have a frame with legs, mattress, blanket, pillow, headboard and footboard, ladders and torches are small shapes). Pointer lock with mouse look (drag to look where pointer lock is not allowed); a short click (left or right) or tap builds/uses, holding mines; touch: left side walks, right side looks. A start inside leaves or blocks is cleared/moved up. Mining time depends on hardness and tool; ores need a good enough pickaxe. Crafting list (planks, sticks, crafting table, torches, sandstone, coloured wool, doors, beds, ladders; with a crafting table nearby: wood/stone/iron/diamond pickaxe, axe, shovel, sword, glass, stone bricks, bricks, gold/diamond/slime blocks and house kits). House kits (wooden hut 6×6, two-floor stone house 8×7, three-floor castle 10×10 with battlements) are generated 3D plans; they cost a quarter of their blocks and are put down with the door facing the player. Doors are two high, open when you walk into them and stay open, right click/tap toggles; beds skip the night and set the spawn; ladders climb. Villages: chunk (2,0) and about one in twenty chunks further out hold a village on flattened ground (two houses, a well, three lanterns, a market stall) with three villagers (6 professions, names) who each offer one trade. Day/night (8 min), torch lights, animals (pig, cow, sheep gives wool, chicken) can't be hurt; slimes hop at night (FSK 6) and pop into slimeballs. 10 hearts with regeneration, fall damage, apples heal, slime blocks bounce; falling over keeps everything. Creative mode: all blocks, instant mining, flying. Saved in `klotzland-v1`.



## How the site works

- **Age and consent:** on the first visit the start page asks for the player’s age and agreement to the Terms of Use and Privacy Policy (plus a parent’s confirmation under 16). Games rated above the player’s age are locked. Game pages check this with `site/assets/gate.js` and show a notice that links to the age question (no redirect, so search engines can read the pages).
- **FSK ratings:** every game has an FSK level (0/6/12/16/18). They are our own assessment, not an official FSK/USK review, and the site says so.
- **Languages:** the start page and legal pages switch between German and English. Every game exists in both languages (see [CONTRIBUTING.md](CONTRIBUTING.md) – this is the rule for all new games).
- **Privacy:** game data is stored in the browser’s localStorage only. No CDNs or web fonts; three.js r128 is served from `site/assets/vendor/`.
- **Analytics (opt-in only):** `site/assets/analytics.js` shows a consent notice at the bottom of the page (after the age question on the start page). Google Analytics 4 (`G-0QMCMFM2YN`) is loaded **only after “Accept”**; before that nothing goes to Google and no cookies are set. For under-16s the button reads “A parent agrees”. The choice lives in `mcg-analytics` and can be changed via “Cookie settings” in every footer. Events: page views, `play_game` (game page opened, with `game_slug`, `game_language`) and `select_game` (card clicked on the start page). Ads, Google signals and ad personalisation are off.

- **SEO & AI assistants:** `tools/seo.py` adds titles, descriptions, canonical and hreflang links, Open Graph images, JSON-LD (VideoGame, WebSite, ItemList, BreadcrumbList), static game cards on the start page, a visible “About this game” section on every game page, and pre-rendered texts for crawlers without JavaScript. It also writes `sitemap.xml`, `robots.txt` (all crawlers welcome, incl. AI assistants), `llms.txt` / `llms-full.txt` and `404.html` into `dist/`.

### Google Analytics settings to check (in the GA admin)

- **Data retention:** Admin → Data collection and modification → Data retention → set event data to **2 months** (the privacy policy promises at most 14).
- **Google signals:** Admin → Data collection → keep **off**.
- **Data sharing:** Admin → Account settings → turn off sharing with Google products and services, benchmarking and technical support.
- **Custom dimensions (optional, for nicer reports):** Admin → Custom definitions → create event-scoped dimensions `game_slug` and `game_language`. Then *Reports → Engagement → Events → play_game* shows which games are played.

## GitHub Pages (deployed by GitHub Actions)

1. Repository **Settings → Pages → Build and deployment → Source: GitHub Actions**.
2. Custom domain: `mycraftgames.com` (set in the same Pages settings; `site/CNAME` keeps it in the build).
3. Every push to `main` runs `.github/workflows/pages.yml`: build → tests → deploy. If the tests fail, nothing is
   published and the previous version stays online. Pull requests are built and tested but not published.

GitHub Pages for a **private** repository needs a paid GitHub plan (Pro, Team or Enterprise). On a free plan, make the repository public or keep it private and host elsewhere.

## Before going public

Fill in the placeholders marked `[ … ]` in `site/imprint.html` and `site/privacy.html` (name, address, email). The legal texts are a starting point, not legal advice.

## Run locally

Build first (`python3 tools/build.py`), then serve `dist/` with any static file server:

```
cd dist && python3 -m http.server 8000
```

then open http://localhost:8000/.

## Licences

© 2026 My Craft Games. All rights reserved: the games, artwork and code may be played and linked to, but not copied, changed or republished without permission (see `LICENSE.txt`). three.js © three.js authors, MIT licence (`site/assets/vendor/three.LICENSE.txt`).

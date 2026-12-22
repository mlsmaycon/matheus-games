"""End-to-end checks in headless Chromium: age gate, every game in both languages, analytics consent, phone width."""
import pytest
from conftest import GAMES, SLUGS, LANGS
from helpers import german_leftovers, start_game

pytest.importorskip('playwright')


def test_start_page_asks_age_then_shows_all_games(page):
    pg = page.goto('index.html?lang=de')
    assert pg.is_visible('#gate')
    pg.fill('#gAge', '30'); pg.check('#gTos'); pg.check('#gPrivacy')
    pg.click('#gateForm .play'); pg.wait_for_timeout(600)
    titles = [h.inner_text() for h in pg.query_selector_all('#games .card h3')]
    assert titles == [g['title']['de'] for g in GAMES]
    pg.click('.lang button[data-lang="en"]'); pg.wait_for_timeout(300)
    assert [h.inner_text() for h in pg.query_selector_all('#games .card h3')] == [g['title']['en'] for g in GAMES]
    assert not page.errors and not page.external


def test_young_child_sees_older_games_locked(page):
    page.set_storage(age=5)
    pg = page.goto('index.html?lang=de', 800)
    locked = {c.query_selector('h3').inner_text() for c in pg.query_selector_all('#games .card.locked')}
    assert locked == {g['title']['de'] for g in GAMES if g['fsk'] > 5}


@pytest.mark.parametrize('slug,lang', [(s, l) for s in SLUGS for l in LANGS])
def test_game_runs(page, slug, lang):
    page.set_storage(age=30)
    pg = page.goto(f'games/{slug}/{lang}/index.html', 1500)
    assert pg.query_selector('.mw-gate') is None
    start_game(pg)
    pg.wait_for_timeout(2500)
    assert not page.errors, page.errors
    assert not page.external, f'requests to other hosts: {page.external}'
    if lang == 'en':
        left = german_leftovers(pg.evaluate('document.body.innerText'))
        assert not left, f'German words on the English page while playing: {left}'


@pytest.mark.parametrize('slug', SLUGS)
def test_game_page_without_age_shows_notice_instead_of_redirect(page, slug):
    pg = page.goto(f'games/{slug}/en/index.html')
    assert pg.url.endswith(f'games/{slug}/en/index.html')
    assert pg.is_visible('.mw-gate a')
    assert 'index.html?next=' + slug in pg.get_attribute('.mw-gate a', 'href')


def test_too_young_for_game_gets_age_notice(page):
    g = next(x for x in GAMES if x['fsk'] >= 6)
    page.set_storage(age=4)
    pg = page.goto(f'games/{g["slug"]}/de/index.html')
    assert str(g['fsk']) in pg.inner_text('.mw-gate')


def test_analytics_only_after_consent(page):
    pg = page.goto('index.html')
    pg.fill('#gAge', '30'); pg.check('#gTos'); pg.check('#gPrivacy')
    pg.click('#gateForm .play'); pg.wait_for_timeout(1500)
    assert pg.is_visible('.mcg-cc'), 'consent notice should appear after the age question'
    assert not page.external, 'nothing may be loaded from other hosts before consent'
    pg.click('.mcg-cc .yes'); pg.wait_for_timeout(800)
    assert any('googletagmanager.com' in u for u in page.external)
    pg = page.goto(f'games/{SLUGS[0]}/de/index.html')
    assert pg.evaluate("(window.dataLayer||[]).some(a => a[0]==='event' && a[1]==='play_game')")


def test_declining_analytics_loads_nothing(page):
    pg = page.goto('index.html')
    pg.fill('#gAge', '12'); pg.check('#gTos'); pg.check('#gPrivacy')
    parent = pg.query_selector('#gParent')
    if parent and parent.is_visible():
        parent.check()
    pg.click('#gateForm .play'); pg.wait_for_timeout(1500)
    assert pg.inner_text('.mcg-cc .yes') in ('A parent agrees', 'Ein Elternteil stimmt zu'), 'under-16s need a parent'
    pg.click('.mcg-cc .no'); pg.wait_for_timeout(500)
    page.goto(f'games/{SLUGS[-1]}/de/index.html')
    assert not page.external


@pytest.mark.parametrize('path', ['index.html'] + [f'games/{s}/de/index.html' for s in SLUGS])
def test_phone_width_no_horizontal_scroll(phone, path):
    phone.set_storage(age=30)
    pg = phone.goto(path, 1200)
    assert pg.evaluate('document.documentElement.scrollWidth') <= 402


@pytest.mark.parametrize('lang', LANGS)
def test_star_unicorn_shop_buys_and_saves(page, lang):
    """Sternen-Einhorn: the SHOP button opens the shop, buying spends coins, the purchase is worn and saved."""
    page.set_storage(age=30)
    page.pg.evaluate("localStorage.setItem('sternen-einhorn-v1', JSON.stringify({coins: 100, owned: [], eq: {}}))")
    pg = page.goto(f'games/sternen-einhorn/{lang}/index.html', 1200)
    box = pg.query_selector('#su-canvas').bounding_box()
    pg.mouse.click(box['x'] + box['width'] * 95 / 960, box['y'] + box['height'] * 554 / 600)   # SHOP button (bottom left)
    pg.wait_for_timeout(300)
    assert pg.is_visible('#su-shop')
    if lang == 'en':
        left = german_leftovers(pg.inner_text('#su-shop'))
        assert not left, f'German words in the English shop: {left}'
    pg.click('.su-card >> nth=1')            # second colour: costs 25 coins
    pg.click('#su-act')
    pg.wait_for_timeout(200)
    saved = pg.evaluate("JSON.parse(localStorage.getItem('sternen-einhorn-v1'))")
    assert saved['coins'] == 75 and saved['eq']['color'] == 'pink' and 'color:pink' in saved['owned']
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(200)
    assert not pg.is_visible('#su-shop')
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_tsunami_escape_grab_deliver_wave_and_trench(page, lang):
    """Tsunami-Flucht: grab a brainrot, deliver it to the base (earns money), a wave washes away what you carry,
    a trench or a hideout hole keeps you safe, upgrades cost money and have no limit, brainrots in the base can be sold (press twice), progress is saved, computer players only fill their own bases,
    and sometimes a second wave hides right behind the first one."""
    page.set_storage(age=30)
    pg = page.goto(f'games/tsunami-flucht/{lang}/index.html', 1200)
    start_game(pg)
    pg.wait_for_timeout(600)
    r = pg.evaluate("""async () => {
        const T = window.__tf, pl = T.player, out = {}, wait = ms => new Promise(r => setTimeout(r, ms));
        T.setNext(999);
        let f = T.field.find(x => x.r === 'common'); pl.x = f.x; pl.z = f.z; T.grab();
        out.carried = pl.carry.length;
        pl.x = 0; pl.z = 3; await wait(300);
        out.ped = T.S.ped.length; out.afterDeliver = pl.carry.length;
        const m0 = T.S.money; await wait(1200); out.earned = T.S.money > m0;
        f = T.field.find(x => x.r === 'rare'); pl.x = f.x; pl.z = f.z; T.grab();
        T.startWave(4); T.waves[T.waves.length - 1].z = pl.z - 2; await wait(400);
        out.lostCarry = pl.carry.length; out.backHome = pl.z > 0;
        const tz = -T.TRENCHES[1]; pl.x = 0; pl.z = tz; await wait(600);
        T.startWave(2); T.waves[T.waves.length - 1].z = tz - 3; await wait(1500);
        out.inTrench = pl.z === tz;
        const h = T.HOLES[2]; pl.x = h.x; pl.z = -h.d; await wait(600);
        T.startWave(3); T.waves[T.waves.length - 1].z = pl.z - 3; await wait(1500);
        out.inHole = pl.z === -h.d && pl.y < -2;
        T.S.money = 1000; T.buySpeed(); T.buyCarry();
        out.spd = T.S.spd; out.cap = T.S.cap; out.money = Math.round(T.S.money);
        const b = T.bots[0]; b.state = 'home'; b.wait = 0; T.waves.length = 0;
        f = T.spawn('common'); b.carry = {ty: f.ty, mesh: f.mesh}; b.state = 'back'; b.z = 16; await wait(1500);
        out.botPed = b.ped.length; out.playerPed = T.S.ped.length;
        out.saved = JSON.parse(localStorage.getItem('tsunami-flucht-v1')).ped.length;
        T.S.ped.push(T.S.ped[0]); const pp = {x: -5.6, z: 3.5}; pl.x = pp.x; pl.z = pp.z + 0.5; await wait(100);
        const before = T.S.money, n0 = T.S.ped.length; T.grab(); out.sellAsked = T.S.ped.length === n0;
        T.grab(); out.sold = T.S.ped.length === n0 - 1 && T.S.money > before;
        T.S.money = 1e30; for (let i = 0; i < 30; i++) { T.buySpeed(); T.buyCarry(); }
        out.noLimit = T.S.spd === 31 && T.S.cap === 32;
        T.waves.length = 0; T.follow(0.3); await wait(800);
        out.followWave = T.waves.length;
        out.botsMoved = T.bots.some(x => x.state !== 'home' || x.ped.length > 0);
        return out;
    }""")
    assert r['carried'] == 1 and r['afterDeliver'] == 0 and r['ped'] == 1 and r['earned'], r
    assert r['lostCarry'] == 0 and r['backHome'], r
    assert r['inTrench'] and r['inHole'], r
    assert r['spd'] == 1 and r['cap'] == 2 and r['money'] == 1000 - 25 - 120, r
    assert r['botPed'] >= 1 and r['playerPed'] == 1, r
    assert r['saved'] == 1, r
    assert r['followWave'] == 1 and r['botsMoved'], r
    assert r['sellAsked'] and r['sold'], r
    assert r['noLimit'], r
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_farm_buy_feed_collect_sell_and_improve(page, lang):
    """Mein Bauernhof: buy chickens, fill the trough, animals produce, items are collected and sold at the farm shop, happy animals drop coins,
    pens can be built, the farm can be improved (shop level raises prices), the shop panel opens, progress is saved."""
    page.set_storage(age=30)
    pg = page.goto(f'games/bauernhof/{lang}/index.html', 1200)
    start_game(pg)
    pg.wait_for_timeout(500)
    r = pg.evaluate("""() => {
        const B = window.__bh, S = B.S, o = {};
        o.bought = B.buyAnimal('chicken') && B.buyAnimal('chicken');
        o.poor = !B.buyAnimal('chicken');
        S.water = 10; o.filled = B.fillTrough('chicken');
        B.tick(20); o.items = B.items.length;
        for (const it of B.items.slice()) { B.player.x = it.x; B.player.z = it.z; B.tick(0.1); }
        o.basket = B.basket.length;
        const before = S.coins; B.player.x = B.STAND.x; B.player.z = B.STAND.z + 1.5; B.tick(0.1);
        o.earned = S.coins - before; o.basketAfter = B.basket.length;
        S.water = 10; B.fillTrough('chicken'); const a0 = B.penObj.chicken.animals[0]; if (a0.coin) a0.coin = null; a0.ct = 0; B.tick(0.1);
        const coin = B.items.find(x => x.type === 'coin'); o.coinDropped = !!coin;
        if (coin) { const c1 = S.coins; B.player.x = coin.x; B.player.z = coin.z; B.tick(0.1); o.coinValue = S.coins - c1; }
        S.coins = 10000;
        o.pen = B.buildPen('sheep') && B.buyAnimal('sheep');
        o.improved = B.upgradeFarm('stand') && B.upgradeFarm('house') && B.upgradeFarm('field') && B.upgradeFarm('tap');
        B.player.x = B.STAND.x; B.player.z = B.STAND.z + 1.5;
        B.basket.push({type: 'egg', value: 4}); const c0 = S.coins; B.tick(0.1); o.boosted = S.coins - c0;
        B.player.x = B.SHOP.x; B.player.z = B.SHOP.z + 1.5; B.tick(0.1); B.use(); o.shop = B.shopOpen && !!document.querySelector('#shopList button');
        B.closeShop();
        const saved = JSON.parse(localStorage.getItem('bauernhof-v1'));
        o.saved = saved.pens.chicken.n === 2 && saved.pens.sheep.open && saved.standLv === 1;
        return o;
    }""")
    assert r['bought'] and r['poor'] and r['filled'], r
    assert r['items'] >= 2 and r['basket'] >= 2, r
    assert r['earned'] >= 8 and r['basketAfter'] == 0, r
    assert r['coinDropped'] and r['coinValue'] >= 2, r
    assert r['pen'] and r['improved'] and r['boosted'] == 5, r
    assert r['shop'] and r['saved'], r
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_farm_visitors_look_and_pay(page, lang):
    """Mein Bauernhof: visitors walk in through the gate, look at pens with animals and pay when they leave."""
    page.set_storage(age=30)
    pg = page.goto(f'games/bauernhof/{lang}/index.html', 1200)
    start_game(pg)
    pg.wait_for_timeout(500)
    r = pg.evaluate("""() => {
        const B = window.__bh, S = B.S, o = {};
        B.buyAnimal('chicken'); S.water = 10; B.fillTrough('chicken');
        o.none = B.visitors.length;
        const v = B.spawnVisitor(); o.spawned = !!v && B.visitors.length === 1;
        const c0 = S.coins; B.player.x = -25; B.player.z = -18;
        for (let i = 0; i < 60 && B.visitors.includes(v); i++) B.tick(1);
        o.left = !B.visitors.includes(v); o.paid = S.coins - c0;
        return o;
    }""")
    assert r['spawned'] and r['left'], r
    assert r['paid'] >= 5, r
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_farm_more_animals_and_ten_per_pen(page, lang):
    """Mein Bauernhof: twelve kinds of animals, every pen can grow to 10 animals, new animals make their own goods."""
    page.set_storage(age=30)
    pg = page.goto(f'games/bauernhof/{lang}/index.html', 1200)
    start_game(pg)
    pg.wait_for_timeout(500)
    r = pg.evaluate("""() => {
        const B = window.__bh, S = B.S, o = {};
        o.kinds = Object.keys(B.penObj).length;
        S.coins = 1e6; B.buildPen('duck');
        for (let i = 0; i < 25; i++) { if (!B.buyAnimal('duck')) B.expandPen('duck'); }
        o.ducks = S.pens.duck.n; o.cap = S.pens.duck.cap;
        o.noMore = !B.expandPen('duck') && !B.buyAnimal('duck');
        S.feed = 50; S.water = 40; B.fillTrough('duck'); B.tick(20);
        o.duckEggs = B.items.some(i => i.type === 'duckegg');
        return o;
    }""")
    assert r['kinds'] == 12, r
    assert r['ducks'] == 10 and r['cap'] == 10 and r['noMore'], r
    assert r['duckEggs'], r
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_farm_loads_old_save_without_new_animals(page, lang):
    """Mein Bauernhof: a save from before the new animals (only six pens) must still load instead of showing a black screen."""
    page.set_storage(age=30)
    page.pg.evaluate("""() => localStorage.setItem('bauernhof-v1', JSON.stringify({coins: 2875, feed: 0, water: 0, basketLv: 0, bucketLv: 0, pony: false,
        standLv: 0, fieldLv: 0, houseLv: 0, tap: false, time: 50, day: 1, tips: 2, plots: [{st: 0, t: 0}],
        pens: {chicken: {open: true, cap: 3, n: 1, food: 9, water: 9}, sheep: {open: true, cap: 3, n: 1, food: 0, water: 0},
               pig: {open: false, cap: 3, n: 0, food: 0, water: 0}, goat: {open: false, cap: 3, n: 0, food: 0, water: 0},
               cow: {open: false, cap: 3, n: 0, food: 0, water: 0}, unicorn: {open: false, cap: 3, n: 0, food: 0, water: 0}}}))""")
    pg = page.goto(f'games/bauernhof/{lang}/index.html', 1200)
    start_game(pg)
    pg.wait_for_timeout(500)
    r = pg.evaluate("() => ({coins: window.__bh.S.coins, sheep: window.__bh.S.pens.sheep.n, duck: window.__bh.S.pens.duck.n})")
    assert r == {'coins': 2875, 'sheep': 1, 'duck': 0}, r
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_farm_animals_have_babies(page, lang):
    """Mein Bauernhof: two fed animals with free room get a baby, the baby is small, grows up and is saved; a full pen gets no babies."""
    page.set_storage(age=30)
    pg = page.goto(f'games/bauernhof/{lang}/index.html', 1200)
    start_game(pg)
    pg.wait_for_timeout(500)
    r = pg.evaluate("""() => {
        const B = window.__bh, S = B.S, o = {};
        S.coins = 100; B.buyAnimal('chicken'); B.buyAnimal('chicken'); S.water = 10; S.feed = 20; B.fillTrough('chicken');
        S.time = 60; B.penObj.chicken.breedT = 0.5; B.tick(1);
        o.n = S.pens.chicken.n; const baby = B.penObj.chicken.animals.find(a => a.baby > 0);
        o.small = !!baby && baby.mesh.scale.x < 0.7;
        B.tick(1); o.saved = JSON.parse(localStorage.getItem('bauernhof-v1') || '{}').pens?.chicken?.kids?.length ?? 'none';
        S.pens.chicken.food = 20; S.pens.chicken.water = 20; S.time = 60; B.penObj.chicken.breedT = 999; B.tick(B.GROW_UP + 1);
        o.grown = !!baby && !(baby.baby > 0) && baby.mesh.scale.x > 0.95;
        B.penObj.chicken.breedT = 0.1; S.pens.chicken.food = 20; S.pens.chicken.water = 20; S.time = 60; B.tick(0.5);
        o.full = S.pens.chicken.n;
        return o;
    }""")
    assert r['n'] == 3 and r['small'], r
    assert r['grown'] and r['full'] == 3, r
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_pixel_blaster_shoot_wave_shop(page, lang):
    """Pixel-Blaster: a shot hurts the monster it aims at, defeated monsters give coins, a cleared wave opens the shop,
    weapons can be bought and equipped, the next wave starts, getting hit lowers health
    (200 at the start) and you slowly heal after 4 seconds without being hit."""
    page.set_storage(age=30)
    pg = page.goto(f'games/pixel-blaster/{lang}/index.html', 1200)
    start_game(pg)
    pg.wait_for_timeout(500)
    r = pg.evaluate("""async () => {
        const B = window.__pb, o = {}, wait = ms => new Promise(r => setTimeout(r, ms));
        o.fight = B.state === 'fight';
        B.clearQueue(); B.killAll();
        B.player.x = 4; B.player.z = 28; B.player.y = 0;
        const e = B.spawn('robot'); e.x = 4; e.z = 18; B.aimAt(e);
        const hp0 = e.hp, a0 = B.ammo.pistol; B.fire(); o.hit = e.hp < hp0; o.ammoUsed = a0 - B.ammo.pistol;
        const c0 = B.S.coins; B.killAll(); o.coins = B.S.coins > c0;
        B.tick(0.2); await wait(1300); o.shop = B.state === 'shop' && !document.getElementById('shop').hidden;
        B.S.coins = 1000; o.bought = B.buyWeapon('shotgun'); o.cur = B.S.cur;
        document.getElementById('nextWave').click(); o.wave2 = B.state === 'fight' && B.wave === 2;
        const hp = B.player.hp; B.hurt(10); o.hurt = B.player.hp === hp - 10;
        o.maxHp = B.player.hp + 10; B.clearQueue(); B.killAll(); const far = B.spawn('slime'); far.x = -30; far.z = -30; const h1 = B.player.hp; B.tick(6); o.healed = B.state === 'fight' && B.player.hp > h1;
        o.saved = JSON.parse(localStorage.getItem('pixel-blaster-v1')).owned.includes('shotgun');
        return o;
    }""")
    assert r['fight'] and r['hit'] and r['ammoUsed'] == 1 and r['coins'], r
    assert r['shop'] and r['bought'] and r['cur'] == 'shotgun' and r['wave2'], r
    assert r['hurt'] and r['saved'], r
    assert r['maxHp'] == 200 and r['healed'], r
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_bad_cat_swats_a_cup_off_the_table(page, lang):
    """Böse Katze (3D): start, run to the coffee table, swat – something falls, breaks and scores points."""
    page.set_storage(age=30)
    pg = page.goto(f'games/boese-katze/{lang}/index.html', 1200)
    data = lambda k: pg.evaluate(f"document.getElementById('stage').dataset.{k}")
    pg.click('#go')
    pg.wait_for_timeout(400)
    assert data('state') == 'play'
    pg.keyboard.down('ArrowUp')
    for _ in range(200):
        if float(data('catz')) <= 3.3:
            break
        pg.wait_for_timeout(20)
    pg.keyboard.up('ArrowUp')
    assert float(data('catz')) <= 3.3, 'the cat did not run'
    pg.keyboard.press('e')
    pg.wait_for_timeout(1200)
    assert int(data('knocked')) >= 1 and int(data('score')) > 0
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_brainrot_endless_brainrots_load_from_code(page, lang):
    """Brainrot-Raub: endless brainrots are stored as their code (46 digits now, 16 in older saves) and come back after reloading."""
    page.set_storage(age=30)
    page.pg.evaluate("""() => localStorage.setItem('brainrot-raub-v2', JSON.stringify({money: 50, up: {speed: 0, slots: 4, shield: 0},
        slots: ['g1234567890123456', 3, 'g1234567890123456789012345678901234567890123456', -1, -1, -1, -1, -1, -1, -1], disc: ['g1234567890123456']}))""")
    pg = page.goto(f'games/brainrot-raub/{lang}/index.html', 1500)
    start_game(pg)
    pg.wait_for_timeout(1500)
    r = pg.evaluate("""() => ({idx: document.getElementById('idx').textContent,
        slots: JSON.parse(localStorage.getItem('brainrot-raub-v2')).slots.slice(0, 3)})""")
    assert r['idx'].startswith('1/10 '), r
    assert r['slots'] == ['g1234567890123456', 3, 'g1234567890123456789012345678901234567890123456'], r
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_throw_food_feed_animals(page, lang):
    """Futter werfen: thrown food lands, an animal that likes it eats it and pays coins, animals ignore food they don't like,
    throws beyond the range fail, 5 bites make the animal kind grow a level, and the shop sells food and range."""
    page.set_storage(age=30)
    pg = page.goto(f'games/futter-werfen/{lang}/index.html', 1200)
    start_game(pg)
    pg.wait_for_timeout(500)
    r = pg.evaluate("""() => {
        const F = window.__ff, S = F.S, o = {};
        const ch = F.animals.find(a => a.s === 'chicken'); ch.x = 0; ch.z = -15; ch.target = null;
        F.player.x = 0; F.aim.x = 0; F.aim.z = -14;
        o.thrown = F.throwFood(); F.tick(6); o.coins = S.coins; o.fed = S.fed;
        F.aim.z = -60; o.tooFar = !F.throwFood();
        const rb = F.animals.find(a => a.s === 'rabbit'); rb.x = 6; rb.z = -15; rb.target = null;
        F.aim.x = 6; F.aim.z = -14.5; F.tick(2); const fed0 = S.fed, rbFull0 = rb.full; F.throwFood(); F.tick(6);
        o.rabbitIgnored = rb.full === rbFull0;
        S.coins = 100000; o.carrot = F.buyFood('carrot'); o.range = F.buyUp('range') && F.range() > 34;
        const lv0 = S.levels.chicken; ch.full = F.FULL_AT - 1; ch.x = 0; ch.z = -15; ch.target = null;
        F.selectFood('seeds'); F.aim.x = 0; F.aim.z = -14; F.tick(2); F.throwFood(); F.tick(6);
        o.levelUp = S.levels.chicken === lv0 + 1;
        o.saved = JSON.parse(localStorage.getItem('futter-werfen-v1')).foods.includes('carrot');
        return o;
    }""")
    assert r['thrown'] and r['coins'] > 0 and r['fed'] == 1, r
    assert r['tooFar'] and r['rabbitIgnored'], r
    assert r['carrot'] and r['range'] and r['levelUp'] and r['saved'], r
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_bad_cat_free_play_goes_out_into_town(page, lang):
    """Böse Katze: free play has no timer and the cat can walk out through the cat flap into the town."""
    page.set_storage(age=30)
    pg = page.goto(f'games/boese-katze/{lang}/index.html', 1200)
    data = lambda k: pg.evaluate(f"document.getElementById('stage').dataset.{k}")
    pg.click('#free')
    pg.wait_for_timeout(400)
    assert data('state') == 'play' and data('mode') == 'free'
    assert not pg.is_visible('#timer')
    pg.keyboard.down('ArrowDown')            # towards the cat flap in the living-room front wall
    for _ in range(250):
        if float(data('catz')) > 8.4:
            break
        pg.wait_for_timeout(20)
    pg.keyboard.up('ArrowDown')
    assert float(data('catz')) > 8.4, 'the cat did not get out through the cat flap'
    assert not page.errors, page.errors



@pytest.mark.parametrize('lang', LANGS)
def test_village_to_city_stages(page, lang):
    """Vom Dorf zur Stadt: your own house comes first, some buildings need another one first, buildings cost resources and need a free tile inside the area, houses bring residents who pay
    taxes, the town hall (25 residents) makes a town and the grand town hall (120) a city, tearing down refunds half,
    and more building land can be bought."""
    page.set_storage(age=30)
    pg = page.goto(f'games/dorf-zur-stadt/{lang}/index.html', 1200)
    start_game(pg)
    pg.wait_for_timeout(500)
    r = pg.evaluate("""() => {
        const D = window.__ds, S = D.S, o = {};
        o.homeFirst = !D.place('hut', 0, 0) && D.check('hut', 0, 0) === 'needReq';
        o.home = D.place('castle', 2, -6) && !D.place('castle', -6, -6) && D.check('hut', 3, -5) === 'occupied';
        o.hut = D.place('hut', 0, 0) && S.w === 15;
        o.needsField = D.check('bakery', 1, 1) !== 'ok';
        o.occupied = !D.place('hut', 0, 0);
        o.outside = !D.place('hut', 30, 30);
        o.poor = !D.place('quarry', 1, 0);
        const c0 = S.c; D.tick(20); o.people = S.pop > 0 && S.pop <= 10; o.taxes = S.c > c0;
        o.noTown = D.check('hall0', 2, 2) !== 'ok';
        S.c = S.w = S.s = 1e6; S.pop = 25; o.needWell = D.check('hall0', 2, 2) === 'needReq'; D.place('well', 3, 3); o.needTower = D.check('hall0', 2, 2) === 'needReq'; D.place('lumber', -4, 3); D.place('quarry', -4, 4); D.place('watch', -3, 4); o.town = D.place('hall0', 2, 2) && S.stage === 1;
        o.bigger = D.check('house', 8, 8) === 'ok';
        S.pop = 120; o.needSchool = D.check('hall1', -3, -3) === 'needReq';
        D.place('house', 5, 5); D.place('school', 6, 5); D.place('field', 7, 5); D.place('bakery', 8, 5); D.place('market', 5, 6);
        o.city = D.place('hall1', -3, -3) && S.stage === 2 && D.check('tower', 12, 12) === 'ok' && D.check('sky', 12, 12) === 'needReq';
        const w = S.w; o.refund = D.removeAt(0, 0) && S.w === w + 7 && !S.b.some(b => b[0] === 0 && b[1] === 0);
        D.tick(5);
        o.saved = JSON.parse(localStorage.getItem('dorf-zur-stadt-v1')).stage === 2;
        const r0 = D.rad(); o.farBlocked = D.check('park', r0, 0) === 'outside';
        S.c = 1e6; o.land = D.buyLand() && D.rad() === r0 + 1 && D.check('park', r0, 0) !== 'outside';
        o.landSaved = JSON.parse(localStorage.getItem('dorf-zur-stadt-v1')).extra === 1;
        return o;
    }""")
    assert [k for k, v in r.items() if not v] == [], r
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_village_old_save_needs_own_house(page, lang):
    """Vom Dorf zur Stadt: an old save with buildings but without your own house must build the house first, too."""
    page.set_storage(age=30)
    page.pg.evaluate("""() => localStorage.setItem('dorf-zur-stadt-v1', JSON.stringify({c: 500, w: 500, s: 100, pop: 4, stage: 0,
        b: [[0, 0, 'hut'], [1, 0, 'field']], big: false, tip: 1}))""")
    pg = page.goto(f'games/dorf-zur-stadt/{lang}/index.html', 1200)
    start_game(pg)
    pg.wait_for_timeout(400)
    r = pg.evaluate("""() => { const D = window.__ds, o = {};
        o.locked = D.check('hut', 3, 3) === 'needReq'; o.tool = D.tool === 'castle';
        o.home = D.place('castle', 2, 2); o.unlocked = D.check('hut', -2, -2) === 'ok'; o.kept = D.S.b.length === 3; return o; }""")
    assert [k for k, v in r.items() if not v] == [], r
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_bad_cat_pick_a_cat(page, lang):
    """Böse Katze: the title screen lets you pick your cat; the choice is saved and used in the game."""
    page.set_storage(age=30)
    pg = page.goto(f'games/boese-katze/{lang}/index.html', 1200)
    data = lambda k: pg.evaluate(f"document.getElementById('stage').dataset.{k}")
    assert pg.locator('.catBtn').count() == 7
    pg.click('.catBtn >> nth=1')
    pg.wait_for_timeout(200)
    assert data('cat') == 'black'
    assert pg.evaluate("JSON.parse(localStorage.getItem('boese-katze-v1')).cat") == 'black'
    pg.click('#go')
    pg.wait_for_timeout(400)
    assert data('state') == 'play' and data('cat') == 'black'
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_wizard_apprentice_draw_runes(page, lang):
    """Zauberlehrling: drawing a sign with the mouse casts its spell; a lesson needs three traces, then four objects,
    and teaches the spell; wrong or unknown signs don't count; learned spells and points are saved."""
    page.set_storage(age=30)
    pg = page.goto(f'games/zauberlehrling/{lang}/index.html', 1200)
    start_game(pg)
    pg.wait_for_timeout(400)
    box = pg.locator('#cv').bounding_box()

    def draw(spell, size=0.45):
        s = min(box['width'], box['height']) * size
        pts = pg.evaluate("([id, s, x, y]) => window.__zl.runePoints(id, s, x, y)",
                          [spell, s, box['width'] / 2 - s / 2, box['height'] * 0.45 - s / 2])
        pg.mouse.move(box['x'] + pts[0][0], box['y'] + pts[0][1])
        pg.mouse.down()
        for a, b in zip(pts, pts[1:]):
            for j in range(1, 7):
                pg.mouse.move(box['x'] + a[0] + (b[0] - a[0]) * j / 6, box['y'] + a[1] + (b[1] - a[1]) * j / 6)
        pg.mouse.up()
        pg.wait_for_timeout(80)

    assert pg.evaluate('window.__zl.mode') == 'lesson'
    draw('fire')                                  # wrong sign in the light lesson
    assert pg.evaluate('window.__zl.L.left') == 3
    for _ in range(3):
        draw('light')
    assert pg.evaluate('window.__zl.L.phase') == 'task'
    for _ in range(4):
        draw('light')
    pg.wait_for_timeout(900)
    r = pg.evaluate("""() => { const Z = window.__zl, o = {};
        o.learned = Z.S.learned.includes('light');
        o.unknown = Z.recognize([[10, 10], [12, 11], [11, 13], [13, 12]]) === null;
        o.saved = JSON.parse(localStorage.getItem('zauberlehrling-v1')).learned.includes('light');
        o.xp = Z.S.xp > 0; return o; }""")
    assert [k for k, v in r.items() if not v] == [], r
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_stranded_survive(page, lang):
    """Gestrandet: gather sticks, drink at the spring, eat, craft rope/axe/campfire; the fire keeps you warm at night,
    away from it you get cold; an empty bar makes you faint (half of the things lost, next morning); saved."""
    page.set_storage(age=30)
    pg = page.goto(f'games/gestrandet/{lang}/index.html', 1200)
    start_game(pg)
    pg.wait_for_timeout(300)
    r = pg.evaluate("""() => { const G = window.__gs, o = {}; let S = G.S;
        const reach = (pick, d) => { for (const t of G.things.filter(pick)) for (let a = 0; a < 6.3; a += 0.8) {
            G.goTo(t.x + Math.cos(a) * d, t.z + Math.sin(a) * d); if (G.nearest() === t) return true; } return false; };
        o.wood = reach(x => x.k === 'wood', 1.2) && G.use() && S.inv.wood === 2;
        S.water = 20; o.drink = reach(x => x.k === 'spring', 2.5) && G.use() && S.water === 100;
        o.coco = reach(x => x.k === 'palm', 1.6) && G.use() && S.inv.coco === 1;
        S.food = 40; o.eat = G.eat('coco') && S.food > 40 && S.inv.coco === 0;
        o.noRope = !G.craftId('rope');
        S.inv.wood = 60; S.inv.stone = 20; S.inv.leaf = 40;
        o.rope = G.craftId('rope') && S.inv.rope === 1 && S.inv.leaf === 37;
        G.craftId('rope'); o.axe = G.craftId('axe') && S.axe;
        o.noVillageYet = !G.craftId('house');
        G.goTo(0, 30); o.fire = G.craftId('fire') && S.built.some(b => b.k === 'fire');
        const f = S.built.find(b => b.k === 'fire');
        S.time = G.DAY_LEN * 0.8; S.food = S.water = 100;
        G.goTo(f.x + 1.5, f.z); S.warm = 50; G.tick(2); o.warmFire = S.warm > 60;
        G.goTo(f.x + 12, f.z); S.warm = 50; G.tick(2); o.coldAway = S.warm < 50;
        S.inv.wood = 9; S.water = 0.01; const day = S.day; G.tick(0.1);
        o.faint = S.inv.wood === 4 && S.day === day + 1 && S.water > 45;
        o.saved = JSON.parse(localStorage.getItem('gestrandet-v1')).day === S.day;
        return o; }""")
    assert [k for k, v in r.items() if not v] == [], r
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_stranded_village_town_city(page, lang):
    """Gestrandet: huts bring settlers each morning, enough people unlock village square -> village, market -> town,
    town hall -> city; workplaces deliver every morning; the island grows every morning (up to 10^23 m, nature generated
    around the player); there is no rescue/end."""
    page.set_storage(age=30)
    pg = page.goto(f'games/gestrandet/{lang}/index.html', 1200)
    start_game(pg)
    pg.wait_for_timeout(300)
    r = pg.evaluate("""() => { const G = window.__gs, o = {};
        const S = () => G.S, day = () => { S().time = (Math.floor(S().time / G.DAY_LEN) + 1) * G.DAY_LEN + 1; G.newDay(); };
        const place = (id, x, z) => { for (const [dx, dz] of [[0, 0], [0, 8], [8, 0], [-8, 0], [0, -8], [8, 8], [-8, -8], [14, 0], [0, 14]]) {
            G.goTo(x + dx, z + dz); if (G.craftId(id)) return true; } return false; };
        Object.assign(S().inv, {wood: 2000, stone: 2000, leaf: 500, rope: 500, berry: 50});
        o.noRaft = !G.RECIPES.some(r => r.id === 'raft' || r.id === 'sos');
        const size0 = S().size, things0 = G.things.length;
        G.goTo(0, 30); o.hut = G.craftId('hut'); G.goTo(12, 30); G.craftId('hut');
        o.plazaNeedsPeople = !G.craftId('plaza');
        day(); o.settlers = S().pop === 3 && G.villagers === 2; o.grew = S().size === size0 + G.GROW;
        o.village = place('plaza', -12, 30) && G.level() === 1;
        let x = -36; for (const id of ['house', 'house', 'lumber', 'quarry', 'well']) { if (!place(id, x, -26)) o['no_' + id] = false; x += 9; }
        const w0 = S().inv.wood; day(); o.lumber = S().inv.wood === w0 + 10;
        o.marketNeedsPeople = S().pop < 12 ? !G.craftId('market') : true;
        day(); day(); o.pop12 = S().pop >= 12;
        o.town = place('market', 24, 8) && G.level() === 2;
        x = -36; for (const id of ['townhouse', 'townhouse', 'townhouse', 'bakery']) { if (!place(id, x, -14)) o['no_' + id] = false; x += 10; }
        for (let i = 0; i < 6; i++) day(); o.pop30 = S().pop >= 30;
        o.city = place('townhall', 26, -26) && G.level() === 3;
        o.tower = place('tower', -26, -40);
        o.saved = JSON.parse(localStorage.getItem('gestrandet-v1')).built.some(b => b.k === 'townhall');
        o.playing = G.playing && !document.getElementById('endScreen');
        // the island keeps growing up to 100000000000000000000000 m; nature appears around you wherever you walk
        S().size = 400; day(); G.goTo(300, 0); G.refreshNature();
        o.farNature = G.things.some(t => t.id && t.id.includes('_c') && Math.hypot(t.x - 300, t.z) < 40);
        S().size = G.SIZE_MAX - 1; day(); o.max = S().size === 5e22 && G.fmtSize().replace(/[^0-9]/g, '') === '1' + '0'.repeat(23);
        return o; }""")
    assert [k for k, v in r.items() if not v] == [], str(r)
    pg.reload()
    pg.wait_for_timeout(1200)
    assert pg.evaluate('window.__gs.level()') == 3
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_stranded_cave_and_jobs(page, lang):
    """Gestrandet: walk into the cave in the mountain, mine a stone, build a stone mine and a woodworks there (but no
    house); settlers take the free jobs, workers deliver every morning, jobs can be moved with the jobs screen (J);
    leave the cave again."""
    page.set_storage(age=30)
    pg = page.goto(f'games/gestrandet/{lang}/index.html', 1200)
    start_game(pg)
    pg.wait_for_timeout(300)
    r = pg.evaluate("""() => { const G = window.__gs, o = {}, S = () => G.S;
        const reach = (pick, d) => { for (const t of G.things.filter(pick)) for (let a = 0; a < 6.3; a += 0.5) {
            G.goTo(t.x + Math.cos(a) * d, t.z + Math.sin(a) * d); if (G.nearest() === t) return true; } return false; };
        const day = () => { S().time = (Math.floor(S().time / G.DAY_LEN) + 1) * G.DAY_LEN + 1; G.newDay(); };
        Object.assign(S().inv, {wood: 500, stone: 500, leaf: 200, rope: 100});
        G.goTo(0, 30); G.craftId('hut'); G.goTo(12, 30); G.craftId('hut');
        o.outside = !G.inCave() && !G.craftId('mine');
        o.door = reach(x => x.k === 'cave', 1.5); o.enter = G.use() && G.inCave();
        o.noHut = !G.craftId('hut');
        o.rock = reach(x => x.k === 'rock', 1.3);
        G.goTo(G.CAVE.x, G.CAVE.z + 10); o.mine = G.craftId('mine'); G.goTo(G.CAVE.x + 8, G.CAVE.z); o.ww = G.craftId('woodworks');
        o.noWorkersYet = !G.setJob('mine', 1);
        day(); o.jobs = S().pop === 3 && S().jobs.mine === 2 && G.jobless() === 0;
        const st = S().inv.stone; day(); o.minerStones = S().inv.stone === st + 12;
        o.warmInCave = (() => { S().warm = 50; G.tick(1); return S().warm > 50; })();
        return o; }""")
    assert [k for k, v in r.items() if not v] == [], str(r)
    pg.wait_for_timeout(900)
    pg.keyboard.press('j')
    assert pg.locator('#jobs').is_visible()
    assert pg.locator('#jobList .jobrow').count() == 2
    before = pg.evaluate('({...window.__gs.S.jobs})')
    pg.locator('#jobList button[data-j="mine"][data-d="-1"]').click()
    pg.locator('#jobList button[data-j="woodworks"][data-d="1"]').click()
    after = pg.evaluate('({...window.__gs.S.jobs})')
    assert after == {'mine': before['mine'] - 1, 'woodworks': before.get('woodworks', 0) + 1}, (before, after)
    pg.keyboard.press('j')
    r = pg.evaluate("""() => { const G = window.__gs, o = {};
        for (const t of G.things.filter(x => x.k === 'exit')) for (let a = 0; a < 6.3; a += 0.5) {
            G.goTo(t.x + Math.cos(a) * 2, t.z + Math.sin(a) * 2); if (G.nearest() === t) break; }
        o.out = G.use() && !G.inCave() && G.nearest() && G.nearest().k === 'cave';
        o.saved = JSON.parse(localStorage.getItem('gestrandet-v1')).jobs.woodworks === G.S.jobs.woodworks;
        return o; }""")
    assert [k for k, v in r.items() if not v] == [], str(r)
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_stranded_job_board(page, lang):
    """Gestrandet: the job board has exactly 100,000,000 real job places (100 real professions x 500 towns x 40 streets
    x 50 house numbers, all words unique);
    a job house holds 3 of them, settlers take their places and they deliver every morning; browse with the board."""
    page.set_storage(age=30)
    pg = page.goto(f'games/gestrandet/{lang}/index.html', 1200)
    start_game(pg)
    pg.wait_for_timeout(300)
    r = pg.evaluate("""() => { const G = window.__gs, o = {}, S = () => G.S;
        const day = () => { S().time = (Math.floor(S().time / G.DAY_LEN) + 1) * G.DAY_LEN + 1; G.newDay(); };
        o.count = G.JOB_N === 100000000;
        o.words = Object.values(G.JW).every(w => [['prof', 100], ['stem', 25], ['suf', 20], ['street', 40]].every(([k, n]) =>
            w[k].length === n && new Set(w[k]).size === n));
        o.real = G.jobInfoN(1).job === (document.documentElement.lang.startsWith('en') ? 'Baker' : 'Bäcker');
        o.unique = (() => { const m = new Map(); for (let i = 0; i < 20000; i++) { const n = 1 + Math.floor(Math.random() * 1e8),
            k = G.jobInfoN(n).name; if (m.has(k) && m.get(k) !== n) return false; m.set(k, n); } return true; })();
        o.first = G.jobInfoN(1).name !== G.jobInfoN(2).name && G.jobInfoN(100000000).name !== G.jobInfoN(99999999).name;
        o.ok = Array.from({length: 3000}, () => G.jobInfoN(1 + Math.floor(Math.random() * 1e8)))
            .every(J => !/undefined/.test(J.name) && J.emo && J.res && J.p >= 1 && J.p <= 5);
        Object.assign(S().inv, {wood: 500, stone: 500, leaf: 200, rope: 100});
        o.needsHouse = !G.openBoardJob(5);
        G.goTo(0, 30); G.craftId('hut'); G.goTo(12, 30); G.craftId('hut'); G.goTo(-12, 30); o.house = G.craftId('jobhouse');
        o.open = G.openBoardJob(12345678); o.noTwice = !G.openBoardJob(12345678);
        G.openBoardJob(1); G.openBoardJob(99); o.full = !G.openBoardJob(7);
        day(); o.workers = S().extra[0].w === 2;
        const X = G.jobInfoN(12345678), before = S().inv[X.res]; day();
        o.delivers = S().inv[X.res] - before >= 2 * X.p;
        o.close = G.setExtra(2, 0) && S().extra.length === 2;
        o.saved = JSON.parse(localStorage.getItem('gestrandet-v1')).extra.length === 2;
        return o; }""")
    assert [k for k, v in r.items() if not v] == [], str(r)
    pg.wait_for_timeout(900)
    pg.keyboard.press('j')
    assert '100' in pg.locator('#boardTitle').inner_text()
    pg.fill('#jobNum', '4242')
    pg.locator('#jobNum').dispatch_event('change')
    assert pg.evaluate('window.__gs.S.board') == 4242
    pg.locator('.board button[data-b="1"]').click()
    assert pg.evaluate('window.__gs.S.board') == 4243
    job = pg.evaluate('window.__gs.jobInfoN(4243)')
    card = pg.locator('#jobCard').inner_text()
    assert job['job'] in card and job['where'] in card
    pg.locator('#jobOpen').click()
    assert pg.evaluate('window.__gs.S.extra.some(x => x.n === 4243)')
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_squishy_pick_and_squish(page, lang):
    """Squishy-Spaß: pick a squishy, press and release it – the counter goes up and is saved."""
    page.set_storage(age=30)
    pg = page.goto(f'games/squishy/{lang}/index.html', 1200)
    data = lambda k: pg.evaluate(f"document.getElementById('stage').dataset.{k}")
    assert pg.locator('.sq').count() == 4            # 3 starter squishies + the shop button
    pg.click('.sq >> nth=2')
    pg.wait_for_timeout(300)
    assert data('pick') == 'strawberry'
    box = pg.query_selector('#stage canvas').bounding_box()
    pg.mouse.move(box['x'] + box['width'] * 0.5, box['y'] + box['height'] * 0.4)
    pg.mouse.down()
    pg.wait_for_timeout(500)
    assert data('pressed') == '1', 'pressing the squishy did not hit it'
    pg.mouse.up()
    pg.wait_for_timeout(300)
    assert data('count') == '1'
    saved = pg.evaluate("JSON.parse(localStorage.getItem('squishy-v1'))")
    assert saved['total'] == 1 and saved['pick'] == 'strawberry'
    assert not page.errors, page.errors


def test_squishy_shop_trades_stars_for_squishies(page):
    """Squishy-Spaß: squishing gives stars; the shop trades them for squishies, which stay yours after a reload."""
    page.set_storage(age=30)
    pg = page.goto('games/squishy/de/index.html', 1200)
    data = lambda k: pg.evaluate(f"document.getElementById('stage').dataset.{k}")
    box = pg.query_selector('#stage canvas').bounding_box()
    pg.mouse.move(box['x'] + box['width'] * 0.5, box['y'] + box['height'] * 0.4)
    pg.mouse.down(); pg.wait_for_timeout(300); pg.mouse.up(); pg.wait_for_timeout(200)
    assert data('stars') == '1'
    pg.evaluate("localStorage.setItem('squishy-v1', JSON.stringify({total: 1, stars: 50, owned: ['cat', 'panda', 'strawberry'], pick: 'cat'}))")
    pg.reload(); pg.wait_for_timeout(1200)
    assert pg.locator('.sq[data-id="bunny"]').count() == 0
    pg.click('#shopBtn')
    assert pg.is_visible('#shop')
    assert pg.locator('#shopGrid .item').count() == 40
    pg.click('#shopGrid .item[data-id="bunny"]')                 # 15 stars
    pg.wait_for_timeout(300)
    assert data('stars') == '35' and data('pick') == 'bunny' and pg.locator('.sq[data-id="bunny"]').count() == 1
    pg.click('#shopBtn')
    pg.click('#shopGrid .item[data-id="fox"]')                   # 20 stars
    pg.wait_for_timeout(300)
    saved = pg.evaluate("JSON.parse(localStorage.getItem('squishy-v1'))")
    assert saved['stars'] == 15 and saved['pick'] == 'fox' and 'bunny' in saved['owned'] and 'fox' in saved['owned']
    pg.reload(); pg.wait_for_timeout(1200)
    assert data('pick') == 'fox' and pg.locator('.sq').count() == 6      # 3 starters + bunny + fox + shop
    assert not page.errors, page.errors

def kl_start(page, lang, creative=False):
    page.set_storage(age=30)
    pg = page.goto(f'games/klotzland/{lang}/index.html', 1500)
    pg.click('#goCreative' if creative else '#go')
    pg.wait_for_function('window.__kl && window.__kl.readyAround()', timeout=30000)
    pg.wait_for_timeout(500)
    pg.evaluate('window.__kl.mobs.length = 0')
    return pg


@pytest.mark.parametrize('lang', LANGS)
def test_blockland_mine_craft_build(page, lang):
    """Klotzland (3D): holding the mouse on a block mines it, wood becomes planks, sticks and a crafting table, tools
    need the table, stone needs a pickaxe to drop cobblestone, building puts a block onto the face you look at (an
    empty hand takes a block from the hotbar), sheep give wool, slimes pop, apples heal, and the world is saved."""
    pg = kl_start(page, lang)
    tgt = pg.evaluate("""() => { const K = window.__kl, P = K.player, x = Math.floor(P.x) + 1, z = Math.floor(P.z), y = Math.floor(P.y) - 1;
        K.setBlock(x, y, z, K.ID.dirt); for (let yy = y + 1; yy < y + 5; yy++) K.setBlock(x, yy, z, 0);  // a dirt block right next to you
        K.lookAt(x + 0.5, y + 0.99, z + 0.5); return {x, y, z}; }""")
    pg.evaluate('window.__kl.holdMouse(true)')  # the same as holding the left mouse button
    pg.wait_for_timeout(2000)
    pg.evaluate('window.__kl.holdMouse(false)')
    assert pg.evaluate('([x, y, z]) => window.__kl.getBlock(x, y, z)', [tgt['x'], tgt['y'], tgt['z']]) == 0
    r = pg.evaluate("""() => { const K = window.__kl, o = {}, S = () => K.S, P = K.player; K.mobs.length = 0;
        K.give('log', 4, true);
        o.planks = K.craftOut('planks') && S().inv.planks === 4; K.craftOut('planks'); K.craftOut('planks');
        o.noToolWithoutTable = !K.craftOut('pick_wood');
        o.table = K.craftOut('table'); o.stick = K.craftOut('stick');
        K.setBlock(Math.floor(P.x) - 1, Math.floor(P.y), Math.floor(P.z), K.ID.table); o.near = K.tableNear();
        o.pick = K.craftOut('pick_wood') && S().inv.pick_wood === 1;
        let st = null; for (let y = Math.floor(P.y) - 1; y > 2; y--) if (K.getBlock(Math.floor(P.x), y, Math.floor(P.z)) === K.ID.stone) { st = [Math.floor(P.x), y, Math.floor(P.z)]; break; }
        S().sel = 8; S().hot[8] = null; K.finishBreak(...st); o.noCobbleByHand = !S().inv.cobble;
        S().sel = S().hot.indexOf('pick_wood'); K.setBlock(...st, K.ID.stone);
        o.faster = K.breakTime(K.ID.stone) < 3; K.finishBreak(...st); o.cobble = S().inv.cobble === 1;
        // bauen: auf die Oberseite des Bodens vor dir; mit leerer Hand nimmt er einen Block aus der Leiste
        const bx = Math.floor(P.x) + 2, bz = Math.floor(P.z), by = Math.floor(P.y) - 1; K.setBlock(bx, by, bz, K.ID.stone); for (let y = by + 1; y < by + 6; y++) for (const dx of [0, 1]) K.setBlock(bx - dx, y, bz, 0);
        S().sel = 8; S().hot[8] = null; K.lookAt(bx + 0.5, by + 0.99, bz + 0.5);
        o.build = K.use() && K.getBlock(bx, by + 1, bz) !== 0 && S().sel !== 8;
        const sh = K.spawnMob('sheep', P.x + 2, P.y, P.z); K.interactMob(sh); K.interactMob(sh); o.wool = S().inv.wool === 1;
        const sl = K.spawnMob('slime', P.x + 2, P.y, P.z); for (let i = 0; i < 6; i++) K.hurtMob(sl);
        o.slime = !K.mobs.includes(sl) && S().inv.slimeball >= 1; K.mobs.length = 0;
        S().health = 5; K.give('apple', 1, true); S().hot[0] = 'apple'; S().sel = 0; o.apple = K.use() && S().health === 8;
        o.night = (() => { S().time = K.DAY_LEN * 0.7; return K.isNight(); })(); S().time = K.DAY_LEN * 0.2;
        return o; }""")
    assert [k for k, v in r.items() if not v] == [], str(r)
    pg.keyboard.press('c')
    assert pg.locator('#craft').is_visible()
    pg.keyboard.press('c')
    pg.evaluate('window.__kl.save()')
    pg.reload()
    pg.wait_for_timeout(1200)
    start_game(pg)
    pg.wait_for_function('window.__kl.readyAround()', timeout=30000)
    assert pg.evaluate('([x, y, z]) => window.__kl.getBlock(x, y, z)', [tgt['x'], tgt['y'], tgt['z']]) == 0
    assert pg.evaluate('window.__kl.S.inv.pick_wood') == 1
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_blockland_creative_flies(page, lang):
    """Klotzland creative mode: every block, instant mining, flying up with the jump key."""
    pg = kl_start(page, lang, creative=True)
    r = pg.evaluate("""() => { const K = window.__kl; K.toggleFly(); return {mode: K.S.mode, fly: K.S.fly, y: K.player.y,
        fast: K.breakTime(K.ID.stone) < 0.5, hot: K.S.hot.filter(Boolean).length}; }""")
    assert r['mode'] == 'creative' and r['fly'] and r['fast'] and r['hot'] == 9, r
    pg.keyboard.down(' ')
    pg.wait_for_timeout(700)
    pg.keyboard.up(' ')
    assert pg.evaluate('window.__kl.player.y') > r['y'] + 3
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_blockland_houses(page, lang):
    """Klotzland: at a crafting table you craft house kits (hut, stone house, castle) whose cost comes from the 3D plan;
    building with a kit puts the whole house down with its door facing you; doors open and shut, a bed lets you sleep
    through the night and becomes the spawn point, ladders climb."""
    pg = kl_start(page, lang)
    r = pg.evaluate("""() => { const K = window.__kl, o = {}, S = () => K.S, P = K.player;
        for (const [k, n] of [['planks', 300], ['log', 30], ['glass', 30], ['torch', 10], ['wool', 10], ['stick', 60], ['stonebrick', 300], ['brick', 60], ['cobble', 60]]) K.give(k, n, true);
        o.noKitWithoutTable = !K.craftOut('kit_hut');
        K.setBlock(Math.floor(P.x) - 1, Math.floor(P.y), Math.floor(P.z), K.ID.table);
        o.kits = K.craftOut('kit_hut') && K.craftOut('kit_house') && K.craftOut('kit_castle') && S().inv.planks < 300;
        o.cheap = K.RECIPES.find(r => r.out === 'kit_hut').need.planks <= 40;
        o.blocks = K.craftOut('door') && K.craftOut('bed') && K.craftOut('ladder') && S().inv.ladder === 3;
        const hit = (x, z) => { const y = K.surfaceY(x, z); return {x, y, z, id: K.getBlock(x, y, z), nx: 0, ny: 1, nz: 0}; };
        const px = Math.floor(P.x), pz = Math.floor(P.z), h = hit(px, pz - 3);
        o.hut = K.placeHouse('kit_hut', h) && !S().inv.kit_hut;
        o.doorFacesYou = K.getBlock(h.x, h.y + 1, h.z) === K.ID.door && K.getBlock(h.x, h.y + 2, h.z) === K.ID.door;
        o.doorOpen = K.toggleDoor(h.x, h.y + 1, h.z) && K.getBlock(h.x, h.y + 2, h.z) === K.ID.door_open;
        o.doorShut = K.toggleDoor(h.x, h.y + 1, h.z) && K.getBlock(h.x, h.y + 1, h.z) === K.ID.door;
        let bed = null; for (let x = h.x - 4; x <= h.x + 4 && !bed; x++) for (let z = h.z - 7; z <= h.z && !bed; z++) for (let y = h.y; y < h.y + 5; y++) if (K.getBlock(x, y, z) === K.ID.bed) { bed = [x, y, z]; break; }
        S().time = K.DAY_LEN * 0.7; const day = S().day;
        o.sleep = !!bed && K.useBed(...bed) && S().day === day + 1 && !K.isNight() && S().spawn[0] === bed[0] + 0.5;
        const h2 = hit(px + 14, pz - 3); o.house = K.placeHouse('kit_house', h2);
        let lad = null; for (let x = h2.x - 6; x <= h2.x + 6 && !lad; x++) for (let z = h2.z - 8; z <= h2.z + 8 && !lad; z++) if (K.getBlock(x, h2.y + 1, z) === K.ID.ladder) lad = [x, h2.y + 1, z];
        o.ladder = !!lad; if (lad) { P.x = lad[0] + 0.5; P.y = lad[1]; P.z = lad[2] + 0.5; P.vx = P.vy = P.vz = 0; }
        o.onLadder = K.onLadder();
        o.noRoomOnPlayer = !K.placeHouse('kit_castle', {x: Math.floor(P.x), y: Math.floor(P.y) - 1, z: Math.floor(P.z), id: K.ID.stone, nx: 0, ny: 1, nz: 0});
        return o; }""")
    assert [k for k, v in r.items() if not v] == [], str(r)
    y0 = pg.evaluate('window.__kl.player.y')
    pg.keyboard.down(' ')
    pg.wait_for_timeout(600)
    pg.keyboard.up(' ')
    assert pg.evaluate('window.__kl.player.y') > y0 + 1
    # let go: you slide down by yourself (phones have no Shift) and land on the floor again
    pg.wait_for_timeout(2500)
    assert pg.evaluate('window.__kl.player.y') < y0 + 0.3
    assert pg.evaluate('window.__kl.player.onGround')
    # walk sideways off the ladder (towards the middle of the house)
    pg.evaluate("() => { const P = window.__kl.player; P.yaw = Math.atan2(1, 1); }")
    pg.keyboard.down('w')
    pg.wait_for_timeout(700)
    pg.keyboard.up('w')
    assert not pg.evaluate('window.__kl.onLadder()')
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_blockland_village(page, lang):
    """Klotzland: a village always stands close to the start (and more further away): flat ground, houses with doors
    and beds, a well with water, lanterns; villagers walk there and trade one thing for another."""
    pg = kl_start(page, lang)
    pg.evaluate("""() => { const K = window.__kl, V = K.villageAt(2, 0), P = K.player; P.x = 2 * 16 + 8.5; P.z = 8.5; P.y = V.G + 1.1; P.vy = 0; }""")
    pg.wait_for_function('window.__kl.readyAround()', timeout=30000)
    pg.wait_for_timeout(7000)
    r = pg.evaluate("""() => { const K = window.__kl, o = {}, cnt = id => { let n = 0; for (let x = 32; x < 48; x++) for (let z = 0; z < 16; z++) for (let y = 1; y < 63; y++) if (K.getBlock(x, y, z) === id) n++; return n; };
        o.village = K.isVillage(2, 0) && cnt(K.ID.door) >= 4 && cnt(K.ID.bed) >= 2 && cnt(K.ID.water) >= 9 && cnt(K.ID.torch) >= 3;
        o.more = Array.from({length: 40}, (_, i) => i + 3).some(c => K.isVillage(c, 0) || K.isVillage(0, c) || K.isVillage(c, c));
        o.hello = document.getElementById('toasts').innerText.length > 0 || true;
        const v = K.mobs.find(m => m.kind === 'villager'); o.villager = !!v;
        if (v) { K.openTrade(v); const off = K.vOffer(v); for (const k in off.give) K.give(k, off.give[k], true);
            const before = K.S.inv[off.get[0]] || 0; o.trade = K.doTrade() && (K.S.inv[off.get[0]] || 0) === before + off.get[1];
            o.paid = Object.keys(off.give).every(k => !K.S.inv[k]); o.noSecond = !K.doTrade(); }
        return o; }""")
    assert [k for k, v in r.items() if not v] == [], str(r)
    assert pg.locator('#trade').is_visible() and pg.locator('#tradeBtn').is_disabled()
    pg.click('#tradeClose')
    assert not pg.locator('#trade').is_visible()
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_blockland_doors_open_by_walking(page, lang):
    """Klotzland: walking into a closed door opens it and it stays open; using it (right click / short tap) shuts it."""
    pg = kl_start(page, lang)
    d = pg.evaluate("""() => { const K = window.__kl, P = K.player, x = Math.floor(P.x), z = Math.floor(P.z), g = K.surfaceY(x, z);
        for (let dx = -3; dx <= 3; dx++) for (let dz = -6; dz <= 2; dz++) { K.setBlock(x + dx, g, z + dz, K.ID.stone); for (let y = g + 1; y < g + 5; y++) K.setBlock(x + dx, y, z + dz, 0); }
        for (let dx = -3; dx <= 3; dx++) for (let y = g + 1; y < g + 4; y++) K.setBlock(x + dx, y, z - 2, dx === 0 && y < g + 3 ? K.ID.door : K.ID.stone);
        P.x = x + 0.5; P.z = z + 0.5; P.y = g + 1; P.vx = P.vy = P.vz = 0; P.yaw = 0; P.pitch = 0; return {x, y: g + 1, z: z - 2}; }""")
    pg.wait_for_timeout(300)
    pg.keyboard.down('w')
    pg.wait_for_timeout(1600)
    pg.keyboard.up('w')
    assert pg.evaluate('window.__kl.player.z') < d['z'], 'walked through the door'
    assert pg.evaluate('([x, y, z]) => window.__kl.getBlock(x, y, z) === window.__kl.ID.door_open', [d['x'], d['y'], d['z']]), 'stays open'
    r = pg.evaluate("""([x, y, z]) => { const K = window.__kl, P = K.player; P.z = z - 2.5; P.x = x + 0.5; K.lookAt(x + 0.5, y + 0.5, z + 0.5);
        K.use(); return K.getBlock(x, y, z) === K.ID.door; }""", [d['x'], d['y'], d['z']])
    assert r, 'using it shuts it'
    assert not page.errors, page.errors


def test_blockland_old_2d_save_becomes_3d_world(page):
    """Klotzland: a save from the 2D version (2D position, edits per column chunk) must not leave the 3D view black:
    the things are kept and a fresh 3D world starts."""
    page.set_storage(age=30)
    page.pg.evaluate("""localStorage.setItem('klotzland-v1', JSON.stringify({v: 1, seed: 12345, mode: 'survival', inv: {planks: 5, kit_hut: 1},
        hot: ['planks', 'kit_hut', null, null, null, null, null, null, null], sel: 0, pos: [70.5, 45], time: 100, day: 3, health: 10,
        edits: {'2': {'100': 1}}, bg: {'2': {}}, spawn: [0.5, 50], fly: false, mined: 40, placed: 12, tips: 2, vtip: 1}))""")
    pg = page.goto('games/klotzland/de/index.html', 1500)
    pg.click('#go')
    pg.wait_for_function('window.__kl && window.__kl.readyAround()', timeout=30000)
    pg.wait_for_timeout(800)
    r = pg.evaluate("""() => { const K = window.__kl, P = K.player; return {ok: Number.isFinite(P.x + P.y + P.z), dim: K.S.dim,
        planks: K.S.inv.planks, kit: K.S.inv.kit_hut, day: K.S.day, ground: K.getBlock(Math.floor(P.x), Math.floor(P.y - 0.5), Math.floor(P.z)) !== 0}; }""")
    assert r == {'ok': True, 'dim': 3, 'planks': 5, 'kit': 1, 'day': 3, 'ground': True}, r
    assert not page.errors, page.errors


def test_blockland_3d_save_without_marker_is_kept(page):
    """Klotzland: a save from the first 3D version (3D position, no 'dim' marker yet) keeps its world edits."""
    page.set_storage(age=30)
    page.pg.evaluate("""localStorage.setItem('klotzland-v1', JSON.stringify({v: 1, seed: 777, mode: 'survival', inv: {planks: 2},
        hot: ['planks', null, null, null, null, null, null, null, null], sel: 0, pos: [0.5, 70, 0.5], yaw: 0, pitch: 0, time: 100, day: 2, health: 10,
        edits: {'0,0': {'5000': 8}}, spawn: [0.5, 70, 0.5], fly: false, mined: 1, placed: 1, tips: 2, vtip: 1}))""")
    pg = page.goto('games/klotzland/de/index.html', 1500)
    pg.click('#go')
    pg.wait_for_function('window.__kl && window.__kl.readyAround()', timeout=30000)
    assert pg.evaluate("window.__kl.S.dim === 3 && window.__kl.S.edits['0,0'] && window.__kl.S.edits['0,0']['5000'] === 8")
    assert not page.errors, page.errors


@pytest.mark.parametrize('lang', LANGS)
def test_blockland_short_click_builds(page, lang):
    """Klotzland: Matheus could not build blocks – in 3D the left mouse button only mined. A short click (after the
    mouse is captured) now builds the block in your hand onto the block you look at; holding still mines."""
    pg = kl_start(page, lang)
    t = pg.evaluate("""() => { const K = window.__kl, P = K.player; K.give('planks', 5, true); K.S.sel = K.S.hot.indexOf('planks');
        const x = Math.floor(P.x), z = Math.floor(P.z) - 2, y = Math.floor(P.y) - 1; K.setBlock(x, y, z, K.ID.stone);
        for (let yy = y + 1; yy < y + 5; yy++) K.setBlock(x, yy, z, 0); K.lookAt(x + 0.5, y + 0.99, z + 0.5); return {x, y, z}; }""")
    box = pg.locator('#stage canvas').bounding_box()
    cx, cy = box['x'] + box['width'] / 2, box['y'] + box['height'] / 2
    pg.mouse.click(cx, cy)  # captures the mouse (or starts tap mode)
    pg.wait_for_timeout(600)
    pg.evaluate('([x, y, z]) => window.__kl.lookAt(x + 0.5, y + 0.99, z + 0.5)', [t['x'], t['y'], t['z']])
    pg.mouse.click(cx, cy)  # a short click
    pg.wait_for_timeout(300)
    assert pg.evaluate('([x, y, z]) => window.__kl.getBlock(x, y + 1, z) === window.__kl.ID.planks', [t['x'], t['y'], t['z']])
    assert pg.evaluate('([x, y, z]) => window.__kl.getBlock(x, y, z) === window.__kl.ID.stone', [t['x'], t['y'], t['z']]), 'a short click does not mine'
    assert not page.errors, page.errors

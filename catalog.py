"""Illustrative launch catalogue. Replace prices, imagery and recipes before sales."""
CATEGORIES = [
    {'slug': 'cookies', 'name': 'کوکی‌های نیویورکی', 'english': 'NEW YORK COOKIES', 'image': 'cookie-classic.webp', 'number': '01'},
    {'slug': 'brownies', 'name': 'براونی و شیرینی', 'english': 'BROWNIES & BAKES', 'image': 'brownie-classic.webp', 'number': '02'},
    {'slug': 'chocolates', 'name': 'شکلات‌های دست‌ساز', 'english': 'HANDCRAFTED CHOCOLATE', 'image': 'truffle-classic.webp', 'number': '03'},
    {'slug': 'gifts', 'name': 'جعبه‌های حال خوب', 'english': 'SWEET LITTLE GIFTS', 'image': 'gift-classic.webp', 'number': '04'},
]

def item(pid, slug, name, english, category, price, pack, image, badge, desc, ingredients):
    return dict(id=pid, slug=slug, name=name, english=english, category=category, price=price,
                pack=pack, image=image, badge=badge, description=desc, ingredients=ingredients,
                allergens='حاوی گلوتن، شیر و تخم‌مرغ؛ ممکن است حاوی مغزها و سویا باشد.')

PRODUCTS = [
    item(1, 'new-york-cookie', 'کوکی چاکلت‌چانک', 'THE NEW YORK CLASSIC', 'cookies', 285000, 'بسته ۴ عددی', 'cookie-classic.webp', 'انتخاب گوبی بار', 'لبه‌های طلایی، قلب نرم و تکه‌های درشت شکلات. برداشتی دست‌ساز از کوکی کلاسیک نیویورک، برای کنار یک لیوان شیر یا قهوه.', 'آرد گندم، کره، شکر قهوه‌ای، تخم‌مرغ، شکلات تلخ، وانیل'),
    item(2, 'fudge-brownie', 'براونی دبل‌چاکلت', 'FUDGY, DEEPLY CHOCOLATE', 'brownies', 320000, 'بسته ۴ برشی', 'brownie-classic.webp', 'برای شکلات‌دوست‌ها', 'پوسته‌ای نازک و براق، بافتی فشرده و شکلاتی. یک برش کوچک از خوشحالی، با تکه‌های شکلات در هر لقمه.', 'شکلات تلخ، کره، پودر کاکائو، آرد گندم، شکر، تخم‌مرغ'),
    item(3, 'chocolate-truffles', 'ترافل شکلات دست‌ساز', 'LITTLE BITES OF HAPPINESS', 'chocolates', 395000, 'جعبه ۹ عددی', 'truffle-classic.webp', 'دست‌ساز', 'گاناش نرم شکلات در یک پوسته لطیف؛ لقمه‌هایی کوچک برای مزه‌مزه‌کردن، آرام و بی‌عجله.', 'شکلات تلخ و شیری، خامه، کره، پودر کاکائو'),
    item(4, 'little-joy-box', 'جعبه یک دنیا حال خوب', 'A BOX FULL OF LOVE', 'gifts', 690000, 'ترکیب ۱۲ تکه', 'gift-classic.webp', 'برای هدیه', 'ترکیبی از کوکی، براونی و شکلات در یک جعبه؛ برای تشکرکردن، تبریک‌گفتن یا یک «به یادت بودم» ساده.', 'ترکیب شیرینی و شکلات؛ مواد و حساسیت‌زاها متناسب با انتخاب نهایی'),
    item(5, 'double-chocolate-cookie', 'کوکی دبل‌چاکلت', 'MORE CHOCOLATE, PLEASE', 'cookies', 310000, 'بسته ۴ عددی', 'cookie-double.webp', '', 'خمیر کاکائویی نرم با تکه‌های شکلات؛ یک انتخاب پررنگ برای کسی که شکلات هیچ‌وقت برایش کافی نیست.', 'آرد گندم، کاکائو، کره، شکر، تخم‌مرغ، شکلات'),
    item(6, 'walnut-brownie', 'براونی گردویی', 'A LITTLE CRUNCH', 'brownies', 345000, 'بسته ۴ برشی', 'brownie-walnut.webp', '', 'بافت نرم و شکلاتی براونی در کنار گردوی ترد؛ یک همراه خوش‌طعم برای عصرهای آرام.', 'آرد گندم، شکلات، گردو، کره، تخم‌مرغ، شکر'),
    item(7, 'dark-chocolate-bark', 'شکلات تلخ و مغزها', 'DARK & BEAUTIFUL', 'chocolates', 370000, 'بسته ۲۰۰ گرمی', 'chocolate-bark.webp', '', 'شکلات دست‌ساز با تکه‌های مغز؛ شکستن هر تکه، شروع یک طعم تازه است.', 'شکلات تلخ، بادام، پسته، فندق، نمک دریایی'),
    item(8, 'cookie-gift-box', 'جعبه کوکی با عشق', 'SHARING IS SWEETER', 'gifts', 550000, 'جعبه ۸ عددی', 'gift-cookies.webp', '', 'هشت کوکی چاکلت‌چانک در یک جعبه ساده و دوست‌داشتنی؛ برای دورهمی، مهمانی یا غافلگیرکردن یک دوست.', 'آرد گندم، کره، شکر قهوه‌ای، تخم‌مرغ، شکلات، وانیل'),
    item(9, 'pistachio-cookie', 'کوکی کرم پسته', 'THE PISTACHIO ONE', 'cookies', 385000, 'بسته ۴ عددی', 'cookie-pistachio.webp', 'طعم تازه', 'کوکی طلایی با قلب کرم پسته و تکه‌های پسته روی هر لقمه؛ نرم، مغزی و خوش‌عطر.', 'آرد گندم، کره، شکر، تخم‌مرغ، پسته، کرم پسته، شکلات سفید'),
    item(10, 'red-velvet-cookie', 'کوکی ردولوت', 'RED VELVET & WHITE CHOCOLATE', 'cookies', 335000, 'بسته ۴ عددی', 'cookie-redvelvet.webp', '', 'کوکی قرمز مخملی با رگه‌ای از کاکائو و تکه‌های شکلات سفید؛ یک طعم متفاوت برای کنار قهوه.', 'آرد گندم، کره، شکر، تخم‌مرغ، کاکائو، شکلات سفید، رنگ خوراکی'),
    item(11, 'oatmeal-raisin-cookie', 'کوکی جو دوسر و کشمش', 'OATS, RAISINS & A LITTLE CINNAMON', 'cookies', 265000, 'بسته ۴ عددی', 'cookie-oat.webp', '', 'جو دوسر، کشمش و کمی دارچین در یک کوکی طلایی؛ لبه‌های ترد و میانه‌ای نرم و جویدنی.', 'جو دوسر، آرد گندم، کره، کشمش، شکر قهوه‌ای، تخم‌مرغ، دارچین'),
    item(12, 'peanut-butter-cookie', 'کوکی کره بادام‌زمینی', 'PEANUT BUTTER CLASSIC', 'cookies', 295000, 'بسته ۴ عددی', 'cookie-peanut.webp', '', 'کوکی کلاسیک کره بادام‌زمینی با بافت لطیف و نقش چهارخانه؛ برای دوست‌دارهای طعم مغزها.', 'کره بادام‌زمینی، آرد گندم، کره، شکر، تخم‌مرغ، بادام‌زمینی'),
    item(13, 'salted-caramel-brownie', 'براونی کارامل نمکی', 'SALTED CARAMEL SWIRL', 'brownies', 365000, 'بسته ۴ برشی', 'brownie-caramel.webp', 'انتخاب گوبی بار', 'رگه‌های کارامل روی براونی غلیظ شکلاتی و چند دانه نمک؛ ترکیب شیرین و کمی شور در هر برش.', 'شکلات تلخ، آرد گندم، کره، خامه، شکر، تخم‌مرغ، نمک دریایی'),
    item(14, 'white-chocolate-blondie', 'بلوندی شکلات سفید', 'GOLDEN & BUTTERY', 'brownies', 350000, 'بسته ۴ برشی', 'blondie-white.webp', '', 'خواهر طلایی براونی؛ با کره، وانیل و تکه‌های شکلات سفید. ساده، نرم و پر از طعم کاراملی شکر قهوه‌ای.', 'آرد گندم، کره، شکر قهوه‌ای، تخم‌مرغ، شکلات سفید، ماکادمیا، وانیل'),
    item(15, 'lemon-shortbread-bars', 'لمون‌بار کره‌ای', 'A LITTLE SUNSHINE', 'brownies', 310000, 'بسته ۴ برشی', 'lemon-bars.webp', '', 'یک لایه کرم لیموی لطیف روی بیس کره‌ای؛ شیرین و ترش، با کمی پودر قند برای آخرین جزئیات.', 'آرد گندم، کره، لیموترش، شکر، تخم‌مرغ، پودر قند'),
    item(16, 'pistachio-praline-chocolate', 'شکلات پرالین پسته', 'PISTACHIO AT HEART', 'chocolates', 445000, 'جعبه ۸ عددی', 'chocolate-pistachio.webp', 'مغزدار', 'پوسته شکلات شیری با مغز پرالین پسته؛ طعمی آرام و مغزی برای مزه‌مزه‌کردن.', 'شکلات شیری، پسته، کره کاکائو، شکر، شیرخشک'),
    item(17, 'orange-dark-chocolate', 'شکلات تلخ و پرتقال', 'DARK CHOCOLATE, BRIGHT CITRUS', 'chocolates', 340000, 'بسته ۲۰۰ گرمی', 'chocolate-orange.webp', '', 'تکه‌های شکلات تلخ با پرتقال خشک و رنده پوست پرتقال؛ عطری روشن در کنار طعم عمیق کاکائو.', 'شکلات تلخ، کره کاکائو، پرتقال خشک، پوست پرتقال'),
    item(18, 'almond-chocolate-clusters', 'خوشه شکلات بادامی', 'ROASTED ALMOND CRUNCH', 'chocolates', 355000, 'بسته ۲۰۰ گرمی', 'chocolate-almond.webp', '', 'بادام برشته زیر لایه‌ای از شکلات شیری، در خوشه‌های کوچک و نامنظم؛ هر کدام کمی متفاوت.', 'شکلات شیری، بادام برشته، کره کاکائو، شیرخشک'),
    item(19, 'bonbon-gift-box', 'جعبه بُن‌بُن دست‌ساز', 'NINE LITTLE REASONS TO SMILE', 'gifts', 495000, 'جعبه ۹ عددی', 'gift-truffles.webp', 'برای هدیه', 'نه شکلات دست‌ساز در یک جعبه کوچک؛ ترکیبی از شکلات تلخ و شیری، برای یک تشکر شیرین.', 'شکلات تلخ و شیری، خامه، کره، کاکائو، پسته و مغزها؛ ترکیب نهایی نیازمند تأیید است'),
    item(20, 'brownie-tasting-box', 'جعبه مزه‌های براونی', 'THE BROWNIE TASTING BOX', 'gifts', 590000, 'جعبه ۶ برشی', 'gift-brownies.webp', '', 'شش برش براونی با طعم گردو و کارامل؛ یک جعبه برای امتحان‌کردن چند مزه و تقسیم‌کردن دور میز.', 'آرد گندم، شکلات، کره، تخم‌مرغ، شکر، گردو، خامه و کارامل'),
]

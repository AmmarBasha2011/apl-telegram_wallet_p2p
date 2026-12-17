"""مولّد تلقائياً — مكتبة telegram_wallet_p2p لـ APL.

مكتبة telegram_wallet_p2p للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية telegram_wallet_p2p، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TELEGRAM_WALLET_P2P_FUNCS = {
    "تيليجرام_والت_اناليتيكس_بريك_سبريد": "telegram_wallet_p2p.analytics.price_spread",
    "تيليجرام_والت_اناليتيكس_بيست_بريك": "telegram_wallet_p2p.analytics.best_price",
    "تيليجرام_والت_اناليتيكس_صفّي_حسب_بيمينت": "telegram_wallet_p2p.analytics.filter_by_payment",
    "تيليجرام_والت_اناليتيكس_صفّي_حسب_ميرتشانت_ليفيل": "telegram_wallet_p2p.analytics.filter_by_merchant_level",
    "تيليجرام_والت_اناليتيكس_ماركيت_سوماري": "telegram_wallet_p2p.analytics.market_summary",
    "تيليجرام_والت_كلينت_واليت_P_2_P_كلينت": "telegram_wallet_p2p.client.WalletP2PClient",
    "تيليجرام_والت_كلينت_واليت_P_2_P_كلينت_أغلق": "telegram_wallet_p2p.client.WalletP2PClient.close",
    "تيليجرام_والت_كلينت_واليت_P_2_P_كلينت_جلب_ونلين_عناصر": "telegram_wallet_p2p.client.WalletP2PClient.get_online_items",
    "تيليجرام_والت_موديلس_تراد_سيد": "telegram_wallet_p2p.models.TradeSide",
    "تيليجرام_والت_موديلس_جلب_ونلين_عناصر_ريسبونس": "telegram_wallet_p2p.models.GetOnlineItemsResponse",
    "تيليجرام_والت_موديلس_جلب_ونلين_عناصر_ريكويست": "telegram_wallet_p2p.models.GetOnlineItemsRequest",
    "تيليجرام_والت_موديلس_ميرتشانت_ليفيل": "telegram_wallet_p2p.models.MerchantLevel",
    "تيليجرام_والت_موديلس_ونلين_عنصر": "telegram_wallet_p2p.models.OnlineItem",
    "تيليجرام_والت_يكسيبتيونس_اكسيس_دينيد_خطأ": "telegram_wallet_p2p.exceptions.AccessDeniedError",
    "تيليجرام_والت_يكسيبتيونس_اوثينتيكاتيون_خطأ": "telegram_wallet_p2p.exceptions.AuthenticationError",
    "تيليجرام_والت_يكسيبتيونس_باد_ريكويست_خطأ": "telegram_wallet_p2p.exceptions.BadRequestError",
    "تيليجرام_والت_يكسيبتيونس_سيرفير_خطأ": "telegram_wallet_p2p.exceptions.ServerError",
    "تيليجرام_والت_يكسيبتيونس_معدل_حد_خطأ": "telegram_wallet_p2p.exceptions.RateLimitError",
    "تيليجرام_والت_يكسيبتيونس_واليت_P_2_P_خطأ": "telegram_wallet_p2p.exceptions.WalletP2PError",
}

TELEGRAM_WALLET_P2P_CONSTS = {
    "تيليجرام_والت_كلينت_افتراضي_BASE_URL": "telegram_wallet_p2p.client.DEFAULT_BASE_URL",
    "تيليجرام_والت_كلينت_ونلين_ITEMS_PATH": "telegram_wallet_p2p.client.ONLINE_ITEMS_PATH",
    "تيليجرام_والت_موديلس_تراد_سيد_BUY": "telegram_wallet_p2p.models.TradeSide.BUY",
    "تيليجرام_والت_موديلس_تراد_سيد_SELL": "telegram_wallet_p2p.models.TradeSide.SELL",
    "تيليجرام_والت_موديلس_ميرتشانت_ليفيل_تروستيد_ميرتشانت": "telegram_wallet_p2p.models.MerchantLevel.TRUSTED_MERCHANT",
    "تيليجرام_والت_موديلس_ميرتشانت_ليفيل_ريجولار_USER": "telegram_wallet_p2p.models.MerchantLevel.REGULAR_USER",
    "تيليجرام_والت_موديلس_ميرتشانت_ليفيل_ميرتشانت": "telegram_wallet_p2p.models.MerchantLevel.MERCHANT",
}

IMPORT_MODULES = ['telegram_wallet_p2p', 'telegram_wallet_p2p.analytics', 'telegram_wallet_p2p.client', 'telegram_wallet_p2p.exceptions', 'telegram_wallet_p2p.models']
IMPORT_CHECK = r"(?<![\w.])(?:telegram_wallet_p2p)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TELEGRAM_WALLET_P2P_HELP = [
    "# telegram_wallet_p2p - مكتبة telegram_wallet_p2p للغة APL",
]

_TELEGRAM_WALLET_P2P_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _telegram_wallet_p2p_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TELEGRAM_WALLET_P2P_CONSTS:
        return TELEGRAM_WALLET_P2P_CONSTS[word]
    if word in TELEGRAM_WALLET_P2P_FUNCS:
        return TELEGRAM_WALLET_P2P_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TELEGRAM_WALLET_P2P_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TELEGRAM_WALLET_P2P_TOKEN.sub(_telegram_wallet_p2p_replace, text)

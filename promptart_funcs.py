"""مولّد تلقائياً — مكتبة promptart لـ APL.

مكتبة promptart للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية promptart، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROMPTART_FUNCS = {
    "برومبتارت_اب_اب": "promptart.app.app",
    "برومبتارت_اوثينتيكاتيون_تشيك_بفل_ابي_مفتاح": "promptart.authentication.check_bfl_api_key",
    "برومبتارت_اوثينتيكاتيون_تشيك_وبيني_ابي_مفتاح": "promptart.authentication.check_openai_api_key",
    "برومبتارت_اوثينتيكاتيون_جلب_ابي_مفتاح": "promptart.authentication.get_api_key",
    "برومبتارت_جاليري_جاليري": "promptart.gallery.gallery",
    "برومبتارت_جاليري_سبيتش_جاليري": "promptart.gallery.speech_gallery",
    "برومبتارت_جاليري_يماج_جاليري": "promptart.gallery.image_gallery",
    "برومبتارت_سبيتش_جينيراتيون_سبيتش_جينيراتيون": "promptart.speech_generation.speech_generation",
    "برومبتارت_يماج_جينيراتيون_أضف_ينتري_فروم_ورل": "promptart.image_generation.add_entry_from_url",
    "برومبتارت_يماج_جينيراتيون_دال_جينيراتيون": "promptart.image_generation.dalle_generation",
    "برومبتارت_يماج_جينيراتيون_فلوكس_جينيراتيون": "promptart.image_generation.flux_generation",
    "برومبتارت_يماج_جينيراتيون_يماج_جينيراتيون": "promptart.image_generation.image_generation",
}

PROMPTART_CONSTS = {
}

IMPORT_MODULES = ['promptart', 'promptart.app', 'promptart.authentication', 'promptart.gallery', 'promptart.image_generation', 'promptart.speech_generation']
IMPORT_CHECK = r"(?<![\w.])(?:promptart)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROMPTART_HELP = [
    "# promptart - مكتبة promptart للغة APL",
]

_PROMPTART_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _promptart_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROMPTART_CONSTS:
        return PROMPTART_CONSTS[word]
    if word in PROMPTART_FUNCS:
        return PROMPTART_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROMPTART_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROMPTART_TOKEN.sub(_promptart_replace, text)

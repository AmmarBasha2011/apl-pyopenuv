"""مولّد تلقائياً — مكتبة pyopenuv لـ APL.

مكتبة pyopenuv للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyopenuv، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYOPENUV_FUNCS = {
    "باي_أوبن_يو_في_كلينت_كلينت": "pyopenuv.client.Client",
    "باي_أوبن_يو_في_كلينت_كلينت_ابي_إحصاءات": "pyopenuv.client.Client.api_statistics",
    "باي_أوبن_يو_في_كلينت_كلينت_ابي_ستاتوس": "pyopenuv.client.Client.api_status",
    "باي_أوبن_يو_في_كلينت_كلينت_وف_بروتيكتيون_نافذة": "pyopenuv.client.Client.uv_protection_window",
    "باي_أوبن_يو_في_كلينت_كلينت_وف_فهرس": "pyopenuv.client.Client.uv_index",
    "باي_أوبن_يو_في_كلينت_كلينت_وف_فوريكاست": "pyopenuv.client.Client.uv_forecast",
    "باي_أوبن_يو_في_يرورس_ابي_ونافيلابل_خطأ": "pyopenuv.errors.ApiUnavailableError",
    "باي_أوبن_يو_في_يرورس_افتح_وف_خطأ": "pyopenuv.errors.OpenUvError",
    "باي_أوبن_يو_في_يرورس_ريس_خطأ": "pyopenuv.errors.raise_error",
    "باي_أوبن_يو_في_يرورس_ريكويست_خطأ": "pyopenuv.errors.RequestError",
    "باي_أوبن_يو_في_يرورس_معدل_حد_يكسيديد_خطأ": "pyopenuv.errors.RateLimitExceededError",
    "باي_أوبن_يو_في_يرورس_ينفاليد_ابي_مفتاح_خطأ": "pyopenuv.errors.InvalidApiKeyError",
}

PYOPENUV_CONSTS = {
    "باي_أوبن_يو_في_كلينت_API_URL_سكافولد": "pyopenuv.client.API_URL_SCAFFOLD",
    "باي_أوبن_يو_في_كلينت_افتراضي_بروتيكتيون_HIGH": "pyopenuv.client.DEFAULT_PROTECTION_HIGH",
    "باي_أوبن_يو_في_كلينت_افتراضي_بروتيكتيون_LOW": "pyopenuv.client.DEFAULT_PROTECTION_LOW",
    "باي_أوبن_يو_في_كلينت_افتراضي_مهلة": "pyopenuv.client.DEFAULT_TIMEOUT",
}

IMPORT_MODULES = ['pyopenuv', 'pyopenuv.client', 'pyopenuv.errors']
IMPORT_CHECK = r"(?<![\w.])(?:pyopenuv)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYOPENUV_HELP = [
    "# pyopenuv - مكتبة pyopenuv للغة APL",
]

_PYOPENUV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyopenuv_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYOPENUV_CONSTS:
        return PYOPENUV_CONSTS[word]
    if word in PYOPENUV_FUNCS:
        return PYOPENUV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYOPENUV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYOPENUV_TOKEN.sub(_pyopenuv_replace, text)

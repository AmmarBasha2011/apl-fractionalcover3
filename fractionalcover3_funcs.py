"""مولّد تلقائياً — مكتبة fractionalcover3 لـ APL.

مكتبة fractionalcover3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fractionalcover3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FRACTIONALCOVER3_FUNCS = {
    "مكتبة_بيانات_جلب_موديل": "fractionalcover3.data.get_model",
    "مكتبة_بيانات_سينتينيل_2_ريفيماج": "fractionalcover3.data.sentinel2_refimage",
    "مكتبة_بيانات_لاندسات_7_ريفيماج": "fractionalcover3.data.landsat7_refimage",
    "مكتبة_ونميكسكوفير_خطأ": "fractionalcover3.unmixcover.Error",
    "مكتبة_ونميكسكوفير_ونميكس_خطأ": "fractionalcover3.unmixcover.UnmixError",
    "مكتبة_ونميكسكوفير_ونميكس_كسري_كوفير": "fractionalcover3.unmixcover.unmix_fractional_cover",
}

FRACTIONALCOVER3_CONSTS = {
    "مكتبة_بيانات_IS_سيليكون_MAC": "fractionalcover3.data.IS_SILICON_MAC",
}

IMPORT_MODULES = ['fractionalcover3', 'fractionalcover3.data', 'fractionalcover3.unmixcover']
IMPORT_CHECK = r"(?<![\w.])(?:fractionalcover3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FRACTIONALCOVER3_HELP = [
    "# fractionalcover3 - مكتبة fractionalcover3 للغة APL",
]

_FRACTIONALCOVER3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fractionalcover3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FRACTIONALCOVER3_CONSTS:
        return FRACTIONALCOVER3_CONSTS[word]
    if word in FRACTIONALCOVER3_FUNCS:
        return FRACTIONALCOVER3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FRACTIONALCOVER3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FRACTIONALCOVER3_TOKEN.sub(_fractionalcover3_replace, text)

"""مولّد تلقائياً — مكتبة expects لـ APL.

مكتبة expects للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية expects، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EXPECTS_FUNCS = {
    "يكسبيكتس_تيكستس_بلين_ينوميرات": "expects.texts.plain_enumerate",
    "يكسبيكتس_فاكتوري_يكسبيكت": "expects.factory.expect",
    "يكسبيكتس_ماتشيرس_افتراضي_ماتشير": "expects.matchers.default_matcher",
    "يكسبيكتس_ماتشيرس_بويلت_ين_بدء_نهاية_ويث_بدء_ويث": "expects.matchers.built_in.start_end_with.start_with",
    "يكسبيكتس_ماتشيرس_بويلت_ين_بدء_نهاية_ويث_نهاية_ويث": "expects.matchers.built_in.start_end_with.end_with",
    "يكسبيكتس_ماتشيرس_ماتشير": "expects.matchers.Matcher",
    "يكسبيكتس_يكسبيكتاتيونس_يكسبيكتاتيون": "expects.expectations.Expectation",
    "يكسبيكتس_يكسبيكتاتيونس_يكسبيكتاتيون_إلى": "expects.expectations.Expectation.to",
}

EXPECTS_CONSTS = {
}

IMPORT_MODULES = ['expects', 'expects.expectations', 'expects.factory', 'expects.matchers', 'expects.matchers.built_in.be', 'expects.matchers.built_in.be_a', 'expects.matchers.built_in.be_above', 'expects.matchers.built_in.be_above_or_equal', 'expects.matchers.built_in.be_below', 'expects.matchers.built_in.be_below_or_equal', 'expects.matchers.built_in.be_within', 'expects.matchers.built_in.contain', 'expects.matchers.built_in.equal', 'expects.matchers.built_in.have_keys', 'expects.matchers.built_in.have_len', 'expects.matchers.built_in.have_properties', 'expects.matchers.built_in.match', 'expects.matchers.built_in.not_', 'expects.matchers.built_in.start_end_with', 'expects.texts']
IMPORT_CHECK = r"(?<![\w.])(?:expects)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EXPECTS_HELP = [
    "# expects - مكتبة expects للغة APL",
]

_EXPECTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _expects_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EXPECTS_CONSTS:
        return EXPECTS_CONSTS[word]
    if word in EXPECTS_FUNCS:
        return EXPECTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EXPECTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EXPECTS_TOKEN.sub(_expects_replace, text)

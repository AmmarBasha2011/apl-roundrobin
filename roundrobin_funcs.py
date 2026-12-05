"""مولّد تلقائياً — مكتبة roundrobin لـ APL.

مكتبة roundrobin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية roundrobin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROUNDROBIN_FUNCS = {
    "راوندروبين_باسيك_دوري_باسيك": "roundrobin.basic_rr.basic",
    "راوندروبين_سموث_دوري_ستاتيفول_سموث_RR": "roundrobin.smooth_rr_stateful.SmoothRR",
    "راوندروبين_سموث_دوري_ستاتيفول_سموث_RR_ديسابل": "roundrobin.smooth_rr_stateful.SmoothRR.disable",
    "راوندروبين_سموث_دوري_ستاتيفول_سموث_RR_ريسيت": "roundrobin.smooth_rr_stateful.SmoothRR.reset",
    "راوندروبين_سموث_دوري_ستاتيفول_سموث_RR_ضبط": "roundrobin.smooth_rr_stateful.SmoothRR.set",
    "راوندروبين_سموث_دوري_ستاتيفول_سموث_RR_ينابل": "roundrobin.smooth_rr_stateful.SmoothRR.enable",
    "راوندروبين_سموث_دوري_ستاتيفول_سموث_ستاتيفول": "roundrobin.smooth_rr_stateful.smooth_stateful",
    "راوندروبين_سموث_دوري_سموث": "roundrobin.smooth_rr.smooth",
    "راوندروبين_سموث_دوري_عنصر_ويغت": "roundrobin.smooth_rr.ItemWeight",
    "راوندروبين_ويغتيد_دوري_ستور": "roundrobin.weighted_rr.Store",
    "راوندروبين_ويغتيد_دوري_ويغتيد": "roundrobin.weighted_rr.weighted",
}

ROUNDROBIN_CONSTS = {
}

IMPORT_MODULES = ['roundrobin', 'roundrobin.basic_rr', 'roundrobin.smooth_rr', 'roundrobin.smooth_rr_stateful', 'roundrobin.weighted_rr']
IMPORT_CHECK = r"(?<![\w.])(?:roundrobin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROUNDROBIN_HELP = [
    "# roundrobin - مكتبة roundrobin للغة APL",
]

_ROUNDROBIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _roundrobin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROUNDROBIN_CONSTS:
        return ROUNDROBIN_CONSTS[word]
    if word in ROUNDROBIN_FUNCS:
        return ROUNDROBIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROUNDROBIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROUNDROBIN_TOKEN.sub(_roundrobin_replace, text)

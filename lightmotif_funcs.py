"""مولّد تلقائياً — مكتبة lightmotif لـ APL.

مكتبة lightmotif للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lightmotif، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIGHTMOTIF_FUNCS = {
    "مكتبة_ليب_إنشاء": "lightmotif.lib.create",
    "مكتبة_ليب_ترانسفاك_موتيف": "lightmotif.lib.TransfacMotif",
    "مكتبة_ليب_جاسبار_موتيف": "lightmotif.lib.JasparMotif",
    "مكتبة_ليب_حمّل": "lightmotif.lib.load",
    "مكتبة_ليب_ستريب": "lightmotif.lib.stripe",
    "مكتبة_ليب_ستريبيد_تسلسل": "lightmotif.lib.StripedSequence",
    "مكتبة_ليب_ستريبيد_تسلسل_انسخ": "lightmotif.lib.StripedSequence.copy",
    "مكتبة_ليب_ستريبيد_سكوريس": "lightmotif.lib.StripedScores",
    "مكتبة_ليب_ستريبيد_سكوريس_أقصى": "lightmotif.lib.StripedScores.max",
    "مكتبة_ليب_ستريبيد_سكوريس_ارجماكس": "lightmotif.lib.StripedScores.argmax",
    "مكتبة_ليب_ستريبيد_سكوريس_ثريشولد": "lightmotif.lib.StripedScores.threshold",
    "مكتبة_ليب_سكان": "lightmotif.lib.scan",
    "مكتبة_ليب_سكانير": "lightmotif.lib.Scanner",
    "مكتبة_ليب_سكور_ديستريبوتيون": "lightmotif.lib.ScoreDistribution",
    "مكتبة_ليب_سكورينج_ماتريكس": "lightmotif.lib.ScoringMatrix",
    "مكتبة_ليب_سكورينج_ماتريكس_أقصى_سكور": "lightmotif.lib.ScoringMatrix.max_score",
    "مكتبة_ليب_سكورينج_ماتريكس_اعكس_كومبليمينت": "lightmotif.lib.ScoringMatrix.reverse_complement",
    "مكتبة_ليب_سكورينج_ماتريكس_بفالوي": "lightmotif.lib.ScoringMatrix.pvalue",
    "مكتبة_ليب_سكورينج_ماتريكس_سكور": "lightmotif.lib.ScoringMatrix.score",
    "مكتبة_ليب_سكورينج_ماتريكس_كالكولات": "lightmotif.lib.ScoringMatrix.calculate",
    "مكتبة_ليب_عدد_ماتريكس": "lightmotif.lib.CountMatrix",
    "مكتبة_ليب_عدد_ماتريكس_نورماليز": "lightmotif.lib.CountMatrix.normalize",
    "مكتبة_ليب_لودير": "lightmotif.lib.Loader",
    "مكتبة_ليب_موتيف": "lightmotif.lib.Motif",
    "مكتبة_ليب_ميم_موتيف": "lightmotif.lib.MemeMotif",
    "مكتبة_ليب_هيت": "lightmotif.lib.Hit",
    "مكتبة_ليب_ونيبروب_موتيف": "lightmotif.lib.UniprobeMotif",
    "مكتبة_ليب_ويغت_ماتريكس": "lightmotif.lib.WeightMatrix",
    "مكتبة_ليب_ويغت_ماتريكس_سجل_ودس": "lightmotif.lib.WeightMatrix.log_odds",
    "مكتبة_ليب_ينكوديد_تسلسل": "lightmotif.lib.EncodedSequence",
    "مكتبة_ليب_ينكوديد_تسلسل_انسخ": "lightmotif.lib.EncodedSequence.copy",
    "مكتبة_ليب_ينكوديد_تسلسل_ستريب": "lightmotif.lib.EncodedSequence.stripe",
}

LIGHTMOTIF_CONSTS = {
    "مكتبة_ليب_AVX2_سوبورتيد": "lightmotif.lib.AVX2_SUPPORTED",
    "مكتبة_ليب_ليميتيد_API": "lightmotif.lib.LIMITED_API",
}

IMPORT_MODULES = ['lightmotif', 'lightmotif.lib']
IMPORT_CHECK = r"(?<![\w.])(?:lightmotif)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIGHTMOTIF_HELP = [
    "# lightmotif - مكتبة lightmotif للغة APL",
]

_LIGHTMOTIF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lightmotif_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIGHTMOTIF_CONSTS:
        return LIGHTMOTIF_CONSTS[word]
    if word in LIGHTMOTIF_FUNCS:
        return LIGHTMOTIF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIGHTMOTIF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIGHTMOTIF_TOKEN.sub(_lightmotif_replace, text)

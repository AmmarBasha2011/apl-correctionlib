"""مولّد تلقائياً — مكتبة correctionlib لـ APL.

مكتبة correctionlib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية correctionlib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CORRECTIONLIB_FUNCS = {
    "كوريكتيونليب_JSON_ينكودير_JSON_ينكودير": "correctionlib.JSONEncoder.JSONEncoder",
    "كوريكتيونليب_JSON_ينكودير_JSON_ينكودير_ينكود": "correctionlib.JSONEncoder.JSONEncoder.encode",
    "كوريكتيونليب_JSON_ينكودير_اكتب": "correctionlib.JSONEncoder.write",
    "كوريكتيونليب_JSON_ينكودير_دومبس": "correctionlib.JSONEncoder.dumps",
    "كوريكتيونليب_بيندينج_ريجيستير_بيروت_بيندينج": "correctionlib.binding.register_pyroot_binding",
    "كوريكتيونليب_ستشيماف_1_بينينج": "correctionlib.schemav1.Binning",
    "كوريكتيونليب_ستشيماف_1_فاريابل": "correctionlib.schemav1.Variable",
    "كوريكتيونليب_ستشيماف_1_فورمولا": "correctionlib.schemav1.Formula",
    "كوريكتيونليب_ستشيماف_1_كاتيجوري": "correctionlib.schemav1.Category",
    "كوريكتيونليب_ستشيماف_1_كوريكتيون": "correctionlib.schemav1.Correction",
    "كوريكتيونليب_ستشيماف_1_كوريكتيون_ضبط": "correctionlib.schemav1.CorrectionSet",
    "كوريكتيونليب_ستشيماف_1_موديل": "correctionlib.schemav1.Model",
    "كوريكتيونليب_ستشيماف_1_مولتي_بينينج": "correctionlib.schemav1.MultiBinning",
    "كوريكتيونليب_ستشيماف_2_LWTNN": "correctionlib.schemav2.LWTNN",
    "كوريكتيونليب_ستشيماف_2_LWTNN_ستشيما": "correctionlib.schemav2.LWTNNSchema",
    "كوريكتيونليب_ستشيماف_2_LWTNN_ينبوت": "correctionlib.schemav2.LWTNNInput",
    "كوريكتيونليب_ستشيماف_2_بينينج": "correctionlib.schemav2.Binning",
    "كوريكتيونليب_ستشيماف_2_بينينج_فاليدات_كونتينت": "correctionlib.schemav2.Binning.validate_content",
    "كوريكتيونليب_ستشيماف_2_ترانسفورم": "correctionlib.schemav2.Transform",
    "كوريكتيونليب_ستشيماف_2_فاريابل": "correctionlib.schemav2.Variable",
    "كوريكتيونليب_ستشيماف_2_فاليدات_نونونيفورم_يدجيس": "correctionlib.schemav2.validate_nonuniform_edges",
    "كوريكتيونليب_ستشيماف_2_فورمولا": "correctionlib.schemav2.Formula",
    "كوريكتيونليب_ستشيماف_2_فورمولا_ريف": "correctionlib.schemav2.FormulaRef",
    "كوريكتيونليب_ستشيماف_2_كاتيجوري": "correctionlib.schemav2.Category",
    "كوريكتيونليب_ستشيماف_2_كاتيجوري_عنصر": "correctionlib.schemav2.CategoryItem",
    "كوريكتيونليب_ستشيماف_2_كاتيجوري_فاليدات_كونتينت": "correctionlib.schemav2.Category.validate_content",
    "كوريكتيونليب_ستشيماف_2_كوريكتيون": "correctionlib.schemav2.Correction",
    "كوريكتيونليب_ستشيماف_2_كوريكتيون_إلى_يفالواتور": "correctionlib.schemav2.Correction.to_evaluator",
    "كوريكتيونليب_ستشيماف_2_كوريكتيون_تشيك_ينبوت_ناميس": "correctionlib.schemav2.Correction.check_input_names",
    "كوريكتيونليب_ستشيماف_2_كوريكتيون_سوماري": "correctionlib.schemav2.Correction.summary",
    "كوريكتيونليب_ستشيماف_2_كوريكتيون_ضبط": "correctionlib.schemav2.CorrectionSet",
    "كوريكتيونليب_ستشيماف_2_كوريكتيون_ضبط_إلى_يفالواتور": "correctionlib.schemav2.CorrectionSet.to_evaluator",
    "كوريكتيونليب_ستشيماف_2_كوريكتيون_ضبط_فاليدات_كوريكتيونس": "correctionlib.schemav2.CorrectionSet.validate_corrections",
    "كوريكتيونليب_ستشيماف_2_كوريكتيون_ضبط_فاليدات_كومباوند": "correctionlib.schemav2.CorrectionSet.validate_compound",
    "كوريكتيونليب_ستشيماف_2_كوريكتيون_فاليدات_اوتبوت": "correctionlib.schemav2.Correction.validate_output",
    "كوريكتيونليب_ستشيماف_2_كومباوند_كوريكتيون": "correctionlib.schemav2.CompoundCorrection",
    "كوريكتيونليب_ستشيماف_2_موديل": "correctionlib.schemav2.Model",
    "كوريكتيونليب_ستشيماف_2_مولتي_بينينج": "correctionlib.schemav2.MultiBinning",
    "كوريكتيونليب_ستشيماف_2_مولتي_بينينج_فاليدات_كونتينت": "correctionlib.schemav2.MultiBinning.validate_content",
    "كوريكتيونليب_ستشيماف_2_هاش_PRNG": "correctionlib.schemav2.HashPRNG",
    "كوريكتيونليب_ستشيماف_2_هاش_PRNG_فاليدات_ديستريبوتيون": "correctionlib.schemav2.HashPRNG.validate_distribution",
    "كوريكتيونليب_ستشيماف_2_والك_كونتينت": "correctionlib.schemav2.walk_content",
    "كوريكتيونليب_ستشيماف_2_ونيفورم_بينينج": "correctionlib.schemav2.UniformBinning",
    "كوريكتيونليب_ستشيماف_2_ونيفورم_بينينج_فاليدات_ن": "correctionlib.schemav2.UniformBinning.validate_n",
    "كوريكتيونليب_ستشيماف_2_ونيفورم_بينينج_فاليدات_يدجيس": "correctionlib.schemav2.UniformBinning.validate_edges",
    "كوريكتيونليب_كلي_إعداد": "correctionlib.cli.config",
    "كوريكتيونليب_كلي_سوماري": "correctionlib.cli.summary",
    "كوريكتيونليب_كلي_سيتوب_إعداد": "correctionlib.cli.setup_config",
    "كوريكتيونليب_كلي_سيتوب_سوماري": "correctionlib.cli.setup_summary",
    "كوريكتيونليب_كلي_سيتوب_فاليدات": "correctionlib.cli.setup_validate",
    "كوريكتيونليب_كلي_سيتوب_ميرج": "correctionlib.cli.setup_merge",
    "كوريكتيونليب_كلي_فاليدات": "correctionlib.cli.validate",
    "كوريكتيونليب_كلي_ميرج": "correctionlib.cli.merge",
    "كوريكتيونليب_كلي_مين": "correctionlib.cli.main",
    "كوريكتيونليب_كونفيرت_فروم_هيستوجرام": "correctionlib.convert.from_histogram",
    "كوريكتيونليب_كونفيرت_فروم_وبروت_T_هكس": "correctionlib.convert.from_uproot_THx",
    "كوريكتيونليب_كونفيرت_ندبوليفيت": "correctionlib.convert.ndpolyfit",
    "كوريكتيونليب_هيغليفيل_افتح_اوتو": "correctionlib.highlevel.open_auto",
    "كوريكتيونليب_هيغليفيل_كوريكتيون": "correctionlib.highlevel.Correction",
    "كوريكتيونليب_هيغليفيل_كوريكتيون_ضبط": "correctionlib.highlevel.CorrectionSet",
    "كوريكتيونليب_هيغليفيل_كوريكتيون_ضبط_فروم_ملف": "correctionlib.highlevel.CorrectionSet.from_file",
    "كوريكتيونليب_هيغليفيل_كوريكتيون_ضبط_فروم_نص": "correctionlib.highlevel.CorrectionSet.from_string",
    "كوريكتيونليب_هيغليفيل_كوريكتيون_يفالوات": "correctionlib.highlevel.Correction.evaluate",
    "كوريكتيونليب_هيغليفيل_كومباوند_كوريكتيون": "correctionlib.highlevel.CompoundCorrection",
    "كوريكتيونليب_هيغليفيل_كومباوند_كوريكتيون_يفالوات": "correctionlib.highlevel.CompoundCorrection.evaluate",
    "كوريكتيونليب_هيغليفيل_موديل_اوتو": "correctionlib.highlevel.model_auto",
    "كوريكتيونليب_وتيل_ارتيفاكت_أساس_دير": "correctionlib.util.artifact_base_dir",
    "كوريكتيونليب_وتيل_ثيس_مودول_مسار": "correctionlib.util.this_module_path",
}

CORRECTIONLIB_CONSTS = {
    "كوريكتيونليب_ستشيماف_1_فيرسيون": "correctionlib.schemav1.VERSION",
    "كوريكتيونليب_ستشيماف_2_فيرسيون": "correctionlib.schemav2.VERSION",
    "كوريكتيونليب_ستشيماف_2_يجنور_FLOAT_INF": "correctionlib.schemav2.IGNORE_FLOAT_INF",
    "كوريكتيونليب_كونفيرت_TYPE_تشيكينج": "correctionlib.convert.TYPE_CHECKING",
    "كوريكتيونليب_هيغليفيل_TYPE_تشيكينج": "correctionlib.highlevel.TYPE_CHECKING",
}

IMPORT_MODULES = ['correctionlib', 'correctionlib.JSONEncoder', 'correctionlib.binding', 'correctionlib.cli', 'correctionlib.convert', 'correctionlib.highlevel', 'correctionlib.schemav1', 'correctionlib.schemav2', 'correctionlib.util']
IMPORT_CHECK = r"(?<![\w.])(?:correctionlib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CORRECTIONLIB_HELP = [
    "# correctionlib - مكتبة correctionlib للغة APL",
]

_CORRECTIONLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _correctionlib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CORRECTIONLIB_CONSTS:
        return CORRECTIONLIB_CONSTS[word]
    if word in CORRECTIONLIB_FUNCS:
        return CORRECTIONLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CORRECTIONLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CORRECTIONLIB_TOKEN.sub(_correctionlib_replace, text)

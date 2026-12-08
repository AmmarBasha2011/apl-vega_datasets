"""مولّد تلقائياً — مكتبة vega_datasets لـ APL.

مكتبة vega_datasets للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vega_datasets، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VEGA_DATASETS_FUNCS = {
    "فيجا_داتاسيتس_كور_LA_ريوتس": "vega_datasets.core.LARiots",
    "فيجا_داتاسيتس_كور_SF_تيمبس": "vega_datasets.core.SFTemps",
    "فيجا_داتاسيتس_كور_US_10M": "vega_datasets.core.US_10M",
    "فيجا_داتاسيتس_كور_ZIP_كوديس": "vega_datasets.core.ZIPCodes",
    "فيجا_داتاسيتس_كور_بيانات_لودير": "vega_datasets.core.DataLoader",
    "فيجا_داتاسيتس_كور_بيانات_لودير_قائمة_داتاسيتس": "vega_datasets.core.DataLoader.list_datasets",
    "فيجا_داتاسيتس_كور_جيثوب": "vega_datasets.core.Github",
    "فيجا_داتاسيتس_كور_داتاسيت": "vega_datasets.core.Dataset",
    "فيجا_داتاسيتس_كور_داتاسيت_راو": "vega_datasets.core.Dataset.raw",
    "فيجا_داتاسيتس_كور_داتاسيت_قائمة_داتاسيتس": "vega_datasets.core.Dataset.list_datasets",
    "فيجا_داتاسيتس_كور_داتاسيت_قائمة_لوكال_داتاسيتس": "vega_datasets.core.Dataset.list_local_datasets",
    "فيجا_داتاسيتس_كور_داتاسيت_ينيت": "vega_datasets.core.Dataset.init",
    "فيجا_داتاسيتس_كور_سب_500": "vega_datasets.core.Sp500",
    "فيجا_داتاسيتس_كور_ستوكس": "vega_datasets.core.Stocks",
    "فيجا_داتاسيتس_كور_سيتل_تيمبس": "vega_datasets.core.SeattleTemps",
    "فيجا_داتاسيتس_كور_سيتل_ويثير": "vega_datasets.core.SeattleWeather",
    "فيجا_داتاسيتس_كور_كارس": "vega_datasets.core.Cars",
    "فيجا_داتاسيتس_كور_كليمات": "vega_datasets.core.Climate",
    "فيجا_داتاسيتس_كور_لوكال_بيانات_لودير": "vega_datasets.core.LocalDataLoader",
    "فيجا_داتاسيتس_كور_لوكال_بيانات_لودير_قائمة_داتاسيتس": "vega_datasets.core.LocalDataLoader.list_datasets",
    "فيجا_داتاسيتس_كور_ميسيرابليس": "vega_datasets.core.Miserables",
    "فيجا_داتاسيتس_كور_ورلد_110M": "vega_datasets.core.World_110M",
    "فيجا_داتاسيتس_كور_ونيمبلويمينت_اكروس_يندوستريس": "vega_datasets.core.UnemploymentAcrossIndustries",
    "فيجا_داتاسيتس_كور_يوا_يليكتريسيتي": "vega_datasets.core.IowaElectricity",
    "فيجا_داتاسيتس_وتيلس_كونيكتيون_وك": "vega_datasets.utils.connection_ok",
}

VEGA_DATASETS_CONSTS = {
    "فيجا_داتاسيتس_كور_ساورك_TAG": "vega_datasets.core.SOURCE_TAG",
}

IMPORT_MODULES = ['vega_datasets', 'vega_datasets.core', 'vega_datasets.utils']
IMPORT_CHECK = r"(?<![\w.])(?:vega_datasets)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VEGA_DATASETS_HELP = [
    "# vega_datasets - مكتبة vega_datasets للغة APL",
]

_VEGA_DATASETS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vega_datasets_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VEGA_DATASETS_CONSTS:
        return VEGA_DATASETS_CONSTS[word]
    if word in VEGA_DATASETS_FUNCS:
        return VEGA_DATASETS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VEGA_DATASETS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VEGA_DATASETS_TOKEN.sub(_vega_datasets_replace, text)

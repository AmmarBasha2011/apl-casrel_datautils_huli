"""مولّد تلقائياً — مكتبة casrel_datautils_huli لـ APL.

مكتبة casrel_datautils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية casrel_datautils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CASREL_DATAUTILS_HULI_FUNCS = {
    "كاسريل_داتاوتيلس_أساس_كونف_أساس_إعداد": "casrel_datautils.Base_Conf.BaseConfig",
    "كاسريل_داتاوتيلس_بروسيس_إنشاء_لابيل": "casrel_datautils.process.create_label",
    "كاسريل_داتاوتيلس_بروسيس_جد_رأس_يدكس": "casrel_datautils.process.find_head_idx",
    "كاسريل_داتاوتيلس_بروسيس_سينجل_عينة_بروسيس": "casrel_datautils.process.single_sample_process",
    "كاسريل_داتاوتيلس_بروسيس_كولات_فن": "casrel_datautils.process.collate_fn",
    "كاسريل_داتاوتيلس_بروسيس_كونفيرت_سكور_إلى_زيرو_واحد": "casrel_datautils.process.convert_score_to_zero_one",
    "كاسريل_داتاوتيلس_بروسيس_يكستراكت_سوب": "casrel_datautils.process.extract_sub",
    "كاسريل_داتاوتيلس_بروسيس_يكستراكت_وبج_اند_ريل": "casrel_datautils.process.extract_obj_and_rel",
    "كاسريل_داتاوتيلس_بيانات_لودير_جلب_داتالودير": "casrel_datautils.data_loader.get_dataloader",
    "كاسريل_داتاوتيلس_بيانات_لودير_مي_داتاسيت": "casrel_datautils.data_loader.MyDataset",
    "كاسريل_داتاوتيلس_جديد_بيانات_بروسيسور_جد_رأس_يدكس": "casrel_datautils.new_data_processor.find_head_idx",
    "كاسريل_داتاوتيلس_جديد_بيانات_بروسيسور_كاسريل_داتاسيت": "casrel_datautils.new_data_processor.CasrelDataset",
    "كاسريل_داتاوتيلس_جديد_بيانات_بروسيسور_كولات_فن": "casrel_datautils.new_data_processor.collate_fn",
    "كاسريل_داتاوتيلس_كاسريل_موديل_كاسريل_موديل": "casrel_datautils.casrel_model.CasrelModel",
    "كاسريل_داتاوتيلس_كاسريل_موديل_كاسريل_موديل_فوروارد": "casrel_datautils.casrel_model.CasrelModel.forward",
    "كاسريل_داتاوتيلس_كاسريل_موديل_كاسريل_موديل_كومبوت_لوس": "casrel_datautils.casrel_model.CasrelModel.compute_loss",
}

CASREL_DATAUTILS_HULI_CONSTS = {
}

IMPORT_MODULES = ['casrel_datautils', 'casrel_datautils.Base_Conf', 'casrel_datautils.casrel_model', 'casrel_datautils.data_loader', 'casrel_datautils.new_data_processor', 'casrel_datautils.process']
IMPORT_CHECK = r"(?<![\w.])(?:casrel_datautils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CASREL_DATAUTILS_HULI_HELP = [
    "# casrel_datautils_huli - مكتبة casrel_datautils للغة APL",
]

_CASREL_DATAUTILS_HULI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _casrel_datautils_huli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CASREL_DATAUTILS_HULI_CONSTS:
        return CASREL_DATAUTILS_HULI_CONSTS[word]
    if word in CASREL_DATAUTILS_HULI_FUNCS:
        return CASREL_DATAUTILS_HULI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CASREL_DATAUTILS_HULI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CASREL_DATAUTILS_HULI_TOKEN.sub(_casrel_datautils_huli_replace, text)

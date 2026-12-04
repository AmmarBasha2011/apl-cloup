"""مولّد تلقائياً — مكتبة cloup لـ APL.

مكتبة cloup للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cloup، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLOUP_FUNCS = {
    "كلاوب_أنواع_دير_مسار": "cloup.types.dir_path",
    "كلاوب_أنواع_مسار": "cloup.types.path",
    "كلاوب_أنواع_ملف_مسار": "cloup.types.file_path",
    "كلاوب_ستيلينج_ستيل": "cloup.styling.Style",
    "كلاوب_ستيلينج_كولور": "cloup.styling.Color",
    "كلاوب_ستيلينج_هيلب_ثيم": "cloup.styling.HelpTheme",
    "كلاوب_ستيلينج_هيلب_ثيم_الياس": "cloup.styling.HelpTheme.alias",
    "كلاوب_ستيلينج_هيلب_ثيم_دارك": "cloup.styling.HelpTheme.dark",
    "كلاوب_ستيلينج_هيلب_ثيم_سيكتيون_هيلب": "cloup.styling.HelpTheme.section_help",
    "كلاوب_ستيلينج_هيلب_ثيم_كول_1": "cloup.styling.HelpTheme.col1",
    "كلاوب_ستيلينج_هيلب_ثيم_كول_2": "cloup.styling.HelpTheme.col2",
    "كلاوب_ستيلينج_هيلب_ثيم_كوماند_هيلب": "cloup.styling.HelpTheme.command_help",
    "كلاوب_ستيلينج_هيلب_ثيم_كونسترينت": "cloup.styling.HelpTheme.constraint",
    "كلاوب_ستيلينج_هيلب_ثيم_ليغت": "cloup.styling.HelpTheme.light",
    "كلاوب_ستيلينج_هيلب_ثيم_هيدينج": "cloup.styling.HelpTheme.heading",
    "كلاوب_ستيلينج_هيلب_ثيم_ويث": "cloup.styling.HelpTheme.with_",
    "كلاوب_ستيلينج_هيلب_ثيم_يبيلوج": "cloup.styling.HelpTheme.epilog",
    "كلاوب_ستيلينج_هيلب_ثيم_ينفوكيد_كوماند": "cloup.styling.HelpTheme.invoked_command",
    "كلاوب_فورماتينج_سيب_جلب_إجمالي_ويدث": "cloup.formatting.sep.get_total_width",
    "كلاوب_فورماتينج_سيب_رو_سيب_بوليسي": "cloup.formatting.sep.RowSepPolicy",
    "كلاوب_فورماتينج_سيب_رو_سيب_شرط": "cloup.formatting.sep.RowSepCondition",
    "كلاوب_فورماتينج_سيب_رو_سيب_يف": "cloup.formatting.sep.RowSepIf",
    "كلاوب_فورماتينج_سيب_سيب_جينيراتور": "cloup.formatting.sep.SepGenerator",
    "كلاوب_فورماتينج_سيب_عدد_مولتيلين_روس": "cloup.formatting.sep.count_multiline_rows",
    "كلاوب_فورماتينج_سيب_مولتيلين_روس_ار_عند_ليست": "cloup.formatting.sep.multiline_rows_are_at_least",
    "كلاوب_فورماتينج_سيب_هلين": "cloup.formatting.sep.Hline",
    "كلاوب_كونسترينتس_كومون_اربط_بارام_لابيلس": "cloup.constraints.common.join_param_labels",
    "كلاوب_كونسترينتس_كومون_اربط_ويث_اند": "cloup.constraints.common.join_with_and",
    "كلاوب_كونسترينتس_كومون_بارام_قيمة_حسب_اسم": "cloup.constraints.common.param_value_by_name",
    "كلاوب_كونسترينتس_كومون_بارام_قيمة_هل_ضبط": "cloup.constraints.common.param_value_is_set",
    "كلاوب_كونسترينتس_كومون_بارام_لابيل_حسب_اسم": "cloup.constraints.common.param_label_by_name",
    "كلاوب_كونسترينتس_كومون_جلب_بارام_اسم": "cloup.constraints.common.get_param_name",
    "كلاوب_كونسترينتس_كومون_جلب_بارام_لابيل": "cloup.constraints.common.get_param_label",
    "كلاوب_كونسترينتس_كومون_جلب_بارام_لابيلس": "cloup.constraints.common.get_param_labels",
    "كلاوب_كونسترينتس_كومون_جلب_بارامس_وهوس_قيمة_هل_ضبط": "cloup.constraints.common.get_params_whose_value_is_set",
    "كلاوب_كونسترينتس_كومون_جلب_ريكويريد_بارامس": "cloup.constraints.common.get_required_params",
    "كلاوب_كونسترينتس_كومون_فورمات_بارام": "cloup.constraints.common.format_param",
    "كلاوب_كونسترينتس_كومون_فورمات_بارام_قائمة": "cloup.constraints.common.format_param_list",
    "كلاوب_كونسترينتس_كونديتيونس_أي_ضبط": "cloup.constraints.conditions.AnySet",
    "كلاوب_كونسترينتس_كونديتيونس_أي_ضبط_ديسكريبتيون": "cloup.constraints.conditions.AnySet.description",
    "كلاوب_كونسترينتس_كونديتيونس_أي_ضبط_نيجاتيد_ديسكريبتيون": "cloup.constraints.conditions.AnySet.negated_description",
    "كلاوب_كونسترينتس_كونديتيونس_كل_ضبط": "cloup.constraints.conditions.AllSet",
    "كلاوب_كونسترينتس_كونديتيونس_كل_ضبط_ديسكريبتيون": "cloup.constraints.conditions.AllSet.description",
    "كلاوب_كونسترينتس_كونديتيونس_كل_ضبط_نيجاتيد_ديسكريبتيون": "cloup.constraints.conditions.AllSet.negated_description",
    "كلاوب_كونسترينتس_كونديتيونس_محمول": "cloup.constraints.conditions.Predicate",
    "كلاوب_كونسترينتس_كونديتيونس_محمول_ديسك": "cloup.constraints.conditions.Predicate.desc",
    "كلاوب_كونسترينتس_كونديتيونس_محمول_ديسكريبتيون": "cloup.constraints.conditions.Predicate.description",
    "كلاوب_كونسترينتس_كونديتيونس_محمول_نيج_ديسك": "cloup.constraints.conditions.Predicate.neg_desc",
    "كلاوب_كونسترينتس_كونديتيونس_محمول_نيجاتيد": "cloup.constraints.conditions.Predicate.negated",
    "كلاوب_كونسترينتس_كونديتيونس_محمول_نيجاتيد_ديسكريبتيون": "cloup.constraints.conditions.Predicate.negated_description",
    "كلاوب_كونسترينتس_كونديتيونس_نوت": "cloup.constraints.conditions.Not",
    "كلاوب_كونسترينتس_كونديتيونس_نوت_ديسكريبتيون": "cloup.constraints.conditions.Not.description",
    "كلاوب_كونسترينتس_كونديتيونس_نوت_نيجاتيد_ديسكريبتيون": "cloup.constraints.conditions.Not.negated_description",
    "كلاوب_كونسترينتس_كونديتيونس_هل_ضبط": "cloup.constraints.conditions.IsSet",
    "كلاوب_كونسترينتس_كونديتيونس_هل_ضبط_ديسكريبتيون": "cloup.constraints.conditions.IsSet.description",
    "كلاوب_كونسترينتس_كونديتيونس_هل_ضبط_نيجاتيد_ديسكريبتيون": "cloup.constraints.conditions.IsSet.negated_description",
    "كلاوب_كونسترينتس_كونديتيونس_يكوال": "cloup.constraints.conditions.Equal",
    "كلاوب_كونسترينتس_كونديتيونس_يكوال_ديسكريبتيون": "cloup.constraints.conditions.Equal.description",
    "كلاوب_كونسترينتس_كونديتيونس_يكوال_نيجاتيد_ديسكريبتيون": "cloup.constraints.conditions.Equal.negated_description",
    "كلاوب_كونسترينتس_يكسيبتيونس_افتراضي_كونسترينت_خطأ": "cloup.constraints.exceptions.default_constraint_error",
    "كلاوب_كونسترينتس_يكسيبتيونس_كونسترينت_فيولاتيد": "cloup.constraints.exceptions.ConstraintViolated",
    "كلاوب_كونسترينتس_يكسيبتيونس_كونسترينت_فيولاتيد_افتراضي": "cloup.constraints.exceptions.ConstraintViolated.default",
    "كلاوب_كونسترينتس_يكسيبتيونس_ونساتيسفيابل_كونسترينت": "cloup.constraints.exceptions.UnsatisfiableConstraint",
}

CLOUP_CONSTS = {
    "كلاوب_TYPE_تشيكينج": "cloup.TYPE_CHECKING",
    "كلاوب_كونسترينتس_يكسيبتيونس_TYPE_تشيكينج": "cloup.constraints.exceptions.TYPE_CHECKING",
}

IMPORT_MODULES = ['cloup', 'cloup.constraints.common', 'cloup.constraints.conditions', 'cloup.constraints.exceptions', 'cloup.formatting.sep', 'cloup.styling', 'cloup.types']
IMPORT_CHECK = r"(?<![\w.])(?:cloup)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLOUP_HELP = [
    "# cloup - مكتبة cloup للغة APL",
]

_CLOUP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cloup_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLOUP_CONSTS:
        return CLOUP_CONSTS[word]
    if word in CLOUP_FUNCS:
        return CLOUP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLOUP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLOUP_TOKEN.sub(_cloup_replace, text)

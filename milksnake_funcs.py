"""مولّد تلقائياً — مكتبة milksnake لـ APL.

مكتبة milksnake للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية milksnake، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MILKSNAKE_FUNCS = {
    "ميلكسناك_سيتوبتولس_يكست_باتش_ونيفيرسال_وهيل": "milksnake.setuptools_ext.patch_universal_wheel",
    "ميلكسناك_سيتوبتولس_يكست_بويلد_ستيب": "milksnake.setuptools_ext.BuildStep",
    "ميلكسناك_سيتوبتولس_يكست_بويلد_ستيب_بريبار_بويلد": "milksnake.setuptools_ext.BuildStep.prepare_build",
    "ميلكسناك_سيتوبتولس_يكست_جلب_رتلد_أعلام": "milksnake.setuptools_ext.get_rtld_flags",
    "ميلكسناك_سيتوبتولس_يكست_سبيك": "milksnake.setuptools_ext.Spec",
    "ميلكسناك_سيتوبتولس_يكست_سبيك_أضف_بويلد_ستيب": "milksnake.setuptools_ext.Spec.add_build_step",
    "ميلكسناك_سيتوبتولس_يكست_سبيك_أضف_بويلد_فونك": "milksnake.setuptools_ext.Spec.add_build_func",
    "ميلكسناك_سيتوبتولس_يكست_سبيك_أضف_كفي_مودول": "milksnake.setuptools_ext.Spec.add_cffi_module",
    "ميلكسناك_سيتوبتولس_يكست_سبيك_أضف_يكستيرنال_بويلد": "milksnake.setuptools_ext.Spec.add_external_build",
    "ميلكسناك_سيتوبتولس_يكست_سبيك_بريبار_بويلد": "milksnake.setuptools_ext.Spec.prepare_build",
    "ميلكسناك_سيتوبتولس_يكست_كفي_مودول_بويلد_ستيب": "milksnake.setuptools_ext.CffiModuleBuildStep",
    "ميلكسناك_سيتوبتولس_يكست_كفي_مودول_بويلد_ستيب_بريبار_بويلد": "milksnake.setuptools_ext.CffiModuleBuildStep.prepare_build",
    "ميلكسناك_سيتوبتولس_يكست_كفي_مودول_بويلد_ستيب_جلب_هيدير_ساورك": "milksnake.setuptools_ext.CffiModuleBuildStep.get_header_source",
    "ميلكسناك_سيتوبتولس_يكست_ميلكسناك_تاسكس": "milksnake.setuptools_ext.milksnake_tasks",
    "ميلكسناك_سيتوبتولس_يكست_ميلكسناك_ونيفيرسال": "milksnake.setuptools_ext.milksnake_universal",
    "ميلكسناك_سيتوبتولس_يكست_يكستيرنال_بويلد_ستيب": "milksnake.setuptools_ext.ExternalBuildStep",
    "ميلكسناك_سيتوبتولس_يكست_يكستيرنال_بويلد_ستيب_بريبار_بويلد": "milksnake.setuptools_ext.ExternalBuildStep.prepare_build",
    "ميلكسناك_سيتوبتولس_يكست_يكستيرنال_بويلد_ستيب_جد_ديليب": "milksnake.setuptools_ext.ExternalBuildStep.find_dylib",
    "ميلكسناك_سيتوبتولس_يكست_يكستيرنال_بويلد_ستيب_جد_هيدير": "milksnake.setuptools_ext.ExternalBuildStep.find_header",
    "ميلكسناك_في_ماك_في": "milksnake.ffi.make_ffi",
}

MILKSNAKE_CONSTS = {
    "ميلكسناك_سيتوبتولس_يكست_BUILD_PY": "milksnake.setuptools_ext.BUILD_PY",
    "ميلكسناك_سيتوبتولس_يكست_EMPTY_C": "milksnake.setuptools_ext.EMPTY_C",
    "ميلكسناك_سيتوبتولس_يكست_مودول_PY": "milksnake.setuptools_ext.MODULE_PY",
    "ميلكسناك_في_PY2": "milksnake.ffi.PY2",
}

IMPORT_MODULES = ['milksnake', 'milksnake.ffi', 'milksnake.setuptools_ext']
IMPORT_CHECK = r"(?<![\w.])(?:milksnake)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MILKSNAKE_HELP = [
    "# milksnake - مكتبة milksnake للغة APL",
]

_MILKSNAKE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _milksnake_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MILKSNAKE_CONSTS:
        return MILKSNAKE_CONSTS[word]
    if word in MILKSNAKE_FUNCS:
        return MILKSNAKE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MILKSNAKE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MILKSNAKE_TOKEN.sub(_milksnake_replace, text)

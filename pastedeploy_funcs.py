"""مولّد تلقائياً — مكتبة pastedeploy لـ APL.

مكتبة paste للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية paste، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PASTEDEPLOY_FUNCS = {
    "باست_ديبلوي_إعداد_إعداد_ميدليوار": "paste.deploy.config.ConfigMiddleware",
    "باست_ديبلوي_إعداد_بريفيكس_ميدليوار": "paste.deploy.config.PrefixMiddleware",
    "باست_ديبلوي_إعداد_ديسباتشينج_إعداد": "paste.deploy.config.DispatchingConfig",
    "باست_ديبلوي_إعداد_ديسباتشينج_إعداد_اسحب_بروسيس_إعداد": "paste.deploy.config.DispatchingConfig.pop_process_config",
    "باست_ديبلوي_إعداد_ديسباتشينج_إعداد_اسحب_ثريد_إعداد": "paste.deploy.config.DispatchingConfig.pop_thread_config",
    "باست_ديبلوي_إعداد_ديسباتشينج_إعداد_بوش_بروسيس_إعداد": "paste.deploy.config.DispatchingConfig.push_process_config",
    "باست_ديبلوي_إعداد_ديسباتشينج_إعداد_بوش_ثريد_إعداد": "paste.deploy.config.DispatchingConfig.push_thread_config",
    "باست_ديبلوي_إعداد_ديسباتشينج_إعداد_كورينت_كونف": "paste.deploy.config.DispatchingConfig.current_conf",
    "باست_ديبلوي_إعداد_لوكال_قاموس": "paste.deploy.config.local_dict",
    "باست_ديبلوي_إعداد_ماك_إعداد_صفّي": "paste.deploy.config.make_config_filter",
    "باست_ديبلوي_إعداد_ماك_بريفيكس_ميدليوار": "paste.deploy.config.make_prefix_middleware",
    "باست_ديبلوي_كونفيرتيرس_اسبول": "paste.deploy.converters.asbool",
    "باست_ديبلوي_كونفيرتيرس_اسليست": "paste.deploy.converters.aslist",
    "باست_ديبلوي_كونفيرتيرس_اسينت": "paste.deploy.converters.asint",
    "باست_ديبلوي_لودوسجي_إعداد_لودير": "paste.deploy.loadwsgi.ConfigLoader",
    "باست_ديبلوي_لودوسجي_إعداد_لودير_جد_إعداد_سيكتيون": "paste.deploy.loadwsgi.ConfigLoader.find_config_section",
    "باست_ديبلوي_لودوسجي_إعداد_لودير_جلب_كونتيكست": "paste.deploy.loadwsgi.ConfigLoader.get_context",
    "باست_ديبلوي_لودوسجي_إعداد_لودير_حدّث_ديفاولتس": "paste.deploy.loadwsgi.ConfigLoader.update_defaults",
    "باست_ديبلوي_لودوسجي_ابكونفيج": "paste.deploy.loadwsgi.appconfig",
    "باست_ديبلوي_لودوسجي_اتر_قاموس": "paste.deploy.loadwsgi.AttrDict",
    "باست_ديبلوي_لودوسجي_جد_ينتري_بوينت": "paste.deploy.loadwsgi.find_entry_point",
    "باست_ديبلوي_لودوسجي_فونك_لودير": "paste.deploy.loadwsgi.FuncLoader",
    "باست_ديبلوي_لودوسجي_فونك_لودير_جلب_كونتيكست": "paste.deploy.loadwsgi.FuncLoader.get_context",
    "باست_ديبلوي_لودوسجي_لوداب": "paste.deploy.loadwsgi.loadapp",
    "باست_ديبلوي_لودوسجي_لودسيرفير": "paste.deploy.loadwsgi.loadserver",
    "باست_ديبلوي_لودوسجي_لودفيلتير": "paste.deploy.loadwsgi.loadfilter",
    "باست_ديبلوي_لودوسجي_لودكونتيكست": "paste.deploy.loadwsgi.loadcontext",
    "باست_ديبلوي_لودوسجي_لودوبج": "paste.deploy.loadwsgi.loadobj",
    "باست_ديبلوي_لودوسجي_لودير_كونتيكست": "paste.deploy.loadwsgi.LoaderContext",
    "باست_ديبلوي_لودوسجي_لودير_كونتيكست_إعداد": "paste.deploy.loadwsgi.LoaderContext.config",
    "باست_ديبلوي_لودوسجي_لودير_كونتيكست_إنشاء": "paste.deploy.loadwsgi.LoaderContext.create",
    "باست_ديبلوي_لودوسجي_نيسير_إعداد_بارسير": "paste.deploy.loadwsgi.NicerConfigParser",
    "باست_ديبلوي_لودوسجي_نيسير_إعداد_بارسير_ديفاولتس": "paste.deploy.loadwsgi.NicerConfigParser.defaults",
    "باست_ديبلوي_لودوسجي_يج_لودير": "paste.deploy.loadwsgi.EggLoader",
    "باست_ديبلوي_لودوسجي_يج_لودير_جد_يج_ينتري_بوينت": "paste.deploy.loadwsgi.EggLoader.find_egg_entry_point",
    "باست_ديبلوي_لودوسجي_يج_لودير_جلب_كونتيكست": "paste.deploy.loadwsgi.EggLoader.get_context",
    "باست_ديبلوي_وتيل_فيكس_استدعاء": "paste.deploy.util.fix_call",
    "باست_ديبلوي_وتيل_فيكس_نوع_خطأ": "paste.deploy.util.fix_type_error",
    "باست_ديبلوي_وتيل_لوكوب_وبجيكت": "paste.deploy.util.lookup_object",
}

PASTEDEPLOY_CONSTS = {
}

IMPORT_MODULES = ['paste', 'paste.deploy.config', 'paste.deploy.converters', 'paste.deploy.loadwsgi', 'paste.deploy.util']
IMPORT_CHECK = r"(?<![\w.])(?:paste)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PASTEDEPLOY_HELP = [
    "# pastedeploy - مكتبة paste للغة APL",
]

_PASTEDEPLOY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pastedeploy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PASTEDEPLOY_CONSTS:
        return PASTEDEPLOY_CONSTS[word]
    if word in PASTEDEPLOY_FUNCS:
        return PASTEDEPLOY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PASTEDEPLOY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PASTEDEPLOY_TOKEN.sub(_pastedeploy_replace, text)

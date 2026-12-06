"""مولّد تلقائياً — مكتبة django_cprofile_middleware لـ APL.

مكتبة django_cprofile_middleware للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_cprofile_middleware، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_CPROFILE_MIDDLEWARE_FUNCS = {
    "دجانجو_كبروفيل_ميدليوار_تيست_ميدليوار_ميدليوار_تيست": "django_cprofile_middleware.test_middleware.MiddlewareTest",
    "دجانجو_كبروفيل_ميدليوار_تيست_ميدليوار_ميدليوار_تيست_تيست_بروفيل": "django_cprofile_middleware.test_middleware.MiddlewareTest.test_profile",
    "دجانجو_كبروفيل_ميدليوار_تيست_ميدليوار_ميدليوار_تيست_تيست_جلب_بارام_ريكويريد": "django_cprofile_middleware.test_middleware.MiddlewareTest.test_get_param_required",
    "دجانجو_كبروفيل_ميدليوار_تيست_ميدليوار_ميدليوار_تيست_تيست_دونلود_بروفيل": "django_cprofile_middleware.test_middleware.MiddlewareTest.test_download_profile",
    "دجانجو_كبروفيل_ميدليوار_تيست_ميدليوار_ميدليوار_تيست_تيست_ديبوج_ريكويريد": "django_cprofile_middleware.test_middleware.MiddlewareTest.test_debug_required",
    "دجانجو_كبروفيل_ميدليوار_تيست_ميدليوار_ميدليوار_تيست_تيست_ستاف_سيتينج_ستاف_وسير": "django_cprofile_middleware.test_middleware.MiddlewareTest.test_staff_setting_staff_user",
    "دجانجو_كبروفيل_ميدليوار_تيست_ميدليوار_ميدليوار_تيست_تيست_ستاف_سيتينج_نو_وسير": "django_cprofile_middleware.test_middleware.MiddlewareTest.test_staff_setting_no_user",
    "دجانجو_كبروفيل_ميدليوار_تيست_ميدليوار_ميدليوار_تيست_تيست_ستاف_سيتينج_نون_ستاف_وسير": "django_cprofile_middleware.test_middleware.MiddlewareTest.test_staff_setting_non_staff_user",
    "دجانجو_كبروفيل_ميدليوار_تيست_ميدليوار_ميدليوار_تيست_ضبط_وب": "django_cprofile_middleware.test_middleware.MiddlewareTest.setUp",
    "دجانجو_كبروفيل_ميدليوار_ميدليوار_بروفيلير_ميدليوار": "django_cprofile_middleware.middleware.ProfilerMiddleware",
    "دجانجو_كبروفيل_ميدليوار_ميدليوار_بروفيلير_ميدليوار_بروسيس_ريسبونس": "django_cprofile_middleware.middleware.ProfilerMiddleware.process_response",
    "دجانجو_كبروفيل_ميدليوار_ميدليوار_بروفيلير_ميدليوار_بروسيس_عرض": "django_cprofile_middleware.middleware.ProfilerMiddleware.process_view",
    "دجانجو_كبروفيل_ميدليوار_ميدليوار_بروفيلير_ميدليوار_كان": "django_cprofile_middleware.middleware.ProfilerMiddleware.can",
    "دجانجو_كبروفيل_ميدليوار_وتيلس_ميدليوار_ميكسين": "django_cprofile_middleware.utils.MiddlewareMixin",
}

DJANGO_CPROFILE_MIDDLEWARE_CONSTS = {
}

IMPORT_MODULES = ['django_cprofile_middleware', 'django_cprofile_middleware.middleware', 'django_cprofile_middleware.test_middleware', 'django_cprofile_middleware.utils']
IMPORT_CHECK = r"(?<![\w.])(?:django_cprofile_middleware)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_CPROFILE_MIDDLEWARE_HELP = [
    "# django_cprofile_middleware - مكتبة django_cprofile_middleware للغة APL",
]

_DJANGO_CPROFILE_MIDDLEWARE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_cprofile_middleware_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_CPROFILE_MIDDLEWARE_CONSTS:
        return DJANGO_CPROFILE_MIDDLEWARE_CONSTS[word]
    if word in DJANGO_CPROFILE_MIDDLEWARE_FUNCS:
        return DJANGO_CPROFILE_MIDDLEWARE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_CPROFILE_MIDDLEWARE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_CPROFILE_MIDDLEWARE_TOKEN.sub(_django_cprofile_middleware_replace, text)

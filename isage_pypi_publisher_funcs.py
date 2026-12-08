"""مولّد تلقائياً — مكتبة isage_pypi_publisher لـ APL.

مكتبة pypi_publisher للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pypi_publisher، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ISAGE_PYPI_PUBLISHER_FUNCS = {
    "بيبي_بوبليشير_ديتيكتور_ديتيكت_بويلد_سيستيم": "pypi_publisher.detector.detect_build_system",
    "بيبي_بوبليشير_كلي_برينت_فيرسيون": "pypi_publisher.cli.print_version",
    "بيبي_بوبليشير_كلي_بوبليش": "pypi_publisher.cli.publish",
    "بيبي_بوبليشير_كلي_بويلد": "pypi_publisher.cli.build",
    "بيبي_بوبليشير_كلي_بويلد_مانيلينوكس": "pypi_publisher.cli.build_manylinux",
    "بيبي_بوبليشير_كلي_جد_مونوريبو_باكاجيس": "pypi_publisher.cli.find_monorepo_packages",
    "بيبي_بوبليشير_كلي_قائمة_فيرسيونس": "pypi_publisher.cli.list_versions",
    "بيبي_بوبليشير_كلي_كومبيل": "pypi_publisher.cli.compile",
    "بيبي_بوبليشير_كلي_مين": "pypi_publisher.cli.main",
    "بيبي_بوبليشير_كلي_مين_رد_نداء": "pypi_publisher.cli.main_callback",
    "بيبي_بوبليشير_كلي_وبلود": "pypi_publisher.cli.upload",
    "بيبي_بوبليشير_كلي_ونينستال_هوكس": "pypi_publisher.cli.uninstall_hooks",
    "بيبي_بوبليشير_كلي_ينستال_هوكس": "pypi_publisher.cli.install_hooks",
    "بيبي_بوبليشير_كومبيلير_بيتيكود_كومبيلير": "pypi_publisher.compiler.BytecodeCompiler",
    "بيبي_بوبليشير_كومبيلير_بيتيكود_كومبيلير_بويلد_سديست": "pypi_publisher.compiler.BytecodeCompiler.build_sdist",
    "بيبي_بوبليشير_كومبيلير_بيتيكود_كومبيلير_بويلد_ونيفيرسال_وهيل": "pypi_publisher.compiler.BytecodeCompiler.build_universal_wheel",
    "بيبي_بوبليشير_كومبيلير_بيتيكود_كومبيلير_بويلد_وهيل": "pypi_publisher.compiler.BytecodeCompiler.build_wheel",
    "بيبي_بوبليشير_كومبيلير_بيتيكود_كومبيلير_كومبيل_باكاج": "pypi_publisher.compiler.BytecodeCompiler.compile_package",
    "بيبي_بوبليشير_كومبيلير_بيتيكود_كومبيلير_وبلود_وهيل": "pypi_publisher.compiler.BytecodeCompiler.upload_wheel",
    "بيبي_بوبليشير_كومبيلير_كومبيل_مولتيبل_باكاجيس": "pypi_publisher.compiler.compile_multiple_packages",
    "بيبي_بوبليشير_مانيلينوكس_بويلدير_مانيلينوكس_بويلدير": "pypi_publisher.manylinux_builder.ManylinuxBuilder",
    "بيبي_بوبليشير_مانيلينوكس_بويلدير_مانيلينوكس_بويلدير_بويلد_مانيلينوكس_وهيل": "pypi_publisher.manylinux_builder.ManylinuxBuilder.build_manylinux_wheel",
    "بيبي_بوبليشير_هوكس_ونينستال_جيت_هوكس": "pypi_publisher.hooks.uninstall_git_hooks",
    "بيبي_بوبليشير_هوكس_ينستال_جيت_هوكس": "pypi_publisher.hooks.install_git_hooks",
    "بيبي_بوبليشير_يكسيبتيونس_إعداد_خطأ": "pypi_publisher.exceptions.ConfigError",
    "بيبي_بوبليشير_يكسيبتيونس_بويلد_خطأ": "pypi_publisher.exceptions.BuildError",
    "بيبي_بوبليشير_يكسيبتيونس_بي_PI_بوبليشير_خطأ": "pypi_publisher.exceptions.PyPIPublisherError",
    "بيبي_بوبليشير_يكسيبتيونس_كومبيلاتيون_خطأ": "pypi_publisher.exceptions.CompilationError",
    "بيبي_بوبليشير_يكسيبتيونس_وبلود_خطأ": "pypi_publisher.exceptions.UploadError",
}

ISAGE_PYPI_PUBLISHER_CONSTS = {
    "بيبي_بوبليشير_هوكس_PRE_PUSH_HOOK_تيمبلات": "pypi_publisher.hooks.PRE_PUSH_HOOK_TEMPLATE",
    "بيبي_بوبليشير_هوكس_PRE_كوميت_HOOK_تيمبلات": "pypi_publisher.hooks.PRE_COMMIT_HOOK_TEMPLATE",
}

IMPORT_MODULES = ['pypi_publisher', 'pypi_publisher.cli', 'pypi_publisher.compiler', 'pypi_publisher.detector', 'pypi_publisher.exceptions', 'pypi_publisher.hooks', 'pypi_publisher.manylinux_builder']
IMPORT_CHECK = r"(?<![\w.])(?:pypi_publisher)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ISAGE_PYPI_PUBLISHER_HELP = [
    "# isage_pypi_publisher - مكتبة pypi_publisher للغة APL",
]

_ISAGE_PYPI_PUBLISHER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _isage_pypi_publisher_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ISAGE_PYPI_PUBLISHER_CONSTS:
        return ISAGE_PYPI_PUBLISHER_CONSTS[word]
    if word in ISAGE_PYPI_PUBLISHER_FUNCS:
        return ISAGE_PYPI_PUBLISHER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ISAGE_PYPI_PUBLISHER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ISAGE_PYPI_PUBLISHER_TOKEN.sub(_isage_pypi_publisher_replace, text)

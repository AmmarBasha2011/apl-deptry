"""مولّد تلقائياً — مكتبة deptry لـ APL.

مكتبة deptry للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية deptry، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEPTRY_FUNCS = {
    "ديبتري_إعداد_اقرأ_كونفيجوراتيون_فروم_بيبروجيكت_تومل": "deptry.config.read_configuration_from_pyproject_toml",
    "ديبتري_بيثون_ملف_فيندير_جلب_كل_بيثون_فيليس_ين": "deptry.python_file_finder.get_all_python_files_in",
    "ديبتري_ديبريكاتيونس_هاندل_ديبريكاتيونس": "deptry.deprecations.handle_deprecations",
    "ديبتري_ديبيندينسي_بارس_بيب_508_ديبيندينسي": "deptry.dependency.parse_pep_508_dependency",
    "ديبتري_ديبيندينسي_جيتير_أساس_ديبيندينسي_جيتير": "deptry.dependency_getter.base.DependencyGetter",
    "ديبتري_ديبيندينسي_جيتير_أساس_ديبيندينسي_جيتير_جلب": "deptry.dependency_getter.base.DependencyGetter.get",
    "ديبتري_ديبيندينسي_جيتير_أساس_ديبيندينسيس_يكستراكت": "deptry.dependency_getter.base.DependenciesExtract",
    "ديبتري_ديبيندينسي_جيتير_بويلدير_ديبيندينسي_جيتير_بويلدير": "deptry.dependency_getter.builder.DependencyGetterBuilder",
    "ديبتري_ديبيندينسي_جيتير_بويلدير_ديبيندينسي_جيتير_بويلدير_بويلد": "deptry.dependency_getter.builder.DependencyGetterBuilder.build",
    "ديبتري_ديبيندينسي_جيتير_بيب_621_أساس_PEP_621_ديبيندينسي_جيتير": "deptry.dependency_getter.pep621.base.PEP621DependencyGetter",
    "ديبتري_ديبيندينسي_جيتير_بيب_621_أساس_PEP_621_ديبيندينسي_جيتير_جلب": "deptry.dependency_getter.pep621.base.PEP621DependencyGetter.get",
    "ديبتري_ديبيندينسي_جيتير_بيب_621_بدم_PDM_ديبيندينسي_جيتير": "deptry.dependency_getter.pep621.pdm.PDMDependencyGetter",
    "ديبتري_ديبيندينسي_جيتير_بيب_621_بويتري_بويتري_ديبيندينسي_جيتير": "deptry.dependency_getter.pep621.poetry.PoetryDependencyGetter",
    "ديبتري_ديبيندينسي_جيتير_بيب_621_وف_وف_ديبيندينسي_جيتير": "deptry.dependency_getter.pep621.uv.UvDependencyGetter",
    "ديبتري_ديبيندينسي_جيتير_ريكويريمينتس_فيليس_جلب_ديبيندينسيس_فروم_ريكويريمينتس_فيليس": "deptry.dependency_getter.requirements_files.get_dependencies_from_requirements_files",
    "ديبتري_ديبيندينسي_جيتير_ريكويريمينتس_فيليس_جلب_ديبيندينسيس_فروم_ريكويريمينتس_ملف": "deptry.dependency_getter.requirements_files.get_dependencies_from_requirements_file",
    "ديبتري_ديبيندينسي_جيتير_ريكويريمينتس_فيليس_ريكويريمينتس_تكست_ديبيندينسي_جيتير": "deptry.dependency_getter.requirements_files.RequirementsTxtDependencyGetter",
    "ديبتري_ديبيندينسي_جيتير_ريكويريمينتس_فيليس_ريكويريمينتس_تكست_ديبيندينسي_جيتير_جلب": "deptry.dependency_getter.requirements_files.RequirementsTxtDependencyGetter.get",
    "ديبتري_ديبيندينسي_ديبيندينسي": "deptry.dependency.Dependency",
    "ديبتري_ديبيندينسي_ديبيندينسي_جد_ديستريبوتيون": "deptry.dependency.Dependency.find_distribution",
    "ديبتري_روست_جد_بيثون_فيليس": "deptry.rust.find_python_files",
    "ديبتري_روست_جلب_يمبورتس_فروم_بي_فيليس": "deptry.rust.get_imports_from_py_files",
    "ديبتري_روست_جلب_يمبورتس_فروم_يبينب_فيليس": "deptry.rust.get_imports_from_ipynb_files",
    "ديبتري_ريبورتيرس_أساس_ريبورتير": "deptry.reporters.base.Reporter",
    "ديبتري_ريبورتيرس_أساس_ريبورتير_ريبورت": "deptry.reporters.base.Reporter.report",
    "ديبتري_ريبورتيرس_جسون_JSON_ريبورتير": "deptry.reporters.json.JSONReporter",
    "ديبتري_ريبورتيرس_جسون_JSON_ريبورتير_ريبورت": "deptry.reporters.json.JSONReporter.report",
    "ديبتري_ريبورتيرس_جيثوب_جيثوب_ريبورتير": "deptry.reporters.github.GithubReporter",
    "ديبتري_ريبورتيرس_جيثوب_جيثوب_ريبورتير_ريبورت": "deptry.reporters.github.GithubReporter.report",
    "ديبتري_ريبورتيرس_نص_نص_ريبورتير": "deptry.reporters.text.TextReporter",
    "ديبتري_ريبورتيرس_نص_نص_ريبورتير_ريبورت": "deptry.reporters.text.TextReporter.report",
    "ديبتري_فيولاتيونس_أساس_فيولاتيون": "deptry.violations.base.Violation",
    "ديبتري_فيولاتيونس_أساس_فيولاتيون_جلب_خطأ_ميساج": "deptry.violations.base.Violation.get_error_message",
    "ديبتري_فيولاتيونس_أساس_فيولاتيونس_فيندير": "deptry.violations.base.ViolationsFinder",
    "ديبتري_فيولاتيونس_أساس_فيولاتيونس_فيندير_جد": "deptry.violations.base.ViolationsFinder.find",
    "ديبتري_فيولاتيونس_ديب_001_ميسينج_فيندير_DEP_001_ميسينج_ديبيندينسيس_فيندير": "deptry.violations.dep001_missing.finder.DEP001MissingDependenciesFinder",
    "ديبتري_فيولاتيونس_ديب_001_ميسينج_فيندير_DEP_001_ميسينج_ديبيندينسيس_فيندير_جد": "deptry.violations.dep001_missing.finder.DEP001MissingDependenciesFinder.find",
    "ديبتري_فيولاتيونس_ديب_001_ميسينج_فيولاتيون_DEP_001_ميسينج_ديبيندينسي_فيولاتيون": "deptry.violations.dep001_missing.violation.DEP001MissingDependencyViolation",
    "ديبتري_فيولاتيونس_ديب_001_ميسينج_فيولاتيون_DEP_001_ميسينج_ديبيندينسي_فيولاتيون_جلب_خطأ_ميساج": "deptry.violations.dep001_missing.violation.DEP001MissingDependencyViolation.get_error_message",
    "ديبتري_فيولاتيونس_ديب_002_ونوسيد_فيندير_DEP_002_ونوسيد_ديبيندينسيس_فيندير": "deptry.violations.dep002_unused.finder.DEP002UnusedDependenciesFinder",
    "ديبتري_فيولاتيونس_ديب_002_ونوسيد_فيندير_DEP_002_ونوسيد_ديبيندينسيس_فيندير_جد": "deptry.violations.dep002_unused.finder.DEP002UnusedDependenciesFinder.find",
    "ديبتري_فيولاتيونس_ديب_002_ونوسيد_فيولاتيون_DEP_002_ونوسيد_ديبيندينسي_فيولاتيون": "deptry.violations.dep002_unused.violation.DEP002UnusedDependencyViolation",
    "ديبتري_فيولاتيونس_ديب_002_ونوسيد_فيولاتيون_DEP_002_ونوسيد_ديبيندينسي_فيولاتيون_جلب_خطأ_ميساج": "deptry.violations.dep002_unused.violation.DEP002UnusedDependencyViolation.get_error_message",
    "ديبتري_فيولاتيونس_ديب_003_ترانسيتيف_فيندير_DEP_003_ترانسيتيف_ديبيندينسيس_فيندير": "deptry.violations.dep003_transitive.finder.DEP003TransitiveDependenciesFinder",
    "ديبتري_فيولاتيونس_ديب_003_ترانسيتيف_فيندير_DEP_003_ترانسيتيف_ديبيندينسيس_فيندير_جد": "deptry.violations.dep003_transitive.finder.DEP003TransitiveDependenciesFinder.find",
    "ديبتري_فيولاتيونس_ديب_003_ترانسيتيف_فيولاتيون_DEP_003_ترانسيتيف_ديبيندينسي_فيولاتيون": "deptry.violations.dep003_transitive.violation.DEP003TransitiveDependencyViolation",
    "ديبتري_فيولاتيونس_ديب_003_ترانسيتيف_فيولاتيون_DEP_003_ترانسيتيف_ديبيندينسي_فيولاتيون_جلب_خطأ_ميساج": "deptry.violations.dep003_transitive.violation.DEP003TransitiveDependencyViolation.get_error_message",
    "ديبتري_فيولاتيونس_ديب_004_ميسبلاسيد_ديف_فيندير_DEP_004_ميسبلاسيد_ديف_ديبيندينسيس_فيندير": "deptry.violations.dep004_misplaced_dev.finder.DEP004MisplacedDevDependenciesFinder",
    "ديبتري_فيولاتيونس_ديب_004_ميسبلاسيد_ديف_فيندير_DEP_004_ميسبلاسيد_ديف_ديبيندينسيس_فيندير_جد": "deptry.violations.dep004_misplaced_dev.finder.DEP004MisplacedDevDependenciesFinder.find",
    "ديبتري_فيولاتيونس_ديب_004_ميسبلاسيد_ديف_فيولاتيون_DEP_004_ميسبلاسيد_ديف_ديبيندينسي_فيولاتيون": "deptry.violations.dep004_misplaced_dev.violation.DEP004MisplacedDevDependencyViolation",
    "ديبتري_فيولاتيونس_ديب_004_ميسبلاسيد_ديف_فيولاتيون_DEP_004_ميسبلاسيد_ديف_ديبيندينسي_فيولاتيون_جلب_خطأ_ميساج": "deptry.violations.dep004_misplaced_dev.violation.DEP004MisplacedDevDependencyViolation.get_error_message",
    "ديبتري_فيولاتيونس_ديب_005_ستاندارد_ليبراري_فيندير_DEP_005_ستاندارد_ليبراري_ديبيندينسيس_فيندير": "deptry.violations.dep005_standard_library.finder.DEP005StandardLibraryDependenciesFinder",
    "ديبتري_فيولاتيونس_ديب_005_ستاندارد_ليبراري_فيندير_DEP_005_ستاندارد_ليبراري_ديبيندينسيس_فيندير_جد": "deptry.violations.dep005_standard_library.finder.DEP005StandardLibraryDependenciesFinder.find",
    "ديبتري_فيولاتيونس_ديب_005_ستاندارد_ليبراري_فيولاتيون_DEP_005_ستاندارد_ليبراري_ديبيندينسي_فيولاتيون": "deptry.violations.dep005_standard_library.violation.DEP005StandardLibraryDependencyViolation",
    "ديبتري_فيولاتيونس_ديب_005_ستاندارد_ليبراري_فيولاتيون_DEP_005_ستاندارد_ليبراري_ديبيندينسي_فيولاتيون_جلب_خطأ_ميساج": "deptry.violations.dep005_standard_library.violation.DEP005StandardLibraryDependencyViolation.get_error_message",
    "ديبتري_فيولاتيونس_فيندير_جد_فيولاتيونس": "deptry.violations.finder.find_violations",
    "ديبتري_كلي_ديبتري": "deptry.cli.deptry",
    "ديبتري_كلي_ديسبلي_ديبتري_فيرسيون": "deptry.cli.display_deptry_version",
    "ديبتري_كلي_ضبط_ديبوج_ليفيل": "deptry.cli.set_debug_level",
    "ديبتري_كلي_فاصلة_سيباراتيد_صف_بارام_نوع": "deptry.cli.CommaSeparatedTupleParamType",
    "ديبتري_كلي_فاصلة_سيباراتيد_صف_بارام_نوع_كونفيرت": "deptry.cli.CommaSeparatedTupleParamType.convert",
    "ديبتري_كلي_فاصلة_سيباراتيد_مابينج_بارام_نوع": "deptry.cli.CommaSeparatedMappingParamType",
    "ديبتري_كلي_فاصلة_سيباراتيد_مابينج_بارام_نوع_كونفيرت": "deptry.cli.CommaSeparatedMappingParamType.convert",
    "ديبتري_كور_كور": "deptry.core.Core",
    "ديبتري_كور_كور_شغّل": "deptry.core.Core.run",
    "ديبتري_مودول_مودول": "deptry.module.Module",
    "ديبتري_مودول_مودول_بويلدير": "deptry.module.ModuleBuilder",
    "ديبتري_مودول_مودول_بويلدير_بويلد": "deptry.module.ModuleBuilder.build",
    "ديبتري_مودول_مودول_لوكاتيونس": "deptry.module.ModuleLocations",
    "ديبتري_وتيلس_حمّل_بيبروجيكت_تومل": "deptry.utils.load_pyproject_toml",
    "ديبتري_يكسيبتيونس_بيبروجيكت_ملف_نوت_فاوند_خطأ": "deptry.exceptions.PyprojectFileNotFoundError",
    "ديبتري_يكسيبتيونس_ديبيندينسي_سبيسيفيكاتيون_نوت_فاوند_خطأ": "deptry.exceptions.DependencySpecificationNotFoundError",
    "ديبتري_يكسيبتيونس_ينفاليد_بيبروجيكت_TOML_خيارات_خطأ": "deptry.exceptions.InvalidPyprojectTOMLOptionsError",
    "ديبتري_يمبورتس_لوكاتيون_لوكاتيون": "deptry.imports.location.Location",
    "ديبتري_يمبورتس_لوكاتيون_لوكاتيون_فروم_روست_لوكاتيون_وبجيكت": "deptry.imports.location.Location.from_rust_location_object",
    "ديبتري_يمبورتس_يكستراكت_جلب_يمبورتيد_مودوليس_فروم_قائمة_من_فيليس": "deptry.imports.extract.get_imported_modules_from_list_of_files",
}

DEPTRY_CONSTS = {
    "ديبتري_إعداد_TYPE_تشيكينج": "deptry.config.TYPE_CHECKING",
    "ديبتري_ديبريكاتيونس_TYPE_تشيكينج": "deptry.deprecations.TYPE_CHECKING",
    "ديبتري_ديبيندينسي_TYPE_تشيكينج": "deptry.dependency.TYPE_CHECKING",
    "ديبتري_ديبيندينسي_جيتير_أساس_TYPE_تشيكينج": "deptry.dependency_getter.base.TYPE_CHECKING",
    "ديبتري_ديبيندينسي_جيتير_بويلدير_TYPE_تشيكينج": "deptry.dependency_getter.builder.TYPE_CHECKING",
    "ديبتري_ديبيندينسي_جيتير_بيب_621_أساس_TYPE_تشيكينج": "deptry.dependency_getter.pep621.base.TYPE_CHECKING",
    "ديبتري_ديبيندينسي_جيتير_بيب_621_بدم_TYPE_تشيكينج": "deptry.dependency_getter.pep621.pdm.TYPE_CHECKING",
    "ديبتري_ديبيندينسي_جيتير_بيب_621_وف_TYPE_تشيكينج": "deptry.dependency_getter.pep621.uv.TYPE_CHECKING",
    "ديبتري_ديبيندينسي_جيتير_ريكويريمينتس_فيليس_TYPE_تشيكينج": "deptry.dependency_getter.requirements_files.TYPE_CHECKING",
    "ديبتري_ريبورتيرس_أساس_TYPE_تشيكينج": "deptry.reporters.base.TYPE_CHECKING",
    "ديبتري_ريبورتيرس_جسون_TYPE_تشيكينج": "deptry.reporters.json.TYPE_CHECKING",
    "ديبتري_ريبورتيرس_جيثوب_TYPE_تشيكينج": "deptry.reporters.github.TYPE_CHECKING",
    "ديبتري_ريبورتيرس_نص_TYPE_تشيكينج": "deptry.reporters.text.TYPE_CHECKING",
    "ديبتري_فيولاتيونس_أساس_TYPE_تشيكينج": "deptry.violations.base.TYPE_CHECKING",
    "ديبتري_فيولاتيونس_ديب_001_ميسينج_فيندير_TYPE_تشيكينج": "deptry.violations.dep001_missing.finder.TYPE_CHECKING",
    "ديبتري_فيولاتيونس_ديب_002_ونوسيد_فيندير_TYPE_تشيكينج": "deptry.violations.dep002_unused.finder.TYPE_CHECKING",
    "ديبتري_فيولاتيونس_ديب_003_ترانسيتيف_فيندير_TYPE_تشيكينج": "deptry.violations.dep003_transitive.finder.TYPE_CHECKING",
    "ديبتري_فيولاتيونس_ديب_004_ميسبلاسيد_ديف_فيندير_TYPE_تشيكينج": "deptry.violations.dep004_misplaced_dev.finder.TYPE_CHECKING",
    "ديبتري_فيولاتيونس_ديب_005_ستاندارد_ليبراري_فيندير_TYPE_تشيكينج": "deptry.violations.dep005_standard_library.finder.TYPE_CHECKING",
    "ديبتري_فيولاتيونس_فيندير_TYPE_تشيكينج": "deptry.violations.finder.TYPE_CHECKING",
    "ديبتري_كلي_TYPE_تشيكينج": "deptry.cli.TYPE_CHECKING",
    "ديبتري_كور_TYPE_تشيكينج": "deptry.core.TYPE_CHECKING",
    "ديبتري_مودول_TYPE_تشيكينج": "deptry.module.TYPE_CHECKING",
    "ديبتري_وتيلس_TYPE_تشيكينج": "deptry.utils.TYPE_CHECKING",
    "ديبتري_يكسيبتيونس_TYPE_تشيكينج": "deptry.exceptions.TYPE_CHECKING",
    "ديبتري_يمبورتس_لوكاتيون_TYPE_تشيكينج": "deptry.imports.location.TYPE_CHECKING",
    "ديبتري_يمبورتس_يكستراكت_TYPE_تشيكينج": "deptry.imports.extract.TYPE_CHECKING",
}

IMPORT_MODULES = ['deptry', 'deptry.cli', 'deptry.config', 'deptry.core', 'deptry.dependency', 'deptry.dependency_getter.base', 'deptry.dependency_getter.builder', 'deptry.dependency_getter.pep621.base', 'deptry.dependency_getter.pep621.pdm', 'deptry.dependency_getter.pep621.poetry', 'deptry.dependency_getter.pep621.uv', 'deptry.dependency_getter.requirements_files', 'deptry.deprecations', 'deptry.exceptions', 'deptry.imports.extract', 'deptry.imports.location', 'deptry.module', 'deptry.python_file_finder', 'deptry.reporters.base', 'deptry.reporters.github', 'deptry.reporters.json', 'deptry.reporters.text', 'deptry.rust', 'deptry.utils', 'deptry.violations.base', 'deptry.violations.dep001_missing.finder', 'deptry.violations.dep001_missing.violation', 'deptry.violations.dep002_unused.finder', 'deptry.violations.dep002_unused.violation', 'deptry.violations.dep003_transitive.finder', 'deptry.violations.dep003_transitive.violation', 'deptry.violations.dep004_misplaced_dev.finder', 'deptry.violations.dep004_misplaced_dev.violation', 'deptry.violations.dep005_standard_library.finder', 'deptry.violations.dep005_standard_library.violation', 'deptry.violations.finder']
IMPORT_CHECK = r"(?<![\w.])(?:deptry)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEPTRY_HELP = [
    "# deptry - مكتبة deptry للغة APL",
]

_DEPTRY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _deptry_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEPTRY_CONSTS:
        return DEPTRY_CONSTS[word]
    if word in DEPTRY_FUNCS:
        return DEPTRY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEPTRY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEPTRY_TOKEN.sub(_deptry_replace, text)

# مكتبة deptry للغة APL

مكتبة deptry للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `deptry`.

## التثبيت

```
عمار مكتبة تحميل deptry
```

أو من داخل مشروعك:

```apl
استورد deptry
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `deptry`، فلازم تكون متسطبة:

```
pip install deptry
```

## الكلمات اللي بتضيفها

**103 عنصراً عربياً** (الدوال: 76، الثوابت: 27).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديبتري_إعداد_اقرأ_كونفيجوراتيون_فروم_بيبروجيكت_تومل` | `deptry.config.read_configuration_from_pyproject_toml` | دالة |
| `ديبتري_بيثون_ملف_فيندير_جلب_كل_بيثون_فيليس_ين` | `deptry.python_file_finder.get_all_python_files_in` | دالة |
| `ديبتري_ديبريكاتيونس_هاندل_ديبريكاتيونس` | `deptry.deprecations.handle_deprecations` | دالة |
| `ديبتري_ديبيندينسي_بارس_بيب_508_ديبيندينسي` | `deptry.dependency.parse_pep_508_dependency` | دالة |
| `ديبتري_ديبيندينسي_جيتير_أساس_ديبيندينسي_جيتير` | `deptry.dependency_getter.base.DependencyGetter` | دالة |
| `ديبتري_ديبيندينسي_جيتير_أساس_ديبيندينسي_جيتير_جلب` | `deptry.dependency_getter.base.DependencyGetter.get` | دالة |
| `ديبتري_ديبيندينسي_جيتير_أساس_ديبيندينسيس_يكستراكت` | `deptry.dependency_getter.base.DependenciesExtract` | دالة |
| `ديبتري_ديبيندينسي_جيتير_بويلدير_ديبيندينسي_جيتير_بويلدير` | `deptry.dependency_getter.builder.DependencyGetterBuilder` | دالة |
| `ديبتري_ديبيندينسي_جيتير_بويلدير_ديبيندينسي_جيتير_بويلدير_بويلد` | `deptry.dependency_getter.builder.DependencyGetterBuilder.build` | دالة |
| `ديبتري_ديبيندينسي_جيتير_بيب_621_أساس_PEP_621_ديبيندينسي_جيتير` | `deptry.dependency_getter.pep621.base.PEP621DependencyGetter` | دالة |
| `ديبتري_ديبيندينسي_جيتير_بيب_621_أساس_PEP_621_ديبيندينسي_جيتير_جلب` | `deptry.dependency_getter.pep621.base.PEP621DependencyGetter.get` | دالة |
| `ديبتري_ديبيندينسي_جيتير_بيب_621_بدم_PDM_ديبيندينسي_جيتير` | `deptry.dependency_getter.pep621.pdm.PDMDependencyGetter` | دالة |
| `ديبتري_ديبيندينسي_جيتير_بيب_621_بويتري_بويتري_ديبيندينسي_جيتير` | `deptry.dependency_getter.pep621.poetry.PoetryDependencyGetter` | دالة |
| `ديبتري_ديبيندينسي_جيتير_بيب_621_وف_وف_ديبيندينسي_جيتير` | `deptry.dependency_getter.pep621.uv.UvDependencyGetter` | دالة |
| `ديبتري_ديبيندينسي_جيتير_ريكويريمينتس_فيليس_جلب_ديبيندينسيس_فروم_ريكويريمينتس_فيليس` | `deptry.dependency_getter.requirements_files.get_dependencies_from_requirements_files` | دالة |
| `ديبتري_ديبيندينسي_جيتير_ريكويريمينتس_فيليس_جلب_ديبيندينسيس_فروم_ريكويريمينتس_ملف` | `deptry.dependency_getter.requirements_files.get_dependencies_from_requirements_file` | دالة |
| `ديبتري_ديبيندينسي_جيتير_ريكويريمينتس_فيليس_ريكويريمينتس_تكست_ديبيندينسي_جيتير` | `deptry.dependency_getter.requirements_files.RequirementsTxtDependencyGetter` | دالة |
| `ديبتري_ديبيندينسي_جيتير_ريكويريمينتس_فيليس_ريكويريمينتس_تكست_ديبيندينسي_جيتير_جلب` | `deptry.dependency_getter.requirements_files.RequirementsTxtDependencyGetter.get` | دالة |
| `ديبتري_ديبيندينسي_ديبيندينسي` | `deptry.dependency.Dependency` | دالة |
| `ديبتري_ديبيندينسي_ديبيندينسي_جد_ديستريبوتيون` | `deptry.dependency.Dependency.find_distribution` | دالة |
| `ديبتري_روست_جد_بيثون_فيليس` | `deptry.rust.find_python_files` | دالة |
| `ديبتري_روست_جلب_يمبورتس_فروم_بي_فيليس` | `deptry.rust.get_imports_from_py_files` | دالة |
| `ديبتري_روست_جلب_يمبورتس_فروم_يبينب_فيليس` | `deptry.rust.get_imports_from_ipynb_files` | دالة |
| `ديبتري_ريبورتيرس_أساس_ريبورتير` | `deptry.reporters.base.Reporter` | دالة |
| `ديبتري_ريبورتيرس_أساس_ريبورتير_ريبورت` | `deptry.reporters.base.Reporter.report` | دالة |
| `ديبتري_ريبورتيرس_جسون_JSON_ريبورتير` | `deptry.reporters.json.JSONReporter` | دالة |
| `ديبتري_ريبورتيرس_جسون_JSON_ريبورتير_ريبورت` | `deptry.reporters.json.JSONReporter.report` | دالة |
| `ديبتري_ريبورتيرس_جيثوب_جيثوب_ريبورتير` | `deptry.reporters.github.GithubReporter` | دالة |
| `ديبتري_ريبورتيرس_جيثوب_جيثوب_ريبورتير_ريبورت` | `deptry.reporters.github.GithubReporter.report` | دالة |
| `ديبتري_ريبورتيرس_نص_نص_ريبورتير` | `deptry.reporters.text.TextReporter` | دالة |
| `ديبتري_ريبورتيرس_نص_نص_ريبورتير_ريبورت` | `deptry.reporters.text.TextReporter.report` | دالة |
| `ديبتري_فيولاتيونس_أساس_فيولاتيون` | `deptry.violations.base.Violation` | دالة |
| `ديبتري_فيولاتيونس_أساس_فيولاتيون_جلب_خطأ_ميساج` | `deptry.violations.base.Violation.get_error_message` | دالة |
| `ديبتري_فيولاتيونس_أساس_فيولاتيونس_فيندير` | `deptry.violations.base.ViolationsFinder` | دالة |
| `ديبتري_فيولاتيونس_أساس_فيولاتيونس_فيندير_جد` | `deptry.violations.base.ViolationsFinder.find` | دالة |
| `ديبتري_فيولاتيونس_ديب_001_ميسينج_فيندير_DEP_001_ميسينج_ديبيندينسيس_فيندير` | `deptry.violations.dep001_missing.finder.DEP001MissingDependenciesFinder` | دالة |
| `ديبتري_فيولاتيونس_ديب_001_ميسينج_فيندير_DEP_001_ميسينج_ديبيندينسيس_فيندير_جد` | `deptry.violations.dep001_missing.finder.DEP001MissingDependenciesFinder.find` | دالة |
| `ديبتري_فيولاتيونس_ديب_001_ميسينج_فيولاتيون_DEP_001_ميسينج_ديبيندينسي_فيولاتيون` | `deptry.violations.dep001_missing.violation.DEP001MissingDependencyViolation` | دالة |
| `ديبتري_فيولاتيونس_ديب_001_ميسينج_فيولاتيون_DEP_001_ميسينج_ديبيندينسي_فيولاتيون_جلب_خطأ_ميساج` | `deptry.violations.dep001_missing.violation.DEP001MissingDependencyViolation.get_error_message` | دالة |
| `ديبتري_فيولاتيونس_ديب_002_ونوسيد_فيندير_DEP_002_ونوسيد_ديبيندينسيس_فيندير` | `deptry.violations.dep002_unused.finder.DEP002UnusedDependenciesFinder` | دالة |
| `ديبتري_فيولاتيونس_ديب_002_ونوسيد_فيندير_DEP_002_ونوسيد_ديبيندينسيس_فيندير_جد` | `deptry.violations.dep002_unused.finder.DEP002UnusedDependenciesFinder.find` | دالة |
| `ديبتري_فيولاتيونس_ديب_002_ونوسيد_فيولاتيون_DEP_002_ونوسيد_ديبيندينسي_فيولاتيون` | `deptry.violations.dep002_unused.violation.DEP002UnusedDependencyViolation` | دالة |
| `ديبتري_فيولاتيونس_ديب_002_ونوسيد_فيولاتيون_DEP_002_ونوسيد_ديبيندينسي_فيولاتيون_جلب_خطأ_ميساج` | `deptry.violations.dep002_unused.violation.DEP002UnusedDependencyViolation.get_error_message` | دالة |
| `ديبتري_فيولاتيونس_ديب_003_ترانسيتيف_فيندير_DEP_003_ترانسيتيف_ديبيندينسيس_فيندير` | `deptry.violations.dep003_transitive.finder.DEP003TransitiveDependenciesFinder` | دالة |
| `ديبتري_فيولاتيونس_ديب_003_ترانسيتيف_فيندير_DEP_003_ترانسيتيف_ديبيندينسيس_فيندير_جد` | `deptry.violations.dep003_transitive.finder.DEP003TransitiveDependenciesFinder.find` | دالة |
| `ديبتري_فيولاتيونس_ديب_003_ترانسيتيف_فيولاتيون_DEP_003_ترانسيتيف_ديبيندينسي_فيولاتيون` | `deptry.violations.dep003_transitive.violation.DEP003TransitiveDependencyViolation` | دالة |
| `ديبتري_فيولاتيونس_ديب_003_ترانسيتيف_فيولاتيون_DEP_003_ترانسيتيف_ديبيندينسي_فيولاتيون_جلب_خطأ_ميساج` | `deptry.violations.dep003_transitive.violation.DEP003TransitiveDependencyViolation.get_error_message` | دالة |
| `ديبتري_فيولاتيونس_ديب_004_ميسبلاسيد_ديف_فيندير_DEP_004_ميسبلاسيد_ديف_ديبيندينسيس_فيندير` | `deptry.violations.dep004_misplaced_dev.finder.DEP004MisplacedDevDependenciesFinder` | دالة |
| `ديبتري_فيولاتيونس_ديب_004_ميسبلاسيد_ديف_فيندير_DEP_004_ميسبلاسيد_ديف_ديبيندينسيس_فيندير_جد` | `deptry.violations.dep004_misplaced_dev.finder.DEP004MisplacedDevDependenciesFinder.find` | دالة |
| `ديبتري_فيولاتيونس_ديب_004_ميسبلاسيد_ديف_فيولاتيون_DEP_004_ميسبلاسيد_ديف_ديبيندينسي_فيولاتيون` | `deptry.violations.dep004_misplaced_dev.violation.DEP004MisplacedDevDependencyViolation` | دالة |
| `ديبتري_فيولاتيونس_ديب_004_ميسبلاسيد_ديف_فيولاتيون_DEP_004_ميسبلاسيد_ديف_ديبيندينسي_فيولاتيون_جلب_خطأ_ميساج` | `deptry.violations.dep004_misplaced_dev.violation.DEP004MisplacedDevDependencyViolation.get_error_message` | دالة |
| `ديبتري_فيولاتيونس_ديب_005_ستاندارد_ليبراري_فيندير_DEP_005_ستاندارد_ليبراري_ديبيندينسيس_فيندير` | `deptry.violations.dep005_standard_library.finder.DEP005StandardLibraryDependenciesFinder` | دالة |
| `ديبتري_فيولاتيونس_ديب_005_ستاندارد_ليبراري_فيندير_DEP_005_ستاندارد_ليبراري_ديبيندينسيس_فيندير_جد` | `deptry.violations.dep005_standard_library.finder.DEP005StandardLibraryDependenciesFinder.find` | دالة |
| `ديبتري_فيولاتيونس_ديب_005_ستاندارد_ليبراري_فيولاتيون_DEP_005_ستاندارد_ليبراري_ديبيندينسي_فيولاتيون` | `deptry.violations.dep005_standard_library.violation.DEP005StandardLibraryDependencyViolation` | دالة |
| `ديبتري_فيولاتيونس_ديب_005_ستاندارد_ليبراري_فيولاتيون_DEP_005_ستاندارد_ليبراري_ديبيندينسي_فيولاتيون_جلب_خطأ_ميساج` | `deptry.violations.dep005_standard_library.violation.DEP005StandardLibraryDependencyViolation.get_error_message` | دالة |
| `ديبتري_فيولاتيونس_فيندير_جد_فيولاتيونس` | `deptry.violations.finder.find_violations` | دالة |
| `ديبتري_كلي_ديبتري` | `deptry.cli.deptry` | دالة |
| `ديبتري_كلي_ديسبلي_ديبتري_فيرسيون` | `deptry.cli.display_deptry_version` | دالة |
| `ديبتري_كلي_ضبط_ديبوج_ليفيل` | `deptry.cli.set_debug_level` | دالة |
| `ديبتري_كلي_فاصلة_سيباراتيد_صف_بارام_نوع` | `deptry.cli.CommaSeparatedTupleParamType` | دالة |
| `ديبتري_كلي_فاصلة_سيباراتيد_صف_بارام_نوع_كونفيرت` | `deptry.cli.CommaSeparatedTupleParamType.convert` | دالة |
| `ديبتري_كلي_فاصلة_سيباراتيد_مابينج_بارام_نوع` | `deptry.cli.CommaSeparatedMappingParamType` | دالة |
| `ديبتري_كلي_فاصلة_سيباراتيد_مابينج_بارام_نوع_كونفيرت` | `deptry.cli.CommaSeparatedMappingParamType.convert` | دالة |
| `ديبتري_كور_كور` | `deptry.core.Core` | دالة |
| `ديبتري_كور_كور_شغّل` | `deptry.core.Core.run` | دالة |
| `ديبتري_مودول_مودول` | `deptry.module.Module` | دالة |
| `ديبتري_مودول_مودول_بويلدير` | `deptry.module.ModuleBuilder` | دالة |
| `ديبتري_مودول_مودول_بويلدير_بويلد` | `deptry.module.ModuleBuilder.build` | دالة |
| `ديبتري_مودول_مودول_لوكاتيونس` | `deptry.module.ModuleLocations` | دالة |
| `ديبتري_وتيلس_حمّل_بيبروجيكت_تومل` | `deptry.utils.load_pyproject_toml` | دالة |
| `ديبتري_يكسيبتيونس_بيبروجيكت_ملف_نوت_فاوند_خطأ` | `deptry.exceptions.PyprojectFileNotFoundError` | دالة |
| `ديبتري_يكسيبتيونس_ديبيندينسي_سبيسيفيكاتيون_نوت_فاوند_خطأ` | `deptry.exceptions.DependencySpecificationNotFoundError` | دالة |
| `ديبتري_يكسيبتيونس_ينفاليد_بيبروجيكت_TOML_خيارات_خطأ` | `deptry.exceptions.InvalidPyprojectTOMLOptionsError` | دالة |
| `ديبتري_يمبورتس_لوكاتيون_لوكاتيون` | `deptry.imports.location.Location` | دالة |
| `ديبتري_يمبورتس_لوكاتيون_لوكاتيون_فروم_روست_لوكاتيون_وبجيكت` | `deptry.imports.location.Location.from_rust_location_object` | دالة |
| `ديبتري_يمبورتس_يكستراكت_جلب_يمبورتيد_مودوليس_فروم_قائمة_من_فيليس` | `deptry.imports.extract.get_imported_modules_from_list_of_files` | دالة |
| `ديبتري_إعداد_TYPE_تشيكينج` | `deptry.config.TYPE_CHECKING` | ثابت |
| `ديبتري_ديبريكاتيونس_TYPE_تشيكينج` | `deptry.deprecations.TYPE_CHECKING` | ثابت |
| `ديبتري_ديبيندينسي_TYPE_تشيكينج` | `deptry.dependency.TYPE_CHECKING` | ثابت |
| `ديبتري_ديبيندينسي_جيتير_أساس_TYPE_تشيكينج` | `deptry.dependency_getter.base.TYPE_CHECKING` | ثابت |
| `ديبتري_ديبيندينسي_جيتير_بويلدير_TYPE_تشيكينج` | `deptry.dependency_getter.builder.TYPE_CHECKING` | ثابت |
| `ديبتري_ديبيندينسي_جيتير_بيب_621_أساس_TYPE_تشيكينج` | `deptry.dependency_getter.pep621.base.TYPE_CHECKING` | ثابت |
| `ديبتري_ديبيندينسي_جيتير_بيب_621_بدم_TYPE_تشيكينج` | `deptry.dependency_getter.pep621.pdm.TYPE_CHECKING` | ثابت |
| `ديبتري_ديبيندينسي_جيتير_بيب_621_وف_TYPE_تشيكينج` | `deptry.dependency_getter.pep621.uv.TYPE_CHECKING` | ثابت |
| `ديبتري_ديبيندينسي_جيتير_ريكويريمينتس_فيليس_TYPE_تشيكينج` | `deptry.dependency_getter.requirements_files.TYPE_CHECKING` | ثابت |
| `ديبتري_ريبورتيرس_أساس_TYPE_تشيكينج` | `deptry.reporters.base.TYPE_CHECKING` | ثابت |
| `ديبتري_ريبورتيرس_جسون_TYPE_تشيكينج` | `deptry.reporters.json.TYPE_CHECKING` | ثابت |
| `ديبتري_ريبورتيرس_جيثوب_TYPE_تشيكينج` | `deptry.reporters.github.TYPE_CHECKING` | ثابت |
| `ديبتري_ريبورتيرس_نص_TYPE_تشيكينج` | `deptry.reporters.text.TYPE_CHECKING` | ثابت |
| `ديبتري_فيولاتيونس_أساس_TYPE_تشيكينج` | `deptry.violations.base.TYPE_CHECKING` | ثابت |
| `ديبتري_فيولاتيونس_ديب_001_ميسينج_فيندير_TYPE_تشيكينج` | `deptry.violations.dep001_missing.finder.TYPE_CHECKING` | ثابت |
| `ديبتري_فيولاتيونس_ديب_002_ونوسيد_فيندير_TYPE_تشيكينج` | `deptry.violations.dep002_unused.finder.TYPE_CHECKING` | ثابت |
| `ديبتري_فيولاتيونس_ديب_003_ترانسيتيف_فيندير_TYPE_تشيكينج` | `deptry.violations.dep003_transitive.finder.TYPE_CHECKING` | ثابت |
| `ديبتري_فيولاتيونس_ديب_004_ميسبلاسيد_ديف_فيندير_TYPE_تشيكينج` | `deptry.violations.dep004_misplaced_dev.finder.TYPE_CHECKING` | ثابت |
| `ديبتري_فيولاتيونس_ديب_005_ستاندارد_ليبراري_فيندير_TYPE_تشيكينج` | `deptry.violations.dep005_standard_library.finder.TYPE_CHECKING` | ثابت |
| `ديبتري_فيولاتيونس_فيندير_TYPE_تشيكينج` | `deptry.violations.finder.TYPE_CHECKING` | ثابت |
| `ديبتري_كلي_TYPE_تشيكينج` | `deptry.cli.TYPE_CHECKING` | ثابت |
| `ديبتري_كور_TYPE_تشيكينج` | `deptry.core.TYPE_CHECKING` | ثابت |
| `ديبتري_مودول_TYPE_تشيكينج` | `deptry.module.TYPE_CHECKING` | ثابت |
| `ديبتري_وتيلس_TYPE_تشيكينج` | `deptry.utils.TYPE_CHECKING` | ثابت |
| `ديبتري_يكسيبتيونس_TYPE_تشيكينج` | `deptry.exceptions.TYPE_CHECKING` | ثابت |
| `ديبتري_يمبورتس_لوكاتيون_TYPE_تشيكينج` | `deptry.imports.location.TYPE_CHECKING` | ثابت |
| `ديبتري_يمبورتس_يكستراكت_TYPE_تشيكينج` | `deptry.imports.extract.TYPE_CHECKING` | ثابت |

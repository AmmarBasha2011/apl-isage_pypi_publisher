# مكتبة isage_pypi_publisher للغة APL

مكتبة pypi_publisher للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pypi_publisher`.

## التثبيت

```
عمار مكتبة تحميل isage_pypi_publisher
```

أو من داخل مشروعك:

```apl
استورد pypi_publisher
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pypi_publisher`، فلازم تكون متسطبة:

```
pip install isage-pypi-publisher
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 29، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيبي_بوبليشير_ديتيكتور_ديتيكت_بويلد_سيستيم` | `pypi_publisher.detector.detect_build_system` | دالة |
| `بيبي_بوبليشير_كلي_برينت_فيرسيون` | `pypi_publisher.cli.print_version` | دالة |
| `بيبي_بوبليشير_كلي_بوبليش` | `pypi_publisher.cli.publish` | دالة |
| `بيبي_بوبليشير_كلي_بويلد` | `pypi_publisher.cli.build` | دالة |
| `بيبي_بوبليشير_كلي_بويلد_مانيلينوكس` | `pypi_publisher.cli.build_manylinux` | دالة |
| `بيبي_بوبليشير_كلي_جد_مونوريبو_باكاجيس` | `pypi_publisher.cli.find_monorepo_packages` | دالة |
| `بيبي_بوبليشير_كلي_قائمة_فيرسيونس` | `pypi_publisher.cli.list_versions` | دالة |
| `بيبي_بوبليشير_كلي_كومبيل` | `pypi_publisher.cli.compile` | دالة |
| `بيبي_بوبليشير_كلي_مين` | `pypi_publisher.cli.main` | دالة |
| `بيبي_بوبليشير_كلي_مين_رد_نداء` | `pypi_publisher.cli.main_callback` | دالة |
| `بيبي_بوبليشير_كلي_وبلود` | `pypi_publisher.cli.upload` | دالة |
| `بيبي_بوبليشير_كلي_ونينستال_هوكس` | `pypi_publisher.cli.uninstall_hooks` | دالة |
| `بيبي_بوبليشير_كلي_ينستال_هوكس` | `pypi_publisher.cli.install_hooks` | دالة |
| `بيبي_بوبليشير_كومبيلير_بيتيكود_كومبيلير` | `pypi_publisher.compiler.BytecodeCompiler` | دالة |
| `بيبي_بوبليشير_كومبيلير_بيتيكود_كومبيلير_بويلد_سديست` | `pypi_publisher.compiler.BytecodeCompiler.build_sdist` | دالة |
| `بيبي_بوبليشير_كومبيلير_بيتيكود_كومبيلير_بويلد_ونيفيرسال_وهيل` | `pypi_publisher.compiler.BytecodeCompiler.build_universal_wheel` | دالة |
| `بيبي_بوبليشير_كومبيلير_بيتيكود_كومبيلير_بويلد_وهيل` | `pypi_publisher.compiler.BytecodeCompiler.build_wheel` | دالة |
| `بيبي_بوبليشير_كومبيلير_بيتيكود_كومبيلير_كومبيل_باكاج` | `pypi_publisher.compiler.BytecodeCompiler.compile_package` | دالة |
| `بيبي_بوبليشير_كومبيلير_بيتيكود_كومبيلير_وبلود_وهيل` | `pypi_publisher.compiler.BytecodeCompiler.upload_wheel` | دالة |
| `بيبي_بوبليشير_كومبيلير_كومبيل_مولتيبل_باكاجيس` | `pypi_publisher.compiler.compile_multiple_packages` | دالة |
| `بيبي_بوبليشير_مانيلينوكس_بويلدير_مانيلينوكس_بويلدير` | `pypi_publisher.manylinux_builder.ManylinuxBuilder` | دالة |
| `بيبي_بوبليشير_مانيلينوكس_بويلدير_مانيلينوكس_بويلدير_بويلد_مانيلينوكس_وهيل` | `pypi_publisher.manylinux_builder.ManylinuxBuilder.build_manylinux_wheel` | دالة |
| `بيبي_بوبليشير_هوكس_ونينستال_جيت_هوكس` | `pypi_publisher.hooks.uninstall_git_hooks` | دالة |
| `بيبي_بوبليشير_هوكس_ينستال_جيت_هوكس` | `pypi_publisher.hooks.install_git_hooks` | دالة |
| `بيبي_بوبليشير_يكسيبتيونس_إعداد_خطأ` | `pypi_publisher.exceptions.ConfigError` | دالة |
| `بيبي_بوبليشير_يكسيبتيونس_بويلد_خطأ` | `pypi_publisher.exceptions.BuildError` | دالة |
| `بيبي_بوبليشير_يكسيبتيونس_بي_PI_بوبليشير_خطأ` | `pypi_publisher.exceptions.PyPIPublisherError` | دالة |
| `بيبي_بوبليشير_يكسيبتيونس_كومبيلاتيون_خطأ` | `pypi_publisher.exceptions.CompilationError` | دالة |
| `بيبي_بوبليشير_يكسيبتيونس_وبلود_خطأ` | `pypi_publisher.exceptions.UploadError` | دالة |
| `بيبي_بوبليشير_هوكس_PRE_PUSH_HOOK_تيمبلات` | `pypi_publisher.hooks.PRE_PUSH_HOOK_TEMPLATE` | ثابت |
| `بيبي_بوبليشير_هوكس_PRE_كوميت_HOOK_تيمبلات` | `pypi_publisher.hooks.PRE_COMMIT_HOOK_TEMPLATE` | ثابت |

"""مولّد تلقائياً — مكتبة adc_appkit لـ APL.

مكتبة adc_appkit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adc_appkit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADC_APPKIT_FUNCS = {
    "ادك_ابكيت_أساس_اب_أساس_اب": "adc_appkit.base_app.BaseApp",
    "ادك_ابكيت_أساس_اب_أساس_اب_إيقاف": "adc_appkit.base_app.BaseApp.stop",
    "ادك_ابكيت_أساس_اب_أساس_اب_بدء": "adc_appkit.base_app.BaseApp.start",
    "ادك_ابكيت_أساس_اب_أساس_اب_ريكويست_سكوب": "adc_appkit.base_app.BaseApp.request_scope",
    "ادك_ابكيت_أساس_اب_أساس_اب_هيلثتشيك": "adc_appkit.base_app.BaseApp.healthcheck",
    "ادك_ابكيت_دي_كونتينير_DI_كونتينير": "adc_appkit.di_container.DIContainer",
    "ادك_ابكيت_دي_كونتينير_DI_كونتينير_جلب_توبولوجيكال_وردير": "adc_appkit.di_container.DIContainer.get_topological_order",
    "ادك_ابكيت_دي_كونتينير_DI_كونتينير_جلب_ديبيندينسيس_توبولوجيكال_وردير": "adc_appkit.di_container.DIContainer.get_dependencies_topological_order",
    "ادك_ابكيت_دي_كونتينير_DI_كونتينير_جلب_كومبونينت": "adc_appkit.di_container.DIContainer.get_component",
    "ادك_ابكيت_دي_كونتينير_DI_كونتينير_ريجيستير": "adc_appkit.di_container.DIContainer.register",
    "ادك_ابكيت_دي_كونتينير_DI_كونتينير_فاليدات_ديبيندينسي_جراف": "adc_appkit.di_container.DIContainer.validate_dependency_graph",
    "ادك_ابكيت_ريكويست_سكوب_جلب_ريكويست_سكوب": "adc_appkit.request_scope.get_request_scope",
    "ادك_ابكيت_ريكويست_سكوب_ريكويست_سكوب": "adc_appkit.request_scope.RequestScope",
    "ادك_ابكيت_ريكويست_سكوب_ريكويست_سكوب_جلب": "adc_appkit.request_scope.RequestScope.get",
    "ادك_ابكيت_ريكويست_سكوب_ريكويست_سكوب_وس": "adc_appkit.request_scope.RequestScope.use",
    "ادك_ابكيت_كومبونينت_ماناجير_كومبونينت": "adc_appkit.component_manager.component",
    "ادك_ابكيت_كومبونينت_ماناجير_كومبونينت_حالة": "adc_appkit.component_manager.ComponentState",
    "ادك_ابكيت_كومبونينت_ماناجير_كومبونينت_ديسكريبتور": "adc_appkit.component_manager.ComponentDescriptor",
    "ادك_ابكيت_كومبونينت_ماناجير_كومبونينت_ستراتيجي": "adc_appkit.component_manager.ComponentStrategy",
    "ادك_ابكيت_كومبونينت_ماناجير_كومبونينت_معلومات": "adc_appkit.component_manager.ComponentInfo",
    "ادك_ابكيت_كومبونينت_ماناجير_كومبونينت_معلومات_ضبط_حالة": "adc_appkit.component_manager.ComponentInfo.set_state",
    "ادك_ابكيت_كومبونينتس_بج_PG": "adc_appkit.components.pg.PG",
    "ادك_ابكيت_كومبونينتس_بج_PG_هل_اليف": "adc_appkit.components.pg.PG.is_alive",
    "ادك_ابكيت_كومبونينتس_س_3_S3": "adc_appkit.components.s3.S3",
    "ادك_ابكيت_كومبونينتس_س_3_S3_هل_اليف": "adc_appkit.components.s3.S3.is_alive",
    "ادك_ابكيت_كومبونينتس_كومبونينت_إنشاء_كومبونينت": "adc_appkit.components.component.create_component",
    "ادك_ابكيت_كومبونينتس_كومبونينت_كومبونينت": "adc_appkit.components.component.Component",
    "ادك_ابكيت_كومبونينتس_كومبونينت_كومبونينت_إيقاف": "adc_appkit.components.component.Component.stop",
    "ادك_ابكيت_كومبونينتس_كومبونينت_كومبونينت_بدء": "adc_appkit.components.component.Component.start",
    "ادك_ابكيت_كومبونينتس_كومبونينت_كومبونينت_ضبط_إعداد": "adc_appkit.components.component.Component.set_config",
    "ادك_ابكيت_كومبونينتس_كومبونينت_كومبونينت_ضبط_اب": "adc_appkit.components.component.Component.set_app",
    "ادك_ابكيت_كومبونينتس_كومبونينت_كومبونينت_هل_اليف": "adc_appkit.components.component.Component.is_alive",
    "ادك_ابكيت_كومبونينتس_هتب_HTTP": "adc_appkit.components.http.HTTP",
    "ادك_ابكيت_كومبونينتس_هتب_HTTP_هل_اليف": "adc_appkit.components.http.HTTP.is_alive",
}

ADC_APPKIT_CONSTS = {
    "ادك_ابكيت_أساس_اب_TYPE_تشيكينج": "adc_appkit.base_app.TYPE_CHECKING",
    "ادك_ابكيت_دي_كونتينير_TYPE_تشيكينج": "adc_appkit.di_container.TYPE_CHECKING",
    "ادك_ابكيت_ريكويست_سكوب_TYPE_تشيكينج": "adc_appkit.request_scope.TYPE_CHECKING",
    "ادك_ابكيت_كومبونينتس_كومبونينت_TYPE_تشيكينج": "adc_appkit.components.component.TYPE_CHECKING",
}

IMPORT_MODULES = ['adc_appkit', 'adc_appkit.base_app', 'adc_appkit.component_manager', 'adc_appkit.components.component', 'adc_appkit.components.http', 'adc_appkit.components.pg', 'adc_appkit.components.s3', 'adc_appkit.di_container', 'adc_appkit.request_scope']
IMPORT_CHECK = r"(?<![\w.])(?:adc_appkit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADC_APPKIT_HELP = [
    "# adc_appkit - مكتبة adc_appkit للغة APL",
]

_ADC_APPKIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adc_appkit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADC_APPKIT_CONSTS:
        return ADC_APPKIT_CONSTS[word]
    if word in ADC_APPKIT_FUNCS:
        return ADC_APPKIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADC_APPKIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADC_APPKIT_TOKEN.sub(_adc_appkit_replace, text)

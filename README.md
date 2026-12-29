Last updated: 2026-12-24

# مكتبة adc_appkit للغة APL

مكتبة adc_appkit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `adc_appkit`.

## التثبيت

```
عمار مكتبة تحميل adc_appkit
```

أو من داخل مشروعك:

```apl
استورد adc_appkit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `adc_appkit`، فلازم تكون متسطبة:

```
pip install adc-appkit
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 34، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ادك_ابكيت_أساس_اب_أساس_اب` | `adc_appkit.base_app.BaseApp` | دالة |
| `ادك_ابكيت_أساس_اب_أساس_اب_إيقاف` | `adc_appkit.base_app.BaseApp.stop` | دالة |
| `ادك_ابكيت_أساس_اب_أساس_اب_بدء` | `adc_appkit.base_app.BaseApp.start` | دالة |
| `ادك_ابكيت_أساس_اب_أساس_اب_ريكويست_سكوب` | `adc_appkit.base_app.BaseApp.request_scope` | دالة |
| `ادك_ابكيت_أساس_اب_أساس_اب_هيلثتشيك` | `adc_appkit.base_app.BaseApp.healthcheck` | دالة |
| `ادك_ابكيت_دي_كونتينير_DI_كونتينير` | `adc_appkit.di_container.DIContainer` | دالة |
| `ادك_ابكيت_دي_كونتينير_DI_كونتينير_جلب_توبولوجيكال_وردير` | `adc_appkit.di_container.DIContainer.get_topological_order` | دالة |
| `ادك_ابكيت_دي_كونتينير_DI_كونتينير_جلب_ديبيندينسيس_توبولوجيكال_وردير` | `adc_appkit.di_container.DIContainer.get_dependencies_topological_order` | دالة |
| `ادك_ابكيت_دي_كونتينير_DI_كونتينير_جلب_كومبونينت` | `adc_appkit.di_container.DIContainer.get_component` | دالة |
| `ادك_ابكيت_دي_كونتينير_DI_كونتينير_ريجيستير` | `adc_appkit.di_container.DIContainer.register` | دالة |
| `ادك_ابكيت_دي_كونتينير_DI_كونتينير_فاليدات_ديبيندينسي_جراف` | `adc_appkit.di_container.DIContainer.validate_dependency_graph` | دالة |
| `ادك_ابكيت_ريكويست_سكوب_جلب_ريكويست_سكوب` | `adc_appkit.request_scope.get_request_scope` | دالة |
| `ادك_ابكيت_ريكويست_سكوب_ريكويست_سكوب` | `adc_appkit.request_scope.RequestScope` | دالة |
| `ادك_ابكيت_ريكويست_سكوب_ريكويست_سكوب_جلب` | `adc_appkit.request_scope.RequestScope.get` | دالة |
| `ادك_ابكيت_ريكويست_سكوب_ريكويست_سكوب_وس` | `adc_appkit.request_scope.RequestScope.use` | دالة |
| `ادك_ابكيت_كومبونينت_ماناجير_كومبونينت` | `adc_appkit.component_manager.component` | دالة |
| `ادك_ابكيت_كومبونينت_ماناجير_كومبونينت_حالة` | `adc_appkit.component_manager.ComponentState` | دالة |
| `ادك_ابكيت_كومبونينت_ماناجير_كومبونينت_ديسكريبتور` | `adc_appkit.component_manager.ComponentDescriptor` | دالة |
| `ادك_ابكيت_كومبونينت_ماناجير_كومبونينت_ستراتيجي` | `adc_appkit.component_manager.ComponentStrategy` | دالة |
| `ادك_ابكيت_كومبونينت_ماناجير_كومبونينت_معلومات` | `adc_appkit.component_manager.ComponentInfo` | دالة |
| `ادك_ابكيت_كومبونينت_ماناجير_كومبونينت_معلومات_ضبط_حالة` | `adc_appkit.component_manager.ComponentInfo.set_state` | دالة |
| `ادك_ابكيت_كومبونينتس_بج_PG` | `adc_appkit.components.pg.PG` | دالة |
| `ادك_ابكيت_كومبونينتس_بج_PG_هل_اليف` | `adc_appkit.components.pg.PG.is_alive` | دالة |
| `ادك_ابكيت_كومبونينتس_س_3_S3` | `adc_appkit.components.s3.S3` | دالة |
| `ادك_ابكيت_كومبونينتس_س_3_S3_هل_اليف` | `adc_appkit.components.s3.S3.is_alive` | دالة |
| `ادك_ابكيت_كومبونينتس_كومبونينت_إنشاء_كومبونينت` | `adc_appkit.components.component.create_component` | دالة |
| `ادك_ابكيت_كومبونينتس_كومبونينت_كومبونينت` | `adc_appkit.components.component.Component` | دالة |
| `ادك_ابكيت_كومبونينتس_كومبونينت_كومبونينت_إيقاف` | `adc_appkit.components.component.Component.stop` | دالة |
| `ادك_ابكيت_كومبونينتس_كومبونينت_كومبونينت_بدء` | `adc_appkit.components.component.Component.start` | دالة |
| `ادك_ابكيت_كومبونينتس_كومبونينت_كومبونينت_ضبط_إعداد` | `adc_appkit.components.component.Component.set_config` | دالة |
| `ادك_ابكيت_كومبونينتس_كومبونينت_كومبونينت_ضبط_اب` | `adc_appkit.components.component.Component.set_app` | دالة |
| `ادك_ابكيت_كومبونينتس_كومبونينت_كومبونينت_هل_اليف` | `adc_appkit.components.component.Component.is_alive` | دالة |
| `ادك_ابكيت_كومبونينتس_هتب_HTTP` | `adc_appkit.components.http.HTTP` | دالة |
| `ادك_ابكيت_كومبونينتس_هتب_HTTP_هل_اليف` | `adc_appkit.components.http.HTTP.is_alive` | دالة |
| `ادك_ابكيت_أساس_اب_TYPE_تشيكينج` | `adc_appkit.base_app.TYPE_CHECKING` | ثابت |
| `ادك_ابكيت_دي_كونتينير_TYPE_تشيكينج` | `adc_appkit.di_container.TYPE_CHECKING` | ثابت |
| `ادك_ابكيت_ريكويست_سكوب_TYPE_تشيكينج` | `adc_appkit.request_scope.TYPE_CHECKING` | ثابت |
| `ادك_ابكيت_كومبونينتس_كومبونينت_TYPE_تشيكينج` | `adc_appkit.components.component.TYPE_CHECKING` | ثابت |

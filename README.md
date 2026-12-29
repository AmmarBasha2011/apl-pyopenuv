Last updated: 2026-12-20

# مكتبة pyopenuv للغة APL

مكتبة pyopenuv للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyopenuv`.

## التثبيت

```
عمار مكتبة تحميل pyopenuv
```

أو من داخل مشروعك:

```apl
استورد pyopenuv
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyopenuv`، فلازم تكون متسطبة:

```
pip install pyopenuv
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 12، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باي_أوبن_يو_في_كلينت_كلينت` | `pyopenuv.client.Client` | دالة |
| `باي_أوبن_يو_في_كلينت_كلينت_ابي_إحصاءات` | `pyopenuv.client.Client.api_statistics` | دالة |
| `باي_أوبن_يو_في_كلينت_كلينت_ابي_ستاتوس` | `pyopenuv.client.Client.api_status` | دالة |
| `باي_أوبن_يو_في_كلينت_كلينت_وف_بروتيكتيون_نافذة` | `pyopenuv.client.Client.uv_protection_window` | دالة |
| `باي_أوبن_يو_في_كلينت_كلينت_وف_فهرس` | `pyopenuv.client.Client.uv_index` | دالة |
| `باي_أوبن_يو_في_كلينت_كلينت_وف_فوريكاست` | `pyopenuv.client.Client.uv_forecast` | دالة |
| `باي_أوبن_يو_في_يرورس_ابي_ونافيلابل_خطأ` | `pyopenuv.errors.ApiUnavailableError` | دالة |
| `باي_أوبن_يو_في_يرورس_افتح_وف_خطأ` | `pyopenuv.errors.OpenUvError` | دالة |
| `باي_أوبن_يو_في_يرورس_ريس_خطأ` | `pyopenuv.errors.raise_error` | دالة |
| `باي_أوبن_يو_في_يرورس_ريكويست_خطأ` | `pyopenuv.errors.RequestError` | دالة |
| `باي_أوبن_يو_في_يرورس_معدل_حد_يكسيديد_خطأ` | `pyopenuv.errors.RateLimitExceededError` | دالة |
| `باي_أوبن_يو_في_يرورس_ينفاليد_ابي_مفتاح_خطأ` | `pyopenuv.errors.InvalidApiKeyError` | دالة |
| `باي_أوبن_يو_في_كلينت_API_URL_سكافولد` | `pyopenuv.client.API_URL_SCAFFOLD` | ثابت |
| `باي_أوبن_يو_في_كلينت_افتراضي_بروتيكتيون_HIGH` | `pyopenuv.client.DEFAULT_PROTECTION_HIGH` | ثابت |
| `باي_أوبن_يو_في_كلينت_افتراضي_بروتيكتيون_LOW` | `pyopenuv.client.DEFAULT_PROTECTION_LOW` | ثابت |
| `باي_أوبن_يو_في_كلينت_افتراضي_مهلة` | `pyopenuv.client.DEFAULT_TIMEOUT` | ثابت |

# مكتبة proxyproviders للغة APL

مكتبة proxyproviders للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `proxyproviders`.

## التثبيت

```
عمار مكتبة تحميل proxyproviders
```

أو من داخل مشروعك:

```apl
استورد proxyproviders
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `proxyproviders`، فلازم تكون متسطبة:

```
pip install proxyproviders
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 38، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بروكسيبروفيديرس_الجوريثمس_أول` | `proxyproviders.algorithms.First` | دالة |
| `بروكسيبروفيديرس_الجوريثمس_أول_سيليكت` | `proxyproviders.algorithms.First.select` | دالة |
| `بروكسيبروفيديرس_الجوريثمس_الجوريثم` | `proxyproviders.algorithms.Algorithm` | دالة |
| `بروكسيبروفيديرس_الجوريثمس_الجوريثم_سيليكت` | `proxyproviders.algorithms.Algorithm.select` | دالة |
| `بروكسيبروفيديرس_الجوريثمس_راوند_روبين` | `proxyproviders.algorithms.RoundRobin` | دالة |
| `بروكسيبروفيديرس_الجوريثمس_راوند_روبين_سيليكت` | `proxyproviders.algorithms.RoundRobin.select` | دالة |
| `بروكسيبروفيديرس_الجوريثمس_عشوائي` | `proxyproviders.algorithms.Random` | دالة |
| `بروكسيبروفيديرس_الجوريثمس_عشوائي_سيليكت` | `proxyproviders.algorithms.Random.select` | دالة |
| `بروكسيبروفيديرس_بروكسي_بروفيدير_بروكسي_إعداد` | `proxyproviders.proxy_provider.ProxyConfig` | دالة |
| `بروكسيبروفيديرس_بروكسي_بروفيدير_بروكسي_بروفيدير` | `proxyproviders.proxy_provider.ProxyProvider` | دالة |
| `بروكسيبروفيديرس_بروكسي_بروفيدير_بروكسي_بروفيدير_افيلابل_بروكسيس` | `proxyproviders.proxy_provider.ProxyProvider.available_proxies` | دالة |
| `بروكسيبروفيديرس_بروكسي_بروفيدير_بروكسي_بروفيدير_جلب_بروكسي` | `proxyproviders.proxy_provider.ProxyProvider.get_proxy` | دالة |
| `بروكسيبروفيديرس_بروكسي_بروفيدير_بروكسي_بروفيدير_ريبورت_سوكسيس` | `proxyproviders.proxy_provider.ProxyProvider.report_success` | دالة |
| `بروكسيبروفيديرس_بروكسي_بروفيدير_بروكسي_بروفيدير_ريبورت_فيلور` | `proxyproviders.proxy_provider.ProxyProvider.report_failure` | دالة |
| `بروكسيبروفيديرس_بروكسي_بروفيدير_بروكسي_بروفيدير_شاولد_ريفريش` | `proxyproviders.proxy_provider.ProxyProvider.should_refresh` | دالة |
| `بروكسيبروفيديرس_بروكسي_بروفيدير_بروكسي_بروفيدير_قائمة_بروكسيس` | `proxyproviders.proxy_provider.ProxyProvider.list_proxies` | دالة |
| `بروكسيبروفيديرس_سيسيون_روتاتينج_سيسيون` | `proxyproviders.session.RotatingSession` | دالة |
| `بروكسيبروفيديرس_سيسيون_روتاتينج_سيسيون_ريكويست` | `proxyproviders.session.RotatingSession.request` | دالة |
| `بروكسيبروفيديرس_سيسيون_روتاتينج_سيسيون_سيند` | `proxyproviders.session.RotatingSession.send` | دالة |
| `بروكسيبروفيديرس_موديلس_بروكسي_بروكسي` | `proxyproviders.models.proxy.Proxy` | دالة |
| `بروكسيبروفيديرس_موديلس_بروكسي_بروكسي_إلى_ورل` | `proxyproviders.models.proxy.Proxy.to_url` | دالة |
| `بروكسيبروفيديرس_موديلس_بروكسي_بروكسي_فروم_نص` | `proxyproviders.models.proxy.Proxy.from_string` | دالة |
| `بروكسيبروفيديرس_موديلس_بروكسي_بروكسي_فروم_ورل` | `proxyproviders.models.proxy.Proxy.from_url` | دالة |
| `بروكسيبروفيديرس_موديلس_بروكسي_بروكسي_فورمات` | `proxyproviders.models.proxy.Proxy.format` | دالة |
| `بروكسيبروفيديرس_موديلس_فورماتس_بارس_بروكسي_نص` | `proxyproviders.models.formats.parse_proxy_string` | دالة |
| `بروكسيبروفيديرس_موديلس_فورماتس_بروكسي_فورمات` | `proxyproviders.models.formats.ProxyFormat` | دالة |
| `بروكسيبروفيديرس_موديلس_فورماتس_فورمات_بروكسي` | `proxyproviders.models.formats.format_proxy` | دالة |
| `بروكسيبروفيديرس_موديلس_فورماتس_هوست_فور_ورل` | `proxyproviders.models.formats.host_for_url` | دالة |
| `بروكسيبروفيديرس_هتبكس_ترانسبورت_اسينك_روتاتينج_ترانسبورت` | `proxyproviders.httpx_transport.AsyncRotatingTransport` | دالة |
| `بروكسيبروفيديرس_هتبكس_ترانسبورت_اسينك_روتاتينج_ترانسبورت_اكلوس` | `proxyproviders.httpx_transport.AsyncRotatingTransport.aclose` | دالة |
| `بروكسيبروفيديرس_هتبكس_ترانسبورت_اسينك_روتاتينج_ترانسبورت_هاندل_اسينك_ريكويست` | `proxyproviders.httpx_transport.AsyncRotatingTransport.handle_async_request` | دالة |
| `بروكسيبروفيديرس_هتبكس_ترانسبورت_روتاتينج_ترانسبورت` | `proxyproviders.httpx_transport.RotatingTransport` | دالة |
| `بروكسيبروفيديرس_هتبكس_ترانسبورت_روتاتينج_ترانسبورت_أغلق` | `proxyproviders.httpx_transport.RotatingTransport.close` | دالة |
| `بروكسيبروفيديرس_هتبكس_ترانسبورت_روتاتينج_ترانسبورت_هاندل_ريكويست` | `proxyproviders.httpx_transport.RotatingTransport.handle_request` | دالة |
| `بروكسيبروفيديرس_يكسيبتيونس_بروكسي_بروفيدير_استثناء` | `proxyproviders.exceptions.ProxyProviderException` | دالة |
| `بروكسيبروفيديرس_يكسيبتيونس_بروكسي_فيتش_استثناء` | `proxyproviders.exceptions.ProxyFetchException` | دالة |
| `بروكسيبروفيديرس_يكسيبتيونس_بروكسي_كونفيرسيون_استثناء` | `proxyproviders.exceptions.ProxyConversionException` | دالة |
| `بروكسيبروفيديرس_يكسيبتيونس_بروكسي_ينفاليد_ريسبونس_استثناء` | `proxyproviders.exceptions.ProxyInvalidResponseException` | دالة |
| `بروكسيبروفيديرس_بروكسي_بروفيدير_TYPE_تشيكينج` | `proxyproviders.proxy_provider.TYPE_CHECKING` | ثابت |
| `بروكسيبروفيديرس_سيسيون_TYPE_تشيكينج` | `proxyproviders.session.TYPE_CHECKING` | ثابت |
| `بروكسيبروفيديرس_موديلس_فورماتس_TYPE_تشيكينج` | `proxyproviders.models.formats.TYPE_CHECKING` | ثابت |
| `بروكسيبروفيديرس_هتبكس_ترانسبورت_TYPE_تشيكينج` | `proxyproviders.httpx_transport.TYPE_CHECKING` | ثابت |

"""مولّد تلقائياً — مكتبة proxyproviders لـ APL.

مكتبة proxyproviders للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية proxyproviders، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROXYPROVIDERS_FUNCS = {
    "بروكسيبروفيديرس_الجوريثمس_أول": "proxyproviders.algorithms.First",
    "بروكسيبروفيديرس_الجوريثمس_أول_سيليكت": "proxyproviders.algorithms.First.select",
    "بروكسيبروفيديرس_الجوريثمس_الجوريثم": "proxyproviders.algorithms.Algorithm",
    "بروكسيبروفيديرس_الجوريثمس_الجوريثم_سيليكت": "proxyproviders.algorithms.Algorithm.select",
    "بروكسيبروفيديرس_الجوريثمس_راوند_روبين": "proxyproviders.algorithms.RoundRobin",
    "بروكسيبروفيديرس_الجوريثمس_راوند_روبين_سيليكت": "proxyproviders.algorithms.RoundRobin.select",
    "بروكسيبروفيديرس_الجوريثمس_عشوائي": "proxyproviders.algorithms.Random",
    "بروكسيبروفيديرس_الجوريثمس_عشوائي_سيليكت": "proxyproviders.algorithms.Random.select",
    "بروكسيبروفيديرس_بروكسي_بروفيدير_بروكسي_إعداد": "proxyproviders.proxy_provider.ProxyConfig",
    "بروكسيبروفيديرس_بروكسي_بروفيدير_بروكسي_بروفيدير": "proxyproviders.proxy_provider.ProxyProvider",
    "بروكسيبروفيديرس_بروكسي_بروفيدير_بروكسي_بروفيدير_افيلابل_بروكسيس": "proxyproviders.proxy_provider.ProxyProvider.available_proxies",
    "بروكسيبروفيديرس_بروكسي_بروفيدير_بروكسي_بروفيدير_جلب_بروكسي": "proxyproviders.proxy_provider.ProxyProvider.get_proxy",
    "بروكسيبروفيديرس_بروكسي_بروفيدير_بروكسي_بروفيدير_ريبورت_سوكسيس": "proxyproviders.proxy_provider.ProxyProvider.report_success",
    "بروكسيبروفيديرس_بروكسي_بروفيدير_بروكسي_بروفيدير_ريبورت_فيلور": "proxyproviders.proxy_provider.ProxyProvider.report_failure",
    "بروكسيبروفيديرس_بروكسي_بروفيدير_بروكسي_بروفيدير_شاولد_ريفريش": "proxyproviders.proxy_provider.ProxyProvider.should_refresh",
    "بروكسيبروفيديرس_بروكسي_بروفيدير_بروكسي_بروفيدير_قائمة_بروكسيس": "proxyproviders.proxy_provider.ProxyProvider.list_proxies",
    "بروكسيبروفيديرس_سيسيون_روتاتينج_سيسيون": "proxyproviders.session.RotatingSession",
    "بروكسيبروفيديرس_سيسيون_روتاتينج_سيسيون_ريكويست": "proxyproviders.session.RotatingSession.request",
    "بروكسيبروفيديرس_سيسيون_روتاتينج_سيسيون_سيند": "proxyproviders.session.RotatingSession.send",
    "بروكسيبروفيديرس_موديلس_بروكسي_بروكسي": "proxyproviders.models.proxy.Proxy",
    "بروكسيبروفيديرس_موديلس_بروكسي_بروكسي_إلى_ورل": "proxyproviders.models.proxy.Proxy.to_url",
    "بروكسيبروفيديرس_موديلس_بروكسي_بروكسي_فروم_نص": "proxyproviders.models.proxy.Proxy.from_string",
    "بروكسيبروفيديرس_موديلس_بروكسي_بروكسي_فروم_ورل": "proxyproviders.models.proxy.Proxy.from_url",
    "بروكسيبروفيديرس_موديلس_بروكسي_بروكسي_فورمات": "proxyproviders.models.proxy.Proxy.format",
    "بروكسيبروفيديرس_موديلس_فورماتس_بارس_بروكسي_نص": "proxyproviders.models.formats.parse_proxy_string",
    "بروكسيبروفيديرس_موديلس_فورماتس_بروكسي_فورمات": "proxyproviders.models.formats.ProxyFormat",
    "بروكسيبروفيديرس_موديلس_فورماتس_فورمات_بروكسي": "proxyproviders.models.formats.format_proxy",
    "بروكسيبروفيديرس_موديلس_فورماتس_هوست_فور_ورل": "proxyproviders.models.formats.host_for_url",
    "بروكسيبروفيديرس_هتبكس_ترانسبورت_اسينك_روتاتينج_ترانسبورت": "proxyproviders.httpx_transport.AsyncRotatingTransport",
    "بروكسيبروفيديرس_هتبكس_ترانسبورت_اسينك_روتاتينج_ترانسبورت_اكلوس": "proxyproviders.httpx_transport.AsyncRotatingTransport.aclose",
    "بروكسيبروفيديرس_هتبكس_ترانسبورت_اسينك_روتاتينج_ترانسبورت_هاندل_اسينك_ريكويست": "proxyproviders.httpx_transport.AsyncRotatingTransport.handle_async_request",
    "بروكسيبروفيديرس_هتبكس_ترانسبورت_روتاتينج_ترانسبورت": "proxyproviders.httpx_transport.RotatingTransport",
    "بروكسيبروفيديرس_هتبكس_ترانسبورت_روتاتينج_ترانسبورت_أغلق": "proxyproviders.httpx_transport.RotatingTransport.close",
    "بروكسيبروفيديرس_هتبكس_ترانسبورت_روتاتينج_ترانسبورت_هاندل_ريكويست": "proxyproviders.httpx_transport.RotatingTransport.handle_request",
    "بروكسيبروفيديرس_يكسيبتيونس_بروكسي_بروفيدير_استثناء": "proxyproviders.exceptions.ProxyProviderException",
    "بروكسيبروفيديرس_يكسيبتيونس_بروكسي_فيتش_استثناء": "proxyproviders.exceptions.ProxyFetchException",
    "بروكسيبروفيديرس_يكسيبتيونس_بروكسي_كونفيرسيون_استثناء": "proxyproviders.exceptions.ProxyConversionException",
    "بروكسيبروفيديرس_يكسيبتيونس_بروكسي_ينفاليد_ريسبونس_استثناء": "proxyproviders.exceptions.ProxyInvalidResponseException",
}

PROXYPROVIDERS_CONSTS = {
    "بروكسيبروفيديرس_بروكسي_بروفيدير_TYPE_تشيكينج": "proxyproviders.proxy_provider.TYPE_CHECKING",
    "بروكسيبروفيديرس_سيسيون_TYPE_تشيكينج": "proxyproviders.session.TYPE_CHECKING",
    "بروكسيبروفيديرس_موديلس_فورماتس_TYPE_تشيكينج": "proxyproviders.models.formats.TYPE_CHECKING",
    "بروكسيبروفيديرس_هتبكس_ترانسبورت_TYPE_تشيكينج": "proxyproviders.httpx_transport.TYPE_CHECKING",
}

IMPORT_MODULES = ['proxyproviders', 'proxyproviders.algorithms', 'proxyproviders.exceptions', 'proxyproviders.httpx_transport', 'proxyproviders.models.formats', 'proxyproviders.models.proxy', 'proxyproviders.proxy_provider', 'proxyproviders.session']
IMPORT_CHECK = r"(?<![\w.])(?:proxyproviders)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROXYPROVIDERS_HELP = [
    "# proxyproviders - مكتبة proxyproviders للغة APL",
]

_PROXYPROVIDERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _proxyproviders_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROXYPROVIDERS_CONSTS:
        return PROXYPROVIDERS_CONSTS[word]
    if word in PROXYPROVIDERS_FUNCS:
        return PROXYPROVIDERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROXYPROVIDERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROXYPROVIDERS_TOKEN.sub(_proxyproviders_replace, text)

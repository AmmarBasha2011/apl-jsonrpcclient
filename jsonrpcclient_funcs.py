"""مولّد تلقائياً — مكتبة jsonrpcclient لـ APL.

مكتبة jsonrpcclient للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonrpcclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONRPCCLIENT_FUNCS = {
    "جسونربكلينت_ريسبونسيس_إلى_ريسبونس": "jsonrpcclient.responses.to_response",
    "جسونربكلينت_ريسبونسيس_بارس": "jsonrpcclient.responses.parse",
    "جسونربكلينت_ريسبونسيس_بارس_جسون": "jsonrpcclient.responses.parse_json",
    "جسونربكلينت_ريسبونسيس_خطأ": "jsonrpcclient.responses.Error",
    "جسونربكلينت_ريسبونسيس_وك": "jsonrpcclient.responses.Ok",
    "جسونربكلينت_ريسبونسيس_ينفاليد_ريسبونس": "jsonrpcclient.responses.InvalidResponse",
    "جسونربكلينت_ريكويستس_ريكويست": "jsonrpcclient.requests.request",
    "جسونربكلينت_ريكويستس_ريكويست_بور": "jsonrpcclient.requests.request_pure",
    "جسونربكلينت_ريكويستس_ريكويست_جسون": "jsonrpcclient.requests.request_json",
    "جسونربكلينت_ريكويستس_ريكويست_جسون_عشوائي": "jsonrpcclient.requests.request_json_random",
    "جسونربكلينت_ريكويستس_ريكويست_جسون_هيكس": "jsonrpcclient.requests.request_json_hex",
    "جسونربكلينت_ريكويستس_ريكويست_جسون_ويد": "jsonrpcclient.requests.request_json_uuid",
    "جسونربكلينت_ريكويستس_ريكويست_عشوائي": "jsonrpcclient.requests.request_random",
    "جسونربكلينت_ريكويستس_ريكويست_هيكس": "jsonrpcclient.requests.request_hex",
    "جسونربكلينت_ريكويستس_ريكويست_ويد": "jsonrpcclient.requests.request_uuid",
    "جسونربكلينت_ريكويستس_ريكويست_يمبور": "jsonrpcclient.requests.request_impure",
    "جسونربكلينت_ريكويستس_نوتيفيكاتيون": "jsonrpcclient.requests.notification",
    "جسونربكلينت_ريكويستس_نوتيفيكاتيون_بور": "jsonrpcclient.requests.notification_pure",
    "جسونربكلينت_ريكويستس_نوتيفيكاتيون_جسون": "jsonrpcclient.requests.notification_json",
    "جسونربكلينت_سينتينيلس_سينتينيل": "jsonrpcclient.sentinels.Sentinel",
    "جسونربكلينت_وتيلس_كومبوس": "jsonrpcclient.utils.compose",
    "جسونربكلينت_يد_جينيراتورس_ديسيمال": "jsonrpcclient.id_generators.decimal",
    "جسونربكلينت_يد_جينيراتورس_عشوائي": "jsonrpcclient.id_generators.random",
    "جسونربكلينت_يد_جينيراتورس_هيكساديسيمال": "jsonrpcclient.id_generators.hexadecimal",
    "جسونربكلينت_يد_جينيراتورس_ويد": "jsonrpcclient.id_generators.uuid",
}

JSONRPCCLIENT_CONSTS = {
}

IMPORT_MODULES = ['jsonrpcclient', 'jsonrpcclient.id_generators', 'jsonrpcclient.requests', 'jsonrpcclient.responses', 'jsonrpcclient.sentinels', 'jsonrpcclient.utils']
IMPORT_CHECK = r"(?<![\w.])(?:jsonrpcclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONRPCCLIENT_HELP = [
    "# jsonrpcclient - مكتبة jsonrpcclient للغة APL",
]

_JSONRPCCLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonrpcclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONRPCCLIENT_CONSTS:
        return JSONRPCCLIENT_CONSTS[word]
    if word in JSONRPCCLIENT_FUNCS:
        return JSONRPCCLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONRPCCLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONRPCCLIENT_TOKEN.sub(_jsonrpcclient_replace, text)

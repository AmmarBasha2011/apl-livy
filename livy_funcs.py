"""مولّد تلقائياً — مكتبة livy لـ APL.

مكتبة livy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية livy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIVY_FUNCS = {
    "ليفي_باتش_ليفي_باتش": "livy.batch.LivyBatch",
    "ليفي_باتش_ليفي_باتش_إنشاء": "livy.batch.LivyBatch.create",
    "ليفي_باتش_ليفي_باتش_انتظار": "livy.batch.LivyBatch.wait",
    "ليفي_باتش_ليفي_باتش_سجل": "livy.batch.LivyBatch.log",
    "ليفي_باتش_ليفي_باتش_كيل": "livy.batch.LivyBatch.kill",
    "ليفي_سيسيون_ليفي_سيسيون": "livy.session.LivySession",
    "ليفي_سيسيون_ليفي_سيسيون_أغلق": "livy.session.LivySession.close",
    "ليفي_سيسيون_ليفي_سيسيون_إنشاء": "livy.session.LivySession.create",
    "ليفي_سيسيون_ليفي_سيسيون_اقرأ": "livy.session.LivySession.read",
    "ليفي_سيسيون_ليفي_سيسيون_اقرأ_سقل": "livy.session.LivySession.read_sql",
    "ليفي_سيسيون_ليفي_سيسيون_انتظار": "livy.session.LivySession.wait",
    "ليفي_سيسيون_ليفي_سيسيون_دونلود": "livy.session.LivySession.download",
    "ليفي_سيسيون_ليفي_سيسيون_دونلود_سقل": "livy.session.LivySession.download_sql",
    "ليفي_سيسيون_ليفي_سيسيون_شغّل": "livy.session.LivySession.run",
    "ليفي_سيسيون_ليفي_سيسيون_وبلود": "livy.session.LivySession.upload",
    "ليفي_كلينت_جسون_كلينت": "livy.client.JsonClient",
    "ليفي_كلينت_جسون_كلينت_أغلق": "livy.client.JsonClient.close",
    "ليفي_كلينت_جسون_كلينت_احذف": "livy.client.JsonClient.delete",
    "ليفي_كلينت_جسون_كلينت_بوست": "livy.client.JsonClient.post",
    "ليفي_كلينت_جسون_كلينت_جلب": "livy.client.JsonClient.get",
    "ليفي_كلينت_ليفي_كلينت": "livy.client.LivyClient",
    "ليفي_كلينت_ليفي_كلينت_أغلق": "livy.client.LivyClient.close",
    "ليفي_كلينت_ليفي_كلينت_إنشاء_باتش": "livy.client.LivyClient.create_batch",
    "ليفي_كلينت_ليفي_كلينت_إنشاء_ستاتيمينت": "livy.client.LivyClient.create_statement",
    "ليفي_كلينت_ليفي_كلينت_إنشاء_سيسيون": "livy.client.LivyClient.create_session",
    "ليفي_كلينت_ليفي_كلينت_احذف_باتش": "livy.client.LivyClient.delete_batch",
    "ليفي_كلينت_ليفي_كلينت_احذف_سيسيون": "livy.client.LivyClient.delete_session",
    "ليفي_كلينت_ليفي_كلينت_جلب_باتش": "livy.client.LivyClient.get_batch",
    "ليفي_كلينت_ليفي_كلينت_جلب_باتش_سجل": "livy.client.LivyClient.get_batch_log",
    "ليفي_كلينت_ليفي_كلينت_جلب_ستاتيمينت": "livy.client.LivyClient.get_statement",
    "ليفي_كلينت_ليفي_كلينت_جلب_سيسيون": "livy.client.LivyClient.get_session",
    "ليفي_كلينت_ليفي_كلينت_سيرفير_فيرسيون": "livy.client.LivyClient.server_version",
    "ليفي_كلينت_ليفي_كلينت_قائمة_باتشيس": "livy.client.LivyClient.list_batches",
    "ليفي_كلينت_ليفي_كلينت_قائمة_ستاتيمينتس": "livy.client.LivyClient.list_statements",
    "ليفي_كلينت_ليفي_كلينت_قائمة_سيسيونس": "livy.client.LivyClient.list_sessions",
    "ليفي_كلينت_ليفي_كلينت_ليجاسي_سيرفير": "livy.client.LivyClient.legacy_server",
    "ليفي_موديلس_اوتبوت": "livy.models.Output",
    "ليفي_موديلس_اوتبوت_ريس_فور_ستاتوس": "livy.models.Output.raise_for_status",
    "ليفي_موديلس_اوتبوت_ستاتوس": "livy.models.OutputStatus",
    "ليفي_موديلس_اوتبوت_فروم_جسون": "livy.models.Output.from_json",
    "ليفي_موديلس_باتش": "livy.models.Batch",
    "ليفي_موديلس_باتش_سجل": "livy.models.BatchLog",
    "ليفي_موديلس_باتش_سجل_فروم_جسون": "livy.models.BatchLog.from_json",
    "ليفي_موديلس_باتش_فروم_جسون": "livy.models.Batch.from_json",
    "ليفي_موديلس_سبارك_رونتيم_خطأ": "livy.models.SparkRuntimeError",
    "ليفي_موديلس_ستاتيمينت": "livy.models.Statement",
    "ليفي_موديلس_ستاتيمينت_حالة": "livy.models.StatementState",
    "ليفي_موديلس_ستاتيمينت_فروم_جسون": "livy.models.Statement.from_json",
    "ليفي_موديلس_ستاتيمينت_كيند": "livy.models.StatementKind",
    "ليفي_موديلس_سيسيون": "livy.models.Session",
    "ليفي_موديلس_سيسيون_حالة": "livy.models.SessionState",
    "ليفي_موديلس_سيسيون_فروم_جسون": "livy.models.Session.from_json",
    "ليفي_موديلس_سيسيون_كيند": "livy.models.SessionKind",
    "ليفي_موديلس_فيرسيون": "livy.models.Version",
    "ليفي_وتيلس_بولينج_ينتيرفالس": "livy.utils.polling_intervals",
}

LIVY_CONSTS = {
    "ليفي_سيسيون_إنشاء_داتافرام_تيمبلات_SPARK": "livy.session.CREATE_DATAFRAME_TEMPLATE_SPARK",
    "ليفي_سيسيون_إنشاء_داتافرام_تيمبلات_بيسبارك": "livy.session.CREATE_DATAFRAME_TEMPLATE_PYSPARK",
    "ليفي_سيسيون_إنشاء_داتافرام_تيمبلات_سباركر": "livy.session.CREATE_DATAFRAME_TEMPLATE_SPARKR",
    "ليفي_سيسيون_سيرياليس_داتافرام_تيمبلات_SPARK": "livy.session.SERIALISE_DATAFRAME_TEMPLATE_SPARK",
    "ليفي_سيسيون_سيرياليس_داتافرام_تيمبلات_بيسبارك": "livy.session.SERIALISE_DATAFRAME_TEMPLATE_PYSPARK",
    "ليفي_سيسيون_سيرياليس_داتافرام_تيمبلات_سباركر": "livy.session.SERIALISE_DATAFRAME_TEMPLATE_SPARKR",
}

IMPORT_MODULES = ['livy', 'livy.batch', 'livy.client', 'livy.models', 'livy.session', 'livy.utils']
IMPORT_CHECK = r"(?<![\w.])(?:livy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIVY_HELP = [
    "# livy - مكتبة livy للغة APL",
]

_LIVY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _livy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIVY_CONSTS:
        return LIVY_CONSTS[word]
    if word in LIVY_FUNCS:
        return LIVY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIVY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIVY_TOKEN.sub(_livy_replace, text)

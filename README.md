Last updated: 2026-12-06

# مكتبة livy للغة APL

مكتبة livy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `livy`.

## التثبيت

```
عمار مكتبة تحميل livy
```

أو من داخل مشروعك:

```apl
استورد livy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `livy`، فلازم تكون متسطبة:

```
pip install livy
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 55، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليفي_باتش_ليفي_باتش` | `livy.batch.LivyBatch` | دالة |
| `ليفي_باتش_ليفي_باتش_إنشاء` | `livy.batch.LivyBatch.create` | دالة |
| `ليفي_باتش_ليفي_باتش_انتظار` | `livy.batch.LivyBatch.wait` | دالة |
| `ليفي_باتش_ليفي_باتش_سجل` | `livy.batch.LivyBatch.log` | دالة |
| `ليفي_باتش_ليفي_باتش_كيل` | `livy.batch.LivyBatch.kill` | دالة |
| `ليفي_سيسيون_ليفي_سيسيون` | `livy.session.LivySession` | دالة |
| `ليفي_سيسيون_ليفي_سيسيون_أغلق` | `livy.session.LivySession.close` | دالة |
| `ليفي_سيسيون_ليفي_سيسيون_إنشاء` | `livy.session.LivySession.create` | دالة |
| `ليفي_سيسيون_ليفي_سيسيون_اقرأ` | `livy.session.LivySession.read` | دالة |
| `ليفي_سيسيون_ليفي_سيسيون_اقرأ_سقل` | `livy.session.LivySession.read_sql` | دالة |
| `ليفي_سيسيون_ليفي_سيسيون_انتظار` | `livy.session.LivySession.wait` | دالة |
| `ليفي_سيسيون_ليفي_سيسيون_دونلود` | `livy.session.LivySession.download` | دالة |
| `ليفي_سيسيون_ليفي_سيسيون_دونلود_سقل` | `livy.session.LivySession.download_sql` | دالة |
| `ليفي_سيسيون_ليفي_سيسيون_شغّل` | `livy.session.LivySession.run` | دالة |
| `ليفي_سيسيون_ليفي_سيسيون_وبلود` | `livy.session.LivySession.upload` | دالة |
| `ليفي_كلينت_جسون_كلينت` | `livy.client.JsonClient` | دالة |
| `ليفي_كلينت_جسون_كلينت_أغلق` | `livy.client.JsonClient.close` | دالة |
| `ليفي_كلينت_جسون_كلينت_احذف` | `livy.client.JsonClient.delete` | دالة |
| `ليفي_كلينت_جسون_كلينت_بوست` | `livy.client.JsonClient.post` | دالة |
| `ليفي_كلينت_جسون_كلينت_جلب` | `livy.client.JsonClient.get` | دالة |
| `ليفي_كلينت_ليفي_كلينت` | `livy.client.LivyClient` | دالة |
| `ليفي_كلينت_ليفي_كلينت_أغلق` | `livy.client.LivyClient.close` | دالة |
| `ليفي_كلينت_ليفي_كلينت_إنشاء_باتش` | `livy.client.LivyClient.create_batch` | دالة |
| `ليفي_كلينت_ليفي_كلينت_إنشاء_ستاتيمينت` | `livy.client.LivyClient.create_statement` | دالة |
| `ليفي_كلينت_ليفي_كلينت_إنشاء_سيسيون` | `livy.client.LivyClient.create_session` | دالة |
| `ليفي_كلينت_ليفي_كلينت_احذف_باتش` | `livy.client.LivyClient.delete_batch` | دالة |
| `ليفي_كلينت_ليفي_كلينت_احذف_سيسيون` | `livy.client.LivyClient.delete_session` | دالة |
| `ليفي_كلينت_ليفي_كلينت_جلب_باتش` | `livy.client.LivyClient.get_batch` | دالة |
| `ليفي_كلينت_ليفي_كلينت_جلب_باتش_سجل` | `livy.client.LivyClient.get_batch_log` | دالة |
| `ليفي_كلينت_ليفي_كلينت_جلب_ستاتيمينت` | `livy.client.LivyClient.get_statement` | دالة |
| `ليفي_كلينت_ليفي_كلينت_جلب_سيسيون` | `livy.client.LivyClient.get_session` | دالة |
| `ليفي_كلينت_ليفي_كلينت_سيرفير_فيرسيون` | `livy.client.LivyClient.server_version` | دالة |
| `ليفي_كلينت_ليفي_كلينت_قائمة_باتشيس` | `livy.client.LivyClient.list_batches` | دالة |
| `ليفي_كلينت_ليفي_كلينت_قائمة_ستاتيمينتس` | `livy.client.LivyClient.list_statements` | دالة |
| `ليفي_كلينت_ليفي_كلينت_قائمة_سيسيونس` | `livy.client.LivyClient.list_sessions` | دالة |
| `ليفي_كلينت_ليفي_كلينت_ليجاسي_سيرفير` | `livy.client.LivyClient.legacy_server` | دالة |
| `ليفي_موديلس_اوتبوت` | `livy.models.Output` | دالة |
| `ليفي_موديلس_اوتبوت_ريس_فور_ستاتوس` | `livy.models.Output.raise_for_status` | دالة |
| `ليفي_موديلس_اوتبوت_ستاتوس` | `livy.models.OutputStatus` | دالة |
| `ليفي_موديلس_اوتبوت_فروم_جسون` | `livy.models.Output.from_json` | دالة |
| `ليفي_موديلس_باتش` | `livy.models.Batch` | دالة |
| `ليفي_موديلس_باتش_سجل` | `livy.models.BatchLog` | دالة |
| `ليفي_موديلس_باتش_سجل_فروم_جسون` | `livy.models.BatchLog.from_json` | دالة |
| `ليفي_موديلس_باتش_فروم_جسون` | `livy.models.Batch.from_json` | دالة |
| `ليفي_موديلس_سبارك_رونتيم_خطأ` | `livy.models.SparkRuntimeError` | دالة |
| `ليفي_موديلس_ستاتيمينت` | `livy.models.Statement` | دالة |
| `ليفي_موديلس_ستاتيمينت_حالة` | `livy.models.StatementState` | دالة |
| `ليفي_موديلس_ستاتيمينت_فروم_جسون` | `livy.models.Statement.from_json` | دالة |
| `ليفي_موديلس_ستاتيمينت_كيند` | `livy.models.StatementKind` | دالة |
| `ليفي_موديلس_سيسيون` | `livy.models.Session` | دالة |
| `ليفي_موديلس_سيسيون_حالة` | `livy.models.SessionState` | دالة |
| `ليفي_موديلس_سيسيون_فروم_جسون` | `livy.models.Session.from_json` | دالة |
| `ليفي_موديلس_سيسيون_كيند` | `livy.models.SessionKind` | دالة |
| `ليفي_موديلس_فيرسيون` | `livy.models.Version` | دالة |
| `ليفي_وتيلس_بولينج_ينتيرفالس` | `livy.utils.polling_intervals` | دالة |
| `ليفي_سيسيون_إنشاء_داتافرام_تيمبلات_SPARK` | `livy.session.CREATE_DATAFRAME_TEMPLATE_SPARK` | ثابت |
| `ليفي_سيسيون_إنشاء_داتافرام_تيمبلات_بيسبارك` | `livy.session.CREATE_DATAFRAME_TEMPLATE_PYSPARK` | ثابت |
| `ليفي_سيسيون_إنشاء_داتافرام_تيمبلات_سباركر` | `livy.session.CREATE_DATAFRAME_TEMPLATE_SPARKR` | ثابت |
| `ليفي_سيسيون_سيرياليس_داتافرام_تيمبلات_SPARK` | `livy.session.SERIALISE_DATAFRAME_TEMPLATE_SPARK` | ثابت |
| `ليفي_سيسيون_سيرياليس_داتافرام_تيمبلات_بيسبارك` | `livy.session.SERIALISE_DATAFRAME_TEMPLATE_PYSPARK` | ثابت |
| `ليفي_سيسيون_سيرياليس_داتافرام_تيمبلات_سباركر` | `livy.session.SERIALISE_DATAFRAME_TEMPLATE_SPARKR` | ثابت |

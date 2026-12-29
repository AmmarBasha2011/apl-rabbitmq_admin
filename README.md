Last updated: 2026-12-05

# مكتبة rabbitmq_admin للغة APL

مكتبة rabbitmq_admin للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rabbitmq_admin`.

## التثبيت

```
عمار مكتبة تحميل rabbitmq_admin
```

أو من داخل مشروعك:

```apl
استورد rabbitmq_admin
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rabbitmq_admin`، فلازم تكون متسطبة:

```
pip install rabbitmq-admin
```

## الكلمات اللي بتضيفها

**44 عنصراً عربياً** (الدوال: 44، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رابيتمق_ادمين_أساس_ريساورك` | `rabbitmq_admin.base.Resource` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API` | `rabbitmq_admin.api.AdminAPI` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_إنشاء_بوليسي_فور_فهوست` | `rabbitmq_admin.api.AdminAPI.create_policy_for_vhost` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_إنشاء_فهوست` | `rabbitmq_admin.api.AdminAPI.create_vhost` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_إنشاء_وسير` | `rabbitmq_admin.api.AdminAPI.create_user` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_إنشاء_وسير_بيرميسيون` | `rabbitmq_admin.api.AdminAPI.create_user_permission` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_إنشاء_يكستشانج_فور_فهوست` | `rabbitmq_admin.api.AdminAPI.create_exchange_for_vhost` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_احذف_بوليسي_فور_فهوست` | `rabbitmq_admin.api.AdminAPI.delete_policy_for_vhost` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_احذف_فهوست` | `rabbitmq_admin.api.AdminAPI.delete_vhost` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_احذف_كونيكتيون` | `rabbitmq_admin.api.AdminAPI.delete_connection` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_احذف_وسير` | `rabbitmq_admin.api.AdminAPI.delete_user` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_احذف_وسير_بيرميسيون` | `rabbitmq_admin.api.AdminAPI.delete_user_permission` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_احذف_يكستشانج_فور_فهوست` | `rabbitmq_admin.api.AdminAPI.delete_exchange_for_vhost` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_بوست_ديفينيتيونس` | `rabbitmq_admin.api.AdminAPI.post_definitions` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_جلب_بوليسي_فور_فهوست` | `rabbitmq_admin.api.AdminAPI.get_policy_for_vhost` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_جلب_تشانيل` | `rabbitmq_admin.api.AdminAPI.get_channel` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_جلب_ديفينيتيونس` | `rabbitmq_admin.api.AdminAPI.get_definitions` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_جلب_فهوست` | `rabbitmq_admin.api.AdminAPI.get_vhost` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_جلب_كلوستير_اسم` | `rabbitmq_admin.api.AdminAPI.get_cluster_name` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_جلب_كونيكتيون` | `rabbitmq_admin.api.AdminAPI.get_connection` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_جلب_نود` | `rabbitmq_admin.api.AdminAPI.get_node` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_جلب_وسير` | `rabbitmq_admin.api.AdminAPI.get_user` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_جلب_وسير_بيرميسيون` | `rabbitmq_admin.api.AdminAPI.get_user_permission` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_جلب_يكستشانج_فور_فهوست` | `rabbitmq_admin.api.AdminAPI.get_exchange_for_vhost` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_قائمة_بوليسيس` | `rabbitmq_admin.api.AdminAPI.list_policies` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_قائمة_بوليسيس_فور_فهوست` | `rabbitmq_admin.api.AdminAPI.list_policies_for_vhost` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_قائمة_بيرميسيونس` | `rabbitmq_admin.api.AdminAPI.list_permissions` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_قائمة_بيندينجس` | `rabbitmq_admin.api.AdminAPI.list_bindings` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_قائمة_بيندينجس_فور_فهوست` | `rabbitmq_admin.api.AdminAPI.list_bindings_for_vhost` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_قائمة_تشانيلس` | `rabbitmq_admin.api.AdminAPI.list_channels` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_قائمة_فهوستس` | `rabbitmq_admin.api.AdminAPI.list_vhosts` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_قائمة_كونسوميرس` | `rabbitmq_admin.api.AdminAPI.list_consumers` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_قائمة_كونسوميرس_فور_فهوست` | `rabbitmq_admin.api.AdminAPI.list_consumers_for_vhost` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_قائمة_كونيكتيون_تشانيلس` | `rabbitmq_admin.api.AdminAPI.list_connection_channels` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_قائمة_كونيكتيونس` | `rabbitmq_admin.api.AdminAPI.list_connections` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_قائمة_نوديس` | `rabbitmq_admin.api.AdminAPI.list_nodes` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_قائمة_وسير_بيرميسيونس` | `rabbitmq_admin.api.AdminAPI.list_user_permissions` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_قائمة_وسيرس` | `rabbitmq_admin.api.AdminAPI.list_users` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_قائمة_يكستشانجيس` | `rabbitmq_admin.api.AdminAPI.list_exchanges` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_قائمة_يكستشانجيس_فور_فهوست` | `rabbitmq_admin.api.AdminAPI.list_exchanges_for_vhost` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_قائمة_يكستينسيونس` | `rabbitmq_admin.api.AdminAPI.list_extensions` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_هل_فهوست_اليف` | `rabbitmq_admin.api.AdminAPI.is_vhost_alive` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_وفيرفيو` | `rabbitmq_admin.api.AdminAPI.overview` | دالة |
| `رابيتمق_ادمين_ابي_ادمين_API_وهومي` | `rabbitmq_admin.api.AdminAPI.whoami` | دالة |

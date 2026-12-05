"""مولّد تلقائياً — مكتبة rabbitmq_admin لـ APL.

مكتبة rabbitmq_admin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rabbitmq_admin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RABBITMQ_ADMIN_FUNCS = {
    "رابيتمق_ادمين_أساس_ريساورك": "rabbitmq_admin.base.Resource",
    "رابيتمق_ادمين_ابي_ادمين_API": "rabbitmq_admin.api.AdminAPI",
    "رابيتمق_ادمين_ابي_ادمين_API_إنشاء_بوليسي_فور_فهوست": "rabbitmq_admin.api.AdminAPI.create_policy_for_vhost",
    "رابيتمق_ادمين_ابي_ادمين_API_إنشاء_فهوست": "rabbitmq_admin.api.AdminAPI.create_vhost",
    "رابيتمق_ادمين_ابي_ادمين_API_إنشاء_وسير": "rabbitmq_admin.api.AdminAPI.create_user",
    "رابيتمق_ادمين_ابي_ادمين_API_إنشاء_وسير_بيرميسيون": "rabbitmq_admin.api.AdminAPI.create_user_permission",
    "رابيتمق_ادمين_ابي_ادمين_API_إنشاء_يكستشانج_فور_فهوست": "rabbitmq_admin.api.AdminAPI.create_exchange_for_vhost",
    "رابيتمق_ادمين_ابي_ادمين_API_احذف_بوليسي_فور_فهوست": "rabbitmq_admin.api.AdminAPI.delete_policy_for_vhost",
    "رابيتمق_ادمين_ابي_ادمين_API_احذف_فهوست": "rabbitmq_admin.api.AdminAPI.delete_vhost",
    "رابيتمق_ادمين_ابي_ادمين_API_احذف_كونيكتيون": "rabbitmq_admin.api.AdminAPI.delete_connection",
    "رابيتمق_ادمين_ابي_ادمين_API_احذف_وسير": "rabbitmq_admin.api.AdminAPI.delete_user",
    "رابيتمق_ادمين_ابي_ادمين_API_احذف_وسير_بيرميسيون": "rabbitmq_admin.api.AdminAPI.delete_user_permission",
    "رابيتمق_ادمين_ابي_ادمين_API_احذف_يكستشانج_فور_فهوست": "rabbitmq_admin.api.AdminAPI.delete_exchange_for_vhost",
    "رابيتمق_ادمين_ابي_ادمين_API_بوست_ديفينيتيونس": "rabbitmq_admin.api.AdminAPI.post_definitions",
    "رابيتمق_ادمين_ابي_ادمين_API_جلب_بوليسي_فور_فهوست": "rabbitmq_admin.api.AdminAPI.get_policy_for_vhost",
    "رابيتمق_ادمين_ابي_ادمين_API_جلب_تشانيل": "rabbitmq_admin.api.AdminAPI.get_channel",
    "رابيتمق_ادمين_ابي_ادمين_API_جلب_ديفينيتيونس": "rabbitmq_admin.api.AdminAPI.get_definitions",
    "رابيتمق_ادمين_ابي_ادمين_API_جلب_فهوست": "rabbitmq_admin.api.AdminAPI.get_vhost",
    "رابيتمق_ادمين_ابي_ادمين_API_جلب_كلوستير_اسم": "rabbitmq_admin.api.AdminAPI.get_cluster_name",
    "رابيتمق_ادمين_ابي_ادمين_API_جلب_كونيكتيون": "rabbitmq_admin.api.AdminAPI.get_connection",
    "رابيتمق_ادمين_ابي_ادمين_API_جلب_نود": "rabbitmq_admin.api.AdminAPI.get_node",
    "رابيتمق_ادمين_ابي_ادمين_API_جلب_وسير": "rabbitmq_admin.api.AdminAPI.get_user",
    "رابيتمق_ادمين_ابي_ادمين_API_جلب_وسير_بيرميسيون": "rabbitmq_admin.api.AdminAPI.get_user_permission",
    "رابيتمق_ادمين_ابي_ادمين_API_جلب_يكستشانج_فور_فهوست": "rabbitmq_admin.api.AdminAPI.get_exchange_for_vhost",
    "رابيتمق_ادمين_ابي_ادمين_API_قائمة_بوليسيس": "rabbitmq_admin.api.AdminAPI.list_policies",
    "رابيتمق_ادمين_ابي_ادمين_API_قائمة_بوليسيس_فور_فهوست": "rabbitmq_admin.api.AdminAPI.list_policies_for_vhost",
    "رابيتمق_ادمين_ابي_ادمين_API_قائمة_بيرميسيونس": "rabbitmq_admin.api.AdminAPI.list_permissions",
    "رابيتمق_ادمين_ابي_ادمين_API_قائمة_بيندينجس": "rabbitmq_admin.api.AdminAPI.list_bindings",
    "رابيتمق_ادمين_ابي_ادمين_API_قائمة_بيندينجس_فور_فهوست": "rabbitmq_admin.api.AdminAPI.list_bindings_for_vhost",
    "رابيتمق_ادمين_ابي_ادمين_API_قائمة_تشانيلس": "rabbitmq_admin.api.AdminAPI.list_channels",
    "رابيتمق_ادمين_ابي_ادمين_API_قائمة_فهوستس": "rabbitmq_admin.api.AdminAPI.list_vhosts",
    "رابيتمق_ادمين_ابي_ادمين_API_قائمة_كونسوميرس": "rabbitmq_admin.api.AdminAPI.list_consumers",
    "رابيتمق_ادمين_ابي_ادمين_API_قائمة_كونسوميرس_فور_فهوست": "rabbitmq_admin.api.AdminAPI.list_consumers_for_vhost",
    "رابيتمق_ادمين_ابي_ادمين_API_قائمة_كونيكتيون_تشانيلس": "rabbitmq_admin.api.AdminAPI.list_connection_channels",
    "رابيتمق_ادمين_ابي_ادمين_API_قائمة_كونيكتيونس": "rabbitmq_admin.api.AdminAPI.list_connections",
    "رابيتمق_ادمين_ابي_ادمين_API_قائمة_نوديس": "rabbitmq_admin.api.AdminAPI.list_nodes",
    "رابيتمق_ادمين_ابي_ادمين_API_قائمة_وسير_بيرميسيونس": "rabbitmq_admin.api.AdminAPI.list_user_permissions",
    "رابيتمق_ادمين_ابي_ادمين_API_قائمة_وسيرس": "rabbitmq_admin.api.AdminAPI.list_users",
    "رابيتمق_ادمين_ابي_ادمين_API_قائمة_يكستشانجيس": "rabbitmq_admin.api.AdminAPI.list_exchanges",
    "رابيتمق_ادمين_ابي_ادمين_API_قائمة_يكستشانجيس_فور_فهوست": "rabbitmq_admin.api.AdminAPI.list_exchanges_for_vhost",
    "رابيتمق_ادمين_ابي_ادمين_API_قائمة_يكستينسيونس": "rabbitmq_admin.api.AdminAPI.list_extensions",
    "رابيتمق_ادمين_ابي_ادمين_API_هل_فهوست_اليف": "rabbitmq_admin.api.AdminAPI.is_vhost_alive",
    "رابيتمق_ادمين_ابي_ادمين_API_وفيرفيو": "rabbitmq_admin.api.AdminAPI.overview",
    "رابيتمق_ادمين_ابي_ادمين_API_وهومي": "rabbitmq_admin.api.AdminAPI.whoami",
}

RABBITMQ_ADMIN_CONSTS = {
}

IMPORT_MODULES = ['rabbitmq_admin', 'rabbitmq_admin.api', 'rabbitmq_admin.base']
IMPORT_CHECK = r"(?<![\w.])(?:rabbitmq_admin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RABBITMQ_ADMIN_HELP = [
    "# rabbitmq_admin - مكتبة rabbitmq_admin للغة APL",
]

_RABBITMQ_ADMIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rabbitmq_admin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RABBITMQ_ADMIN_CONSTS:
        return RABBITMQ_ADMIN_CONSTS[word]
    if word in RABBITMQ_ADMIN_FUNCS:
        return RABBITMQ_ADMIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RABBITMQ_ADMIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RABBITMQ_ADMIN_TOKEN.sub(_rabbitmq_admin_replace, text)

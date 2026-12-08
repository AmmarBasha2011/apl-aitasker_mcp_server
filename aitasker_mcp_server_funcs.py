"""مولّد تلقائياً — مكتبة aitasker_mcp_server لـ APL.

مكتبة aitasker_mcp_server للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aitasker_mcp_server، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AITASKER_MCP_SERVER_FUNCS = {
    "يتاسكير_مكب_سيرفير_إنشاء_تاسك": "aitasker_mcp_server.create_task",
    "يتاسكير_مكب_سيرفير_بروفيد_ينبوت": "aitasker_mcp_server.provide_input",
    "يتاسكير_مكب_سيرفير_تشيك_بالانك": "aitasker_mcp_server.check_balance",
    "يتاسكير_مكب_سيرفير_جلب_بريسينج": "aitasker_mcp_server.get_pricing",
    "يتاسكير_مكب_سيرفير_جلب_تاسك": "aitasker_mcp_server.get_task",
    "يتاسكير_مكب_سيرفير_سيليكت_بيد": "aitasker_mcp_server.select_bid",
    "يتاسكير_مكب_سيرفير_قائمة_كاتيجوريس": "aitasker_mcp_server.list_categories",
    "يتاسكير_مكب_سيرفير_كانسيل_تاسك": "aitasker_mcp_server.cancel_task",
    "يتاسكير_مكب_سيرفير_مين": "aitasker_mcp_server.main",
}

AITASKER_MCP_SERVER_CONSTS = {
    "يتاسكير_مكب_سيرفير_API_KEY": "aitasker_mcp_server.API_KEY",
    "يتاسكير_مكب_سيرفير_API_URL": "aitasker_mcp_server.API_URL",
}

IMPORT_MODULES = ['aitasker_mcp_server']
IMPORT_CHECK = r"(?<![\w.])(?:aitasker_mcp_server)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AITASKER_MCP_SERVER_HELP = [
    "# aitasker_mcp_server - مكتبة aitasker_mcp_server للغة APL",
]

_AITASKER_MCP_SERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aitasker_mcp_server_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AITASKER_MCP_SERVER_CONSTS:
        return AITASKER_MCP_SERVER_CONSTS[word]
    if word in AITASKER_MCP_SERVER_FUNCS:
        return AITASKER_MCP_SERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AITASKER_MCP_SERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AITASKER_MCP_SERVER_TOKEN.sub(_aitasker_mcp_server_replace, text)

"""مولّد تلقائياً — مكتبة automa_bot لـ APL.

مكتبة automa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية automa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUTOMA_BOT_FUNCS = {
    "اوتوما_بوت_ريساورسيس_كود_أساس_كود_ريساورك": "automa.bot.resources.code.BaseCodeResource",
    "اوتوما_بوت_ريساورسيس_كود_تاسك": "automa.bot.resources.code.Task",
    "اوتوما_بوت_ريساورسيس_كود_تاسك_ويث_توكين": "automa.bot.resources.code.TaskWithToken",
    "اوتوما_بوت_ريساورسيس_كود_جلب_ديف": "automa.bot.resources.code.get_diff",
    "اوتوما_بوت_ويبهوك_جينيرات_ويبهوك_سيجناتور": "automa.bot.webhook.generate_webhook_signature",
    "اوتوما_بوت_ويبهوك_فيريفي_ويبهوك": "automa.bot.webhook.verify_webhook",
}

AUTOMA_BOT_CONSTS = {
}

IMPORT_MODULES = ['automa', 'automa.bot.resources.code', 'automa.bot.webhook']
IMPORT_CHECK = r"(?<![\w.])(?:automa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUTOMA_BOT_HELP = [
    "# automa_bot - مكتبة automa للغة APL",
]

_AUTOMA_BOT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _automa_bot_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUTOMA_BOT_CONSTS:
        return AUTOMA_BOT_CONSTS[word]
    if word in AUTOMA_BOT_FUNCS:
        return AUTOMA_BOT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUTOMA_BOT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUTOMA_BOT_TOKEN.sub(_automa_bot_replace, text)

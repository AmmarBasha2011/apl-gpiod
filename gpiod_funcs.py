"""مولّد تلقائياً — مكتبة gpiod لـ APL.

مكتبة gpiod للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gpiod، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GPIOD_FUNCS = {
    "جبيود_استثناء_تشيب_كلوسيد_خطأ": "gpiod.exception.ChipClosedError",
    "جبيود_استثناء_ريكويست_ريليسيد_خطأ": "gpiod.exception.RequestReleasedError",
    "جبيود_تشيب_تشيب": "gpiod.chip.Chip",
    "جبيود_تشيب_تشيب_أغلق": "gpiod.chip.Chip.close",
    "جبيود_تشيب_تشيب_اقرأ_معلومات_يفينت": "gpiod.chip.Chip.read_info_event",
    "جبيود_تشيب_تشيب_انتظار_معلومات_يفينت": "gpiod.chip.Chip.wait_info_event",
    "جبيود_تشيب_تشيب_جلب_سطر_معلومات": "gpiod.chip.Chip.get_line_info",
    "جبيود_تشيب_تشيب_جلب_معلومات": "gpiod.chip.Chip.get_info",
    "جبيود_تشيب_تشيب_ريكويست_أسطر": "gpiod.chip.Chip.request_lines",
    "جبيود_تشيب_تشيب_سطر_وفسيت_فروم_يد": "gpiod.chip.Chip.line_offset_from_id",
    "جبيود_تشيب_تشيب_فيلينو": "gpiod.chip.Chip.fileno",
    "جبيود_تشيب_تشيب_واتش_سطر_معلومات": "gpiod.chip.Chip.watch_line_info",
    "جبيود_تشيب_تشيب_ونواتش_سطر_معلومات": "gpiod.chip.Chip.unwatch_line_info",
    "جبيود_تشيب_معلومات_تشيب_معلومات": "gpiod.chip_info.ChipInfo",
    "جبيود_ريكويست_أسطر": "gpiod.request_lines",
    "جبيود_سطر_انحياز": "gpiod.line.Bias",
    "جبيود_سطر_دريف": "gpiod.line.Drive",
    "جبيود_سطر_ديريكتيون": "gpiod.line.Direction",
    "جبيود_سطر_ريكويست_سطر_ريكويست": "gpiod.line_request.LineRequest",
    "جبيود_سطر_ريكويست_سطر_ريكويست_اقرأ_يدج_يفينتس": "gpiod.line_request.LineRequest.read_edge_events",
    "جبيود_سطر_ريكويست_سطر_ريكويست_انتظار_يدج_يفينتس": "gpiod.line_request.LineRequest.wait_edge_events",
    "جبيود_سطر_ريكويست_سطر_ريكويست_جلب_قيم": "gpiod.line_request.LineRequest.get_values",
    "جبيود_سطر_ريكويست_سطر_ريكويست_جلب_قيمة": "gpiod.line_request.LineRequest.get_value",
    "جبيود_سطر_ريكويست_سطر_ريكويست_ريكونفيجور_أسطر": "gpiod.line_request.LineRequest.reconfigure_lines",
    "جبيود_سطر_ريكويست_سطر_ريكويست_ريليس": "gpiod.line_request.LineRequest.release",
    "جبيود_سطر_ريكويست_سطر_ريكويست_ضبط_قيم": "gpiod.line_request.LineRequest.set_values",
    "جبيود_سطر_ريكويست_سطر_ريكويست_ضبط_قيمة": "gpiod.line_request.LineRequest.set_value",
    "جبيود_سطر_ريكويست_سطر_ريكويست_فيلينو": "gpiod.line_request.LineRequest.fileno",
    "جبيود_سطر_سيتينجس_سطر_سيتينجس": "gpiod.line_settings.LineSettings",
    "جبيود_سطر_قيمة": "gpiod.line.Value",
    "جبيود_سطر_كلوك": "gpiod.line.Clock",
    "جبيود_سطر_معلومات_سطر_معلومات": "gpiod.line_info.LineInfo",
    "جبيود_سطر_يدج": "gpiod.line.Edge",
    "جبيود_معلومات_يفينت_معلومات_يفينت": "gpiod.info_event.InfoEvent",
    "جبيود_هل_جبيوتشيب_ديفيك": "gpiod.is_gpiochip_device",
    "جبيود_يدج_يفينت_يدج_يفينت": "gpiod.edge_event.EdgeEvent",
}

GPIOD_CONSTS = {
    "جبيود_تشيب_TYPE_تشيكينج": "gpiod.chip.TYPE_CHECKING",
    "جبيود_تشيب_ينوينت": "gpiod.chip.ENOENT",
    "جبيود_سطر_ريكويست_TYPE_تشيكينج": "gpiod.line_request.TYPE_CHECKING",
}

IMPORT_MODULES = ['gpiod', 'gpiod.chip', 'gpiod.chip_info', 'gpiod.edge_event', 'gpiod.exception', 'gpiod.info_event', 'gpiod.line', 'gpiod.line_info', 'gpiod.line_request', 'gpiod.line_settings']
IMPORT_CHECK = r"(?<![\w.])(?:gpiod)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GPIOD_HELP = [
    "# gpiod - مكتبة gpiod للغة APL",
]

_GPIOD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gpiod_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GPIOD_CONSTS:
        return GPIOD_CONSTS[word]
    if word in GPIOD_FUNCS:
        return GPIOD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GPIOD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GPIOD_TOKEN.sub(_gpiod_replace, text)

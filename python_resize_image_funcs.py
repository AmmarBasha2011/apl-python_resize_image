"""مولّد تلقائياً — مكتبة python_resize_image لـ APL.

مكتبة resizeimage للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية resizeimage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_RESIZE_IMAGE_FUNCS = {
    "ريسيزيماج_ريسيزيماج_ريسيز": "resizeimage.resizeimage.resize",
    "ريسيزيماج_ريسيزيماج_ريسيز_ثومبنيل": "resizeimage.resizeimage.resize_thumbnail",
    "ريسيزيماج_ريسيزيماج_ريسيز_كروب": "resizeimage.resizeimage.resize_crop",
    "ريسيزيماج_ريسيزيماج_ريسيز_كوفير": "resizeimage.resizeimage.resize_cover",
    "ريسيزيماج_ريسيزيماج_ريسيز_هيغت": "resizeimage.resizeimage.resize_height",
    "ريسيزيماج_ريسيزيماج_ريسيز_ويدث": "resizeimage.resizeimage.resize_width",
    "ريسيزيماج_ريسيزيماج_ريسيز_يحتوي": "resizeimage.resizeimage.resize_contain",
    "ريسيزيماج_ريسيزيماج_فاليدات": "resizeimage.resizeimage.validate",
    "ريسيزيماج_يماجيكسيبتيونس_يماج_حجم_خطأ": "resizeimage.imageexceptions.ImageSizeError",
}

PYTHON_RESIZE_IMAGE_CONSTS = {
}

IMPORT_MODULES = ['resizeimage', 'resizeimage.imageexceptions', 'resizeimage.resizeimage']
IMPORT_CHECK = r"(?<![\w.])(?:resizeimage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_RESIZE_IMAGE_HELP = [
    "# python_resize_image - مكتبة resizeimage للغة APL",
]

_PYTHON_RESIZE_IMAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_resize_image_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_RESIZE_IMAGE_CONSTS:
        return PYTHON_RESIZE_IMAGE_CONSTS[word]
    if word in PYTHON_RESIZE_IMAGE_FUNCS:
        return PYTHON_RESIZE_IMAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_RESIZE_IMAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_RESIZE_IMAGE_TOKEN.sub(_python_resize_image_replace, text)

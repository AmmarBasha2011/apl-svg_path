"""مولّد تلقائياً — مكتبة svg_path لـ APL.

مكتبة svg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية svg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SVG_PATH_FUNCS = {
    "سفج_مسار_بارسير_اسحب_رقم": "svg.path.parser.pop_number",
    "سفج_مسار_بارسير_اسحب_علم": "svg.path.parser.pop_flag",
    "سفج_مسار_بارسير_اسحب_كوردينات_زوج": "svg.path.parser.pop_coordinate_pair",
    "سفج_مسار_بارسير_اسحب_ونسيجنيد_رقم": "svg.path.parser.pop_unsigned_number",
    "سفج_مسار_بارسير_بارس_مسار": "svg.path.parser.parse_path",
    "سفج_مسار_بارسير_ستريب_اري": "svg.path.parser.strip_array",
    "سفج_مسار_بارسير_ينفاليد_مسار_خطأ": "svg.path.parser.InvalidPathError",
    "سفج_مسار_مسار_أغلق": "svg.path.path.Close",
    "سفج_مسار_مسار_أغلق_باوندينجبوكس": "svg.path.path.Close.boundingbox",
    "سفج_مسار_مسار_ارك": "svg.path.path.Arc",
    "سفج_مسار_مسار_ارك_باوندينجبوكس": "svg.path.path.Arc.boundingbox",
    "سفج_مسار_مسار_ارك_بوينت": "svg.path.path.Arc.point",
    "سفج_مسار_مسار_ارك_تانجينت": "svg.path.path.Arc.tangent",
    "سفج_مسار_مسار_ارك_طول": "svg.path.path.Arc.length",
    "سفج_مسار_مسار_سطر": "svg.path.path.Line",
    "سفج_مسار_مسار_سطر_باوندينجبوكس": "svg.path.path.Line.boundingbox",
    "سفج_مسار_مسار_سطر_هل_فيرتيكال_فروم": "svg.path.path.Line.is_vertical_from",
    "سفج_مسار_مسار_سطر_هل_هوريزونتال_فروم": "svg.path.path.Line.is_horizontal_from",
    "سفج_مسار_مسار_سيجمينت_طول": "svg.path.path.segment_length",
    "سفج_مسار_مسار_كوادراتيك_بيزير": "svg.path.path.QuadraticBezier",
    "سفج_مسار_مسار_كوادراتيك_بيزير_باوندينجبوكس": "svg.path.path.QuadraticBezier.boundingbox",
    "سفج_مسار_مسار_كوادراتيك_بيزير_بوينت": "svg.path.path.QuadraticBezier.point",
    "سفج_مسار_مسار_كوادراتيك_بيزير_تانجينت": "svg.path.path.QuadraticBezier.tangent",
    "سفج_مسار_مسار_كوادراتيك_بيزير_ضبط_سموث_فروم": "svg.path.path.QuadraticBezier.set_smooth_from",
    "سفج_مسار_مسار_كوادراتيك_بيزير_طول": "svg.path.path.QuadraticBezier.length",
    "سفج_مسار_مسار_كوادراتيك_بيزير_هل_سموث_فروم": "svg.path.path.QuadraticBezier.is_smooth_from",
    "سفج_مسار_مسار_كوبيك_بيزير": "svg.path.path.CubicBezier",
    "سفج_مسار_مسار_كوبيك_بيزير_باوندينجبوكس": "svg.path.path.CubicBezier.boundingbox",
    "سفج_مسار_مسار_كوبيك_بيزير_بوينت": "svg.path.path.CubicBezier.point",
    "سفج_مسار_مسار_كوبيك_بيزير_تانجينت": "svg.path.path.CubicBezier.tangent",
    "سفج_مسار_مسار_كوبيك_بيزير_ضبط_سموث_فروم": "svg.path.path.CubicBezier.set_smooth_from",
    "سفج_مسار_مسار_كوبيك_بيزير_طول": "svg.path.path.CubicBezier.length",
    "سفج_مسار_مسار_كوبيك_بيزير_هل_سموث_فروم": "svg.path.path.CubicBezier.is_smooth_from",
    "سفج_مسار_مسار_لينير": "svg.path.path.Linear",
    "سفج_مسار_مسار_لينير_بوينت": "svg.path.path.Linear.point",
    "سفج_مسار_مسار_لينير_تانجينت": "svg.path.path.Linear.tangent",
    "سفج_مسار_مسار_لينير_طول": "svg.path.path.Linear.length",
    "سفج_مسار_مسار_مسار": "svg.path.path.Path",
    "سفج_مسار_مسار_مسار_أدرج": "svg.path.path.Path.insert",
    "سفج_مسار_مسار_مسار_اعكس": "svg.path.path.Path.reverse",
    "سفج_مسار_مسار_مسار_باوندينجبوكس": "svg.path.path.Path.boundingbox",
    "سفج_مسار_مسار_مسار_بوينت": "svg.path.path.Path.point",
    "سفج_مسار_مسار_مسار_تانجينت": "svg.path.path.Path.tangent",
    "سفج_مسار_مسار_مسار_د": "svg.path.path.Path.d",
    "سفج_مسار_مسار_مسار_سيجمينت": "svg.path.path.PathSegment",
    "سفج_مسار_مسار_مسار_سيجمينت_باوندينجبوكس": "svg.path.path.PathSegment.boundingbox",
    "سفج_مسار_مسار_مسار_سيجمينت_بوينت": "svg.path.path.PathSegment.point",
    "سفج_مسار_مسار_مسار_سيجمينت_تانجينت": "svg.path.path.PathSegment.tangent",
    "سفج_مسار_مسار_مسار_سيجمينت_طول": "svg.path.path.PathSegment.length",
    "سفج_مسار_مسار_مسار_طول": "svg.path.path.Path.length",
    "سفج_مسار_مسار_مسار_نوع": "svg.path.path.PathType",
    "سفج_مسار_مسار_موف": "svg.path.path.Move",
    "سفج_مسار_مسار_موف_باوندينجبوكس": "svg.path.path.Move.boundingbox",
    "سفج_مسار_مسار_موف_بوينت": "svg.path.path.Move.point",
    "سفج_مسار_مسار_موف_تانجينت": "svg.path.path.Move.tangent",
    "سفج_مسار_مسار_موف_طول": "svg.path.path.Move.length",
    "سفج_مسار_مسار_نون_لينير": "svg.path.path.NonLinear",
}

SVG_PATH_CONSTS = {
    "سفج_مسار_مسار_ERROR": "svg.path.path.ERROR",
    "سفج_مسار_مسار_MIN_DEPTH": "svg.path.path.MIN_DEPTH",
    "سفج_مسار_مسار_TYPE_تشيكينج": "svg.path.path.TYPE_CHECKING",
}

IMPORT_MODULES = ['svg', 'svg.path.parser', 'svg.path.path']
IMPORT_CHECK = r"(?<![\w.])(?:svg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SVG_PATH_HELP = [
    "# svg_path - مكتبة svg للغة APL",
]

_SVG_PATH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _svg_path_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SVG_PATH_CONSTS:
        return SVG_PATH_CONSTS[word]
    if word in SVG_PATH_FUNCS:
        return SVG_PATH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SVG_PATH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SVG_PATH_TOKEN.sub(_svg_path_replace, text)

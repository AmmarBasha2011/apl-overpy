"""مولّد تلقائياً — مكتبة overpy لـ APL.

مكتبة overpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية overpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OVERPY_FUNCS = {
    "وفيربي_اري": "overpy.Area",
    "وفيربي_اري_فروم_جسون": "overpy.Area.from_json",
    "وفيربي_اري_فروم_كسمل": "overpy.Area.from_xml",
    "وفيربي_استثناء_أقصى_ريتريس_ريتشيد": "overpy.exception.MaxRetriesReached",
    "وفيربي_استثناء_بيانات_ينكومبليت": "overpy.exception.DataIncomplete",
    "وفيربي_استثناء_وفير_بي_استثناء": "overpy.exception.OverPyException",
    "وفيربي_استثناء_وفيرباس_باد_ريكويست": "overpy.exception.OverpassBadRequest",
    "وفيربي_استثناء_وفيرباس_تو_كثير_ريكويستس": "overpy.exception.OverpassTooManyRequests",
    "وفيربي_استثناء_وفيرباس_جاتيوي_مهلة": "overpy.exception.OverpassGatewayTimeout",
    "وفيربي_استثناء_وفيرباس_خطأ": "overpy.exception.OverpassError",
    "وفيربي_استثناء_وفيرباس_رونتيم_خطأ": "overpy.exception.OverpassRuntimeError",
    "وفيربي_استثناء_وفيرباس_رونتيم_ريمارك": "overpy.exception.OverpassRuntimeRemark",
    "وفيربي_استثناء_وفيرباس_ونكنون_HTTP_ستاتوس_كود": "overpy.exception.OverpassUnknownHTTPStatusCode",
    "وفيربي_استثناء_وفيرباس_ونكنون_خطأ": "overpy.exception.OverpassUnknownError",
    "وفيربي_استثناء_وفيرباس_ونكنون_كونتينت_نوع": "overpy.exception.OverpassUnknownContentType",
    "وفيربي_استثناء_يليمينت_بيانات_ورونج_نوع": "overpy.exception.ElementDataWrongType",
    "وفيربي_ريلاتيون": "overpy.Relation",
    "وفيربي_ريلاتيون_اري": "overpy.RelationArea",
    "وفيربي_ريلاتيون_اري_ريسولف": "overpy.RelationArea.resolve",
    "وفيربي_ريلاتيون_ريلاتيون": "overpy.RelationRelation",
    "وفيربي_ريلاتيون_ريلاتيون_ريسولف": "overpy.RelationRelation.resolve",
    "وفيربي_ريلاتيون_فروم_جسون": "overpy.Relation.from_json",
    "وفيربي_ريلاتيون_فروم_كسمل": "overpy.Relation.from_xml",
    "وفيربي_ريلاتيون_ميمبير": "overpy.RelationMember",
    "وفيربي_ريلاتيون_ميمبير_فروم_جسون": "overpy.RelationMember.from_json",
    "وفيربي_ريلاتيون_ميمبير_فروم_كسمل": "overpy.RelationMember.from_xml",
    "وفيربي_ريلاتيون_نود": "overpy.RelationNode",
    "وفيربي_ريلاتيون_نود_ريسولف": "overpy.RelationNode.resolve",
    "وفيربي_ريلاتيون_وي": "overpy.RelationWay",
    "وفيربي_ريلاتيون_وي_جيوميتري_قيمة": "overpy.RelationWayGeometryValue",
    "وفيربي_ريلاتيون_وي_ريسولف": "overpy.RelationWay.resolve",
    "وفيربي_نتيجة": "overpy.Result",
    "وفيربي_نتيجة_ألحق": "overpy.Result.append",
    "وفيربي_نتيجة_جلب_اري": "overpy.Result.get_area",
    "وفيربي_نتيجة_جلب_اري_يدس": "overpy.Result.get_area_ids",
    "وفيربي_نتيجة_جلب_اريس": "overpy.Result.get_areas",
    "وفيربي_نتيجة_جلب_ريلاتيون": "overpy.Result.get_relation",
    "وفيربي_نتيجة_جلب_ريلاتيون_يدس": "overpy.Result.get_relation_ids",
    "وفيربي_نتيجة_جلب_ريلاتيونس": "overpy.Result.get_relations",
    "وفيربي_نتيجة_جلب_نود": "overpy.Result.get_node",
    "وفيربي_نتيجة_جلب_نود_يدس": "overpy.Result.get_node_ids",
    "وفيربي_نتيجة_جلب_نوديس": "overpy.Result.get_nodes",
    "وفيربي_نتيجة_جلب_وي": "overpy.Result.get_way",
    "وفيربي_نتيجة_جلب_وي_يدس": "overpy.Result.get_way_ids",
    "وفيربي_نتيجة_جلب_ويس": "overpy.Result.get_ways",
    "وفيربي_نتيجة_جلب_يدس": "overpy.Result.get_ids",
    "وفيربي_نتيجة_جلب_يليمينتس": "overpy.Result.get_elements",
    "وفيربي_نتيجة_فروم_جسون": "overpy.Result.from_json",
    "وفيربي_نتيجة_فروم_كسمل": "overpy.Result.from_xml",
    "وفيربي_نتيجة_يكسباند": "overpy.Result.expand",
    "وفيربي_نود": "overpy.Node",
    "وفيربي_نود_فروم_جسون": "overpy.Node.from_json",
    "وفيربي_نود_فروم_كسمل": "overpy.Node.from_xml",
    "وفيربي_هل_فاليد_نوع": "overpy.is_valid_type",
    "وفيربي_هيلبير_جلب_تقاطع": "overpy.helper.get_intersection",
    "وفيربي_هيلبير_جلب_ستريت": "overpy.helper.get_street",
    "وفيربي_وسمساكس_هاندلير": "overpy.OSMSAXHandler",
    "وفيربي_وسمساكس_هاندلير_بدء_يليمينت": "overpy.OSMSAXHandler.startElement",
    "وفيربي_وسمساكس_هاندلير_نهاية_يليمينت": "overpy.OSMSAXHandler.endElement",
    "وفيربي_وفيرباس": "overpy.Overpass",
    "وفيربي_وفيرباس_بارس_جسون": "overpy.Overpass.parse_json",
    "وفيربي_وفيرباس_بارس_كسمل": "overpy.Overpass.parse_xml",
    "وفيربي_وفيرباس_كويري": "overpy.Overpass.query",
    "وفيربي_وي": "overpy.Way",
    "وفيربي_وي_جلب_نوديس": "overpy.Way.get_nodes",
    "وفيربي_وي_فروم_جسون": "overpy.Way.from_json",
    "وفيربي_وي_فروم_كسمل": "overpy.Way.from_xml",
    "وفيربي_يليمينت": "overpy.Element",
    "وفيربي_يليمينت_جلب_سينتير_فروم_جسون": "overpy.Element.get_center_from_json",
    "وفيربي_يليمينت_جلب_سينتير_فروم_كسمل_دوم": "overpy.Element.get_center_from_xml_dom",
    "وفيربي_يليمينت_فروم_جسون": "overpy.Element.from_json",
    "وفيربي_يليمينت_فروم_كسمل": "overpy.Element.from_xml",
}

OVERPY_CONSTS = {
    "وفيربي_XML_بارسير_DOM": "overpy.XML_PARSER_DOM",
    "وفيربي_XML_بارسير_SAX": "overpy.XML_PARSER_SAX",
}

IMPORT_MODULES = ['overpy', 'overpy.exception', 'overpy.helper']
IMPORT_CHECK = r"(?<![\w.])(?:overpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OVERPY_HELP = [
    "# overpy - مكتبة overpy للغة APL",
]

_OVERPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _overpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OVERPY_CONSTS:
        return OVERPY_CONSTS[word]
    if word in OVERPY_FUNCS:
        return OVERPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OVERPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OVERPY_TOKEN.sub(_overpy_replace, text)

Last updated: 2026-12-07

# مكتبة overpy للغة APL

مكتبة overpy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `overpy`.

## التثبيت

```
عمار مكتبة تحميل overpy
```

أو من داخل مشروعك:

```apl
استورد overpy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `overpy`، فلازم تكون متسطبة:

```
pip install overpy
```

## الكلمات اللي بتضيفها

**74 عنصراً عربياً** (الدوال: 72، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وفيربي_اري` | `overpy.Area` | دالة |
| `وفيربي_اري_فروم_جسون` | `overpy.Area.from_json` | دالة |
| `وفيربي_اري_فروم_كسمل` | `overpy.Area.from_xml` | دالة |
| `وفيربي_استثناء_أقصى_ريتريس_ريتشيد` | `overpy.exception.MaxRetriesReached` | دالة |
| `وفيربي_استثناء_بيانات_ينكومبليت` | `overpy.exception.DataIncomplete` | دالة |
| `وفيربي_استثناء_وفير_بي_استثناء` | `overpy.exception.OverPyException` | دالة |
| `وفيربي_استثناء_وفيرباس_باد_ريكويست` | `overpy.exception.OverpassBadRequest` | دالة |
| `وفيربي_استثناء_وفيرباس_تو_كثير_ريكويستس` | `overpy.exception.OverpassTooManyRequests` | دالة |
| `وفيربي_استثناء_وفيرباس_جاتيوي_مهلة` | `overpy.exception.OverpassGatewayTimeout` | دالة |
| `وفيربي_استثناء_وفيرباس_خطأ` | `overpy.exception.OverpassError` | دالة |
| `وفيربي_استثناء_وفيرباس_رونتيم_خطأ` | `overpy.exception.OverpassRuntimeError` | دالة |
| `وفيربي_استثناء_وفيرباس_رونتيم_ريمارك` | `overpy.exception.OverpassRuntimeRemark` | دالة |
| `وفيربي_استثناء_وفيرباس_ونكنون_HTTP_ستاتوس_كود` | `overpy.exception.OverpassUnknownHTTPStatusCode` | دالة |
| `وفيربي_استثناء_وفيرباس_ونكنون_خطأ` | `overpy.exception.OverpassUnknownError` | دالة |
| `وفيربي_استثناء_وفيرباس_ونكنون_كونتينت_نوع` | `overpy.exception.OverpassUnknownContentType` | دالة |
| `وفيربي_استثناء_يليمينت_بيانات_ورونج_نوع` | `overpy.exception.ElementDataWrongType` | دالة |
| `وفيربي_ريلاتيون` | `overpy.Relation` | دالة |
| `وفيربي_ريلاتيون_اري` | `overpy.RelationArea` | دالة |
| `وفيربي_ريلاتيون_اري_ريسولف` | `overpy.RelationArea.resolve` | دالة |
| `وفيربي_ريلاتيون_ريلاتيون` | `overpy.RelationRelation` | دالة |
| `وفيربي_ريلاتيون_ريلاتيون_ريسولف` | `overpy.RelationRelation.resolve` | دالة |
| `وفيربي_ريلاتيون_فروم_جسون` | `overpy.Relation.from_json` | دالة |
| `وفيربي_ريلاتيون_فروم_كسمل` | `overpy.Relation.from_xml` | دالة |
| `وفيربي_ريلاتيون_ميمبير` | `overpy.RelationMember` | دالة |
| `وفيربي_ريلاتيون_ميمبير_فروم_جسون` | `overpy.RelationMember.from_json` | دالة |
| `وفيربي_ريلاتيون_ميمبير_فروم_كسمل` | `overpy.RelationMember.from_xml` | دالة |
| `وفيربي_ريلاتيون_نود` | `overpy.RelationNode` | دالة |
| `وفيربي_ريلاتيون_نود_ريسولف` | `overpy.RelationNode.resolve` | دالة |
| `وفيربي_ريلاتيون_وي` | `overpy.RelationWay` | دالة |
| `وفيربي_ريلاتيون_وي_جيوميتري_قيمة` | `overpy.RelationWayGeometryValue` | دالة |
| `وفيربي_ريلاتيون_وي_ريسولف` | `overpy.RelationWay.resolve` | دالة |
| `وفيربي_نتيجة` | `overpy.Result` | دالة |
| `وفيربي_نتيجة_ألحق` | `overpy.Result.append` | دالة |
| `وفيربي_نتيجة_جلب_اري` | `overpy.Result.get_area` | دالة |
| `وفيربي_نتيجة_جلب_اري_يدس` | `overpy.Result.get_area_ids` | دالة |
| `وفيربي_نتيجة_جلب_اريس` | `overpy.Result.get_areas` | دالة |
| `وفيربي_نتيجة_جلب_ريلاتيون` | `overpy.Result.get_relation` | دالة |
| `وفيربي_نتيجة_جلب_ريلاتيون_يدس` | `overpy.Result.get_relation_ids` | دالة |
| `وفيربي_نتيجة_جلب_ريلاتيونس` | `overpy.Result.get_relations` | دالة |
| `وفيربي_نتيجة_جلب_نود` | `overpy.Result.get_node` | دالة |
| `وفيربي_نتيجة_جلب_نود_يدس` | `overpy.Result.get_node_ids` | دالة |
| `وفيربي_نتيجة_جلب_نوديس` | `overpy.Result.get_nodes` | دالة |
| `وفيربي_نتيجة_جلب_وي` | `overpy.Result.get_way` | دالة |
| `وفيربي_نتيجة_جلب_وي_يدس` | `overpy.Result.get_way_ids` | دالة |
| `وفيربي_نتيجة_جلب_ويس` | `overpy.Result.get_ways` | دالة |
| `وفيربي_نتيجة_جلب_يدس` | `overpy.Result.get_ids` | دالة |
| `وفيربي_نتيجة_جلب_يليمينتس` | `overpy.Result.get_elements` | دالة |
| `وفيربي_نتيجة_فروم_جسون` | `overpy.Result.from_json` | دالة |
| `وفيربي_نتيجة_فروم_كسمل` | `overpy.Result.from_xml` | دالة |
| `وفيربي_نتيجة_يكسباند` | `overpy.Result.expand` | دالة |
| `وفيربي_نود` | `overpy.Node` | دالة |
| `وفيربي_نود_فروم_جسون` | `overpy.Node.from_json` | دالة |
| `وفيربي_نود_فروم_كسمل` | `overpy.Node.from_xml` | دالة |
| `وفيربي_هل_فاليد_نوع` | `overpy.is_valid_type` | دالة |
| `وفيربي_هيلبير_جلب_تقاطع` | `overpy.helper.get_intersection` | دالة |
| `وفيربي_هيلبير_جلب_ستريت` | `overpy.helper.get_street` | دالة |
| `وفيربي_وسمساكس_هاندلير` | `overpy.OSMSAXHandler` | دالة |
| `وفيربي_وسمساكس_هاندلير_بدء_يليمينت` | `overpy.OSMSAXHandler.startElement` | دالة |
| `وفيربي_وسمساكس_هاندلير_نهاية_يليمينت` | `overpy.OSMSAXHandler.endElement` | دالة |
| `وفيربي_وفيرباس` | `overpy.Overpass` | دالة |
| `وفيربي_وفيرباس_بارس_جسون` | `overpy.Overpass.parse_json` | دالة |
| `وفيربي_وفيرباس_بارس_كسمل` | `overpy.Overpass.parse_xml` | دالة |
| `وفيربي_وفيرباس_كويري` | `overpy.Overpass.query` | دالة |
| `وفيربي_وي` | `overpy.Way` | دالة |
| `وفيربي_وي_جلب_نوديس` | `overpy.Way.get_nodes` | دالة |
| `وفيربي_وي_فروم_جسون` | `overpy.Way.from_json` | دالة |
| `وفيربي_وي_فروم_كسمل` | `overpy.Way.from_xml` | دالة |
| `وفيربي_يليمينت` | `overpy.Element` | دالة |
| `وفيربي_يليمينت_جلب_سينتير_فروم_جسون` | `overpy.Element.get_center_from_json` | دالة |
| `وفيربي_يليمينت_جلب_سينتير_فروم_كسمل_دوم` | `overpy.Element.get_center_from_xml_dom` | دالة |
| `وفيربي_يليمينت_فروم_جسون` | `overpy.Element.from_json` | دالة |
| `وفيربي_يليمينت_فروم_كسمل` | `overpy.Element.from_xml` | دالة |
| `وفيربي_XML_بارسير_DOM` | `overpy.XML_PARSER_DOM` | ثابت |
| `وفيربي_XML_بارسير_SAX` | `overpy.XML_PARSER_SAX` | ثابت |

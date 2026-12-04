# مكتبة svg_path للغة APL

مكتبة svg للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `svg`.

## التثبيت

```
عمار مكتبة تحميل svg_path
```

أو من داخل مشروعك:

```apl
استورد svg
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `svg`، فلازم تكون متسطبة:

```
pip install svg.path
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 57، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سفج_مسار_بارسير_اسحب_رقم` | `svg.path.parser.pop_number` | دالة |
| `سفج_مسار_بارسير_اسحب_علم` | `svg.path.parser.pop_flag` | دالة |
| `سفج_مسار_بارسير_اسحب_كوردينات_زوج` | `svg.path.parser.pop_coordinate_pair` | دالة |
| `سفج_مسار_بارسير_اسحب_ونسيجنيد_رقم` | `svg.path.parser.pop_unsigned_number` | دالة |
| `سفج_مسار_بارسير_بارس_مسار` | `svg.path.parser.parse_path` | دالة |
| `سفج_مسار_بارسير_ستريب_اري` | `svg.path.parser.strip_array` | دالة |
| `سفج_مسار_بارسير_ينفاليد_مسار_خطأ` | `svg.path.parser.InvalidPathError` | دالة |
| `سفج_مسار_مسار_أغلق` | `svg.path.path.Close` | دالة |
| `سفج_مسار_مسار_أغلق_باوندينجبوكس` | `svg.path.path.Close.boundingbox` | دالة |
| `سفج_مسار_مسار_ارك` | `svg.path.path.Arc` | دالة |
| `سفج_مسار_مسار_ارك_باوندينجبوكس` | `svg.path.path.Arc.boundingbox` | دالة |
| `سفج_مسار_مسار_ارك_بوينت` | `svg.path.path.Arc.point` | دالة |
| `سفج_مسار_مسار_ارك_تانجينت` | `svg.path.path.Arc.tangent` | دالة |
| `سفج_مسار_مسار_ارك_طول` | `svg.path.path.Arc.length` | دالة |
| `سفج_مسار_مسار_سطر` | `svg.path.path.Line` | دالة |
| `سفج_مسار_مسار_سطر_باوندينجبوكس` | `svg.path.path.Line.boundingbox` | دالة |
| `سفج_مسار_مسار_سطر_هل_فيرتيكال_فروم` | `svg.path.path.Line.is_vertical_from` | دالة |
| `سفج_مسار_مسار_سطر_هل_هوريزونتال_فروم` | `svg.path.path.Line.is_horizontal_from` | دالة |
| `سفج_مسار_مسار_سيجمينت_طول` | `svg.path.path.segment_length` | دالة |
| `سفج_مسار_مسار_كوادراتيك_بيزير` | `svg.path.path.QuadraticBezier` | دالة |
| `سفج_مسار_مسار_كوادراتيك_بيزير_باوندينجبوكس` | `svg.path.path.QuadraticBezier.boundingbox` | دالة |
| `سفج_مسار_مسار_كوادراتيك_بيزير_بوينت` | `svg.path.path.QuadraticBezier.point` | دالة |
| `سفج_مسار_مسار_كوادراتيك_بيزير_تانجينت` | `svg.path.path.QuadraticBezier.tangent` | دالة |
| `سفج_مسار_مسار_كوادراتيك_بيزير_ضبط_سموث_فروم` | `svg.path.path.QuadraticBezier.set_smooth_from` | دالة |
| `سفج_مسار_مسار_كوادراتيك_بيزير_طول` | `svg.path.path.QuadraticBezier.length` | دالة |
| `سفج_مسار_مسار_كوادراتيك_بيزير_هل_سموث_فروم` | `svg.path.path.QuadraticBezier.is_smooth_from` | دالة |
| `سفج_مسار_مسار_كوبيك_بيزير` | `svg.path.path.CubicBezier` | دالة |
| `سفج_مسار_مسار_كوبيك_بيزير_باوندينجبوكس` | `svg.path.path.CubicBezier.boundingbox` | دالة |
| `سفج_مسار_مسار_كوبيك_بيزير_بوينت` | `svg.path.path.CubicBezier.point` | دالة |
| `سفج_مسار_مسار_كوبيك_بيزير_تانجينت` | `svg.path.path.CubicBezier.tangent` | دالة |
| `سفج_مسار_مسار_كوبيك_بيزير_ضبط_سموث_فروم` | `svg.path.path.CubicBezier.set_smooth_from` | دالة |
| `سفج_مسار_مسار_كوبيك_بيزير_طول` | `svg.path.path.CubicBezier.length` | دالة |
| `سفج_مسار_مسار_كوبيك_بيزير_هل_سموث_فروم` | `svg.path.path.CubicBezier.is_smooth_from` | دالة |
| `سفج_مسار_مسار_لينير` | `svg.path.path.Linear` | دالة |
| `سفج_مسار_مسار_لينير_بوينت` | `svg.path.path.Linear.point` | دالة |
| `سفج_مسار_مسار_لينير_تانجينت` | `svg.path.path.Linear.tangent` | دالة |
| `سفج_مسار_مسار_لينير_طول` | `svg.path.path.Linear.length` | دالة |
| `سفج_مسار_مسار_مسار` | `svg.path.path.Path` | دالة |
| `سفج_مسار_مسار_مسار_أدرج` | `svg.path.path.Path.insert` | دالة |
| `سفج_مسار_مسار_مسار_اعكس` | `svg.path.path.Path.reverse` | دالة |
| `سفج_مسار_مسار_مسار_باوندينجبوكس` | `svg.path.path.Path.boundingbox` | دالة |
| `سفج_مسار_مسار_مسار_بوينت` | `svg.path.path.Path.point` | دالة |
| `سفج_مسار_مسار_مسار_تانجينت` | `svg.path.path.Path.tangent` | دالة |
| `سفج_مسار_مسار_مسار_د` | `svg.path.path.Path.d` | دالة |
| `سفج_مسار_مسار_مسار_سيجمينت` | `svg.path.path.PathSegment` | دالة |
| `سفج_مسار_مسار_مسار_سيجمينت_باوندينجبوكس` | `svg.path.path.PathSegment.boundingbox` | دالة |
| `سفج_مسار_مسار_مسار_سيجمينت_بوينت` | `svg.path.path.PathSegment.point` | دالة |
| `سفج_مسار_مسار_مسار_سيجمينت_تانجينت` | `svg.path.path.PathSegment.tangent` | دالة |
| `سفج_مسار_مسار_مسار_سيجمينت_طول` | `svg.path.path.PathSegment.length` | دالة |
| `سفج_مسار_مسار_مسار_طول` | `svg.path.path.Path.length` | دالة |
| `سفج_مسار_مسار_مسار_نوع` | `svg.path.path.PathType` | دالة |
| `سفج_مسار_مسار_موف` | `svg.path.path.Move` | دالة |
| `سفج_مسار_مسار_موف_باوندينجبوكس` | `svg.path.path.Move.boundingbox` | دالة |
| `سفج_مسار_مسار_موف_بوينت` | `svg.path.path.Move.point` | دالة |
| `سفج_مسار_مسار_موف_تانجينت` | `svg.path.path.Move.tangent` | دالة |
| `سفج_مسار_مسار_موف_طول` | `svg.path.path.Move.length` | دالة |
| `سفج_مسار_مسار_نون_لينير` | `svg.path.path.NonLinear` | دالة |
| `سفج_مسار_مسار_ERROR` | `svg.path.path.ERROR` | ثابت |
| `سفج_مسار_مسار_MIN_DEPTH` | `svg.path.path.MIN_DEPTH` | ثابت |
| `سفج_مسار_مسار_TYPE_تشيكينج` | `svg.path.path.TYPE_CHECKING` | ثابت |

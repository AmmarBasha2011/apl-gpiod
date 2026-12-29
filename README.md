Last updated: 2026-12-04

# مكتبة gpiod للغة APL

مكتبة gpiod للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gpiod`.

## التثبيت

```
عمار مكتبة تحميل gpiod
```

أو من داخل مشروعك:

```apl
استورد gpiod
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gpiod`، فلازم تكون متسطبة:

```
pip install gpiod
```

## الكلمات اللي بتضيفها

**39 عنصراً عربياً** (الدوال: 36، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جبيود_استثناء_تشيب_كلوسيد_خطأ` | `gpiod.exception.ChipClosedError` | دالة |
| `جبيود_استثناء_ريكويست_ريليسيد_خطأ` | `gpiod.exception.RequestReleasedError` | دالة |
| `جبيود_تشيب_تشيب` | `gpiod.chip.Chip` | دالة |
| `جبيود_تشيب_تشيب_أغلق` | `gpiod.chip.Chip.close` | دالة |
| `جبيود_تشيب_تشيب_اقرأ_معلومات_يفينت` | `gpiod.chip.Chip.read_info_event` | دالة |
| `جبيود_تشيب_تشيب_انتظار_معلومات_يفينت` | `gpiod.chip.Chip.wait_info_event` | دالة |
| `جبيود_تشيب_تشيب_جلب_سطر_معلومات` | `gpiod.chip.Chip.get_line_info` | دالة |
| `جبيود_تشيب_تشيب_جلب_معلومات` | `gpiod.chip.Chip.get_info` | دالة |
| `جبيود_تشيب_تشيب_ريكويست_أسطر` | `gpiod.chip.Chip.request_lines` | دالة |
| `جبيود_تشيب_تشيب_سطر_وفسيت_فروم_يد` | `gpiod.chip.Chip.line_offset_from_id` | دالة |
| `جبيود_تشيب_تشيب_فيلينو` | `gpiod.chip.Chip.fileno` | دالة |
| `جبيود_تشيب_تشيب_واتش_سطر_معلومات` | `gpiod.chip.Chip.watch_line_info` | دالة |
| `جبيود_تشيب_تشيب_ونواتش_سطر_معلومات` | `gpiod.chip.Chip.unwatch_line_info` | دالة |
| `جبيود_تشيب_معلومات_تشيب_معلومات` | `gpiod.chip_info.ChipInfo` | دالة |
| `جبيود_ريكويست_أسطر` | `gpiod.request_lines` | دالة |
| `جبيود_سطر_انحياز` | `gpiod.line.Bias` | دالة |
| `جبيود_سطر_دريف` | `gpiod.line.Drive` | دالة |
| `جبيود_سطر_ديريكتيون` | `gpiod.line.Direction` | دالة |
| `جبيود_سطر_ريكويست_سطر_ريكويست` | `gpiod.line_request.LineRequest` | دالة |
| `جبيود_سطر_ريكويست_سطر_ريكويست_اقرأ_يدج_يفينتس` | `gpiod.line_request.LineRequest.read_edge_events` | دالة |
| `جبيود_سطر_ريكويست_سطر_ريكويست_انتظار_يدج_يفينتس` | `gpiod.line_request.LineRequest.wait_edge_events` | دالة |
| `جبيود_سطر_ريكويست_سطر_ريكويست_جلب_قيم` | `gpiod.line_request.LineRequest.get_values` | دالة |
| `جبيود_سطر_ريكويست_سطر_ريكويست_جلب_قيمة` | `gpiod.line_request.LineRequest.get_value` | دالة |
| `جبيود_سطر_ريكويست_سطر_ريكويست_ريكونفيجور_أسطر` | `gpiod.line_request.LineRequest.reconfigure_lines` | دالة |
| `جبيود_سطر_ريكويست_سطر_ريكويست_ريليس` | `gpiod.line_request.LineRequest.release` | دالة |
| `جبيود_سطر_ريكويست_سطر_ريكويست_ضبط_قيم` | `gpiod.line_request.LineRequest.set_values` | دالة |
| `جبيود_سطر_ريكويست_سطر_ريكويست_ضبط_قيمة` | `gpiod.line_request.LineRequest.set_value` | دالة |
| `جبيود_سطر_ريكويست_سطر_ريكويست_فيلينو` | `gpiod.line_request.LineRequest.fileno` | دالة |
| `جبيود_سطر_سيتينجس_سطر_سيتينجس` | `gpiod.line_settings.LineSettings` | دالة |
| `جبيود_سطر_قيمة` | `gpiod.line.Value` | دالة |
| `جبيود_سطر_كلوك` | `gpiod.line.Clock` | دالة |
| `جبيود_سطر_معلومات_سطر_معلومات` | `gpiod.line_info.LineInfo` | دالة |
| `جبيود_سطر_يدج` | `gpiod.line.Edge` | دالة |
| `جبيود_معلومات_يفينت_معلومات_يفينت` | `gpiod.info_event.InfoEvent` | دالة |
| `جبيود_هل_جبيوتشيب_ديفيك` | `gpiod.is_gpiochip_device` | دالة |
| `جبيود_يدج_يفينت_يدج_يفينت` | `gpiod.edge_event.EdgeEvent` | دالة |
| `جبيود_تشيب_TYPE_تشيكينج` | `gpiod.chip.TYPE_CHECKING` | ثابت |
| `جبيود_تشيب_ينوينت` | `gpiod.chip.ENOENT` | ثابت |
| `جبيود_سطر_ريكويست_TYPE_تشيكينج` | `gpiod.line_request.TYPE_CHECKING` | ثابت |

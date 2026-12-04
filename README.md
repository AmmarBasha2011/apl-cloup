# مكتبة cloup للغة APL

مكتبة cloup للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cloup`.

## التثبيت

```
عمار مكتبة تحميل cloup
```

أو من داخل مشروعك:

```apl
استورد cloup
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cloup`، فلازم تكون متسطبة:

```
pip install cloup
```

## الكلمات اللي بتضيفها

**65 عنصراً عربياً** (الدوال: 63، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كلاوب_أنواع_دير_مسار` | `cloup.types.dir_path` | دالة |
| `كلاوب_أنواع_مسار` | `cloup.types.path` | دالة |
| `كلاوب_أنواع_ملف_مسار` | `cloup.types.file_path` | دالة |
| `كلاوب_ستيلينج_ستيل` | `cloup.styling.Style` | دالة |
| `كلاوب_ستيلينج_كولور` | `cloup.styling.Color` | دالة |
| `كلاوب_ستيلينج_هيلب_ثيم` | `cloup.styling.HelpTheme` | دالة |
| `كلاوب_ستيلينج_هيلب_ثيم_الياس` | `cloup.styling.HelpTheme.alias` | دالة |
| `كلاوب_ستيلينج_هيلب_ثيم_دارك` | `cloup.styling.HelpTheme.dark` | دالة |
| `كلاوب_ستيلينج_هيلب_ثيم_سيكتيون_هيلب` | `cloup.styling.HelpTheme.section_help` | دالة |
| `كلاوب_ستيلينج_هيلب_ثيم_كول_1` | `cloup.styling.HelpTheme.col1` | دالة |
| `كلاوب_ستيلينج_هيلب_ثيم_كول_2` | `cloup.styling.HelpTheme.col2` | دالة |
| `كلاوب_ستيلينج_هيلب_ثيم_كوماند_هيلب` | `cloup.styling.HelpTheme.command_help` | دالة |
| `كلاوب_ستيلينج_هيلب_ثيم_كونسترينت` | `cloup.styling.HelpTheme.constraint` | دالة |
| `كلاوب_ستيلينج_هيلب_ثيم_ليغت` | `cloup.styling.HelpTheme.light` | دالة |
| `كلاوب_ستيلينج_هيلب_ثيم_هيدينج` | `cloup.styling.HelpTheme.heading` | دالة |
| `كلاوب_ستيلينج_هيلب_ثيم_ويث` | `cloup.styling.HelpTheme.with_` | دالة |
| `كلاوب_ستيلينج_هيلب_ثيم_يبيلوج` | `cloup.styling.HelpTheme.epilog` | دالة |
| `كلاوب_ستيلينج_هيلب_ثيم_ينفوكيد_كوماند` | `cloup.styling.HelpTheme.invoked_command` | دالة |
| `كلاوب_فورماتينج_سيب_جلب_إجمالي_ويدث` | `cloup.formatting.sep.get_total_width` | دالة |
| `كلاوب_فورماتينج_سيب_رو_سيب_بوليسي` | `cloup.formatting.sep.RowSepPolicy` | دالة |
| `كلاوب_فورماتينج_سيب_رو_سيب_شرط` | `cloup.formatting.sep.RowSepCondition` | دالة |
| `كلاوب_فورماتينج_سيب_رو_سيب_يف` | `cloup.formatting.sep.RowSepIf` | دالة |
| `كلاوب_فورماتينج_سيب_سيب_جينيراتور` | `cloup.formatting.sep.SepGenerator` | دالة |
| `كلاوب_فورماتينج_سيب_عدد_مولتيلين_روس` | `cloup.formatting.sep.count_multiline_rows` | دالة |
| `كلاوب_فورماتينج_سيب_مولتيلين_روس_ار_عند_ليست` | `cloup.formatting.sep.multiline_rows_are_at_least` | دالة |
| `كلاوب_فورماتينج_سيب_هلين` | `cloup.formatting.sep.Hline` | دالة |
| `كلاوب_كونسترينتس_كومون_اربط_بارام_لابيلس` | `cloup.constraints.common.join_param_labels` | دالة |
| `كلاوب_كونسترينتس_كومون_اربط_ويث_اند` | `cloup.constraints.common.join_with_and` | دالة |
| `كلاوب_كونسترينتس_كومون_بارام_قيمة_حسب_اسم` | `cloup.constraints.common.param_value_by_name` | دالة |
| `كلاوب_كونسترينتس_كومون_بارام_قيمة_هل_ضبط` | `cloup.constraints.common.param_value_is_set` | دالة |
| `كلاوب_كونسترينتس_كومون_بارام_لابيل_حسب_اسم` | `cloup.constraints.common.param_label_by_name` | دالة |
| `كلاوب_كونسترينتس_كومون_جلب_بارام_اسم` | `cloup.constraints.common.get_param_name` | دالة |
| `كلاوب_كونسترينتس_كومون_جلب_بارام_لابيل` | `cloup.constraints.common.get_param_label` | دالة |
| `كلاوب_كونسترينتس_كومون_جلب_بارام_لابيلس` | `cloup.constraints.common.get_param_labels` | دالة |
| `كلاوب_كونسترينتس_كومون_جلب_بارامس_وهوس_قيمة_هل_ضبط` | `cloup.constraints.common.get_params_whose_value_is_set` | دالة |
| `كلاوب_كونسترينتس_كومون_جلب_ريكويريد_بارامس` | `cloup.constraints.common.get_required_params` | دالة |
| `كلاوب_كونسترينتس_كومون_فورمات_بارام` | `cloup.constraints.common.format_param` | دالة |
| `كلاوب_كونسترينتس_كومون_فورمات_بارام_قائمة` | `cloup.constraints.common.format_param_list` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_أي_ضبط` | `cloup.constraints.conditions.AnySet` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_أي_ضبط_ديسكريبتيون` | `cloup.constraints.conditions.AnySet.description` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_أي_ضبط_نيجاتيد_ديسكريبتيون` | `cloup.constraints.conditions.AnySet.negated_description` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_كل_ضبط` | `cloup.constraints.conditions.AllSet` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_كل_ضبط_ديسكريبتيون` | `cloup.constraints.conditions.AllSet.description` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_كل_ضبط_نيجاتيد_ديسكريبتيون` | `cloup.constraints.conditions.AllSet.negated_description` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_محمول` | `cloup.constraints.conditions.Predicate` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_محمول_ديسك` | `cloup.constraints.conditions.Predicate.desc` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_محمول_ديسكريبتيون` | `cloup.constraints.conditions.Predicate.description` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_محمول_نيج_ديسك` | `cloup.constraints.conditions.Predicate.neg_desc` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_محمول_نيجاتيد` | `cloup.constraints.conditions.Predicate.negated` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_محمول_نيجاتيد_ديسكريبتيون` | `cloup.constraints.conditions.Predicate.negated_description` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_نوت` | `cloup.constraints.conditions.Not` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_نوت_ديسكريبتيون` | `cloup.constraints.conditions.Not.description` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_نوت_نيجاتيد_ديسكريبتيون` | `cloup.constraints.conditions.Not.negated_description` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_هل_ضبط` | `cloup.constraints.conditions.IsSet` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_هل_ضبط_ديسكريبتيون` | `cloup.constraints.conditions.IsSet.description` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_هل_ضبط_نيجاتيد_ديسكريبتيون` | `cloup.constraints.conditions.IsSet.negated_description` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_يكوال` | `cloup.constraints.conditions.Equal` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_يكوال_ديسكريبتيون` | `cloup.constraints.conditions.Equal.description` | دالة |
| `كلاوب_كونسترينتس_كونديتيونس_يكوال_نيجاتيد_ديسكريبتيون` | `cloup.constraints.conditions.Equal.negated_description` | دالة |
| `كلاوب_كونسترينتس_يكسيبتيونس_افتراضي_كونسترينت_خطأ` | `cloup.constraints.exceptions.default_constraint_error` | دالة |
| `كلاوب_كونسترينتس_يكسيبتيونس_كونسترينت_فيولاتيد` | `cloup.constraints.exceptions.ConstraintViolated` | دالة |
| `كلاوب_كونسترينتس_يكسيبتيونس_كونسترينت_فيولاتيد_افتراضي` | `cloup.constraints.exceptions.ConstraintViolated.default` | دالة |
| `كلاوب_كونسترينتس_يكسيبتيونس_ونساتيسفيابل_كونسترينت` | `cloup.constraints.exceptions.UnsatisfiableConstraint` | دالة |
| `كلاوب_TYPE_تشيكينج` | `cloup.TYPE_CHECKING` | ثابت |
| `كلاوب_كونسترينتس_يكسيبتيونس_TYPE_تشيكينج` | `cloup.constraints.exceptions.TYPE_CHECKING` | ثابت |

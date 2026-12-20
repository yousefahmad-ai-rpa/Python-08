#!/usr/bin/env python3
# السطر الأول بحدد Python 3 عند تشغيل الملف مباشرةً على لينكس.

# استورد sys عشان نقرأ القيم المكتوبة بأمر التشغيل.
import sys

# عرّف دالة بتستقبل نص في المتغيّر text_downcase.
def downcase_it(text_downcase):
    
    # lower() بتحوّل الأحرف لصغيرة، وreturn بترجّع النص الناتج.
    return text_downcase.lower()

# خذ كل القيم اللي كتبها المستخدم بعد اسم الملف.
arguments = sys.argv[1:]

# إذا قائمة القيم فاضية، اطبع none.
if not arguments:
    print("none")

else:
    
    # مرّ على كل قيمة حسب ترتيبها بأمر التشغيل.
    for argument in arguments:
        
        # مرّر القيمة للدالة واطبع النتيجة بسطر لحالها.
        print(downcase_it(argument))
        
    
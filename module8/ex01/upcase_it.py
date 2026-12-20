#!/usr/bin/env python3
# السطر الأول بحدد Python 3 عند تشغيل الملف مباشرةً على لينكس.

# عرّف دالة اسمها upcase_it بتستقبل نص في المتغيّر text.
def upcase_it(text):
    # upper() بتحوّل الأحرف لكبيرة، وreturn بترجّع النص الناتج.
    return text.upper()

# مرّر "hello" للدالة، واطبع القيمة اللي بترجّعها.
print(upcase_it("hello"))
#!/usr/bin/env python3
# السطر الأول بالأعلى (Shebang) يخبر النظام إنه يشغل هذا الملف باستخدام بايثون 3

# تعريف دالة باسم add_one تستقبل معامل باسم num
def add_one(num):
    num += 1

value = 5
print(value)           # بطبع 5
print(add_one(value))  # بطبع 6
print(value)           # بضل يطبع 5! لأننا ما حفظنا النتيجة داخل value

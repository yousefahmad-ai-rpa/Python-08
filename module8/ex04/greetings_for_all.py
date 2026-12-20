#!/usr/bin/env python3
# السطر الأول بحدد Python 3 عند تشغيل الملف مباشرةً على لينكس.

# تعريف دالة باسم greetings تستقبل معامل اسمه name، وإذا ما مررنا شيء رح ياخذ القيمة الافتراضية "noble stranger"
def greetings(name="noble stranger"):
    # التحقق إذا كانت القيمة الممررة في name نوعها نص (str) باستخدام دالة isinstance
    # isinstance(...): دالة جاهزة في بايثون وظيفتها تفحص نوع البيانات
    if isinstance(name, str):
        # طباعة رسالة الترحيب مع دمج الاسم داخل النص باستخدام f-string
        print(f"Hello, {name}!")
    # في حال كانت القيمة الممررة ليست نصاً (مثل رقم أو قائمة)
    
    else:
        print("Error! It was not a name.")
        
# استدعاء الدالة وتمرير النص 'Alexandra'
greetings('Alexandra')
# استدعاء الدالة وتمرير النص 'Wil'
greetings('Wil')
# استدعاء الدالة بدون أي معامل، فرح تستخدم القيمة الافتراضية "noble stranger"
greetings()
# استدعاء الدالة وتمرير الرقم 42، فرح تدخل على شرط else وتطبع رسالة الخطأ
greetings(42)


#تقدر تستخدم isinstance مع أي نوع بيانات ثاني في بايثون، مش بس النصوص:

#isinstance("Amman", str)   # True  -> لأنه نص
#isinstance(42, str)        # False -> لأنه رقم مش نص
#isinstance(42, int)        # True  -> لأن int يعني رقم صحيح
#isinstance(3.14, float)    # True  -> لأن float يعني رقم عشري
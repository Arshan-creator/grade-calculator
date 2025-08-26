print('📌 Calculate Sampad / Nemoone Score')

    
# گرفتن نمرات از کاربر
print('Calculate Sampad score')
print('✅Enter the number of correct answers✅')
your_Arabic_grade = int(input('Enter your Arabic grade (0–10): '))
your_Math_grade = int(input('Enter your Math grade (0–15): '))
your_Science_grade = int(input('Enter your Science grade (0–15): '))
your_Persian_grade = int(input('Enter your Persian grade (0–15): '))
your_Quran_grade = int(input('Enter your Quran grade (0–10): '))
your_SocialStudies_grade = int(input('Enter your Social Studies grade (0–10): '))
your_IQ_grade=int(input('Enter your IQ grade(0-50):'))
#############################################################################################
#پاسخ های غلط 
print('❌Enter the number of wrong answers❌')
Arabic = int(input('Enter your Arabic grade (0–10): '))
Math = int(input('Enter your Math grade (0–15): '))
Science= int(input('Enter your Science grade (0–15): '))
Persian = int(input('Enter your Persian grade (0–15): '))
Quran= int(input('Enter your Quran grade (0–10): '))
SocialStudies= int(input('Enter your Social Studies grade (0–10): '))
IQ=int(input('Enter your IQ grade(0-50):'))

# تعداد سؤالات هر درس
x = 15
y = 10
z=50

# غلط‌ها:
wrong1=Math+Science
wrong2=Quran+SocialStudies+Persian
wrong3=Arabic
wrong4=IQ
# wrongS = x - your_Science_grade
# t1wrong = wrongM + wrongS

# wrongP = x - your_Persian_grade
# wrongQ = y - your_Quran_grade
# wrongSS = y - your_SocialStudies_grade
# t2wrong = wrongP + wrongQ + wrongSS

# wrongA = y - your_Arabic_grade
# wrongI=z-your_IQ_grade
# محاسبه نمره تیزهوشان:
part1 = (your_Science_grade + your_Math_grade - wrong1 // 3) * 3
part2 = (your_Persian_grade + your_Quran_grade + your_SocialStudies_grade - wrong2 // 3) * 2
part3 = (your_Arabic_grade - wrong3 // 3)
n=(part1+part2+part3)*5000//17
part4 = (your_IQ_grade-wrong4/3)*1000
finalT_score = n + part4

#  نمایش نمره نهایی با ۲ رقم اعشار تیزهوشان
print(f"\n✅ Your Tizhooshan Score: {finalT_score:.0f}")

#محاسبه نمره نمونه دولتی
fianlN_score = (part1+part2+part3)*1.2 + part4//5

# باررگزاری نمرات پایان ترم برای نمونه
print('Calculate Nemoone score')
print('Please enter your final grades on the transcript:')
math=float(input('math:'))
sciense=float(input('science:'))
arabic=float(input('arabic:'))
persian=float(input('persian:'))
socialstudies=float(input('socialstudies:'))
quran=float(input('quran:'))
defensereadiness=float(input('defensereadiness:'))
english=float(input('english:'))
religious=float(input('relegious:'))
dictation=float(input('dictation:'))
essay=float(input('essay:'))


m=(math+sciense+arabic+persian+socialstudies+quran+defensereadiness+english+religious+dictation+essay)//11*1500
t1=fianlN_score+m
#نمایش نمره نمونه دولتی
print(f"\nyour nemoone score: {t1:.0f}")






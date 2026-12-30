#List comprehension = A concise way to create lists in Python
#Compact and easier to read than traditional loops [expression for value in iterable if condition]

#লিস্ট কম্প্রিহেনশন (List comprehension) = পাইথনে লিস্ট তৈরির একটি সংক্ষিপ্ত উপায়
#প্রচলিত লুপের চেয়ে কম জায়গা নেয় এবং পড়তে সহজ [expression for value in iterable if condition]
#সহজ কথায় অংশগুলোর মানে:

#expression: প্রতিটি উপাদানের জন্য যে মান বা হিসাবটি লিস্টে যুক্ত হবে।

#value: iterable থেকে নেওয়া বর্তমান উপাদান।

#iterable: যে তালিকা বা সংগ্রহ (যেমন লিস্ট, রেঞ্জ) থেকে মান নেওয়া হচ্ছে।

#if condition: ঐচ্ছিক শর্ত—শর্ত মিললেই কেবল উপাদানটি লিস্টে যাবে।

grades=[80,90,70,60,41,31,20]
grades_pass=[grade for grade in grades if grade > 59]
grades_fail=[grade for grade in grades if grade < 60]
print(grades_fail)
print(grades_pass)



positive_negative_num= [1,-2,3,-4,5,-6,9,7,-8,]
positive=[num for num in positive_negative_num  if num >= 0 ]
negative=[num for num in positive_negative_num  if num < 0 ]
odd_num=[num for num in positive_negative_num if num % 3 ]
print(odd_num)
print(negative)
print(positive)



furits=[furit.upper() for furit in ["apple","banana","watermealon"]]
furits_d=[furit[0:3:2] for furit in ["apple","banana","watermealon"]]
print(furits_d)
print(furits)






#range(start, stop, step)

doubles=[x*2 for x in range(1, 11)]
triples=[y*3 for y in range(1,11) ]
square=[z*z for z in range(1,11)]
print(square)
print(triples)
print(doubles)
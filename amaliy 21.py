"""
1
"""

# with open("ismlar.txt" , "w") as f:
#     for i in range(10):
#         ism = input(f"{i+1}-ism kriting")
#         f.write(ism + "\n")
# with open("ismlar.txt" , "r") as f:
#     ismlar = f.readlines()
#     print(ismlar)
# jami = len(ismlar)
# uzun = max(ismlar , key=len)
# kalta = min(ismlar)
#
# print(jami)
# print(uzun)
# print(kalta)

"""
2
"""

# with open("ballar.txt", "r") as f:
#     lines = f.readlines()
#
# jami_ball = 0
# max_ball = -1
# eng_yaxshi = ""
# yuqori_70 = []
# for line in lines:
#     ism, ball = line.strip().split(",")
#     ball = int(ball)
#     jami_ball += ball
#     if ball > max_ball:
#         max_ball = ball
#         eng_yaxshi = ism
#     if ball > 70:
#         yuqori_70.append(ism)
# orta = jami_ball / len(lines)
#
# print("Ortacha ball:", orta)
# print("Eng yuqori ball olgan:", eng_yaxshi)
# print("70 dan yuqori olganlar:", yuqori_70)

"""
3
"""



# with open('manba.txt','r') as f , open('nusxa.txt','w') as g:
#     g.write(f.read())
#
# with open('nusxa.txt','r') as g:
#     print(g.read())


"""
4
"""

# with open('kichik.txt','r') as f:
#     matn = f.read()
# katta_matn = matn.upper()
# with open('kata_matn.txt','w') as g:
#     g.write(katta_matn)
# with open('kata_matn.txt','r') as g:
#     print(g.read())


"""
5
"""

# import os
#
# fayl_nomi = input("Fayl nomini kiriting: ")
#
# if os.path.exists(fayl_nomi):
#     with open(fayl_nomi, "r") as f:
#         print(f.read())
# else:
#     print("Bunday fayl topilmadi")


"""
6
"""

# while True:
#     ism = input("Talaba ismini kriting (tohtatishga stop) : ")
#     if ism.lower() == "stop":
#         break
#     while True:
#         try:
#             baho = int(input("Baho (0-100): "))
#             if 0 <= baho <= 100:
#                 break
#             else:
#                 print("Baho 0 dan 100 gacha bo‘lishi kerak!")
#         except:
#             print("Iltimos, to‘g‘ri son kiriting!")
#     with open("natijalar.txt", "a") as f:
#         f.write(f"{ism},{baho}\n")
# print("Malumotlar saqlandi!")

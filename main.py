#1
mevaa = ["Olma", "Anor", "Banan", "Uzum", "Mandarin"]
print(mevaa)




#2 
sonlar = []
for i in range(3):
    son = int(input(f"{i+1} sonni kiriting: "))
    sonlar.append(son)
print("Kiritilgan sonlar:", sonlar)



#3
son =[10,20,30,40,50]
oxri=sonlar[-1]
print("Ohirgi elimentlat" ,oxri)



#4
mevaa = ["Olma", "Anor", "Banan", "Uzum", ]
mevaa.append("Mandarin")
print("yengi royhat:  ", mevaa)



#5
mevaa = ["Olma", "Anor", "Banan", "Uzum", "Mandarin"]
print("Teskari royhat:  ", mevaa[::-1])
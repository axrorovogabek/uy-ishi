set1 = {1,2,3,4,5,6}
set2 = {4,5,6,7,8,9}

umumiy_yigindi = sum(set1 & set2)
faqat_birinchi = sum(set1 - set2)

natija = umumiy_yigindi - faqat_birinchi
print(natija)





set1 = {'olma', 'anor', 'youtube', 'instagram', 'gilos'}
set2 = {'youtube', 'gilos', 'anor', 'BMW', 'Tesla', 'Nissan'}
set3 = {'gilos', 'olma', 'instagram', 'Tesla', 'Nissan'}

natija = (set1 & set2) - set3
print(*natija)




set1 = {1,2,3,4,5,6}
set2 = {4,5,6,7,8,9}

natija = sorted(set1 ^ set2, reverse=True)
print(*natija)


ali = {"Toshkent", "Samarqand", "Buxoro", "Andijon"}
vali = {"Toshkent", "Farg'ona", "Buxoro", "Xiva"}

ikkalasi_borgan = ali & vali
faqat_ali = ali - vali

print("Ikkalasi borgan:", ikkalasi_borgan)
print("Faqat Ali borgan:", faqat_ali)





def anagram(soz1, soz2):
    return sorted(soz1) == sorted(soz2)

print(anagram("listen", "silent"))
print(anagram("apple", "angel"))
print(anagram("thing", "night"))

# Ül.1

# nimi=input("Mis su nimi on?")
# if nimi=="Juku":
#     print("Lähme Jukuga kinno!")
#     try:
#         vanus=int(input("Kui vana sa oled? "))
#         if vanus<0 or vanus>100:
#             print("Viga andmetega!")
#         elif vanus<6:
#                 print("Pilet on tasuta!")
#         elif 6<=vanus<14:
#             print("Osta lastepilet!")
#         elif 15<=vanus<=65:
#             print("Osta täispilet!")
#         else:
#             print("Osta sooduspilet")
#     except:
#             print("Viga, Sisesta täisarv!")
                    



# Ül.2

# nimi1=input("Mis on esimese inimese nimi?")
# nimi2=input("Mis on teise inimese nimi?")

# if nimi1.isalpha() and nimi2.isalpha():
#     print("Nimed Korras.")
#     if nimi1.upper() == "MARAT" and nimi2.upper() == "MARTIN" and nimi2.upper() == "MARAT":
#         print("Marat ja Martin on pinginaabrid.")
#     else:
#         print("Ei ole pinginaabrid.")
# else:
#     print("Nimed peavad sisaldama ainult numbreid.")
#     exit()
        

# Ül.3

# try: 
#     pikkus=float(input("Palun anna pikkus meetrites."))
#     laius=float(input("Palun anna laius  meetristes."))
#     if pikkus>0 and laius>0:
#       pindala=pikkus*laius
#       print("pindala on ", pindala, "ruutmeetrit")
#       vastus=input("Kas soovid remonti teha? (Jah/Ei)")
#     if vastus "jah":
#          print("Suurepärane, Hakkame pihta!")
#          ruutmeeter=float(input("Milline on ruutmeetri hind?")
#        if ruutmeeter>0:
#             maatulu=pindala*ruutmeeter
#             print("Hinnaks on", maatulu, "eurot.")
#     elif vastus== "Ei":
#         print("Teeme siis hiljem")

# exceptd:
#     print("Palun sisesta numbreid")

# Ül.4

# alghind=int(input("Palju maksab toode? "))
# if alghind>700:
#     soodushind = alghind * 0.7
#     print(soodushind)
# else:
#     print("Soodust pole kurb lugu.Nüüd maksa maksud ära...")
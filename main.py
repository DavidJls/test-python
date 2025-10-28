nom = input("Quel est ton nom ?")


age = 0 
while age == 0:
    age_str = input("Quel est votre âge ?")
    try:
        age = int(age_str) 
    except ValueError: 
       print("ERREUR : Vous devez rentrer un nombre pour l'âge")

print("Vous vous appelez " + nom + " et vous avez " + str(age) + " ans")
print ("L'an prochain vous aurez " + str(age+1) + " ans")






# boucle while : "tant que ..."

n = 0 # cree la variable
# print(n)
# n = 1 # reaffecte la variable 
# print(n)
# n = n +1 # incrémente
# print(n)

"""while n < 10: 
    print("Valeur de n: " + str(n))
    n = n + 1 

print("Fin de la boucle")"""

"""mot_de_passe = ""
while not mot_de_passe == "TOTO":
    mot_de_passe = input("Quel est le mot de passe ?")

print("Mot de passe correct")"""
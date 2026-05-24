"""Raffle Experio"""
import secrets

#Noms
pn = "Petite nation en fête"
of = "Outaouais en fête"
feq = "Festival été Québec"
elgf = "El gros fest"
cred = "Cartes credits 25$"

montants = {
    pn: 15,
    of: 10,
    feq:4,
    elgf:2,
    cred: 8
}

boites_tirage = {
    pn:[],
    of: [],
    feq:[],
    elgf:[],
    cred: []
}

participants = (
    ("landry", {cred: 8}),
    ("emile", {pn: 2, of: 2, elgf: 2, cred: 2}),
    ("rosali", {pn: 1, of: 2, feq: 3, cred: 2}),
    ("emma", {pn: 9}),
    ("niels", {pn: 2, of: 2, feq: 2, elgf: 2, cred: 2}),
    ("charlotte", {cred: 7}),
    ("raphael", {pn: 1, of: 1, feq: 4, elgf: 2}),
    ("manouan", {of: 3, cred: 3}),
    ("laurence", {of: 3, feq: 2, cred: 1}),
    ("antoine", {feq: 2, cred: 6}),
    ("justine", {of: 2, feq: 5}),
    ("winner", {of: 2, cred: 4}),
    ("luca", {of: 1, feq: 2, cred: 2}),
    ("benedicte", {cred: 4}),
    ("benedict", {of: 2, cred : 2}),
    ("ania", {cred: 4}),
    ("newman", {of: 2, cred: 5}),
    ("yacine", {of: 2, elgf: 2, cred: 1}),
    ("aimerick", {pn: 2, cred: 4}),
    ("esteban", {}),
    ("mykael", {cred: 8}),
    ("caleb", {feq: 5}),
    ("sonia", {pn: 1, feq: 2, cred: 2}),
    ("salem", {cred: 4})
)

#Ajouter les billets des participants dans les boites de tirage
total_tickets = 0
for nom, votes in participants:
    for option, valeur in votes.items():
        for i in range(0, valeur):
            boites_tirage[option].append(nom)
            total_tickets += 1

print(f"total_tickets: {total_tickets}")

#piger les billets
for option, votes in boites_tirage.items():
    winners_dict = {}
    print(f"-== Gagnants pour: {option} ==-")

    #comptabiliser les fois gagnés
    for i in range(0, montants[option]):
        winner_index = secrets.randbelow(len(votes))
        winner_name = votes[winner_index]
        if winner_name in winners_dict:
            winners_dict[winner_name] += 1
        else:
            winners_dict[winner_name] = 1

    #afficher gagnants
    for gagnant, montant in winners_dict.items():
        if montant <= 1:
            print(f"{gagnant} !")
        else:
            print(f"{gagnant}, a gagné {montant} fois!")
def saluer(nom):
    return f"Bonjour, {nom} !"

def additionner(a, b):
    return a + b

if __name__ == "__main__":
    print(saluer("DevOps"))

def diviser(a, b):
    if b == 0:
        raise ValueError("Division par zéro impossible")
    return a / b

def moyenne(liste):
    if not liste:
        raise ValueError("Liste vide")
    return sum(liste) / len(liste)

def moyenne(liste):
    if not liste:
        raise ValueError("Liste vide")
    return sum(liste) / len(liste)

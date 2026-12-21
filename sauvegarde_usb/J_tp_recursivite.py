import sys
from time import perf_counter
from turtle import forward, speed, left, right, hideturtle, done

#partie 1 Flocon de Koch


#question 5 
nb_appels_koch = 0
nb_forward = 0

def fragment_koch(n, longueur):
    #question 5
    global nb_appels_koch, nb_forward
    nb_appels_koch += 1
   
    speed(0)
    hideturtle()
    if n == 0:
        forward(longueur)
        # question 5
        nb_forward += 1
    else:
        fragment_koch(n - 1, longueur / 3)
        left(60)
        fragment_koch(n - 1, longueur / 3)
        right(120)
        fragment_koch(n - 1, longueur / 3)
        left(60)
        fragment_koch(n - 1, longueur / 3)

# question 2
def koch(n):
    longueur = 150
    for _ in range(3):
        fragment_koch(n, longueur)
        right(120)

#tests
#fragment_koch(0, 200)
#fragment_koch(1, 200)
#fragment_koch(2, 200)
#koch(2)
#koch(3)
#done()

# question 5 Relevé des compteurs
for k in range(5):
    nb_appels_koch = 0
    nb_forward = 0
    fragment_koch(k, 100)
    print("Koch n=",k   ,"segments=",nb_forward, "appels=",nb_appels_koch)



# PARTIE 2 Les Tours de Hanoï


# question 1
def hanoi(n, p_source, p_arrivee, p_auxiliaire):
    if n > 0:
        hanoi(n - 1, p_source, p_auxiliaire, p_arrivee)
        print((p_source, p_arrivee))
        hanoi(n - 1, p_auxiliaire, p_arrivee, p_source)

# question 2
def hanoi_liste(n, p_source, p_arrivee, p_auxiliaire):
    if n > 0:
        return (hanoi_liste(n - 1, p_source, p_auxiliaire, p_arrivee)
                + [(p_source, p_arrivee)]
                + hanoi_liste(n - 1, p_auxiliaire, p_arrivee, p_source))
    else:
        return []



#tests assert Partie 2
assert hanoi_liste(0, "x", "y", "z") == []
assert hanoi_liste(1, "x", "y", "z") == [("x", "y")]
assert hanoi_liste(2, "x", "y", "z") == [("x", "z"), ("x", "y"), ("z", "y")]
assert len(hanoi_liste(3, "x", "y", "z")) == 7
assert len(hanoi_liste(4, "x", "y", "z")) == 15
print("Partie 2 tests OK")

#question 3 verification de la formule 
for n in range(1, 16):
    assert len(hanoi_liste(n, "x", "y", "z")) == 2**n - 1

#question 5 
for n in (10, 15, 20):
    debut = perf_counter()
    hanoi_liste(n, "x", "y", "z")
    duree = perf_counter() - debut
    print("Hanoï n=",n,": temps =",round(duree,6),"s")



#partie 3  Recherche dichotomique


#3.1 Version itérative
def dichotomie_iter(x, t):
    i_min = 0
    i_max = len(t) - 1
    while i_min <= i_max:
        mid = (i_min + i_max) // 2
        if t[mid] == x:
            return mid
        elif t[mid] < x:
            i_min = mid + 1
        else:
            i_max = mid - 1
    return -1

#test 3.1
tab = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
assert dichotomie_iter(23, tab) == 5
assert dichotomie_iter(2, tab) == 0
assert dichotomie_iter(91, tab) == 9
assert dichotomie_iter(42, tab) == -1
assert dichotomie_iter(10, []) == -1
print("Partie 3.1: tests OK")

#3.3 question 1 Compteurs globaux
compteur_dicho = 0
compteur_lin = 0

#3.2 question 1 version recursive
def recherche(x, t, i_min, i_max):
    # 3.3 question 1
    global compteur_dicho
    compteur_dicho += 1
   
    if i_min > i_max:
        return -1
    mid = (i_min + i_max) // 2
    if t[mid] == x:
        return mid
    elif t[mid] < x:
        #3.2 question 1
        return recherche(x, t, mid + 1, i_max)
    else:
        #3.2 question 1
        return recherche(x, t, i_min, mid - 1)

def recherche_dichotomique(x, t):
    assert sorted(t) == t, "Précondition: le tableau doit etre trier"
    return recherche(x, t, 0, len(t) - 1)

#test 3.2 
assert recherche_dichotomique(23, tab) == 5
assert recherche_dichotomique(91, tab) == 9
assert recherche_dichotomique(42, tab) == -1
assert recherche_dichotomique(10, []) == -1
assert recherche_dichotomique(7, [7]) == 0
assert recherche_dichotomique(3, [7]) == -1
print("Partie 3.2  : tests OK")

#3.3 Recherche lineaire recursive 
def appartient(v, t, i):
    # 3.3 question 1
    global compteur_lin
    compteur_lin += 1
   
    if i == len(t):
        return False
    elif t[i] == v:
        return True
    else:
        return appartient(v, t, i + 1)

#tes simples appartient 
assert appartient(3, [], 0) == False
assert appartient(3, [3], 0) == True
assert appartient(3, [1, 2, 3, 4], 0) == True
assert appartient(3, [1, 2], 0) == False

#3.3 question 1  Comparaison sur 1024 éléments
t_1024 = list(range(1024))
compteur_lin = 0
appartient(-1, t_1024, 0)
compteur_dicho = 0
recherche_dichotomique(-1, t_1024)
print("n=1024 appartient=",compteur_lin, "appels", "recherche=",compteur_dicho, "appels")

#3.3 question 3 
sys.setrecursionlimit(20000)

for n in (10**2, 10**3, 10**4):
    t_test = list(range(n))
    compteur_lin = 0
    appartient(-1, t_test, 0)
   
    compteur_dicho = 0
    recherche_dichotomique(-1, t_test)
   
    print("n=",n  ,"appartient=",compteur_lin, "appels", "recherche=",compteur_dicho, "appels")



#partie 4


# 4.1 trace
def recherche_trace(x, t, i_min, i_max):
    if i_min > i_max:
        return -1
    mid = (i_min + i_max) // 2
    print("i_min=", i_min, "i_max=", i_max, "mid=", mid)
    if t[mid] == x:
        return mid
    elif t[mid] < x:
        return recherche_trace(x, t, mid + 1, i_max)
    else:
        return recherche_trace(x, t, i_min, mid - 1)

recherche_trace(999, list(range(1024)), 0, 1023)

#4.2 appartient_dicho
def appartient_dicho(x, t, i_min, i_max):
    if i_min > i_max:
        return False
    mid = (i_min + i_max) // 2
    if t[mid] == x:
        return True
    elif t[mid] < x:
        return appartient_dicho(x, t, mid + 1, i_max)
    else:
        return appartient_dicho(x, t, i_min, mid - 1)

assert appartient_dicho(23, tab, 0, len(tab) - 1) == True
assert appartient_dicho(42, tab, 0, len(tab) - 1) == False

#4.3 C(n, p) avec memoisation
appels_comb = 0
appels_comb_memo = 0

def comb(n, p):
    global appels_comb
    appels_comb += 1
    if p == 0 or p == n:
        return 1
    return comb(n - 1, p - 1) + comb(n - 1, p)

def comb_memo(n, p, memo):
    global appels_comb_memo
    appels_comb_memo += 1
    if p == 0 or p == n:
        return 1
    if (n, p) in memo:
        return memo[(n, p)]
    memo[(n, p)] = comb_memo(n - 1, p - 1, memo) + comb_memo(n - 1, p, memo)
    return memo[(n, p)]

comb(20, 10)
comb_memo(20, 10, {})
print("C(20, 10) sans memo =", appels_comb, "appels  avec memo =", appels_comb_memo, "appels")

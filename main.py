#### Imports et définition des variables globales

FILENAME = "listes.csv"

#### Fonctions secondaires

def read_data(filename):
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: le contenu du fichier (1 list par ligne)
    """
    with open(filename, mode="r", encoding="utf8") as f:
        lines = f.readlines()
    data = [[int(x) for x in line.strip().split(";")] for line in lines]
    l=data
    return data

   

def get_list_k(data, k):
    
    return data[k]

def get_first(l):
    return l[1]

def get_last(l):
    return l[-1]

def get_max(l):
    return max(l)

def get_min(l):
    return min(l)

def get_sum(l):
    return sum(l)


#### Fonction principale


def main():
    pass
    data = read_data(FILENAME)
    for i, l in enumerate(data):
        print(i, l)
    k = 37
    print(k, get_list_k(data, k))
    print("Premier élément :", get_first(data[k]))
    print("Dernier élément :", get_last(data[k]))
    print("Maximum :", get_max(data[k]))
    print("Minimum :", get_min(data[k]))
    print("Somme :", get_sum(data[k]))

if __name__ == "__main__":
    main()

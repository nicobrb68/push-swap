import subprocess
import sys

# Chemin vers ton exécutable
EXEC_PATH = "./push_swap"

# Format: ("Description du test", ["arg1", "arg2", ...], Attend_une_erreur_boolean)
tests = [
    # 1. CAS VALIDES BASIQUES (Ne doivent rien afficher sur STDERR)
    ("Basique", ["1", "2", "3"], False),
    ("Un seul nombre", ["42"], False),
    ("Nombres négatifs", ["-1", "-5", "3"], False),
    ("En une seule string", ["1 2 3"], False),
    ("Espaces bizarres", ["  1   2\t 3 "], False),
    ("Zeros initiaux", ["001", "002", "003"], False),
    
    # 2. CRASH TESTS - LIMITES D'ENTIERS
    ("INT_MAX + 1", ["2147483648"], True),
    ("INT_MIN - 1", ["-2147483649"], True),
    ("Au-dessus de LONG_MAX", ["99999999999999999999"], True),
    ("Moins LONG_MIN", ["-99999999999999999999"], True),
    
    # 3. CRASH TESTS - NON-ENTIERS & FORMATAGE
    ("Lettre au milieu", ["1", "2", "a", "3"], True),
    ("Mot à la place d'un chiffre", ["0", "one", "2", "3"], True), 
    ("Chiffre collé à une lettre", ["123a"], True),
    ("Signe plus seul", ["+"], True),
    ("Signe moins seul", ["-"], True),
    ("Double signe moins", ["--1"], True),
    ("Double signe plus", ["++1"], True),
    ("Signe au milieu", ["1-1"], True),
    ("Flottant", ["1.5"], True),
    
    # 4. CRASH TESTS - DOUBLONS
    ("Doublon simple", ["1", "2", "1"], True),
    ("Doublon espacé", ["1", "2", "3", "4", "1"], True),
    ("Doublon avec zéros", ["001", "2", "1"], True),
    ("Doublon négatif", ["-1", "2", "-1"], True),
    
    # 5. EDGE CASES D'ARGUMENTS
    ("Chaîne vide (argument vide)", [""], True), 
    ("Chaîne avec juste des espaces", ["   "], True)
]

def run_test(desc, args, expect_error):
    try:
        # Exécution du programme avec un timeout pour éviter les boucles infinies
        result = subprocess.run([EXEC_PATH] + args, capture_output=True, text=True, timeout=2)
        
        stdout = result.stdout
        stderr = result.stderr
        
        # Vérification du comportement sans arguments
        if not args:
            if stdout == "" and stderr == "":
                print(f"✅ [PASS] {desc}")
            else:
                print(f"❌ [FAIL] {desc}\n   Attendu : Rien du tout\n   Reçu : STDOUT='{stdout}' STDERR='{stderr}'")
            return

        if expect_error:
            if stderr == "Error\n":
                print(f"✅ [PASS] {desc}")
            else:
                print(f"❌ [FAIL] {desc}")
                print(f"   Attendu : 'Error\\n' sur STDERR")
                print(f"   Reçu STDERR : {repr(stderr)}")
                print(f"   Reçu STDOUT : {repr(stdout)}")
        else:
            if stderr == "":
                print(f"✅ [PASS] {desc}")
            else:
                print(f"❌ [FAIL] {desc}")
                print(f"   Erreur inattendue sur STDERR : {repr(stderr)}")
                
    except FileNotFoundError:
        print(f"⚠️ Erreur : Impossible de trouver {EXEC_PATH}. As-tu bien compilé le projet avec 'make' ?")
        sys.exit(1)
    except subprocess.TimeoutExpired:
        print(f"⏱️ [TIMEOUT] {desc} (Ton programme semble bloqué dans une boucle infinie)")

print("🚀 Lancement du Crash-Testeur Push_swap...\n")

# Test spécifique pour l'absence d'arguments
run_test("Aucun argument", [], False)

for desc, args, expect_error in tests:
    run_test(desc, args, expect_error)
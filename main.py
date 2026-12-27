
import pyautogui
import time
import os
import webbrowser

# ==========================================
# CONFIGURATION
# ==========================================

URL = "https://pr.social/tasks"

DOSSIER_IMAGES = "images"

IMAGE_INSTAGRAM = os.path.join(
    DOSSIER_IMAGES, "instagram.png"
)

IMAGE_COMMENCER = os.path.join(
    DOSSIER_IMAGES, "commencer.png"
)

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 1


# ==========================================
# FONCTION : RECHERCHER UNE IMAGE
# ==========================================

def rechercher_image(chemin, nom, timeout=5):

    print(f"\nRecherche : {nom}")

    if not os.path.exists(chemin):
        print(f"ERREUR : image introuvable : {chemin}")
        return None

    debut = time.time()

    while time.time() - debut < timeout:

        try:
            position = pyautogui.locateCenterOnScreen(
                chemin,
                confidence=0.8,
                grayscale=True
            )

            if position:
                print(f"{nom} détecté !")
                return position

        except pyautogui.ImageNotFoundException:
            pass

        time.sleep(1)

    print(f"{nom} introuvable.")
    return None


# ==========================================
# FONCTION : CLIQUER SUR UN BOUTON
# ==========================================

def cliquer_bouton(chemin, nom, timeout=15):

    position = rechercher_image(
        chemin,
        nom,
        timeout
    )

    if position is None:
        return False

    pyautogui.click(position)

    print(f"Clic effectué : {nom}")

    return True


# ==========================================
# FONCTION : OUVRIR CHROME
# ==========================================

def ouvrir_chrome():

    print("\nOuverture de PR.SOCIAL...")

    webbrowser.open(URL)

    time.sleep(2)

    print("Chrome est ouvert !")


# ==========================================
# PROGRAMME PRINCIPAL
# ==========================================

def main():

    print("=" * 45)
    print("          MON BOT AUTOMATIQUE")
    print("=" * 45)

    print("\nDémarrage dans 3 secondes...")
    time.sleep(1)

    # ÉTAPE 1 : OUVRIR CHROME

    ouvrir_chrome()

    # ÉTAPE 2 : CLIQUER SUR INSTAGRAM

    resultat = cliquer_bouton(
        IMAGE_INSTAGRAM,
        "Instagram",
        timeout=2
    )

    if not resultat:
        print("Arrêt : Instagram introuvable.")
        return

    time.sleep(4)

    # ÉTAPE 3 : DÉTECTER LE BOUTON COMMENCER

    print("\nDétection du bouton Commencer...")

    position = cliquer_bouton(
        IMAGE_COMMENCER,
        "Commencer",
        timeout=15
    )

    if position is None:
        print("Arrêt : bouton Commencer introuvable.")
        return

    # ÉTAPE 4 : ARRÊT AVANT TOUTE ACTION

    print("\nBouton Commencer détecté.")
    print("Aucun clic automatique sur ce bouton.")
    print("Aucune mission ne sera lancée.")

    print("\n" + "=" * 45)
    print("             BOT TERMINÉ")
    print("=" * 45)


# ==========================================
# LANCEMENT DU BOT
# ==========================================

if __name__ == "__main__":

    try:
        main()

    except pyautogui.FailSafeException:
        print("\nBOT ARRÊTÉ PAR SÉCURITÉ.")

    except Exception as erreur:
        print(f"\nERREUR : {erreur}")

import os
import subprocess
import time
import pyautogui

try:
    import cv2
    import numpy as np
except Exception:
    cv2 = None
    np = None

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOSSIER_IMAGES = os.path.join(BASE_DIR, "images")
DOSSIER_LOGIN_CHROME = os.path.join(DOSSIER_IMAGES, "login_chrome")
DOSSIER_PR_SOCIAL = os.path.join(DOSSIER_IMAGES, "pr.social")
DOSSIER_WATCHEARN = os.path.join(DOSSIER_IMAGES, "watchearn")

URL_PR_SOCIAL = "https://pr.social/tasks"
URL_WATCHEARN = "https://watchearn.vip/watch/"
DUREE_BOUCLE_SEC = 30  # 30 secondes ao amin'ny pr.social
DUREE_WATCHEARN_SEC = 15 * 60

CHEMINS_CHROME_WINDOWS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
]

TEMPLATES = {
    "chrome_icone": os.path.join(DOSSIER_LOGIN_CHROME, "chrome_icone.png"),
    "profil_sarobidy": os.path.join(DOSSIER_LOGIN_CHROME, "profil_sarobidy.png"),
    "verif_sarobidy": os.path.join(DOSSIER_LOGIN_CHROME, "verif_sarobidy.png"),
    "connecter_google": os.path.join(DOSSIER_LOGIN_CHROME, "connecter_google.png"),
    "barre_url": os.path.join(DOSSIER_PR_SOCIAL, "barre_url.png"),
    "premier_lien": os.path.join(DOSSIER_PR_SOCIAL, "premier_lien.png"),
    "verif_pr_social": os.path.join(DOSSIER_PR_SOCIAL, "verif_pr_social.png"),
    "instagram": os.path.join(DOSSIER_PR_SOCIAL, "instagram.png"),
    "commencer": os.path.join(DOSSIER_PR_SOCIAL, "commencer.png"),
    "vers_instagram": os.path.join(DOSSIER_PR_SOCIAL, "vers_instagram.png"),
    "capture": os.path.join(DOSSIER_PR_SOCIAL, "capture.png"),
    "refresh": os.path.join(DOSSIER_PR_SOCIAL, "refresh.png"),
    "follow_court": os.path.join(DOSSIER_PR_SOCIAL, "follow_court.png"),
    "follow_large": os.path.join(DOSSIER_PR_SOCIAL, "follow_large.png"),
    "follow": os.path.join(DOSSIER_PR_SOCIAL, "follow.png"),
    "verification": os.path.join(DOSSIER_PR_SOCIAL, "verification.png"),
    "tache_suivant": os.path.join(DOSSIER_PR_SOCIAL, "tache_suivant.png"),
    "autre_tache": os.path.join(DOSSIER_PR_SOCIAL, "autre_tache.png"),
    "start": os.path.join(DOSSIER_WATCHEARN, "start.png"),
    "copy": os.path.join(DOSSIER_WATCHEARN, "copy.png"),
    "open_youtube": os.path.join(DOSSIER_WATCHEARN, "open_youtube.png"),
    "barre_recherche_youtube": os.path.join(DOSSIER_WATCHEARN, "recherche.png"),
    "abonner": os.path.join(DOSSIER_WATCHEARN, "abonner.png"),
    "fin_abonner": os.path.join(DOSSIER_WATCHEARN, "fin_abonner.png"),
    "annuler": os.path.join(DOSSIER_WATCHEARN, "annuler.png"),
    "check": os.path.join(DOSSIER_WATCHEARN, "check.png"),
    "verif_check": os.path.join(DOSSIER_WATCHEARN, "verif_check.png"),
    "open_video": os.path.join(DOSSIER_WATCHEARN, "open_video.png"),
    "progress": os.path.join(DOSSIER_WATCHEARN, "progress.png"),
    "continue_watch": os.path.join(DOSSIER_WATCHEARN, "continue_watch.png"),
    "play": os.path.join(DOSSIER_WATCHEARN, "play.png"),
}

CONFIANCES = (0.94, 0.90, 0.86)
CONFIANCES_COMMENCER = (0.92, 0.88, 0.84)
CONFIANCES_FLECHE = (0.94, 0.90, 0.85)
CONFIANCES_CAPTURE = (0.92, 0.88, 0.84)
CONFIANCES_REFRESH = (0.92, 0.88, 0.82, 0.76)
CONFIANCES_FOLLOW = (0.92, 0.88, 0.82)
CONFIANCES_VERIF = (0.92, 0.88, 0.84)
CONFIANCES_SKIP = (0.92, 0.88, 0.84)
CONFIANCES_GOOGLE = (0.94, 0.90, 0.86, 0.82)
CONFIANCES_START = (0.94, 0.90, 0.86, 0.82)
CONFIANCES_WATCH = (0.94, 0.90, 0.86, 0.82)
CONFIANCES_CONTINUE = (0.92, 0.88, 0.84)
CONFIANCES_ABONNER = (0.92, 0.86, 0.80, 0.74, 0.68)
CONFIANCES_ANNULER = (0.94, 0.90, 0.85, 0.80, 0.74)

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.05


def log(dingana, hafatra):
    ora = time.strftime("%H:%M:%S")
    print(f"[{ora}] [{dingana}] {hafatra}")


def resoudre_template_dans_dossier(dossier, cle, anarana_lisitra):
    if os.path.exists(TEMPLATES.get(cle, "")):
        return True
    for anarana in anarana_lisitra:
        lalana = os.path.join(dossier, anarana)
        if os.path.exists(lalana):
            TEMPLATES[cle] = lalana
            return True
    return False


def resoudre_template(cle, anarana_lisitra):
    return resoudre_template_dans_dossier(DOSSIER_WATCHEARN, cle, anarana_lisitra)


def resoudre_template_instagram():
    if os.path.exists(TEMPLATES["instagram"]):
        return True
    for anarana in ("instagarm.png", "instagram.jpg"):
        secours = os.path.join(DOSSIER_PR_SOCIAL, anarana)
        if os.path.exists(secours):
            TEMPLATES["instagram"] = secours
            return True
    return False


def resoudre_templates_pr_social_capture_refresh():
    ok_cap = resoudre_template_dans_dossier(DOSSIER_PR_SOCIAL, "capture", ("capture", "capture.png", "capture.png.png", "capture.jpg"))
    ok_ref = resoudre_template_dans_dossier(DOSSIER_PR_SOCIAL, "refresh", ("refresh", "refresh.png", "refresh.png.png", "refresh.jpg"))
    return ok_cap or ok_ref


def resoudre_template_recherche_youtube():
    return resoudre_template("barre_recherche_youtube", ("recherche.png", "barre_recherche_youtube.png"))


def resoudre_template_abonner():
    return resoudre_template("abonner", ("abonner", "abonner.png", "abonner.png.png", "abonner.jpg"))


def resoudre_template_annuler():
    return resoudre_template("annuler", ("annuler", "annuler.png", "annuler.png.png", "annuler.jpg"))


def resoudre_templates_continue_watch():
    ok_prog = resoudre_template("progress", ("progress", "progress.png", "progress.png.png"))
    ok_cont = resoudre_template("continue_watch", ("continue_watch", "continue_watch.png", "continue_watch.png.png"))
    return ok_prog or ok_cont


def copier_presse_papiers(texte):
    try:
        import pyperclip
        pyperclip.copy(texte)
        return True
    except Exception:
        pass
    if os.name == "nt":
        try:
            cmd = f'Set-Clipboard -Value "{texte}"'
            subprocess.run(
                ["powershell", "-NoProfile", "-Command", cmd],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return True
        except Exception:
            return False
    return False


def hitady_sary_multi_echelle(lalan_sary, seuil=0.78):
    if cv2 is None or np is None or not os.path.exists(lalan_sary):
        return None
    try:
        capture = pyautogui.screenshot()
        ecran = cv2.cvtColor(np.array(capture), cv2.COLOR_RGB2GRAY)
        tpl = cv2.imread(lalan_sary, cv2.IMREAD_GRAYSCALE)
        if tpl is None:
            return None

        h_t, w_t = tpl.shape
        meilleur_val = -1.0
        meilleur_pos = None

        for echelle in (0.90, 0.95, 1.0, 1.05, 1.10):
            w_r = int(w_t * echelle)
            h_r = int(h_t * echelle)
            if w_r < 10 or h_r < 10 or w_r > ecran.shape[1] or h_r > ecran.shape[0]:
                continue
            tpl_r = cv2.resize(tpl, (w_r, h_r), interpolation=cv2.INTER_AREA)
            res = cv2.matchTemplate(ecran, tpl_r, cv2.TM_CCOEFF_NORMED)
            _, max_val, _, max_loc = cv2.minMaxLoc(res)
            if max_val > meilleur_val:
                meilleur_val = max_val
                meilleur_pos = (max_loc[0] + w_r // 2, max_loc[1] + h_r // 2)

        if meilleur_pos is not None and meilleur_val >= seuil:
            log("OPENCV", f"Match '{os.path.basename(lalan_sary)}' score={meilleur_val:.2f} @ {meilleur_pos}")
            return meilleur_pos
    except Exception:
        return None
    return None


def hitady_boxes(cle, confiances=CONFIANCES, grayscale=False):
    lalan_sary = TEMPLATES.get(cle)
    if not lalan_sary or not os.path.exists(lalan_sary):
        return []
    for conf in confiances:
        try:
            boxes = list(pyautogui.locateAllOnScreen(lalan_sary, confidence=conf, grayscale=grayscale))
            if boxes:
                return boxes
        except pyautogui.ImageNotFoundException:
            pass
        except TypeError:
            try:
                boxes = list(pyautogui.locateAllOnScreen(lalan_sary, grayscale=grayscale))
                if boxes:
                    return boxes
            except Exception:
                return []
        except Exception:
            return []
    return []


def hitady_sary(cle, timeout=3.0, confiances=CONFIANCES, grayscale=False, premier_haut=False, seuil_opencv=0.78):
    lalan_sary = TEMPLATES.get(cle)
    if not lalan_sary or not os.path.exists(lalan_sary):
        return None

    fanombohana = time.monotonic()
    while (time.monotonic() - fanombohana) < timeout:
        for conf in confiances:
            try:
                if premier_haut:
                    boxes = list(pyautogui.locateAllOnScreen(lalan_sary, confidence=conf, grayscale=grayscale))
                    if boxes:
                        box = min(boxes, key=lambda b: b.top)
                        center = pyautogui.center(box)
                        return (int(center.x), int(center.y))
                else:
                    pos = pyautogui.locateCenterOnScreen(
                        lalan_sary,
                        confidence=conf,
                        grayscale=grayscale,
                    )
                    if pos is not None:
                        return pos
            except pyautogui.ImageNotFoundException:
                pass
            except TypeError:
                try:
                    pos = pyautogui.locateCenterOnScreen(lalan_sary, grayscale=grayscale)
                    if pos is not None:
                        return pos
                except Exception:
                    return None
            except Exception:
                return None
        time.sleep(0.15)

    return hitady_sary_multi_echelle(lalan_sary, seuil=seuil_opencv)


def tsindrio_sary(cle, timeout=3.0, pause_apres=0.3, confiances=CONFIANCES, grayscale=False, premier_haut=False, seuil_opencv=0.78):
    pos = hitady_sary(
        cle,
        timeout=timeout,
        confiances=confiances,
        grayscale=grayscale,
        premier_haut=premier_haut,
        seuil_opencv=seuil_opencv,
    )
    if pos is None:
        log("MISS", f"Tsy hita '{cle}' ({TEMPLATES.get(cle)})")
        return False
    pyautogui.click(pos)
    log("CLIC", f"'{cle}' @ ({pos[0]}, {pos[1]})")
    if pause_apres > 0:
        time.sleep(pause_apres)
    return True


def sokafana_chrome():
    log("CHROME", "Manokatra Chrome...")
    if os.path.exists(TEMPLATES["chrome_icone"]):
        if tsindrio_sary("chrome_icone", timeout=4.0, pause_apres=1.5, grayscale=True):
            return True
    for chemin in CHEMINS_CHROME_WINDOWS:
        if os.path.exists(chemin):
            subprocess.Popen([chemin, "--profile-picker"])
            time.sleep(2.5)
            return True
    log("ERREUR", "Tsy hita ny Chrome.")
    return False


def misafidy_profil_sarobidy():
    if not os.path.exists(TEMPLATES["profil_sarobidy"]):
        log("MISS", f"Tsy hita '{TEMPLATES['profil_sarobidy']}'")
        return False
    if not tsindrio_sary("profil_sarobidy", timeout=8.0, pause_apres=1.8, grayscale=True):
        return False
    if os.path.exists(TEMPLATES["verif_sarobidy"]):
        ok = hitady_sary("verif_sarobidy", timeout=6.0, grayscale=True) is not None
        log("PROFIL", f"verif_sarobidy = {ok}")
        return ok
    return True


def miditra_url(url, verif_cle=None, allow_premier_lien=False):
    log("NAV", f"Manokatra {url}...")
    if os.path.exists(TEMPLATES["barre_url"]):
        if not tsindrio_sary("barre_url", timeout=2.0, pause_apres=0.2, grayscale=True):
            pyautogui.hotkey("ctrl", "l")
    else:
        pyautogui.hotkey("ctrl", "l")

    time.sleep(0.25)
    pyautogui.hotkey("ctrl", "a")
    time.sleep(0.1)
    if copier_presse_papiers(url):
        pyautogui.hotkey("ctrl", "v")
    else:
        pyautogui.write(url, interval=0.015)
    time.sleep(0.5)

    if verif_cle and os.path.exists(TEMPLATES.get(verif_cle, "")):
        if hitady_sary(verif_cle, timeout=1.2, grayscale=True) is not None:
            log("NAV", f"Efa tafiditra ({verif_cle}).")
            return True

    pyautogui.press("escape")
    time.sleep(0.15)
    if allow_premier_lien and os.path.exists(TEMPLATES["premier_lien"]):
        if tsindrio_sary("premier_lien", timeout=2.5, pause_apres=2.0, grayscale=True):
            pass
        else:
            pyautogui.press("enter")
            time.sleep(2.5)
    else:
        pyautogui.press("enter")
        time.sleep(2.5)

    if verif_cle and os.path.exists(TEMPLATES.get(verif_cle, "")):
        ok = hitady_sary(verif_cle, timeout=5.0, grayscale=True) is not None
        log("NAV", f"Verif {verif_cle} = {ok}")
        return ok

    return True


def miditra_pr_social():
    return miditra_url(URL_PR_SOCIAL, verif_cle="verif_pr_social", allow_premier_lien=True)


def manindry_instagram():
    resoudre_template_instagram()
    log("INSTA", "Miandry sy manindry ny bouton 'instagram' (scan écran complet)...")
    while True:
        if tsindrio_sary("instagram", timeout=3.0, pause_apres=1.5, confiances=(0.94, 0.90, 0.86), grayscale=False):
            return True
        time.sleep(1.0)


def mijery_sy_manindry_commencer(date_fin, timeout=2.0):
    if not os.path.exists(TEMPLATES["commencer"]):
        log("MISS", f"Tsy hita '{TEMPLATES['commencer']}'")
        return False

    fanombohana = time.monotonic()
    while time.monotonic() < date_fin and (time.monotonic() - fanombohana) < timeout:
        if tsindrio_sary(
            "commencer",
            timeout=1.0,
            pause_apres=1.2,
            confiances=CONFIANCES_COMMENCER,
            grayscale=False,
        ):
            return True
        time.sleep(0.4)
    return False


def manao_follow_instagram():
    time.sleep(1.8)
    for cle in ("follow_court", "follow_large", "follow"):
        if os.path.exists(TEMPLATES.get(cle, "")):
            if tsindrio_sary(cle, timeout=3.5, pause_apres=2.0, confiances=CONFIANCES_FOLLOW, grayscale=False):
                return True
    log("MISS", "Tsy hita ny bouton 'follow_court' / 'follow_large' ao amin'ny Instagram.")
    return False


def manakatona_onglet_ctrl_w(hafatra="Ctrl+W nalefa."):
    pyautogui.hotkey("ctrl", "w")
    log("ONGLET", hafatra)
    time.sleep(1.2)


def manakatona_modal_instruction_watchearn():
    resoudre_template_annuler()
    if not os.path.exists(TEMPLATES["annuler"]):
        return False
    return tsindrio_sary(
        "annuler",
        timeout=5.0,
        pause_apres=0.8,
        confiances=CONFIANCES_ANNULER,
        grayscale=True,
    )


def manindry_verification():
    if not os.path.exists(TEMPLATES["verification"]):
        log("MISS", f"Tsy hita '{TEMPLATES['verification']}'")
        return False
    return tsindrio_sary(
        "verification",
        timeout=5.0,
        pause_apres=1.2,
        confiances=CONFIANCES_VERIF,
        grayscale=False,
    )


def manindry_tache_suivant_na_autre_tache():
    for cle in ("tache_suivant", "autre_tache"):
        if os.path.exists(TEMPLATES[cle]):
            if tsindrio_sary(cle, timeout=1.5, pause_apres=1.2, confiances=CONFIANCES_SKIP, grayscale=False):
                return True
    return False


def boucle_pr_social_30s():
    resoudre_templates_pr_social_capture_refresh()
    date_fin = time.monotonic() + DUREE_BOUCLE_SEC
    log("BOUCLE", f"Manomboka ny boucle Instagram ao amin'ny pr.social mandritra ny {DUREE_BOUCLE_SEC}s.")

    while time.monotonic() < date_fin:
        pos_fleche = hitady_sary(
            "vers_instagram",
            timeout=1.2,
            confiances=CONFIANCES_FLECHE,
            grayscale=False,
        )

        if pos_fleche is None:
            if not mijery_sy_manindry_commencer(date_fin, timeout=2.0):
                if (
                    os.path.exists(TEMPLATES["verification"])
                    and hitady_sary("verification", timeout=0.8, confiances=CONFIANCES_VERIF, grayscale=False) is not None
                ):
                    manindry_verification()
                else:
                    manindry_tache_suivant_na_autre_tache()
                time.sleep(0.6)
                continue

            pos_fleche = hitady_sary(
                "vers_instagram",
                timeout=2.5,
                confiances=CONFIANCES_FLECHE,
                grayscale=False,
            )

        if pos_fleche is not None:
            hita_capture = os.path.exists(TEMPLATES["capture"]) and (
                hitady_sary(
                    "capture",
                    timeout=1.0,
                    confiances=CONFIANCES_CAPTURE,
                    grayscale=False,
                    seuil_opencv=0.84,
                )
                is not None
            )
            if hita_capture:
                log("PR_SOCIAL", "Hita 'capture' -> tsy manindry 'vers_instagram', manindry 'refresh'...")
                if not tsindrio_sary(
                    "refresh",
                    timeout=2.5,
                    pause_apres=1.8,
                    confiances=CONFIANCES_REFRESH,
                    grayscale=True,
                    seuil_opencv=0.80,
                ):
                    manindry_tache_suivant_na_autre_tache()
                continue

            pyautogui.click(pos_fleche)
            log("CLIC", f"'vers_instagram' @ ({pos_fleche[0]}, {pos_fleche[1]})")
            manao_follow_instagram()
            manakatona_onglet_ctrl_w("Ctrl+W nalefa tao amin'ny Instagram -> miverina ao amin'ny pr.social.")
            manindry_verification()
        else:
            log("CAS_2", "Tsy hita 'vers_instagram' -> mitady 'tache_suivant' / 'autre_tache'...")
            manindry_tache_suivant_na_autre_tache()

    log("BOUCLE", f"Tapitra ny {DUREE_BOUCLE_SEC} segondra tao amin'ny pr.social.")


def miditra_watchearn_ary_manomboka():
    miditra_url(URL_WATCHEARN, verif_cle=None, allow_premier_lien=False)
    time.sleep(2.5)

    if os.path.exists(TEMPLATES["connecter_google"]):
        pos_google = hitady_sary(
            "connecter_google",
            timeout=4.0,
            confiances=CONFIANCES_GOOGLE,
            grayscale=False,
        )
        if pos_google is not None:
            pyautogui.click(pos_google)
            log("CLIC", f"'connecter_google' @ ({pos_google[0]}, {pos_google[1]})")
            time.sleep(2.5)
        else:
            log("WATCHEARN", "Tsy hita 'connecter_google' -> manohy mivantana any amin'ny 'start'.")
    else:
        log("WATCHEARN", "Tsy misy fichier 'connecter_google.png' -> manohy mivantana any amin'ny 'start'.")

    if mijery_sy_manindry_check_rehetra(max_essais=5):
        log("WATCHEARN", "Efa voatsindry ny 'check' sisa talohan'ny 'start'.")

    if not os.path.exists(TEMPLATES["start"]):
        log("MISS", f"Tsy hita '{TEMPLATES['start']}'")
        return False

    return tsindrio_sary(
        "start",
        timeout=8.0,
        pause_apres=1.5,
        confiances=CONFIANCES_START,
        grayscale=False,
    )


def mijery_sy_manindry_check_rehetra(max_essais=5):
    if not os.path.exists(TEMPLATES["check"]):
        return False

    nisy_voatsindry = False
    for _ in range(max_essais):
        pos_check = hitady_sary(
            "check",
            timeout=1.0,
            confiances=CONFIANCES_WATCH,
            grayscale=False,
            premier_haut=True,
            seuil_opencv=0.86,
        )
        if pos_check is None:
            break
        pyautogui.click(pos_check)
        log("CLIC", f"'check' @ ({pos_check[0]}, {pos_check[1]})")
        nisy_voatsindry = True
        time.sleep(1.5)

        if os.path.exists(TEMPLATES["verif_check"]):
            ok = hitady_sary("verif_check", timeout=2.5, confiances=CONFIANCES_WATCH, grayscale=False, seuil_opencv=0.86) is not None
            log("WATCHEARN", f"verif_check = {ok}")
            if not ok:
                break
    return nisy_voatsindry


def manao_choix_open_youtube():
    resoudre_template_recherche_youtube()
    resoudre_template_abonner()

    if os.path.exists(TEMPLATES["copy"]):
        tsindrio_sary("copy", timeout=3.0, pause_apres=0.5, confiances=CONFIANCES_WATCH, grayscale=False)

    if not tsindrio_sary("open_youtube", timeout=3.0, pause_apres=4.0, confiances=CONFIANCES_WATCH, grayscale=False):
        return False

    hita_barre = False
    if os.path.exists(TEMPLATES["barre_recherche_youtube"]):
        hita_barre = tsindrio_sary(
            "barre_recherche_youtube",
            timeout=8.0,
            pause_apres=0.4,
            confiances=(0.92, 0.86, 0.80, 0.74),
            grayscale=True,
        )

    if not hita_barre:
        log("YT", "Tsy hita 'recherche.png' -> manandrana '/' ho fallback...")
        time.sleep(1.0)
        pyautogui.press("/")
        time.sleep(0.4)

    pyautogui.hotkey("ctrl", "a")
    time.sleep(0.1)
    pyautogui.hotkey("ctrl", "v")
    time.sleep(0.4)
    pyautogui.press("enter")
    time.sleep(3.0)

    voatsindry = False
    if os.path.exists(TEMPLATES["abonner"]):
        voatsindry = tsindrio_sary(
            "abonner",
            timeout=8.0,
            pause_apres=2.0,
            confiances=CONFIANCES_ABONNER,
            grayscale=True,
            premier_haut=True,
        )

    if os.path.exists(TEMPLATES["fin_abonner"]):
        hita_fin = hitady_sary(
            "fin_abonner",
            timeout=4.0,
            confiances=CONFIANCES_ABONNER,
            grayscale=True,
        ) is not None
        log("YT", f"fin_abonner = {hita_fin} (voatsindry={voatsindry})")

    manakatona_onglet_ctrl_w("Ctrl+W nalefa tao amin'ny YouTube -> miverina ao amin'ny WatchEarn.")
    manakatona_modal_instruction_watchearn()
    mijery_sy_manindry_check_rehetra(max_essais=3)
    return True


def manao_choix_open_video():
    if not tsindrio_sary("open_video", timeout=3.0, pause_apres=2.5, confiances=CONFIANCES_WATCH, grayscale=False):
        return False

    if os.path.exists(TEMPLATES["play"]):
        tsindrio_sary("play", timeout=6.0, pause_apres=0.5, confiances=CONFIANCES_WATCH, grayscale=False)

    log("VIDEO", "Miandry 4s aorian'ny play...")
    time.sleep(4.0)
    manakatona_onglet_ctrl_w("Ctrl+W nalefa tao amin'ny video -> miverina ao amin'ny WatchEarn.")
    return True


def manao_choix_continue_watch():
    resoudre_templates_continue_watch()
    if not os.path.exists(TEMPLATES["continue_watch"]):
        return False

    prog_boxes = hitady_boxes("progress", confiances=CONFIANCES_CONTINUE, grayscale=True) if os.path.exists(TEMPLATES["progress"]) else []
    cont_boxes = hitady_boxes("continue_watch", confiances=CONFIANCES_CONTINUE, grayscale=True)

    cible_pos = None
    if prog_boxes and cont_boxes:
        prog_top = min(prog_boxes, key=lambda b: b.top)
        prog_center_y = prog_top.top + (prog_top.height / 2.0)
        cont_match = min(cont_boxes, key=lambda b: abs((b.top + b.height / 2.0) - prog_center_y))
        c = pyautogui.center(cont_match)
        cible_pos = (int(c.x), int(c.y))
    elif cont_boxes:
        cont_top = min(cont_boxes, key=lambda b: b.top)
        c = pyautogui.center(cont_top)
        cible_pos = (int(c.x), int(c.y))
    else:
        cible_pos = hitady_sary(
            "continue_watch",
            timeout=1.0,
            confiances=CONFIANCES_CONTINUE,
            grayscale=True,
            premier_haut=True,
            seuil_opencv=0.84,
        )

    if cible_pos is None:
        return False

    pyautogui.click(cible_pos)
    log("CLIC", f"'continue_watch' (in progress) @ ({cible_pos[0]}, {cible_pos[1]})")
    time.sleep(2.5)

    if os.path.exists(TEMPLATES["play"]):
        tsindrio_sary("play", timeout=6.0, pause_apres=0.5, confiances=CONFIANCES_WATCH, grayscale=False)

    log("VIDEO", "Miandry 4s aorian'ny play (continue_watch)...")
    time.sleep(4.0)
    manakatona_onglet_ctrl_w("Ctrl+W nalefa tao amin'ny video (continue_watch) -> miverina ao amin'ny WatchEarn.")
    return True


def boucle_watchearn():
    date_fin = time.monotonic() + DUREE_WATCHEARN_SEC
    log("WATCHEARN", "Manomboka ny boucle WatchEarn (scan écran complet + scroll).")

    scroll_count = 0
    max_scroll = 6
    continue_fail_count = 0

    while time.monotonic() < date_fin:
        if mijery_sy_manindry_check_rehetra(max_essais=5):
            scroll_count = 0
            continue_fail_count = 0
            continue

        hita_yt = os.path.exists(TEMPLATES["open_youtube"]) and (
            hitady_sary("open_youtube", timeout=1.0, confiances=CONFIANCES_WATCH, grayscale=False, seuil_opencv=0.86) is not None
        )
        hita_vid = os.path.exists(TEMPLATES["open_video"]) and (
            hitady_sary("open_video", timeout=1.0, confiances=CONFIANCES_WATCH, grayscale=False, seuil_opencv=0.86) is not None
        )
        resoudre_templates_continue_watch()
        hita_cont = (continue_fail_count < 2) and os.path.exists(TEMPLATES["continue_watch"]) and (
            hitady_sary("continue_watch", timeout=0.8, confiances=CONFIANCES_CONTINUE, grayscale=True, seuil_opencv=0.84) is not None
        )

        if hita_yt:
            log("WATCHEARN", "Choix: open_youtube")
            manao_choix_open_youtube()
            scroll_count = 0
            continue_fail_count = 0
        elif hita_vid:
            log("WATCHEARN", "Choix: open_video")
            manao_choix_open_video()
            scroll_count = 0
            continue_fail_count = 0
        elif hita_cont:
            log("WATCHEARN", "Choix: continue_watch (In progress)")
            if manao_choix_continue_watch():
                scroll_count = 0
                continue_fail_count = 0
            else:
                continue_fail_count += 1
        elif os.path.exists(TEMPLATES["start"]) and (
            hitady_sary("start", timeout=1.0, confiances=CONFIANCES_START, grayscale=False, seuil_opencv=0.86) is not None
        ):
            tsindrio_sary("start", timeout=1.5, pause_apres=1.5, confiances=CONFIANCES_START, grayscale=False, seuil_opencv=0.86)
            scroll_count = 0
            continue_fail_count = 0
        else:
            if scroll_count < max_scroll:
                pyautogui.scroll(-550)
                scroll_count += 1
                log("SCROLL", f"Midina ({scroll_count}/{max_scroll}) mitady start/task...")
                time.sleep(0.8)
            else:
                pyautogui.scroll(550 * max_scroll)
                scroll_count = 0
                continue_fail_count = 0
                log("SCROLL", "Miverina any ambony...")
                time.sleep(1.5)

    log("WATCHEARN", "Tapitra ny boucle WatchEarn.")


def main():
    if not sokafana_chrome():
        return
    if not misafidy_profil_sarobidy():
        return
    if not miditra_pr_social():
        log("STOP", "Tsy tafiditra tao amin'ny pr.social.")
        return
    manindry_instagram()
    boucle_pr_social_30s()
    if miditra_watchearn_ary_manomboka():
        boucle_watchearn()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        log("STOP", "Najanona tamin'ny KeyboardInterrupt.")
    except pyautogui.FailSafeException:
        log("STOP", "FailSafe nirehitra.")
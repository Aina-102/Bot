import os
import time
import webbrowser
import tkinter as tk
import pyautogui

# ==========================================
# CONFIGURATION
# ==========================================

URL_PR_SOCIAL = "https://pr.social/tasks"
URL_WATCHEARN = "https://watchearn.vip/watch/"

# Fotoana hijanonana ao amin'ny pr.social (5s ho an'ny fitsapana)
DUREE_MAX_PR_SOCIAL_SEC = 5

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOSSIER_IMAGES = os.path.join(BASE_DIR, "images")
DOSSIER_CAPTURES = os.path.join(BASE_DIR, "captures")

TEMPLATES = {
    # pr.social
    "profil": os.path.join(DOSSIER_IMAGES, "profil_sarobidy.png"),
    "instagram": os.path.join(DOSSIER_IMAGES, "instagram.png"),
    "commencer": os.path.join(DOSSIER_IMAGES, "commencer.png"),
    "vers_instagram": os.path.join(DOSSIER_IMAGES, "vers instagram.png"),
    "tache_suivant": os.path.join(DOSSIER_IMAGES, "tache suivant.png"),
    "follow": os.path.join(DOSSIER_IMAGES, "follow.png"),
    "retour_pr_social": os.path.join(DOSSIER_IMAGES, "retour vers pr social.png"),
    "verification": os.path.join(DOSSIER_IMAGES, "verification.png"),
    # watchearn & youtube
    "connecter_google": os.path.join(DOSSIER_IMAGES, "connecter_google.png"),
    "subscriptions_tab": os.path.join(DOSSIER_IMAGES, "subscriptions.png"),
    "views_tab": os.path.join(DOSSIER_IMAGES, "views.png"),
    "check": os.path.join(DOSSIER_IMAGES, "check.png"),
    "start": os.path.join(DOSSIER_IMAGES, "start.png"),
    "continue_watch": os.path.join(DOSSIER_IMAGES, "continue_watch.png"),
    "completed": os.path.join(DOSSIER_IMAGES, "completed.png"),
    "copy": os.path.join(DOSSIER_IMAGES, "copy.png"),
    "open_video": os.path.join(DOSSIER_IMAGES, "open-video.png"),
    "barre_recherche": os.path.join(DOSSIER_IMAGES, "barre_recherche_youtube.png"),
    "abonner": os.path.join(DOSSIER_IMAGES, "abonner.png"),
    "play": os.path.join(DOSSIER_IMAGES, "play.png"),
    "return_watch": os.path.join(DOSSIER_IMAGES, "return_watch.png"),
}

TIMEOUT_INSTAGRAM = 6.0
TIMEOUT_COMMENCER = 5.0
TIMEOUT_ACTION = 0.8
TIMEOUT_CONNECTER_GOOGLE = 3.0
TIMEOUT_CHECK = 3.0
TIMEOUT_START = 3.0
TIMEOUT_CONTINUE_WATCH = 3.0
TIMEOUT_COPY = 6.0
TIMEOUT_OPEN_VIDEO = 6.0
TIMEOUT_YOUTUBE = 8.0
TIMEOUT_ABONNER = 8.0
TIMEOUT_PLAY = 6.0
TIMEOUT_RETURN_WATCH = 8.0
PAUSE_APRES_PLAY = 2.0

PAS_SCROLL_KELY = -350
MAX_SCROLL_SUBS = 4
MAX_SCROLL_VIEWS = 14

INTERVALLE_SCAN = 0.03
CONFIANCES = (0.86, 0.80, 0.75)
CONFIANCES_START = (0.90, 0.85, 0.80, 0.76)
CONFIANCES_PLAY = (0.92, 0.88, 0.84, 0.80)

MAX_CYCLES_PR_SOCIAL = 100
MAX_SKIPS_CONSECUTIFS = 25
MAX_CYCLES_WATCHEARN = 500

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.04


# ==========================================
# FITAOVANA : LOGS, CLIPBOARD & CAPTURES
# ==========================================

def log(dingana, hafatra):
    ora = time.strftime("%H:%M:%S")
    if dingana == "COMPLETED":
        print(f"[{ora}] [\033[92m{dingana}\033[0m] \033[92m{hafatra}\033[0m")
    else:
        print(f"[{ora}] [{dingana}] {hafatra}")


def vakiana_clipboard():
    try:
        r = tk.Tk()
        r.withdraw()
        texte = r.clipboard_get()
        r.destroy()
        return (texte or "").strip()
    except Exception:
        return ""


def sauvegarder_ecran(antony, anarana_rakitra=None):
    os.makedirs(DOSSIER_CAPTURES, exist_ok=True)
    if anarana_rakitra is None:
        anarana_rakitra = f"{antony}_{time.strftime('%H%M%S')}.png"
    lalan_sary = os.path.join(DOSSIER_CAPTURES, anarana_rakitra)
    try:
        pyautogui.screenshot().save(lalan_sary)
        log("CAPTURE", f"Voatahiry -> {lalan_sary} ({antony})")
    except Exception as exc:
        log("CAPTURE", f"Tsy nahomby ny capture : {exc}")


def verifier_templates(cles_requises):
    tsy_hita = [cle for cle in cles_requises if not os.path.exists(TEMPLATES[cle])]
    if tsy_hita:
        log("INIT", f"Sary tsy hita ao amin'ny images/ : {', '.join(tsy_hita)}")
        return False
    return True


def resoudre_template_optionnel(cle, anarana_hafa):
    if os.path.exists(TEMPLATES[cle]):
        return True
    for anarana in anarana_hafa:
        secours = os.path.join(DOSSIER_IMAGES, anarana)
        if os.path.exists(secours):
            TEMPLATES[cle] = secours
            return True
    return False


def faritra_navigateur():
    """Manalavitra ny barre des tâches (Photoshop, sns.) ao ambany sy ny onglets ao ambony."""
    largeur, hauteur = pyautogui.size()
    top = int(hauteur * 0.11)
    bottom = int(hauteur * 0.93)
    return (0, top, largeur, max(100, bottom - top))


def faritra_ecran_video():
    largeur, hauteur = pyautogui.size()
    return (int(largeur * 0.10), int(hauteur * 0.14), int(largeur * 0.80), int(hauteur * 0.72))


def reinitialiser_zoom_navigateur():
    """Mamerina ny zoom navigateur ho 100% mba tsy ho tapaka ny Start Task."""
    pyautogui.hotkey("ctrl", "0")
    time.sleep(0.5)


# ==========================================
# FIKAROHANA & TSIKIRA
# ==========================================

def get_confidences_pour(cle, confidences=CONFIANCES):
    if confidences is not CONFIANCES:
        return confidences
    if cle == "start":
        return CONFIANCES_START
    return confidences


def est_dans_zone_securisee(pos, region):
    if pos is None or region is None:
        return pos is not None
    rx, ry, rw, rh = region
    x, y = pos
    return (rx <= x <= rx + rw) and (ry <= y <= ry + rh)


def hitady_sary(cle, timeout=TIMEOUT_ACTION, confidences=CONFIANCES, scroll_max=0, region=None):
    if not os.path.exists(TEMPLATES[cle]):
        return None
    lalan_sary = TEMPLATES[cle]
    confs = get_confidences_pour(cle, confidences)
    zone = region if region is not None else faritra_navigateur()
    fanombohana = time.time()
    scrolls = 0

    while time.time() - fanombohana < timeout:
        for conf in confs:
            try:
                pos = pyautogui.locateCenterOnScreen(lalan_sary, confidence=conf, grayscale=True, region=zone)
                if est_dans_zone_securisee(pos, zone):
                    return pos
            except pyautogui.ImageNotFoundException:
                pass
            except TypeError:
                try:
                    pos = pyautogui.locateCenterOnScreen(lalan_sary, grayscale=True, region=zone)
                    if est_dans_zone_securisee(pos, zone):
                        return pos
                except Exception:
                    return None
            except Exception:
                return None

        if scroll_max > 0 and scrolls < scroll_max and (time.time() - fanombohana) > (scrolls + 1) * (timeout / (scroll_max + 1)):
            pyautogui.scroll(-350 if scrolls % 2 == 0 else 350)
            scrolls += 1

        if INTERVALLE_SCAN > 0:
            time.sleep(INTERVALLE_SCAN)

    return None


def tsindrio(cle, timeout=TIMEOUT_ACTION, confidences=CONFIANCES, scroll_max=0, capturer=False, region=None):
    pos = hitady_sary(cle, timeout=timeout, confidences=confidences, scroll_max=scroll_max, region=region)
    if pos is None:
        log("MISS", f"Tsy hita ny '{cle}' ({timeout}s)")
        if capturer:
            sauvegarder_ecran(f"miss_{cle}")
        return False
    pyautogui.moveTo(pos[0], pos[1])
    pyautogui.click(pos)
    log("CLIC", f"'{cle}' @ {pos}")
    return True


def tsindrio_play_azo_antoka():
    if not resoudre_template_optionnel("play", ["play.jpg"]):
        log("MISS", "Tsy hita ny images/play.png")
        return False

    faritra = faritra_ecran_video()
    pos = hitady_sary("play", timeout=TIMEOUT_PLAY, confidences=CONFIANCES_PLAY, scroll_max=0, region=faritra)

    if pos is not None:
        time.sleep(0.25)
        pos2 = hitady_sary("play", timeout=0.6, confidences=CONFIANCES_PLAY, scroll_max=0, region=faritra)
        if pos2 is not None and abs(pos2[0] - pos[0]) <= 25 and abs(pos2[1] - pos[1]) <= 25:
            pyautogui.moveTo(pos2[0], pos2[1])
            pyautogui.click(pos2)
            log("CLIC", f"'play' (marina) @ {pos2}")
            return True
        log("WARN", "Niova ny toerana/sary play -> tsy tsindrina mba tsy hikasika zavatra hafa.")
        sauvegarder_ecran("play_tsy_marina")
        return False

    log("MISS", "Tsy hita azo antoka ny play.png -> manandrana 'k'")
    pyautogui.press("k")
    return True


def miverina_watchearn():
    if resoudre_template_optionnel("return_watch", ["return-watch.png", "return_watch.jpg"]):
        if tsindrio("return_watch", timeout=TIMEOUT_RETURN_WATCH, scroll_max=1, capturer=True):
            time.sleep(1.0)
            return True
    log("RETOUR", "Tsy hita return_watch.png -> miverina amin'ny Ctrl+Shift+Tab")
    pyautogui.hotkey("ctrl", "shift", "tab")
    time.sleep(0.8)
    return True


def mitady_midina_tsikelikely(cles_kendrena, max_scroll, pas_scroll=PAS_SCROLL_KELY):
    """Mitady eo amin'ny faritra navigateur (tsy mikasika taskbar), avy eo mi-scroll midina kely."""
    zone = faritra_navigateur()
    for cle in cles_kendrena:
        if cle == "continue_watch":
            resoudre_template_optionnel("continue_watch", ["continue-watch.png", "continue_watching.png"])
        elif cle == "check":
            resoudre_template_optionnel("check", ["check.jpg", "verifier.png"])
        elif cle == "start":
            resoudre_template_optionnel("start", ["start_task.png", "start-task.png", "start.jpg"])
        pos = hitady_sary(cle, timeout=0.35, region=zone)
        if pos is not None:
            return cle, pos

    for dingana in range(1, max_scroll + 1):
        pyautogui.scroll(pas_scroll)
        time.sleep(0.3)
        for cle in cles_kendrena:
            if cle == "continue_watch":
                resoudre_template_optionnel("continue_watch", ["continue-watch.png", "continue_watching.png"])
            elif cle == "check":
                resoudre_template_optionnel("check", ["check.jpg", "verifier.png"])
            elif cle == "start":
                resoudre_template_optionnel("start", ["start_task.png", "start-task.png", "start.jpg"])
            pos = hitady_sary(cle, timeout=0.35, region=zone)
            if pos is not None:
                log("SCROLL", f"Hita '{cle}' taorian'ny scroll #{dingana}")
                return cle, pos

    return None, None


# ==========================================
# WATCHEARN : SUBSCRIPTIONS & VIEWS
# ==========================================

def manao_check(pos_check=None):
    log("CHECK", "Manindry check.png...")
    if pos_check is not None:
        pyautogui.moveTo(pos_check[0], pos_check[1])
        pyautogui.click(pos_check)
        log("CLIC", f"'check' @ {pos_check}")
    elif not tsindrio("check", timeout=TIMEOUT_CHECK, scroll_max=2, capturer=True):
        return False
    time.sleep(1.5)
    if resoudre_template_optionnel("completed", ["completed.jpg"]) and hitady_sary("completed", timeout=0.8) is not None:
        log("COMPLETED", "Voamarina fa vita (Completed - maitso).")
    return True


def manao_continue_watching(pos_continue=None):
    log("CONTINUE", "Manindry continue_watch.png -> play.png -> 2s -> return_watch.png")
    if pos_continue is not None:
        pyautogui.moveTo(pos_continue[0], pos_continue[1])
        pyautogui.click(pos_continue)
        log("CLIC", f"'continue_watch' @ {pos_continue}")
    time.sleep(1.5)
    if tsindrio_play_azo_antoka():
        log("WAIT", f"Miandry {PAUSE_APRES_PLAY}s aorian'ny play...")
        time.sleep(PAUSE_APRES_PLAY)
    miverina_watchearn()
    if resoudre_template_optionnel("completed", ["completed.jpg"]) and hitady_sary("completed", timeout=0.8) is not None:
        log("COMPLETED", "Task vita aorian'ny continue watching.")
    return True


def manao_tache_subscription(pos_start=None):
    log("SUBS", "Manomboka task ao amin'ny SUBSCRIPTIONS...")
    if pos_start is not None:
        pyautogui.moveTo(pos_start[0], pos_start[1])
        pyautogui.click(pos_start)
        log("CLIC", f"'start' @ {pos_start}")
    elif not tsindrio("start", timeout=TIMEOUT_START, scroll_max=2):
        return False

    time.sleep(0.8)

    if not resoudre_template_optionnel("copy", ["copy.jpg", "copier.png"]):
        log("MISS", "Tsy hita ny images/copy.png")
        return False
    if not tsindrio("copy", timeout=TIMEOUT_COPY, scroll_max=1, capturer=True):
        return False
    time.sleep(0.4)
    if not vakiana_clipboard():
        time.sleep(0.4)

    if not resoudre_template_optionnel("open_video", ["open_video.png", "open_video.jpg", "open-video.jpg"]):
        log("MISS", "Tsy hita ny images/open-video.png")
        return False
    if not tsindrio("open_video", timeout=TIMEOUT_OPEN_VIDEO, scroll_max=2, capturer=True):
        return False

    time.sleep(2.5)
    if resoudre_template_optionnel("barre_recherche", ["barre_recherche.png", "search_youtube.png"]):
        if not tsindrio("barre_recherche", timeout=TIMEOUT_YOUTUBE, capturer=False):
            pyautogui.press("/")
    else:
        pyautogui.press("/")

    time.sleep(0.35)
    pyautogui.hotkey("ctrl", "a")
    pyautogui.hotkey("ctrl", "v")
    time.sleep(0.25)
    pyautogui.press("enter")

    time.sleep(2.2)
    if resoudre_template_optionnel("abonner", ["abonner.jpg", "subscribe.png"]):
        if not tsindrio("abonner", timeout=TIMEOUT_ABONNER, scroll_max=3, capturer=True):
            log("MISS", "Tsy hita ny abonner.png")
    else:
        log("MISS", "Tsy hita ny images/abonner.png")

    time.sleep(0.8)
    miverina_watchearn()
    log("COMPLETED", "Task SUBSCRIPTIONS vita.")
    return True


def manao_tache_view(pos_start=None):
    log("VIEWS", "Manomboka task ao amin'ny VIEWS...")
    if pos_start is not None:
        pyautogui.moveTo(pos_start[0], pos_start[1])
        pyautogui.click(pos_start)
        log("CLIC", f"'start' @ {pos_start}")
    elif not tsindrio("start", timeout=TIMEOUT_START, scroll_max=2):
        return False

    time.sleep(0.8)
    if not resoudre_template_optionnel("open_video", ["open_video.png", "open_video.jpg", "open-video.jpg"]):
        log("MISS", "Tsy hita ny images/open-video.png")
        return False
    if not tsindrio("open_video", timeout=TIMEOUT_OPEN_VIDEO, scroll_max=2, capturer=True):
        return False

    time.sleep(1.5)
    if tsindrio_play_azo_antoka():
        log("WAIT", f"Miandry {PAUSE_APRES_PLAY}s aorian'ny play...")
        time.sleep(PAUSE_APRES_PLAY)

    miverina_watchearn()
    log("COMPLETED", "Task VIEWS vita.")
    return True


def mandeha_watchearn(validees_pr=0):
    log("LIMITE", f"Tapitra ny fotoana tao amin'ny pr.social ({DUREE_MAX_PR_SOCIAL_SEC}s) -> {URL_WATCHEARN} (ok={validees_pr})")
    webbrowser.open(URL_WATCHEARN)
    time.sleep(2.5)
    reinitialiser_zoom_navigateur()

    if resoudre_template_optionnel("connecter_google", ["connecter-google.png"]):
        if tsindrio("connecter_google", timeout=TIMEOUT_CONNECTER_GOOGLE, scroll_max=1, capturer=False):
            log("LOGIN", "Nisafidy connecter_google -> miandry kely...")
            time.sleep(3.0)
        else:
            log("LOGIN", "Efa tafaconnect (tsy hita ny connecter_google).")

    if not os.path.exists(TEMPLATES["start"]):
        resoudre_template_optionnel("start", ["start_task.png", "start-task.png", "start.jpg"])
    if not os.path.exists(TEMPLATES["start"]):
        log("WARN", "Tsy hita ao amin'ny images/ ny start.png !")

    subs_vita = False
    if resoudre_template_optionnel("subscriptions_tab", ["subscriptions_tab.png", "subscription.png"]):
        if hitady_sary("subscriptions_tab", timeout=0.6) is not None:
            tsindrio("subscriptions_tab", timeout=0.8, scroll_max=0)
            time.sleep(0.5)
            karazana_s, pos_s = mitady_midina_tsikelikely(["check", "start"], max_scroll=MAX_SCROLL_SUBS)
            if karazana_s == "check":
                manao_check(pos_s)
            elif karazana_s == "start":
                manao_tache_subscription(pos_s)
            else:
                log("INFO", "Tsy misy SUBSCRIPTIONS -> mifindra mivantana amin'ny VIEWS.")
                subs_vita = True
        else:
            subs_vita = True
    else:
        subs_vita = True

    tsy_hita_count = 0

    for cycle in range(1, MAX_CYCLES_WATCHEARN + 1):
        log("WATCH", f"Fihodinana #{cycle}/{MAX_CYCLES_WATCHEARN} (VIEWS)")

        if not subs_vita:
            karazana_s, pos_s = mitady_midina_tsikelikely(["check", "start"], max_scroll=2)
            if karazana_s == "check":
                tsy_hita_count = 0
                manao_check(pos_s)
                continue
            if karazana_s == "start":
                tsy_hita_count = 0
                manao_tache_subscription(pos_s)
                continue
            subs_vita = True

        karazana_v, pos_v = mitady_midina_tsikelikely(["continue_watch", "check", "start"], max_scroll=MAX_SCROLL_VIEWS)
        if karazana_v == "continue_watch":
            tsy_hita_count = 0
            manao_continue_watching(pos_v)
            continue
        if karazana_v == "check":
            tsy_hita_count = 0
            manao_check(pos_v)
            continue
        if karazana_v == "start":
            tsy_hita_count = 0
            manao_tache_view(pos_v)
            continue

        tsy_hita_count += 1
        log("WAIT", f"Tsy hita start/continue_watch ao amin'ny VIEWS ({tsy_hita_count}) -> miakatra kely ary manandrana indray.")
        sauvegarder_ecran("miss_start_views")
        reinitialiser_zoom_navigateur()
        pyautogui.scroll(3000)
        time.sleep(1.2)
        if tsy_hita_count >= 4:
            log("STOP", "Tsy hita mihitsy ny start.png ao amin'ny VIEWS (hamarino ny images/start.png sy zoom navigateur).")
            return


# ==========================================
# PR.SOCIAL
# ==========================================

def revenir_pr_social_sans_follow():
    log("RETOUR", "Tsy hita ny follow -> miverina ao amin'ny pr.social")
    if tsindrio("retour_pr_social", timeout=max(TIMEOUT_ACTION, 2.5), capturer=False):
        return True
    pyautogui.hotkey("ctrl", "shift", "tab")
    time.sleep(0.5)
    if hitady_sary("commencer", timeout=1.0) is None and hitady_sary("tache_suivant", timeout=1.0) is None:
        pyautogui.hotkey("alt", "left")
        time.sleep(0.6)
    return True


def traiter_boucle_pr_social(date_fin_pr_social):
    validees = 0
    skips = 0

    for cycle in range(1, MAX_CYCLES_PR_SOCIAL + 1):
        if time.time() >= date_fin_pr_social:
            mandeha_watchearn(validees)
            return

        log("CYCLE", f"pr.social {cycle}/{MAX_CYCLES_PR_SOCIAL} | ok={validees}")

        timeout_c = TIMEOUT_COMMENCER if cycle == 1 else max(TIMEOUT_ACTION, 2.0)
        if not tsindrio("commencer", timeout=timeout_c, scroll_max=2, capturer=(cycle == 1)):
            if time.time() >= date_fin_pr_social:
                mandeha_watchearn(validees)
                return
            if not tsindrio("tache_suivant", timeout=TIMEOUT_ACTION, scroll_max=1):
                log("STOP", "Tsy hita na 'commencer' na 'tache_suivant'.")
                mandeha_watchearn(validees)
                return
            skips += 1
            if skips >= MAX_SKIPS_CONSECUTIFS:
                mandeha_watchearn(validees)
                return
            continue

        if time.time() >= date_fin_pr_social:
            mandeha_watchearn(validees)
            return

        if tsindrio("vers_instagram", timeout=max(TIMEOUT_ACTION, 2.5), scroll_max=1):
            skips = 0

            if not tsindrio("follow", timeout=max(TIMEOUT_ACTION, 3.0), capturer=True):
                revenir_pr_social_sans_follow()
                if time.time() >= date_fin_pr_social:
                    mandeha_watchearn(validees)
                    return
                tsindrio("tache_suivant", timeout=TIMEOUT_ACTION)
                skips += 1
                if skips >= MAX_SKIPS_CONSECUTIFS:
                    mandeha_watchearn(validees)
                    return
                continue

            if not (
                tsindrio("retour_pr_social", timeout=max(TIMEOUT_ACTION, 2.5), capturer=True)
                and tsindrio("verification", timeout=max(TIMEOUT_ACTION, 2.5), capturer=True)
            ):
                if time.time() >= date_fin_pr_social:
                    mandeha_watchearn(validees)
                    return
                tsindrio("tache_suivant", timeout=TIMEOUT_ACTION)
                continue

            validees += 1
            log("COMPLETED", f"#{cycle} vita (total={validees})")

            if time.time() >= date_fin_pr_social:
                mandeha_watchearn(validees)
                return

            if hitady_sary("commencer", timeout=max(TIMEOUT_ACTION, 2.0)) is None:
                tsindrio("tache_suivant", timeout=TIMEOUT_ACTION)
        else:
            if time.time() >= date_fin_pr_social:
                mandeha_watchearn(validees)
                return
            tsindrio("tache_suivant", timeout=TIMEOUT_ACTION, capturer=True)
            skips += 1
            if skips >= MAX_SKIPS_CONSECUTIFS:
                mandeha_watchearn(validees)
                return

    mandeha_watchearn(validees)


def main():
    cles_pr = [
        "instagram",
        "commencer",
        "vers_instagram",
        "tache_suivant",
        "follow",
        "retour_pr_social",
        "verification",
    ]
    if not verifier_templates(cles_pr):
        return

    if os.path.exists(TEMPLATES["profil"]):
        hitady_sary("profil", timeout=0.6)

    webbrowser.open(URL_PR_SOCIAL)
    date_fin_pr_social = time.time() + DUREE_MAX_PR_SOCIAL_SEC

    if not tsindrio("instagram", timeout=TIMEOUT_INSTAGRAM, scroll_max=2, capturer=True):
        log("STOP", "Tsy hita ny Instagram.")
        if time.time() >= date_fin_pr_social:
            mandeha_watchearn(0)
        return

    traiter_boucle_pr_social(date_fin_pr_social)


if __name__ == "__main__":
    try:
        main()
    except pyautogui.FailSafeException:
        log("STOP", "FailSafe nirehitra.")
    except Exception as exc:
        log("ERREUR", str(exc))
        sauvegarder_ecran("exception")
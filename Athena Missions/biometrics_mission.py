"""
PROJECT ATHENA - BIOMETRICS - FINGERPRINT CHALLENGE      (biometrics_mission.py)
Everything here is a FICTIONAL simulation.  Bright redesign: cream background, white cards, Poppins font.

Run:   pip install pygame      then      python biometrics_mission.py
Needs: athena_theme.py in the same folder.   ESC = leave the mission.   M = sound on/off.
(Both story-card missions now run in pygame, so one install is enough - no Tkinter.)
"""
from athena_theme import *

# ============================================================== CONTENT (edit me!)
# (name, is_enrolled). Results are FIXED - never random.
USERS = [("Rohan", True), ("Simran", True), ("Raj", False), ("Unknown Person", False)]
SCAN_TIME = 1.2                       # seconds the scanning animation takes
RESULTS_DELAY = 1.5                   # seconds the last result stays visible before the summary appears
INFO_TEXT = ("Rohan's and Simran's fingerprints are enrolled on the phone. "
             "Raj and the unknown person are not enrolled.")
QUESTION = ("Simran can unlock Rohan's phone because her fingerprint was enrolled. "
            "What should Rohan do if he no longer wants anyone else to access his phone?")
ANSWERS = [
    ("A", "Keep every enrolled fingerprint without checking"),
    ("B", "Review the enrolled fingerprints and remove anyone who should no longer have access"),
    ("C", "Share his phone password with everyone"),
    ("D", "Disable the phone's screen lock"),
]
CORRECT = "B"
WRONG_TEXT = {
    "A": "Keeping unnecessary enrolled fingerprints can allow unauthorized people to continue accessing the device.",
    "C": "Sharing passwords can give other people access to the device and weakens account security.",
    "D": "Removing the screen lock would make the phone less secure.",
}
CORRECT_TEXT = "Rohan should manage who is enrolled and remove fingerprints that should no longer have access."
EXPLANATION = ("Biometric authentication is only secure when the enrolled users are controlled. If someone should "
               "no longer have access, their biometric data should be removed from the device.")

DW, DH = 1000, 760
class MissionState:
    def __init__(self):
        self.reset()

    def reset(self):
        """Used at start AND by RESTART MINI-GAME: clears absolutely everything."""
        self.phase = "SCAN"
        self.results = [None] * len(USERS)      # None = not tested, True = granted, False = denied
        self.scanning = None                    # index being scanned right now
        self.scan_t0 = 0.0
        self.last = None                        # index of the most recent result
        self.last_t = 0.0
        self.log = []                           # (name, granted) in the order tested
        self.selected = None                    # chosen answer letter
        self.wrong = None                       # answer letter whose "INCORRECT" popup is open
        self.phase_t = 0.0                      # when the current phase began

    @property
    def tested(self):
        return sum(r is not None for r in self.results)

    @property
    def all_tested(self):
        return self.tested == len(USERS)

    def can_test(self, i):
        """A fingerprint can be tested only in SCAN phase, only once, and only if no scan is running."""
        return self.phase == "SCAN" and self.scanning is None and self.results[i] is None

    def start_scan(self, i, now):
        if self.can_test(i):
            self.scanning, self.scan_t0 = i, now
            return True
        return False

    def finish_scan(self, now):
        i = self.scanning
        self.results[i] = USERS[i][1]           # fixed result from USERS
        self.log.append((USERS[i][0], USERS[i][1]))
        self.scanning, self.last, self.last_t = None, i, now


class Game(TkLike):
    def __init__(self):
        super().__init__("PROJECT ATHENA - Biometrics: Fingerprint Challenge")
        self.state = MissionState()

    def update(self):
        st, now = self.state, self.now
        if st.scanning is not None and now - st.scan_t0 >= SCAN_TIME:
            st.finish_scan(now)
            self.snd.play("ok" if st.results[st.last] else "alert")
        if st.phase == "SCAN" and st.all_tested and st.scanning is None and now - st.last_t > RESULTS_DELAY:
            self.set_phase("RESULTS")

    def render(self):
        st = self.state
        sweep = (self.now * 55) % DH                               # slow scan line = cyber vibe
        self.line(0, sweep, DW, sweep, (206, 232, 238), 2)
        self.draw_header()
        self.button("hub", 24, 62, 134, 90, "<  HUB", GREY, self.to_hub, 11)
        phase = st.phase
        if phase in ("SCAN", "RESULTS"):
            self.draw_phone()
            self.draw_side_panels()
            if phase == "RESULTS":
                self.draw_results_modal()
        elif phase == "QUESTION":
            self.draw_question()
            if st.wrong:
                self.draw_wrong_modal()
        elif phase == "CORRECT":
            self.draw_correct()

    def set_phase(self, phase):
        self.state.phase, self.state.phase_t = phase, self.now

    def test_card(self, i):
        self.state.start_scan(i, self.now)                      # ignored if already tested / busy

    def do_continue(self):
        if self.state.phase == "RESULTS":
            self.set_phase("QUESTION")

    def pick_answer(self, letter):
        st = self.state
        if st.phase != "QUESTION" or st.wrong:
            return
        st.selected = letter
        if letter == CORRECT:
            self.set_phase("CORRECT")
            self.snd.play("win")
        else:
            st.wrong = letter
            self.snd.play("alert")

    def try_again(self):
        self.state.wrong, self.state.selected = None, None      # back to the question, tests are kept

    def restart(self):
        self.state.reset()
        self.state.phase_t = self.now

    def draw_header(self):
        self.label(500, 28, "A T H E N A", 26, CYAN, True)
        self.label(500, 56, "BIOMETRICS MODULE", 12, MUTED)
        self.label(24, 28, "LOCATION", 10, MUTED, anchor="w")
        self.label(24, 46, "CITY BUS \u2014 ROHAN'S PHONE", 12, TEXT, True, anchor="w")
        self.button("restart_top", 800, 16, 980, 52, "RESTART MINI-GAME", AMBER, self.restart, 11)

    def draw_phone(self):
        st, now = self.state, self.now
        pulse = 0.5 + 0.5 * math.sin(now * 3)
        self.glow(280, 80, 720, 745, 40, CYAN, 0.6 + 0.4 * pulse)                  # phone body
        self.rr(280, 80, 720, 745, 40, fill=(36, 44, 78), outline=mix(BG, CYAN, 0.7), width=3)
        self.rr(298, 112, 702, 725, 26, fill=PANEL2, outline=EDGE, width=1)    # screen
        self.rr(450, 90, 550, 104, 7, fill=(22, 26, 48))                              # notch
        self.label(318, 128, "09:41", 11, MUTED, True, anchor="w")
        self.rr(660, 122, 684, 134, 3, outline=MUTED, width=1)                     # battery
        self.rr(662, 124, 679, 132, 2, fill=GREEN)
        self.label(500, 164, "ROHAN'S PHONE", 19, CYAN, True)
        self.label(500, 192, "Fingerprint Authentication", 15, TEXT, True)
        n = st.tested
        self.rr(430, 210, 570, 238, 14, fill=mix(PANEL, GREEN if n == 4 else CYAN, 0.18),
                outline=GREEN if n == 4 else CYAN, width=1)
        self.label(500, 224, f"{n}/{len(USERS)} tested", 13, GREEN if n == 4 else CYAN, True)
        self.label(500, 262, "Tap each fingerprint to test whether it is enrolled.", 11, MUTED, width=360)
        for i in range(len(USERS)):
            self.draw_card(i)
        self.draw_console()
        self.rr(440, 712, 560, 716, 2, fill=EDGE)                             # home bar

    def card_rect(self, i):
        x = 310 + (i % 2) * 200
        y = 288 + (i // 2) * 124
        return x, y, x + 180, y + 114

    def draw_card(self, i):
        st, now = self.state, self.now
        x1, y1, x2, y2 = self.card_rect(i)
        name = USERS[i][0]
        res = st.results[i]
        scanning = st.scanning == i
        clickable = st.can_test(i) and st.phase == "SCAN"
        hov = clickable and self.hover == f"card{i}"
        if res is True:
            col, status, scol = GREEN, "Access Granted", GREEN
        elif res is False:
            col, status, scol = RED, "Access Denied", RED
        elif scanning:
            col, status, scol = CYAN, "Scanning...", CYAN
        else:
            col, status, scol = CYAN, "Not tested", MUTED
        k = 1.4 if hov else (0.9 + 0.5 * math.sin(now * 10) if scanning else (0.5 if res is not None else 0.25))
        self.glow(x1, y1, x2, y2, 14, col, k)
        self.rr(x1, y1, x2, y2, 14, fill=mix(PANEL, col, 0.2 if (hov or res is not None) else 0.06),
                outline=col if (hov or scanning or res is not None) else mix(BG, col, 0.45), width=2)
        cx, cy = (x1 + x2) / 2, y1 + 40
        self.fingerprint(cx, cy, 28, col if (res is not None or scanning or hov) else mix(BG, col, 0.6), 2)
        if scanning:                                                               # moving scan beam over the print
            f = ((now - st.scan_t0) * 2.2) % 2
            f = f if f <= 1 else 2 - f
            by = cy - 32 + 64 * f
            self.line(cx - 36, by, cx + 36, by, CYAN, 3)
            self.line(cx - 36, by, cx + 36, by, (140, 224, 236), 1)
        self.person_icon(x1 + 22, y1 + 83, 7, MUTED)
        self.label(x1 + 36, y1 + 82, name, 13, TEXT, True, anchor="w")
        self.label((x1 + x2) / 2, y1 + 102, status, 11, scol, True)
        if clickable:
            self.hits.append((f"card{i}", self.X(x1), self.Y(y1), self.X(x2), self.Y(y2), lambda i=i: self.test_card(i)))

    def draw_console(self):
        """Bottom of the phone screen: scanning text / bar, or the latest result."""
        st, now = self.state, self.now
        x1, y1, x2, y2 = 310, 540, 690, 700
        self.rr(x1, y1, x2, y2, 14, fill=(241, 247, 251), outline=EDGE, width=1)
        if st.scanning is not None:
            p = min(1.0, (now - st.scan_t0) / SCAN_TIME)
            self.label(x1 + 18, y1 + 22, f"Subject: {USERS[st.scanning][0]}", 11, MUTED, anchor="w", mono=True)
            self.label(x1 + 18, y1 + 50, "Scanning fingerprint..." + "." * (int(now * 4) % 3), 14, CYAN, True, anchor="w", mono=True)
            blocks = 16
            for b in range(blocks):                                                # block progress bar
                on = b < int(p * blocks + 0.001)
                self.rr(x1 + 18 + b * 22, y1 + 72, x1 + 18 + b * 22 + 18, y1 + 92, 3, fill=CYAN if on else (221, 231, 240))
            self.label(x2 - 18, y1 + 22, f"{int(p * 100)}%", 11, CYAN, True, anchor="e", mono=True)
            self.label(x1 + 18, y1 + 122, "Verifying biometric...", 14, CYAN if p > 0.55 else (150, 172, 190), True, anchor="w", mono=True)
        elif st.last is not None:
            ok = st.results[st.last]
            col = GREEN if ok else RED
            k = ease((now - st.last_t) / 0.35)
            self.glow(x1, y1, x2, y2, 14, col, 0.8 * k)
            self.rr(x1, y1, x2, y2, 14, fill=(241, 247, 251), outline=col, width=2)
            self.label(500, y1 + 40, "ACCESS GRANTED" if ok else "ACCESS DENIED", 26, mix((241, 247, 251), col, 0.4 + 0.6 * k), True)
            self.label(500, y1 + 82, USERS[st.last][0], 15, TEXT, True)
            self.label(500, y1 + 112, "Fingerprint matches an enrolled user." if ok else
                       "No matching enrolled fingerprint.", 11, MUTED, width=340)
            if st.tested < len(USERS):
                self.label(500, y1 + 142, "Select the next fingerprint.", 11, CYAN)
        else:
            self.label(500, y1 + 60, "Awaiting fingerprint test...", 14, MUTED, True, mono=True)
            self.label(500, y1 + 96, "Select a fingerprint above.", 12, MUTED, mono=True)

    def draw_side_panels(self):
        st = self.state
        # left: authentication log
        self.rr(20, 100, 262, 420, 16, fill=PANEL2, outline=EDGE, width=1)
        self.label(40, 124, "AUTH LOG", 13, CYAN, True, anchor="w")
        self.line(36, 140, 246, 140, EDGE)
        if not st.log:
            self.label(40, 170, "No tests yet.", 12, MUTED, anchor="w")
        for i, (name, ok) in enumerate(st.log):
            y = 166 + i * 46
            self.rr(32, y - 16, 250, y + 24, 8, fill=mix(PANEL2, GREEN if ok else RED, 0.12), outline=GREEN if ok else RED, width=1)
            self.label(44, y, f"{i + 1}. {name}", 12, TEXT, True, anchor="w")
            self.label(44, y + 15, "ACCESS GRANTED" if ok else "ACCESS DENIED", 10, GREEN if ok else RED, True, anchor="w")
        # right: system status
        self.rr(738, 100, 980, 420, 16, fill=PANEL2, outline=EDGE, width=1)
        self.label(758, 124, "SYSTEM STATUS", 13, CYAN, True, anchor="w")
        self.line(754, 140, 964, 140, EDGE)
        granted = sum(1 for r in st.results if r is True)
        denied = sum(1 for r in st.results if r is False)
        rows = [("Biometric sensor", "ACTIVE", GREEN), ("Mode", "AUTH TEST", CYAN), ("Tested", f"{st.tested}/{len(USERS)}", TEXT),
                ("Granted", str(granted), GREEN), ("Denied", str(denied), RED),
                ("Scanner", "BUSY" if st.scanning is not None else "READY", AMBER if st.scanning is not None else GREEN)]
        for i, (k, v, col) in enumerate(rows):
            y = 168 + i * 38
            self.label(758, y, k, 12, MUTED, anchor="w")
            self.label(960, y, v, 12, col, True, anchor="e")
        self.rr(738, 440, 980, 520, 16, fill=PANEL2, outline=EDGE, width=1)
        self.label(858, 462, "MISSION", 11, MUTED)
        self.label(858, 488, "Test all four fingerprints", 12, TEXT, True, width=220)

    def draw_results_modal(self):
        self.dim()
        k = ease((self.now - self.state.phase_t) / 0.4)
        y0 = 170 + 20 * (1 - k)
        self.glow(180, y0, 820, y0 + 470, 20, GREEN, 0.8)
        self.rr(180, y0, 820, y0 + 470, 20, fill=PANEL, outline=GREEN, width=2)
        self.label(500, y0 + 44, "Authentication tests complete!", 26, GREEN, True)
        for i, (name, enrolled) in enumerate(USERS):
            y = y0 + 90 + i * 42
            col = GREEN if enrolled else RED
            self.rr(220, y, 780, y + 34, 10, fill=mix(PANEL, col, 0.12), outline=col, width=1)
            self.label(240, y + 17, name, 14, TEXT, True, anchor="w")
            self.label(760, y + 17, ("ENROLLED" if enrolled else "NOT ENROLLED"), 13, col, True, anchor="e")
        self.label(500, y0 + 300, INFO_TEXT, 15, TEXT, width=540)
        self.button("continue", 350, y0 + 380, 650, y0 + 430, "CONTINUE", CYAN, self.do_continue, 17)

    def draw_question(self):
        st = self.state
        self.glow(120, 90, 880, 725, 20, CYAN, 0.6)
        self.rr(120, 90, 880, 725, 20, fill=PANEL2, outline=CYAN, width=2)
        self.label(500, 135, "WHAT SHOULD ROHAN DO?", 30, CYAN, True)
        self.label(500, 205, QUESTION, 15, TEXT, width=680)
        for i, (letter, txt) in enumerate(ANSWERS):
            y = 270 + i * 106
            key = "ans" + letter
            hov = self.hover == key and not st.wrong
            col = (CYAN, BLUE, AMBER, VIOLET)[i]                                # distinct but hint-free colours
            self.glow(160, y, 840, y + 88, 14, col, 1.5 if hov else 0.5)
            self.rr(160, y, 840, y + 88, 14, fill=mix(PANEL, col, 0.22 if hov else 0.07), outline=col, width=2)
            self.oval(206, y + 44, 24, outline=col, width=3)
            self.label(206, y + 44, letter, 24, col, True)
            self.label(255, y + 44, txt, 16, TEXT, True, anchor="w", width=560, justify="left")
            self.hits.append((key, self.X(160), self.Y(y), self.X(840), self.Y(y + 88), lambda l=letter: self.pick_answer(l)))

    def draw_wrong_modal(self):
        self.dim()
        st = self.state
        self.glow(200, 240, 800, 560, 20, RED, 0.9)
        self.rr(200, 240, 800, 560, 20, fill=PANEL, outline=RED, width=2)
        self.label(500, 295, "INCORRECT", 32, RED, True)
        self.label(500, 345, f"Your answer: {st.wrong}", 13, MUTED)
        self.label(500, 420, WRONG_TEXT[st.wrong], 17, TEXT, width=520)
        self.button("tryagain", 350, 485, 650, 535, "TRY AGAIN", RED, self.try_again, 17)

    def draw_correct(self):
        t = self.now - self.state.phase_t
        self.glow(120, 90, 880, 725, 20, GREEN, 0.7 + 0.3 * math.sin(self.now * 3))
        self.rr(120, 90, 880, 725, 20, fill=PANEL2, outline=GREEN, width=2)
        self.label(500, 135, "CORRECT!", 38, mix(PANEL2, GREEN, ease(t / 0.4)), True)
        self.label(500, 190, CORRECT_TEXT, 16, mix(PANEL2, TEXT, ease((t - 0.3) / 0.5)), True, width=700)
        k = ease((t - 0.8) / 0.6)
        self.rr(170, 235, 830, 325, 14, fill=mix(PANEL2, PANEL, k), outline=mix(PANEL2, EDGE, k), width=1)
        self.label(500, 280, EXPLANATION, 14, mix(PANEL2, MUTED, k), width=620)
        k2 = ease((t - 1.6) / 0.7)                                                   # trophy + achievement fade in
        self.trophy(500, 420, 46, mix(PANEL2, AMBER, k2))
        self.label(500, 508, "MISSION COMPLETE", 34, mix(PANEL2, AMBER, k2), True)
        self.rr(260, 545, 740, 605, 14, fill=mix(PANEL2, (255, 244, 214), k2), outline=mix(PANEL2, AMBER, k2), width=2)
        self.label(500, 565, "Achievement Unlocked:", 12, mix(PANEL2, TEXT, k2))
        self.label(500, 590, "Biometric Guardian", 20, mix(PANEL2, AMBER, k2), True)
        if k2 > 0.9:
            self.button("restart_end", 350, 640, 650, 690, "RESTART MINI-GAME", CYAN, self.restart, 16)

if __name__ == "__main__":
    try:
        Game().run()
    except BackToHub:            # ESC / EXIT MISSION when this file is run on its own
        pygame.quit()
    except pygame.error as exc:
        print("Pygame error:", exc)
        sys.exit(1)

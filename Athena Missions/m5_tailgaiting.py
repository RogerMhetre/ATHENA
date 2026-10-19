"""
PROJECT ATHENA - Level 6: TAILGATING - MISSION: ACCESS GUARDIAN      (tailgating_mission.py)
Everything here is a FICTIONAL simulation.  Bright redesign: cream background, white cards, Poppins font.

Run:   pip install pygame      then      python tailgating_mission.py
Needs: athena_theme.py in the same folder.   ESC = leave the mission.

Flow:  LAB ENTRANCE -> START INVESTIGATION -> select 4 warning signs -> CHECK ANSWERS -> CONTINUE
       -> FINAL ACTION (A/B/C/D) -> SUBMIT ANSWER -> (wrong: TRY AGAIN) / (correct: MISSION COMPLETED)
"""
from athena_theme import *

# ============================================================== CONTENT (edit me!)
LOCATION = "ADVANCED COMPUTING & CYBER SECURITY LAB  |  3RD FLOOR"
ACCESS_INFO = [                      # (label, value, colour)
    ("Visitor status", "UNVERIFIED", RED),
    ("Access authorization", "NOT CONFIRMED", RED),
    ("Visitor claim", "College IT Department", AMBER),
    ("Staff ID", "NOT PRESENTED", RED),
]
OBJECTIVE = ("Inspect the visitor's access status and identify the warning signs before deciding "
             "whether to grant entry.")
GOAL = "Prevent unauthorized entry by identifying tailgating attempts and following proper access-control procedures."

CLUES = [
    dict(icon="key", name="Staff ID", title="The visitor says he forgot his staff ID.",
         why="The visitor cannot present the expected staff identification. His identity and authorization "
             "need to be independently verified."),
    dict(icon="person", name="IT Department Claim", title="He claims he works for the college IT department.",
         why="Anyone can claim to belong to a department. A job title or verbal claim alone does not prove "
             "authorization."),
    dict(icon="warn", name="Urgency and Pressure", title="He insists that the students hold the door because he is late.",
         why="Creating urgency and pressuring others to bypass security procedures is a common "
             "social-engineering tactic."),
    dict(icon="lock", name="Security Verification", title="The visitor has not yet been verified by security.",
         why="The visitor's identity and access authorization remain unconfirmed. Security must verify the "
             "visitor before entry."),
]
CLUES_OK_TITLE = "CORRECT! WARNING SIGNS IDENTIFIED."
CLUES_OK_TEXT = ("The visitor's identity and access are unverified, and he is pressuring students to bypass the "
                 "normal procedure. His claim alone does not prove he is authorized.")

QUESTION = ("The unfamiliar visitor is still waiting at the restricted lab entrance and insists that he is from IT. "
            "What should Raj and his friends do?")
ANSWERS = [
    ("A", "Allow him inside because he claims to work for IT."),
    ("B", "Hold the door open because he says he is late."),
    ("C", "Refuse entry and ask security to verify his identity and authorization."),
    ("D", "Let him enter but ask him to show his ID later."),
]
CORRECT = "C"
WRONG_TEXT = {
    "A": "An individual claiming to work for IT is not automatically authorized to enter a restricted laboratory. "
         "Verify their identity and access rights first.",
    "B": "Urgency and pressure should never override security procedures. Holding the door open for an "
         "unverified visitor could enable tailgating.",
    "D": "Allowing entry before checking identification creates an opportunity for unauthorized access. "
         "Verification must happen before entry.",
}
CORRECT_TEXT = ("Raj should refuse entry and ask security to verify the visitor's identity and authorization "
                "before granting access.")
EDU_TEXT = ("Tailgating occurs when an unauthorized person gains access to a restricted area by following or "
            "persuading an authorized person to let them in. Always follow access-control procedures and verify "
            "visitors before granting entry.")
MISSION_LINE = "Mission: Tailgating \u2014 Access Guardian"
ACHIEVEMENT = "Access Guardian"
LEARNING_POINTS = [
    "Never allow entry based only on someone's verbal claim.",
    "Do not bypass access-control procedures because of urgency.",
    "Verify identity and authorization through security.",
    "Prevent unauthorized visitors from entering restricted areas.",
]
LEARNING_OUTCOME = ("Recognize tailgating attempts, identify social-engineering warning signs, and follow proper "
                    "physical access-control procedures.")
STEPS = ["BRIEFING", "WARNING SIGNS", "ACCESS DECISION"]

DW, DH = 1000, 760


# ============================================================== game state (reset() clears everything)
class MissionState:
    def __init__(self):
        self.reset()

    def reset(self):
        self.phase = "INTRO"          # INTRO, CLUES, CLUES_OK, FINAL, CORRECT, END
        self.selected = set()         # indexes of selected clue cards (a set: no duplicate counting)
        self.missing = None           # list of clue names still missing after CHECK ANSWERS
        self.answer = None            # selected answer letter on the final screen
        self.wrong = None             # letter whose INCORRECT popup is open
        self.phase_t = 0.0

    @property
    def step(self):                   # which progress step is active (3 = all done)
        return {"INTRO": 0, "CLUES": 1, "CLUES_OK": 1, "FINAL": 2, "CORRECT": 3, "END": 3}[self.phase]


class Game(TkLike):
    def __init__(self):
        super().__init__("PROJECT ATHENA - Level 6: Tailgating - Access Guardian")
        self.state = MissionState()

    # ---------------------------------------------------------------- actions
    def set_phase(self, phase):
        self.state.phase, self.state.phase_t = phase, self.now

    def start(self):
        if self.state.phase == "INTRO":
            self.set_phase("CLUES")

    def toggle(self, i):
        st = self.state
        if st.phase != "CLUES":
            return
        st.selected ^= {i}            # select / deselect
        st.missing = None             # old feedback is stale once the selection changes

    def check_answers(self):
        st = self.state
        if st.phase != "CLUES":
            return
        missing = [c["name"] for i, c in enumerate(CLUES) if i not in st.selected]
        if missing:
            st.missing = missing
            self.snd.play("alert")
        else:
            st.missing = None
            self.set_phase("CLUES_OK")
            self.snd.play("ok")

    def go_final(self):
        if self.state.phase == "CLUES_OK":
            self.set_phase("FINAL")

    def pick(self, letter):
        if self.state.phase == "FINAL" and not self.state.wrong:
            self.state.answer = letter

    def submit(self):
        st = self.state
        if st.phase != "FINAL" or st.wrong or not st.answer:
            return
        if st.answer == CORRECT:
            self.set_phase("CORRECT")
            self.snd.play("win")
        else:
            st.wrong = st.answer
            self.snd.play("alert")

    def try_again(self):              # back to the question - the clue stage is NOT repeated
        self.state.wrong, self.state.answer = None, None

    def complete_mission(self):
        if self.state.phase == "CORRECT":
            self.set_phase("END")
        elif self.state.phase == "END":
            self.to_hub()

    def restart(self):
        self.state.reset()
        self.state.phase_t = self.now

    # ---------------------------------------------------------------- main render
    def render(self):
        st = self.state
        sweep = (self.now * 55) % DH
        self.line(0, sweep, DW, sweep, (206, 232, 238), 2)
        self.draw_header()
        self.button("hub", 24, 14, 150, 44, "<  HUB", GREY, self.to_hub, 11)
        {"INTRO": self.draw_intro, "CLUES": self.draw_clues, "CLUES_OK": self.draw_clues_ok,
         "FINAL": self.draw_final, "CORRECT": self.draw_correct, "END": self.draw_end}[st.phase]()
        if st.phase == "FINAL" and st.wrong:
            self.draw_wrong_modal()

    def draw_header(self):
        self.label(500, 22, "A T H E N A", 24, CYAN, True)
        self.label(500, 46, "LEVEL 6  |  TAILGATING   \u2022   MISSION: ACCESS GUARDIAN", 12, MUTED, True)
        self.button("restart_top", 790, 14, 980, 50, "RESTART MISSION", AMBER, self.restart, 11)
        # mission progress indicator
        cur = self.state.step
        xs = (330, 500, 670)
        self.line(xs[0], 78, xs[2], 78, SOFT, 2)
        for i, (x, name) in enumerate(zip(xs, STEPS)):
            col = GREEN if i < cur else (CYAN if i == cur else SOFT)
            self.oval(x, 78, 10, fill=col if i <= cur else PANEL, outline=col, width=2)
            if i < cur:
                self.line(x - 4, 78, x - 1, 82, (255, 255, 255), 2)
                self.line(x - 1, 82, x + 5, 74, (255, 255, 255), 2)
            else:
                self.label(x, 78, str(i + 1), 10, (255, 255, 255) if i == cur else MUTED, True)
            self.label(x + 18, 78, name, 10, INK if i <= cur else MUTED, i == cur, anchor="w")

    # ---------------------------------------------------------------- person helper + lab scene
    def person(self, cx, by, sc, shirt, name=None, skin=(226, 176, 146), hair=(52, 36, 32), legs=(70, 78, 112),
               long_hair=False, outline=None, bag=False, bubble=None):
        """A friendly flat-style figure standing with its feet at y=by."""
        if long_hair:
            self.rr(cx - 17 * sc, by - 108 * sc, cx + 17 * sc, by - 62 * sc, 10 * sc, fill=hair)
        self.rr(cx - 13 * sc, by - 38 * sc, cx - 2 * sc, by, 3 * sc, fill=legs)           # legs
        self.rr(cx + 2 * sc, by - 38 * sc, cx + 13 * sc, by, 3 * sc, fill=legs)
        self.rr(cx - 16 * sc, by - 82 * sc, cx + 16 * sc, by - 34 * sc, 9 * sc, fill=shirt, outline=outline or "", width=1)
        self.line(cx - 15 * sc, by - 76 * sc, cx - 21 * sc, by - 46 * sc, shirt, 6 * sc)   # arms
        self.line(cx + 15 * sc, by - 76 * sc, cx + 21 * sc, by - 46 * sc, shirt, 6 * sc)
        self.oval(cx - 21 * sc, by - 44 * sc, 3.5 * sc, fill=skin)
        self.oval(cx + 21 * sc, by - 44 * sc, 3.5 * sc, fill=skin)
        self.oval(cx, by - 97 * sc, 15 * sc, fill=hair)                                    # head: hair then face
        self.oval(cx, by - 94 * sc, 13 * sc, fill=skin)
        self.oval(cx - 5 * sc, by - 94 * sc, 1.6 * sc, fill=INK)
        self.oval(cx + 5 * sc, by - 94 * sc, 1.6 * sc, fill=INK)
        if bag:                                                                            # laptop bag with strap
            self.line(cx - 14 * sc, by - 80 * sc, cx + 20 * sc, by - 40 * sc, (120, 78, 48), 3 * sc)
            self.rr(cx + 12 * sc, by - 50 * sc, cx + 42 * sc, by - 22 * sc, 5 * sc, fill=(150, 98, 62), outline=(110, 70, 44), width=2)
            self.rr(cx + 18 * sc, by - 46 * sc, cx + 36 * sc, by - 42 * sc, 2, fill=(110, 70, 44))
        if bubble:
            self.rr(cx - 36 * sc, by - 150 * sc, cx + 36 * sc, by - 124 * sc, 8 * sc, fill=PANEL, outline=RED, width=2)
            self.label(cx, by - 137 * sc, bubble, max(8, 10 * sc), RED, True)
        if name:
            self.label(cx, by + 13 * sc, name, max(9, 11 * sc), INK, True)

    def draw_scene(self, x, y, w, h, loc=True):
        """Restricted laboratory entrance: lab interior (left), door + ID scanner (middle), corridor (right)."""
        u = lambda f: x + f * w
        v = lambda f: y + f * h
        sc = h / 250.0
        fs = max(9, h / 21)
        pulse = 0.5 + 0.5 * math.sin(self.now * 4)
        self.glow(x, y, x + w, y + h, 16, CYAN, 0.5)
        self.rr(x, y, x + w, y + h, 16, fill=(255, 248, 236), outline=mix(CYAN, PANEL, .45), width=2)
        # lab interior (behind glass wall)
        self.rr(u(.012), v(.03), u(.43), v(.97), 12, fill=(226, 241, 246))
        self.rr(u(.012), v(.78), u(.43), v(.97), 12, fill=(206, 224, 232))
        for wx in (.05, .22):                                                    # lab windows
            self.rr(u(wx), v(.14), u(wx + .13), v(.40), 5, fill=(196, 226, 246), outline=(120, 150, 190), width=2)
        for dx in (.06, .26):                                                    # desks with monitors
            self.rr(u(dx), v(.62), u(dx + .14), v(.67), 3, fill=(176, 118, 72))
            self.rr(u(dx + .02), v(.64), u(dx + .03), v(.78), 2, fill=(150, 98, 60))
            self.rr(u(dx + .105), v(.64), u(dx + .115), v(.78), 2, fill=(150, 98, 60))
            self.rr(u(dx + .03), v(.46), u(dx + .11), v(.61), 4, fill=(40, 48, 84), outline=(150, 160, 190), width=2)
            self.rr(u(dx + .04), v(.49), u(dx + .10), v(.58), 2, fill=mix((40, 48, 84), CYAN, .6 + .2 * pulse))
        self.person(u(.185), v(.93), sc * 1.05, (196, 60, 112), "Simran", hair=(86, 50, 40), long_hair=True)
        # wall + door
        self.rr(u(.43), v(.03), u(.47), v(.97), 3, fill=(196, 172, 150))
        self.rr(u(.47), v(.10), u(.62), v(.88), 8, fill=(212, 160, 108), outline=(150, 98, 60), width=3)
        self.rr(u(.49), v(.14), u(.60), v(.40), 6, fill=(214, 236, 246), outline=(120, 150, 190), width=2)   # door glass
        self.rr(u(.485), v(.46), u(.605), v(.64), 6, fill=PANEL, outline=RED, width=2)                       # restricted sign
        self.label(u(.545), v(.52), "RESTRICTED", fs, RED, True)
        self.label(u(.545), v(.58), "ACCESS ONLY", fs * .9, INK, True)
        self.oval(u(.605), v(.70), 3.5 * sc, fill=(120, 78, 48))                                              # handle
        # ID card scanner beside the door
        self.rr(u(.635), v(.30), u(.69), v(.60), 8, fill=(62, 72, 108), outline=(36, 44, 78), width=2)
        self.rr(u(.642), v(.34), u(.683), v(.43), 4, fill=(190, 226, 238))
        self.oval(u(.6625), v(.50), 5 * sc, fill=mix((120, 40, 56), RED, .5 + .5 * pulse))                    # red light = locked
        self.label(u(.6625), v(.675), "ID SCAN", fs * .85, MUTED, True)
        # corridor floor + people outside
        self.rr(u(.47), v(.88), u(.99), v(.97), 6, fill=(232, 212, 184))
        self.person(u(.755), v(.93), sc * 1.05, (96, 104, 128), "Visitor", bag=True, bubble="?  IT?")
        self.person(u(.865), v(.93), sc * 1.05, (250, 250, 250), "Raj", hair=(40, 28, 26), outline=SOFT)
        self.person(u(.94), v(.93), sc * 1.0, GREEN, "Student", hair=(30, 24, 24))
        # security warning panel
        self.rr(u(.66), v(.04), u(.985), v(.17), 8, fill=(255, 232, 236), outline=RED, width=2)
        self.label(u(.8225), v(.105), "SECURITY WARNING: UNVERIFIED VISITOR", fs, RED, True)
        if loc:
            self.rr(u(.015), v(.04), u(.43), v(.115), 6, fill=PANEL, outline=SOFT, width=1)
            self.label(u(.222), v(.077), LOCATION, fs * .8, MUTED, True)

    # ---------------------------------------------------------------- screens
    def draw_intro(self):
        self.draw_scene(60, 100, 880, 290)
        # access-control information panel
        self.glow(60, 408, 520, 718, 16, CYAN, .5)
        self.rr(60, 408, 520, 718, 16, fill=PANEL2, outline=CYAN, width=2)
        self.label(80, 432, "RESTRICTED LABORATORY \u2014 ACCESS CONTROL", 14, CYAN, True, anchor="w")
        self.line(80, 452, 500, 452, EDGE)
        for i, (k, val, col) in enumerate(ACCESS_INFO):
            y = 482 + i * 56
            self.label(84, y, k, 13, MUTED, anchor="w")
            self.rr(262, y - 18, 500, y + 18, 10, fill=mix(PANEL, col, .12), outline=mix(col, PANEL, .35), width=2)
            self.label(381, y, val, 14, col, True)
        # objective panel
        self.glow(540, 408, 940, 718, 16, AMBER, .5)
        self.rr(540, 408, 940, 718, 16, fill=PANEL2, outline=AMBER, width=2)
        self.label(562, 432, "MISSION OBJECTIVE", 14, AMBER, True, anchor="w")
        self.line(562, 452, 918, 452, EDGE)
        self.label(562, 478, GOAL, 12, MUTED, anchor="w", width=356, justify="left")
        self.label(562, 560, "\u201c" + OBJECTIVE + "\u201d", 15, INK, True, anchor="w", width=356, justify="left")
        self.button("start", 590, 650, 890, 700, "START INVESTIGATION", CYAN, self.start, 16)

    def draw_clues(self):
        st = self.state
        self.label(500, 118, "IDENTIFY THE WARNING SIGNS", 28, CYAN, True)
        self.label(500, 152, "Select all the details that mean the visitor's access should be verified.", 14, MUTED)
        for i, c in enumerate(CLUES):
            x1, y1 = 40 + (i % 2) * 470, 180 + (i // 2) * 182
            x2, y2 = x1 + 450, y1 + 168
            on = i in st.selected
            hov = self.hover == f"clue{i}"
            col = GREEN if on else CYAN
            self.glow(x1, y1, x2, y2, 14, col, 1.4 if (hov or on) else .35)
            self.rr(x1, y1, x2, y2, 14, fill=mix(PANEL, col, .14 if on else (.08 if hov else .03)), outline=col if on else mix(col, PANEL, .45), width=2)
            self.oval(x1 + 38, y1 + 38, 22, fill=mix(PANEL, col, .14), outline=col, width=2)
            self.icon(c["icon"], x1 + 38, y1 + 38, 15, col)
            self.label(x1 + 74, y1 + 24, f"WARNING SIGN {i + 1}  \u2022  {c['name'].upper()}", 11, col, True, anchor="w")
            self.label(x1 + 74, y1 + 56, c["title"], 14, INK, True, anchor="w", width=310, justify="left")
            # checkbox
            bx = (x2 - 40, y1 + 14, x2 - 14, y1 + 40)
            self.rr(*bx, 6, fill=GREEN if on else PANEL, outline=GREEN if on else MUTED, width=2)
            if on:
                self.line(x2 - 34, y1 + 27, x2 - 29, y1 + 33, (255, 255, 255), 3)
                self.line(x2 - 29, y1 + 33, x2 - 20, y1 + 20, (255, 255, 255), 3)
            if on:                                                    # explanation appears after selection
                self.line(x1 + 20, y1 + 96, x2 - 20, y1 + 96, mix(GREEN, PANEL, .6))
                self.label(x1 + 22, y1 + 132, c["why"], 11, INK, anchor="w", width=410, justify="left")
            else:
                self.label(x1 + 22, y1 + 132, "Click to select this warning sign", 11, MUTED, anchor="w")
            self.hits.append((f"clue{i}", self.X(x1), self.Y(y1), self.X(x2), self.Y(y2), lambda i=i: self.toggle(i)))
        n = len(st.selected)
        self.label(40, 568, f"WARNING SIGNS IDENTIFIED: {n}/4", 18, GREEN if n == 4 else INK, True, anchor="w")
        for k in range(4):
            self.oval(380 + k * 26, 568, 8, fill=GREEN if k < n else PANEL, outline=GREEN if k < n else SOFT, width=2)
        if st.missing:                                               # feedback after an incomplete CHECK ANSWERS
            self.glow(40, 590, 960, 650, 12, RED, .6)
            self.rr(40, 590, 960, 650, 12, fill=(255, 238, 240), outline=RED, width=2)
            left = len(st.missing)
            self.label(60, 607, f"{left} warning sign{'s' if left > 1 else ''} still need{'' if left > 1 else 's'} to be selected:", 13, RED, True, anchor="w")
            self.label(60, 632, "  \u2022  ".join(st.missing), 13, INK, anchor="w", width=880, justify="left")
        else:
            self.label(500, 620, "Tap a card to select it, tap again to deselect.  When you are ready, press CHECK ANSWERS.", 12, MUTED)
        self.button("check", 330, 668, 670, 720, "CHECK ANSWERS", CYAN, self.check_answers, 17)

    def draw_clues_ok(self):
        t = self.now - self.state.phase_t
        a = ease(t / .4)
        self.glow(100, 120, 900, 640, 20, GREEN, .7 + .3 * math.sin(self.now * 3))
        self.rr(100, 120, 900, 640, 20, fill=PANEL2, outline=GREEN, width=2)
        self.check(500, 190, 32, mix(PANEL2, GREEN, a))
        self.label(500, 262, CLUES_OK_TITLE, 28, mix(PANEL2, GREEN, a), True)
        self.label(500, 330, CLUES_OK_TEXT, 16, mix(PANEL2, INK, ease((t - .3) / .5)), width=680)
        for i, c in enumerate(CLUES):
            k = ease((t - .6 - i * .15) / .4)
            x1, y1 = 140 + (i % 2) * 366, 396 + (i // 2) * 62
            self.rr(x1, y1, x1 + 354, y1 + 50, 12, fill=mix(PANEL2, (220, 244, 232), k), outline=mix(PANEL2, GREEN, k), width=2)
            self.check(x1 + 28, y1 + 25, 11, mix(PANEL2, GREEN, k))
            self.label(x1 + 54, y1 + 25, c["name"], 14, mix(PANEL2, INK, k), True, anchor="w")
        if t > 1.4:
            self.button("continue", 350, 548, 650, 600, "CONTINUE", GREEN, self.go_final, 17)

    def draw_final(self):
        st = self.state
        self.label(500, 112, "FINAL ACTION \u2014 ACCESS CONTROL", 26, CYAN, True)
        self.draw_scene(120, 136, 760, 190, loc=False)
        self.label(500, 362, QUESTION, 14, INK, True, width=800)
        for i, (letter, txt) in enumerate(ANSWERS):
            x1, y1 = 40 + (i % 2) * 470, 398 + (i // 2) * 124
            x2, y2 = x1 + 450, y1 + 112
            key = "ans" + letter
            on = st.answer == letter
            hov = self.hover == key and not st.wrong
            col = (CYAN, BLUE, AMBER, VIOLET)[i]                 # distinct colours that don't hint at the answer
            self.glow(x1, y1, x2, y2, 14, col, 1.5 if (hov or on) else .4)
            self.rr(x1, y1, x2, y2, 14, fill=mix(PANEL, col, .22 if on else (.12 if hov else .05)), outline=col, width=3 if on else 2)
            self.oval(x1 + 40, y1 + 56, 24, fill=col if on else PANEL, outline=col, width=3)
            self.label(x1 + 40, y1 + 56, letter, 22, (255, 255, 255) if on else col, True)
            self.label(x1 + 80, y1 + 56, txt, 15, INK, True, anchor="w", width=350, justify="left")
            self.hits.append((key, self.X(x1), self.Y(y1), self.X(x2), self.Y(y2), lambda l=letter: self.pick(l)))
        self.button("submit", 330, 654, 670, 706, "SUBMIT ANSWER", GREEN, self.submit, 17, enabled=bool(st.answer) and not st.wrong)
        if not st.answer:
            self.label(500, 726, "Select one option, then press SUBMIT ANSWER.", 12, MUTED)

    def draw_wrong_modal(self):
        st = self.state
        self.dim()
        self.glow(170, 220, 830, 580, 20, RED, .9)
        self.rr(170, 220, 830, 580, 20, fill=PANEL, outline=RED, width=2)
        self.cross(500, 280, 24, RED)
        self.label(500, 336, "INCORRECT \u2014 TRY AGAIN", 30, RED, True)
        self.label(500, 372, f"Your answer: {st.wrong}", 13, MUTED)
        self.label(500, 446, WRONG_TEXT[st.wrong], 16, INK, width=560)
        self.button("tryagain", 350, 508, 650, 556, "TRY AGAIN", RED, self.try_again, 17)

    def draw_correct(self):
        t = self.now - self.state.phase_t
        self.glow(50, 98, 950, 736, 20, GREEN, .7 + .3 * math.sin(self.now * 3))
        self.rr(50, 98, 950, 736, 20, fill=PANEL2, outline=GREEN, width=2)
        a = ease(t / .4)
        self.check(250, 138, 22, mix(PANEL2, GREEN, a))
        self.label(520, 138, "CORRECT! ACCESS GUARDIAN!", 28, mix(PANEL2, GREEN, a), True)
        self.label(500, 190, CORRECT_TEXT, 15, mix(PANEL2, INK, ease((t - .3) / .5)), width=800)
        kk = ease((t - .6) / .5)
        self.rr(80, 224, 920, 300, 12, fill=mix(PANEL2, (232, 246, 250), kk), outline=mix(PANEL2, CYAN, kk), width=1)
        self.label(500, 262, EDU_TEXT, 13, mix(PANEL2, INK, kk), width=800)
        k = ease((t - 1.1) / .6)
        self.trophy(330, 346, 20, mix(PANEL2, AMBER, k))
        self.label(530, 346, "MISSION COMPLETED", 28, mix(PANEL2, AMBER, k), True)
        self.label(500, 386, MISSION_LINE, 15, mix(PANEL2, INK, k), True)
        self.rr(290, 404, 710, 452, 14, fill=mix(PANEL2, (255, 244, 214), k), outline=mix(PANEL2, AMBER, k), width=2)
        self.label(500, 428, "Achievement:  " + ACHIEVEMENT, 18, mix(PANEL2, (150, 96, 6), k), True)
        k2 = ease((t - 1.9) / .6)
        self.rr(80, 468, 920, 636, 14, fill=mix(PANEL2, PANEL, k2), outline=mix(PANEL2, EDGE, k2), width=1)
        self.label(104, 490, "LEARNING", 13, mix(PANEL2, CYAN, k2), True, anchor="w")
        for i, pt in enumerate(LEARNING_POINTS):
            y = 520 + i * 28
            self.oval(112, y, 4, fill=mix(PANEL2, GREEN, k2))
            self.label(128, y, pt, 14, mix(PANEL2, INK, k2), anchor="w")
        if k2 > .9:
            self.button("complete", 350, 658, 650, 710, "COMPLETE MISSION", GREEN, self.complete_mission, 17)

    def shield(self, cx, cy, z, col, fill):
        pts = [(cx, cy - z), (cx + z * .85, cy - z * .55), (cx + z * .75, cy + z * .2), (cx, cy + z),
               (cx - z * .75, cy + z * .2), (cx - z * .85, cy - z * .55)]
        self.poly(pts, fill=fill, outline=col, width=4)
        self.line(cx - z * .38, cy, cx - z * .08, cy + z * .3, col, 6)
        self.line(cx - z * .08, cy + z * .3, cx + z * .42, cy - z * .28, col, 6)

    def draw_end(self):
        t = self.now - self.state.phase_t
        k = ease(t / .5)
        pulse = 0.5 + 0.5 * math.sin(self.now * 3)
        self.glow(120, 100, 880, 736, 20, GREEN, .7 + .3 * pulse)
        self.rr(120, 100, 880, 736, 20, fill=PANEL2, outline=GREEN, width=2)
        self.oval(500, 196, 74 + 4 * pulse, outline=mix(PANEL2, (170, 226, 196), k), width=3)
        self.shield(500, 196, 54, mix(PANEL2, GREEN, k), mix(PANEL2, (220, 244, 232), k))
        self.label(500, 296, "ACCESS GRANTED TO AUTHORIZED USERS ONLY", 20, mix(PANEL2, GREEN, k), True)
        self.label(500, 346, "MISSION COMPLETED", 34, mix(PANEL2, AMBER, k), True)
        self.label(500, 394, "Level 6 \u2014 Tailgating", 18, mix(PANEL2, INK, k), True)
        self.label(500, 424, "Mission: Access Guardian", 15, mix(PANEL2, INK, k))
        self.rr(300, 446, 700, 494, 14, fill=mix(PANEL2, (255, 244, 214), k), outline=mix(PANEL2, AMBER, k), width=2)
        self.label(500, 470, "Achievement:  " + ACHIEVEMENT, 18, mix(PANEL2, (150, 96, 6), k), True)
        self.label(500, 536, "LEARNING OUTCOME", 12, mix(PANEL2, CYAN, k), True)
        self.label(500, 590, "\u201c" + LEARNING_OUTCOME + "\u201d", 14, mix(PANEL2, MUTED, k), width=640)
        self.button("restart_end", 170, 650, 480, 702, "RESTART MISSION", CYAN, self.restart, 16)
        self.button("complete_end", 520, 650, 830, 702, "COMPLETE MISSION", GREEN, self.complete_mission, 16)


if __name__ == "__main__":
    try:
        Game().run()
    except BackToHub:            # ESC / COMPLETE MISSION when this file is run on its own
        pygame.quit()
    except pygame.error as exc:
        print("Pygame error:", exc)
        sys.exit(1)

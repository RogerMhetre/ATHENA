"""
PROJECT ATHENA - Level 08: PRETEXTING - THE FAKE IT SUPPORT CALL      (pretexting_mission.py)
Everything here is a FICTIONAL simulation.  Bright redesign: cream background, white cards, Poppins font.

Run:   pip install pygame      then      python pretexting_mission.py
Needs: athena_theme.py in the same folder.   ESC = leave the mission.   M = sound on/off.
(Both story-card missions now run in pygame, so one install is enough - no Tkinter.)
"""
from athena_theme import *

# ============================================================== CONTENT (edit me!)
# kind: "correct" = one of the main warning signs, "info" = worth inspecting but not proof by itself
CLUES = [
    dict(key="info", icon="person", title="Caller knows Raj's name and student ID", kind="correct",
         head="PERSONAL INFORMATION", tag="CORRECT CLUE",
         text="Personal details alone do not prove that the caller is genuine."),
    dict(key="login", icon="lock", title="Caller claims there is an unfamiliar login", kind="info",
         head="SECURITY ALERT", tag="NOT PROOF BY ITSELF",
         text="A security alert can be real, but the caller's claim still needs independent verification."),
    dict(key="otp", icon="key", title="Caller asks Raj to read out the OTP", kind="correct",
         head="OTP REQUEST", tag="CORRECT CLUE",
         text="The caller is asking Raj to reveal a verification code sent to his own phone."),
    dict(key="threat", icon="warn", title="Caller threatens account suspension", kind="correct",
         head="URGENCY & PRESSURE", tag="CORRECT CLUE",
         text="The caller uses urgency and pressure to make Raj comply."),
]
ALL_DONE_TITLE = "ALL CLUES ANALYZED"
ALL_DONE_TEXT = ("Knowing someone's details is not proof of identity. The OTP request and threat of suspension are "
                 "the strongest warning signs.")
SUMMARY_DELAY = 1.6          # seconds the last clue's feedback stays before the summary appears
QUESTION = ("The caller is asking Raj to share the OTP and threatening to suspend his account. "
            "What should Raj do?")
ANSWERS = [
    ("A", "Share the OTP because the caller knows his student ID."),
    ("B", "Stay on the call and negotiate with the caller."),
    ("C", "Refuse to share the OTP, end the call, and independently contact the official college IT department "
          "to verify the issue."),
    ("D", "Send the OTP to the caller by text instead of saying it aloud."),
]
CORRECT = "C"
WRONG_TEXT = {
    "A": "Knowing Raj's name or student ID does not prove that the caller is genuine. Never reveal an OTP to "
         "someone who calls asking for it.",
    "B": "Staying engaged with a suspicious caller allows them to continue applying pressure. End the call and "
         "verify independently.",
    "D": "An OTP is still sensitive authentication information. Sending it by text does not make it safe.",
}
CORRECT_TEXT = ("Raj should never reveal his OTP to the caller. Ending the call and verifying through an "
                "independently obtained official contact prevents the caller from controlling the interaction.")
MISSION_LINE = "Mission: Pretexting \u2014 The Fake IT Support Call"
ACHIEVEMENT = "Social Engineering Defender"
LEARNING = ("Pretexting uses a fabricated identity or situation to gain trust and manipulate someone into revealing "
            "sensitive information. Verify identities through official channels, never share OTPs, and don't let "
            "threats rush your decisions.")

DW, DH = 1000, 760
class MissionState:
    def __init__(self):
        self.reset()

    def reset(self):
        """Used at start AND by RESTART MISSION: clears absolutely everything."""
        self.phase = "CLUES"
        self.analyzed = {}            # clue key -> time it was analyzed (each clue only once)
        self.last = None              # key of the most recently analyzed clue (its feedback is shown)
        self.all_done_t = None        # when the 4th clue was analyzed
        self.selected = None          # final answer letter
        self.wrong = None             # answer letter whose INCORRECT popup is open
        self.phase_t = 0.0

    @property
    def count(self):
        return len(self.analyzed)

    @property
    def all_analyzed(self):
        return self.count == len(CLUES)

    def analyze(self, key, now):
        """Returns True only the first time a clue is analyzed (no duplicate counting)."""
        if self.phase != "CLUES" or key in self.analyzed:
            return False
        self.analyzed[key] = now
        self.last = key
        if self.all_analyzed:
            self.all_done_t = now
        return True

    def summary_ready(self, now):
        return self.all_done_t is not None and now - self.all_done_t >= SUMMARY_DELAY


class Game(TkLike):
    def __init__(self):
        super().__init__("PROJECT ATHENA - Level 8: Pretexting - The Fake IT Support Call")
        self.state = MissionState()

    def update(self):
        pass

    def render(self):
        st = self.state
        sweep = (self.now * 55) % DH                               # slow scan line = cyber vibe
        self.line(0, sweep, DW, sweep, (206, 232, 238), 2)
        self.draw_header()
        self.button("hub", 24, 14, 150, 44, "<  HUB", GREY, self.to_hub, 11)
        phase = st.phase
        if phase == "CLUES":
            self.draw_clues()
        elif phase == "FINAL":
            self.draw_final()
            if st.wrong:
                self.draw_wrong_modal()
        elif phase == "CORRECT":
            self.draw_correct()
        elif phase == "END":
            self.draw_end()

    def set_phase(self, phase):
        self.state.phase, self.state.phase_t = phase, self.now

    def analyze_card(self, key):
        self.state.analyze(key, self.now)

    def go_final(self):
        st = self.state
        if st.phase == "CLUES" and st.summary_ready(self.now):    # CONTINUE only works after all 4 are analyzed
            self.set_phase("FINAL")

    def pick_answer(self, letter):
        st = self.state
        if st.phase != "FINAL" or st.wrong:
            return
        st.selected = letter
        if letter == CORRECT:
            self.set_phase("CORRECT")
            self.snd.play("win")
        else:
            st.wrong = letter
            self.snd.play("alert")

    def try_again(self):
        self.state.wrong, self.state.selected = None, None        # back to the question; clues are kept

    def complete(self):
        if self.state.phase == "CORRECT":
            self.set_phase("END")

    def restart(self):
        self.state.reset()
        self.state.phase_t = self.now

    def draw_header(self):
        self.label(500, 26, "A T H E N A", 26, CYAN, True)
        self.label(500, 54, "LEVEL 8 \u2014 PRETEXTING", 13, MUTED, True)
        self.button("restart_top", 790, 14, 980, 50, "RESTART MISSION", AMBER, self.restart, 11)

    def draw_clues(self):
        st, now = self.state, self.now
        self.draw_call_record()
        self.label(500, 224, "FIND THE WARNING SIGNS", 17, CYAN, True)
        self.label(500, 247, "Analyze each piece of information from the call.", 12, MUTED)
        for i, clue in enumerate(CLUES):
            self.draw_card(i, clue)
        self.draw_feedback_area()
        # counter + progress dots + continue button
        n = st.count
        self.label(60, 706, f"CLUES ANALYZED: {n}/{len(CLUES)}", 18, GREEN if n == len(CLUES) else TEXT, True, anchor="w")
        for i in range(len(CLUES)):
            self.oval(335 + i * 26, 706, 8, outline=GREEN if i < n else EDGE, fill=GREEN if i < n else "", width=2)
        ready = st.summary_ready(now)
        self.button("continue", 560, 680, 940, 732, "CONTINUE TO FINAL ACTION", GREEN if ready else MUTED,
                    self.go_final, 15, enabled=ready)

    def draw_call_record(self):
        now = self.now
        pulse = 0.5 + 0.5 * math.sin(now * 4)
        self.glow(60, 74, 940, 204, 18, RED, 0.35 + 0.35 * pulse)
        self.rr(60, 74, 940, 204, 18, fill=PANEL2, outline=mix(BG, RED, 0.8), width=2)
        for k in range(3):                                           # ringing ripples around the phone icon
            f = ((now * 0.8 + k / 3) % 1)
            self.oval(135, 139, 36 + 28 * f, outline=mix(PANEL2, RED, 0.8 * (1 - f)), width=2)
        self.oval(135, 139, 36, outline=RED, fill=mix(PANEL2, RED, 0.18), width=3)
        self.icon("phone", 135, 139, 24, TEXT)
        self.label(210, 98, "SIMULATED CALL RECORD", 13, CYAN, True, anchor="w")
        self.label(210, 126, "Incoming Call \u2014 IT Support", 22, TEXT, True, anchor="w")
        self.label(210, 158, "Caller:  Amit \u2014 College IT Support Department", 15, TEXT, anchor="w")
        self.label(210, 184, "Objective:  Find the warning signs", 14, AMBER, True, anchor="w")
        self.rr(700, 96, 920, 138, 14, fill=mix(PANEL2, RED, 0.2 + 0.15 * pulse), outline=RED, width=2)
        self.icon("warn", 724, 117, 13, RED)
        self.label(745, 117, "STATUS: SUSPICIOUS", 14, RED, True, anchor="w")

    def draw_card(self, i, clue):
        st, now = self.state, self.now
        x1 = 60 + (i % 2) * 460
        y1 = 266 + (i // 2) * 138
        x2, y2 = x1 + 420, y1 + 124
        key = clue["key"]
        done = key in st.analyzed
        clickable = not done
        hov = clickable and self.hover == "card_" + key
        if done:
            col = GREEN if clue["kind"] == "correct" else AMBER
            fresh = ease(1 - (now - st.analyzed[key]) / 0.8)           # short glow burst right after analyzing
            self.glow(x1, y1, x2, y2, 16, col, 0.5 + 1.2 * fresh)
            self.rr(x1, y1, x2, y2, 16, fill=mix(PANEL, col, 0.14), outline=col, width=2)
        else:
            col = CYAN
            self.glow(x1, y1, x2, y2, 16, col, 1.5 if hov else 0.25)
            self.rr(x1, y1, x2, y2, 16, fill=mix(PANEL, col, 0.16 if hov else 0.05),
                    outline=col if hov else mix(BG, col, 0.5), width=2)
        icol = col if (done or hov) else mix(BG, CYAN, 0.7)
        self.oval(x1 + 62, y1 + 62, 38, outline=icol, fill=mix(PANEL2, col, 0.1), width=2)
        self.icon(clue["icon"], x1 + 62, y1 + 62, 24, icol)
        self.label(x1 + 120, y1 + 18, f"CLUE {i + 1}", 11, MUTED, True, anchor="w")
        self.label(x1 + 120, y1 + 56, clue["title"], 15, TEXT, True, anchor="w", width=280, justify="left")
        if done:
            self.rr(x1 + 120, y1 + 86, x1 + 120 + (150 if clue["kind"] == "correct" else 190), y1 + 112, 12,
                    fill=mix(PANEL2, col, 0.25), outline=col, width=1)
            if clue["kind"] == "correct":
                self.check(x1 + 136, y1 + 99, 8, col)
            else:
                self.icon("warn", x1 + 136, y1 + 99, 10, col)
            self.label(x1 + 150, y1 + 99, clue["tag"], 11, col, True, anchor="w")
        else:
            self.label(x1 + 120, y1 + 99, "CLICK TO ANALYZE", 11, CYAN if hov else MUTED, True, anchor="w")
        if clickable:
            self.hits.append(("card_" + key, self.X(x1), self.Y(y1), self.X(x2), self.Y(y2),
                              lambda k=key: self.analyze_card(k)))

    def draw_feedback_area(self):
        """Panel under the cards: feedback for the last clicked clue, then the 'ALL CLUES ANALYZED' summary."""
        st, now = self.state, self.now
        x1, y1, x2, y2 = 60, 556, 940, 664
        if st.summary_ready(now):
            k = ease((now - st.all_done_t - SUMMARY_DELAY) / 0.4 + 0.01)
            self.glow(x1, y1, x2, y2, 16, GREEN, 0.9)
            self.rr(x1, y1, x2, y2, 16, fill=mix(PANEL, GREEN, 0.12), outline=GREEN, width=2)
            self.check(100, y1 + 30, 14, GREEN)
            self.label(128, y1 + 30, "ALL CLUES ANALYZED", 22, GREEN, True, anchor="w")
            self.label(100, y1 + 74, ALL_DONE_TEXT, 15, TEXT, anchor="w", width=800, justify="left")
            return
        if st.last is None:
            self.rr(x1, y1, x2, y2, 16, fill=PANEL2, outline=EDGE, width=1)
            self.label(500, (y1 + y2) / 2, "Click a clue card to analyze it. Feedback appears here.", 15, MUTED)
            return
        clue = next(c for c in CLUES if c["key"] == st.last)
        col = GREEN if clue["kind"] == "correct" else AMBER
        k = ease((now - st.analyzed[st.last]) / 0.3)
        self.glow(x1, y1, x2, y2, 16, col, 0.6)
        self.rr(x1, y1, x2, y2, 16, fill=mix(PANEL, col, 0.10), outline=col, width=2)
        self.label(86, y1 + 28, clue["head"], 20, mix(PANEL, col, 0.4 + 0.6 * k), True, anchor="w")
        self.rr(700, y1 + 14, 920, y1 + 44, 12, fill=mix(PANEL2, col, 0.25), outline=col, width=1)
        self.label(810, y1 + 29, clue["tag"], 12, col, True)
        self.label(86, y1 + 70, clue["text"], 16, mix(PANEL, TEXT, 0.3 + 0.7 * k), anchor="w", width=820, justify="left")

    def draw_final(self):
        st = self.state
        self.glow(100, 76, 900, 730, 20, CYAN, 0.6)
        self.rr(100, 76, 900, 730, 20, fill=PANEL2, outline=CYAN, width=2)
        self.label(500, 122, "FINAL ACTION", 34, CYAN, True)
        self.label(500, 196, QUESTION, 16, TEXT, width=680)
        for i, (letter, txt) in enumerate(ANSWERS):
            y = 250 + i * 118
            key = "ans" + letter
            hov = self.hover == key and not st.wrong
            col = (CYAN, BLUE, AMBER, VIOLET)[i]                   # distinct colours that don't hint at the answer
            self.glow(130, y, 870, y + 102, 14, col, 1.5 if hov else 0.45)
            self.rr(130, y, 870, y + 102, 14, fill=mix(PANEL, col, 0.22 if hov else 0.07), outline=col, width=2)
            self.oval(184, y + 51, 26, outline=col, width=3)
            self.label(184, y + 51, letter, 24, col, True)
            self.label(236, y + 51, txt, 16, TEXT, True, anchor="w", width=600, justify="left")
            self.hits.append((key, self.X(130), self.Y(y), self.X(870), self.Y(y + 102), lambda l=letter: self.pick_answer(l)))

    def draw_wrong_modal(self):
        st = self.state
        self.dim()
        self.glow(190, 230, 810, 570, 20, RED, 0.9)
        self.rr(190, 230, 810, 570, 20, fill=PANEL, outline=RED, width=2)
        self.cross(500, 285, 22, RED)
        self.label(500, 335, "INCORRECT", 32, RED, True)
        self.label(500, 372, f"Your answer: {st.wrong}", 13, MUTED)
        self.label(500, 440, WRONG_TEXT[st.wrong], 16, TEXT, width=540)
        self.button("tryagain", 350, 500, 650, 550, "TRY AGAIN", RED, self.try_again, 17)

    def draw_correct(self):
        t = self.now - self.state.phase_t
        self.glow(60, 76, 940, 730, 20, GREEN, 0.7 + 0.3 * math.sin(self.now * 3))
        self.rr(60, 76, 940, 730, 20, fill=PANEL2, outline=GREEN, width=2)
        a = ease(t / 0.4)
        self.check(300, 124, 22, mix(PANEL2, GREEN, a))
        self.label(520, 124, "CORRECT ACTION", 34, mix(PANEL2, GREEN, a), True)
        self.label(500, 196, CORRECT_TEXT, 16, mix(PANEL2, TEXT, ease((t - 0.3) / 0.5)), width=780)
        k = ease((t - 1.1) / 0.6)
        self.line(120, 252, 880, 252, mix(PANEL2, EDGE, k))
        self.trophy(500, 300, 34, mix(PANEL2, AMBER, k))
        self.label(500, 362, "MISSION COMPLETE", 34, mix(PANEL2, AMBER, k), True)
        self.label(500, 400, MISSION_LINE, 16, mix(PANEL2, TEXT, k), True)
        self.rr(280, 424, 720, 478, 14, fill=mix(PANEL2, (255, 244, 214), k), outline=mix(PANEL2, AMBER, k), width=2)
        self.label(500, 442, "Achievement:", 12, mix(PANEL2, TEXT, k))
        self.label(500, 464, ACHIEVEMENT, 20, mix(PANEL2, AMBER, k), True)
        k2 = ease((t - 1.9) / 0.6)
        self.rr(100, 496, 900, 632, 14, fill=mix(PANEL2, PANEL, k2), outline=mix(PANEL2, EDGE, k2), width=1)
        self.label(120, 516, "LEARNING", 13, mix(PANEL2, CYAN, k2), True, anchor="w")
        self.label(120, 580, LEARNING, 14, mix(PANEL2, MUTED, k2), anchor="w", width=760, justify="left")
        if k2 > 0.9:
            self.button("complete", 350, 654, 650, 706, "COMPLETE MISSION", GREEN, self.complete, 17)

    def draw_end(self):
        t = self.now - self.state.phase_t
        k = ease(t / 0.5)
        self.glow(200, 160, 800, 600, 20, GREEN, 0.7)
        self.rr(200, 160, 800, 600, 20, fill=PANEL2, outline=GREEN, width=2)
        self.trophy(500, 270, 46, mix(PANEL2, AMBER, k))
        self.label(500, 360, "MISSION COMPLETE", 34, mix(PANEL2, GREEN, k), True)
        self.label(500, 405, "Level 8 \u2014 Pretexting", 18, mix(PANEL2, TEXT, k), True)
        self.label(500, 440, "Achievement unlocked: " + ACHIEVEMENT, 14, mix(PANEL2, AMBER, k))
        self.label(500, 485, "Athena is standing by for the next mission briefing...", 13, mix(PANEL2, MUTED, k))
        self.button("restart_end", 350, 520, 650, 572, "RESTART MISSION", CYAN, self.restart, 17)

if __name__ == "__main__":
    try:
        Game().run()
    except BackToHub:            # ESC / EXIT MISSION when this file is run on its own
        pygame.quit()
    except pygame.error as exc:
        print("Pygame error:", exc)
        sys.exit(1)

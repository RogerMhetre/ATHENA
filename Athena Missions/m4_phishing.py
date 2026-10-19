"""
PROJECT ATHENA - Level 05: PHISHING - SPOT THE FAKE      (mission05.py)
Everything here is a FICTIONAL simulation.  Bright redesign: cream background, white cards, Poppins font.

Run:   pip install pygame      then      python mission05.py
Needs: athena_theme.py in the same folder.   ESC = leave the mission.   M = sound on/off.
"""
from athena_theme import *

# ======================= end of shared helpers =======================

# ====================================================================== CONTENT (edit me!)
# Everything the player reads about the email lives here. All of it is FICTIONAL.
EMAIL = dict(
    display_name="Funstagram Security",
    address="security@funstagram-alert.example",
    subject="Unusual login detected",
    received="Today, 9:42 PM",
    greeting="Dear Simran,",
    line1="Unusual login activity has been detected on your Funstagram account.",
    threat="Your account will be permanently locked unless you verify your identity immediately.",
    link_label="VERIFY YOUR ACCOUNT",
    link_url="https://funstagram-account-verify.example",
    line2="Click the link above to prevent your account from being locked.",
    sign="Thank you,\nFunstagram Security Team",
)
# The three clues. 'ok' = feedback when found, 'hint' = gentle nudge (never reveals the answer outright).
CLUES = {
    "sender": dict(label="Sender", ok="Correct! The sender's actual email address does not match the service it "
                                       "claims to represent.",
                   hint="Check whether the sender's real address matches the service."),
    "link": dict(label="Link", ok="Correct! The verification link uses a domain that does not match the official "
                                  "service.",
                 hint="Look closely at where the verification button claims to take you."),
    "urgent": dict(label="Urgency", ok="Correct! Threatening to permanently lock an account creates pressure and "
                                       "encourages rushed decisions.",
                   hint="Pay attention to the language that pressures Simran to act immediately."),
}
CLUE_ORDER = ["sender", "link", "urgent"]
NOT_CLUE = "This part of the email is not one of the three main clues. Examine the sender, link, and urgency carefully."
LINK_WARNING = "WARNING: You are about to interact with a suspicious link. Investigate the email before taking action."
SAY = dict(
    inbox="A new email just arrived, Simran. Let's open the Funstagram alert and take a closer look.",
    start="Simran, don't trust an email just because it displays a familiar company name.",
    good="Good observation! That is one of the signs we should investigate.",
    miss="Look carefully at the email's details. Phishing messages often imitate trusted services.",
    all="Excellent! You've identified the suspicious sender, misleading link, and urgent threat.",
    decision="Now that we've investigated the email, let's decide how Simran should respond.",
    correct="Excellent work, Simran! You avoided the suspicious link and checked your account independently through "
            "the official app. This helps you avoid being tricked by a fake login page.",
)
OPTIONS = [
    ("A", "Click the verification link immediately."),
    ("B", "Reply to the sender with her password."),
    ("C", "Open the official Funstagram app separately and verify the alert."),
    ("D", "Forward the email to all her friends."),
]
CORRECT = "C"
WRONG = {
    "A": "Clicking the suspicious link could take Simran to a fake website designed to steal her login details. "
         "Never use an untrusted link to verify an account.",
    "B": "Legitimate services should never require users to reply with their passwords. Sharing credentials can "
         "compromise the account.",
    "D": "Forwarding a suspicious email may expose other people to the same phishing attempt. Avoid spreading the message.",
}
CHECKLIST = ["Suspicious sender identified.", "Misleading link avoided.", "Urgent threat recognized.",
             "Account checked independently through the official app."]
LEARNING = [
    "Always inspect the actual sender's email address.",
    "Be careful with links in unexpected emails.",
    "Recognize urgent threats and fear-based messages.",
    "Never share passwords through email.",
    "Independently verify account alerts through an official app or website.",
    "Report or mark suspicious emails as phishing when appropriate.",
]
INTRO_PARAS = [
    ("PROJECT ATHENA \u2014 INCOMING ALERT", RED, 22, True),
    ("Simran: Athena, I've received an email from Funstagram saying that someone tried to log in to my account.",
     (176, 40, 110), 17, False),
    ("Simran: It says my account will be permanently locked unless I verify my identity immediately.",
     (176, 40, 110), 17, False),
    ("Athena: Be careful, Simran. This could be a phishing email designed to trick you into revealing personal "
     "information.", CYAN, 17, False),
    ("Athena: Let's investigate the email and identify the warning signs before taking any action.", CYAN, 17, False),
]
INTRO_CHARS = sum(len(p[0]) for p in INTRO_PARAS)
INTRO_TYPE_START = 3.0
INBOX_ROWS = [
    ("Funstagram Security", "Unusual login detected", "9:42 PM"),
    ("College Notices", "Assignment submission reminder", "6:10 PM"),
    ("Study Group", "Notes for tomorrow's class", "4:25 PM"),
    ("LearnHub", "Your weekly progress report", "Yesterday"),
    ("Music Weekly", "New playlists picked for you", "Yesterday"),
]
SIDEBAR = ["Inbox", "Starred", "Sent", "Drafts", "Spam", "Trash"]
LIGHT = (52, 60, 92)
BODY_W = 600           # wrap width of the email text


# ====================================================================== clue logic (no drawing)
class ClueSystem:
    """Keeps track of found clues and hints. Knows nothing about pygame."""

    def __init__(self):
        self.reset()

    def reset(self):
        self.found, self.hints_used = [], 0

    @property
    def count(self):
        return len(self.found)

    @property
    def all_found(self):
        return self.count == len(CLUE_ORDER)

    def inspect(self, clue):
        """clue = clue key or None. Returns 'found', 'repeat' or 'miss'."""
        if clue is None:
            return "miss"
        if clue in self.found:           # same clue can never be counted twice
            return "repeat"
        self.found.append(clue)
        return "found"

    def next_hint(self):
        left = [c for c in CLUE_ORDER if c not in self.found]
        if not left:
            return None
        msg = CLUES[left[self.hints_used % len(left)]]["hint"]   # rotates between unfound clues
        self.hints_used += 1
        return msg


class Zone:
    """A clickable part of the email. clue=None means 'not suspicious'."""

    def __init__(self, key, rect, clue=None):
        self.key, self.rect, self.clue = key, pygame.Rect(rect), clue
        self.h, self.flash, self.flash_col = 0.0, 0.0, AMBER


class Card(Button):
    """Large answer card with wrapped text."""

    def __init__(self, rect, key, label):
        super().__init__(rect, label)
        self.key = key

    def draw(self, s):
        panel(s, self.rect, CYAN, alpha=235, glow=0.3 + self.h)
        pygame.draw.rect(s, tuple(int(lerp(a, b, self.h * 0.3)) for a, b in zip(PANEL, CYAN)),
                         self.rect.inflate(-6, -6), border_radius=6)
        c = (self.rect.x + 45, self.rect.centery)
        pygame.draw.circle(s, CYAN, c, 24, 2)
        text(s, self.key, font(26, True), CYAN, c, center=True)
        f = font(20, True)
        lines = wrap(f, self.label, self.rect.w - 110)
        y = self.rect.centery - len(lines) * 13
        for ln in lines:
            text(s, ln, f, WHITE, (self.rect.x + 85, y))
            y += 26


def draw_check(s, cx, cy, r=11, col=GREEN):
    pygame.draw.circle(s, (212, 242, 226), (cx, cy), r)
    pygame.draw.circle(s, col, (cx, cy), r, 2)
    pygame.draw.lines(s, col, False, [(cx - r * .45, cy), (cx - r * .1, cy + r * .4), (cx + r * .5, cy - r * .4)], 3)


def mmss_unused():  # kept tiny on purpose: this mission has no timer
    return ""


# ====================================================================== the game
class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("PROJECT ATHENA - Level 05: Phishing - Spot the Fake")
        info = pygame.display.Info()
        k = min(1.0, (info.current_w - 60) / W, (info.current_h - 120) / H)
        self.screen = pygame.display.set_mode((int(W * k), int(H * k)), pygame.RESIZABLE)
        self.canvas = pygame.Surface((W, H))
        self.scale, self.off, self.mouse = 1.0, (0, 0), (0, 0)
        self.snd = Sound()
        self.clock_t = 0.0

        self.bg = make_bg()
        self.scanline = pygame.Surface((W, 3), pygame.SRCALPHA)
        self.scanline.fill((*CYAN, 34))
        self.particles = [[random.uniform(0, W), random.uniform(0, H), random.uniform(8, 30)] for _ in range(60)]
        self.room = build_room_bright()
        self.cone = pygame.Surface((W, H), pygame.SRCALPHA)       # warm desk-lamp light
        pygame.draw.polygon(self.cone, (255, 220, 140, 26), [(1000, 244), (1052, 236), (1130, 335), (800, 335)])
        for rad, a in ((150, 10), (100, 14), (60, 20), (30, 30)):
            pygame.draw.circle(self.cone, (255, 214, 130, a // 2), (1030, 232), rad)

        self.btn_sound = Button((1120, 9, 140, 34), "SOUND: ON", GREY, 15)
        self.btn_open = Button((490, 650, 300, 52), "OPEN INBOX")
        self.btn_hint = Button((935, 608, 150, 36), "HINT", AMBER, 18)
        self.btn_continue = Button((0, 0, 220, 34), "CONTINUE", GREEN, 18)
        self.btn_complete = Button((490, 585, 300, 50), "COMPLETE MISSION", GREEN)
        self.btn_retry = Button((490, 540, 300, 50), "TRY AGAIN", RED)
        self.btn_return = Button((490, 636, 300, 40), "RETURN TO ATHENA", CYAN, 20)
        self.btn_replay = Button((490, 400, 300, 50), "REPLAY LEVEL 05")
        self.btn_quit = Button((490, 470, 300, 50), "EXIT MISSION", GREY)
        self.cards = [Card((200 + (i % 2) * 450, 240 + (i // 2) * 145, 430, 125), k, t)
                      for i, (k, t) in enumerate(OPTIONS)]
        self.build_zones()

        self.clues = ClueSystem()
        self.state, self.t = "INTRO", 0.0
        self.fade, self.next = 255.0, None        # start black, fade in
        self.ath_text, self.ath_t = "", 0.0
        self.new_round()

    # ---- layout of the clickable email parts (measured with the real font, so text always fits)
    def build_zones(self):
        E, z = EMAIL, []
        f = font(16)
        z.append(Zone("subject", (226, 80, 500, 38)))
        z.append(Zone("received", (730, 84, 148, 30)))
        z.append(Zone("sender_name", (298, 128, font(19, True).size(E["display_name"])[0] + 14, 28), "sender"))
        z.append(Zone("sender_addr", (298, 158, f.size(f"<{E['address']}>")[0] + 14, 26), "sender"))
        z.append(Zone("greeting", (226, 200, 648, 28)))
        y = 236

        def block(key, txt, clue=None):
            nonlocal y
            h = len(wrap(f, txt, BODY_W)) * 21 + 10
            z.append(Zone(key, (226, y, 648, h), clue))
            y += h + 10

        block("line1", E["line1"])
        block("threat", E["threat"], "urgent")
        self.verify_rect = pygame.Rect(238, y, 280, 44)
        z.append(Zone("verify", self.verify_rect))                       # the fake button (warning only)
        y += 52
        z.append(Zone("link_url", (238, y, 540, 30), "link"))            # link preview = link clue
        y += 40
        block("line2", E["line2"])
        z.append(Zone("sign", (226, y, 648, 52)))
        self.zones = z

    def zone(self, key):
        return next(z for z in self.zones if z.key == key)

    # ---- round / dialogue
    def new_round(self):
        self.clues.reset()
        self.msg, self.msg_col, self.msg_t = "Click parts of the email to inspect them. Take your time - there is no timer.", GREY, 0.0
        self.flash, self.done_t = 0.0, 0.0
        self.choice, self.shake = None, 0.0
        for z in self.zones:
            z.h = z.flash = 0.0
        self.say(SAY["inbox"])

    def say(self, m):
        self.ath_text, self.ath_t = m, 0.0

    def set_msg(self, m, col):
        self.msg, self.msg_col, self.msg_t = m, col, 0.0

    # ---- state machine
    def go(self, state, fade=True):
        if self.next is not None:
            return
        if fade:
            self.next = state
        else:
            self.enter(state)

    def enter(self, state):
        self.state, self.t = state, 0.0
        if state == "INBOX":
            self.say(SAY["inbox"])
        elif state == "INVESTIGATION":
            self.say(SAY["start"])
        elif state == "CLUES_COMPLETE":
            self.done_t = 0.0
            self.snd.play("win")
            self.say(SAY["all"])
        elif state == "DECISION":
            self.choice = None
            self.say(SAY["decision"])
        elif state == "FEEDBACK":
            if self.choice == CORRECT:
                self.snd.play("win")
                self.say(SAY["correct"])
            else:
                self.snd.play("alert")

    # ---- window helpers
    def to_canvas(self, pos):
        return ((pos[0] - self.off[0]) / self.scale, (pos[1] - self.off[1]) / self.scale)

    def present(self):
        ww, wh = self.screen.get_size()
        self.scale = min(ww / W, wh / H)
        size = (int(W * self.scale), int(H * self.scale))
        self.off = ((ww - size[0]) // 2, (wh - size[1]) // 2)
        self.screen.fill((0, 0, 0))
        self.screen.blit(self.canvas if size == (W, H) else pygame.transform.smoothscale(self.canvas, size), self.off)
        pygame.display.flip()

    def toggle_sound(self):
        self.snd.enabled = not self.snd.enabled
        self.btn_sound.label = "SOUND: ON" if self.snd.enabled else "SOUND: OFF"
        self.snd.play("click")

    # ---- input
    def intro_done(self):
        return (self.t - INTRO_TYPE_START) * 45 >= INTRO_CHARS

    def inbox_row(self, i):
        return pygame.Rect(226, 160 + i * 68, 658, 60)

    def on_down(self, pos):
        if self.btn_sound.hit(pos):
            return self.toggle_sound()
        st = self.state
        if st == "INTRO":
            if self.intro_done() and self.btn_open.hit(pos):
                self.snd.play("click")
                self.new_round()
                self.go("INBOX")
            else:
                self.t = max(self.t, INTRO_TYPE_START + INTRO_CHARS / 45 + 0.1)      # click = skip typing
        elif st == "INBOX":
            for i in range(len(INBOX_ROWS)):
                if self.inbox_row(i).collidepoint(pos):
                    if i == 0 and self.t > 1.4:
                        self.snd.play("click")
                        self.go("INVESTIGATION")
                    elif i > 0:
                        self.snd.play("click")
                        self.say("Focus on the new Funstagram alert, Simran. That's the one we need to investigate.")
        elif st == "INVESTIGATION":
            if self.btn_hint.hit(pos):
                h = self.clues.next_hint()
                if h:
                    self.snd.play("click")
                    self.say(h)                       # hints never mark a clue as found
                return
            for z in reversed(self.zones):
                if z.rect.collidepoint(pos):
                    self.click_zone(z)
                    break
        elif st == "CLUES_COMPLETE" and self.btn_continue.hit(pos):
            self.snd.play("click")
            self.go("DECISION")
        elif st == "DECISION":
            for c in self.cards:
                if c.hit(pos):
                    self.choice = c.key
                    self.go("FEEDBACK", fade=False)
                    break
        elif st == "FEEDBACK":
            if self.choice == CORRECT and self.btn_complete.hit(pos):
                self.snd.play("click")
                self.go("COMPLETE")
            elif self.choice != CORRECT and self.btn_retry.hit(pos):
                self.snd.play("click")
                self.go("DECISION", fade=False)       # clues stay found
        elif st == "COMPLETE" and self.btn_return.hit(pos):
            self.snd.play("click")
            self.go("MENU")
        elif st == "MENU":
            if self.btn_replay.hit(pos):
                self.snd.play("click")
                self.new_round()
                self.go("INTRO")
            elif self.btn_quit.hit(pos):
                raise BackToHub()

    def click_zone(self, z):
        """The fake verify button NEVER opens anything - it only shows a warning."""
        if z.key == "verify":
            z.flash, z.flash_col = 1.0, RED
            self.flash, self.shake = 0.7, 1.0
            self.snd.play("alert")
            self.set_msg(LINK_WARNING, RED)
            self.say(CLUES["link"]["hint"])
            return
        result = self.clues.inspect(z.clue)
        if result == "found":
            self.snd.play("ok")
            self.set_msg(CLUES[z.clue]["ok"], GREEN)
            for zz in self.zones:
                if zz.clue == z.clue:
                    zz.flash, zz.flash_col = 1.0, GREEN
            if self.clues.all_found:
                self.go("CLUES_COMPLETE", fade=False)
            else:
                self.say(SAY["good"])
        elif result == "repeat":
            self.snd.play("click")
            self.set_msg("You already found this clue. Keep looking for the others.", GREEN)
        else:
            self.snd.play("click")
            z.flash, z.flash_col = 1.0, AMBER
            self.set_msg(NOT_CLUE, AMBER)
            self.say(SAY["miss"])

    # ---- update
    def update(self, dt):
        self.t += dt
        self.clock_t += dt
        self.ath_t += dt
        self.msg_t += dt
        self.flash = max(0, self.flash - dt * 1.6)
        self.shake = max(0, self.shake - dt * 2.0)
        if self.state == "CLUES_COMPLETE":
            self.done_t += dt
        for p in self.particles:
            p[1] -= p[2] * dt
            if p[1] < 0:
                p[0], p[1] = random.uniform(0, W), H
        if self.next:
            self.fade = min(255, self.fade + dt * 700)
            if self.fade >= 255:
                self.enter(self.next)
                self.next = None
        else:
            self.fade = max(0, self.fade - dt * (190 if self.state == "INTRO" else 500))
        for z in self.zones:
            hover = self.state == "INVESTIGATION" and z.rect.collidepoint(self.mouse)
            z.h += ((1.0 if hover else 0.0) - z.h) * min(1, dt * 14)
            z.flash = max(0, z.flash - dt * 1.2)
        groups = {"INTRO": [self.btn_open], "INVESTIGATION": [self.btn_hint], "CLUES_COMPLETE": [self.btn_continue],
                  "DECISION": self.cards, "FEEDBACK": [self.btn_complete, self.btn_retry],
                  "COMPLETE": [self.btn_return], "MENU": [self.btn_replay, self.btn_quit]}
        for b in groups.get(self.state, []) + [self.btn_sound]:
            b.update(self.mouse, dt)

    # ---- shared drawing: top bar, bottom bar, sidebars
    def status(self):
        st = self.state
        if st == "INBOX":
            return "NEW EMAIL", AMBER
        if st == "INVESTIGATION":
            return "SUSPICIOUS EMAIL", AMBER
        if st in ("CLUES_COMPLETE", "DECISION"):
            return "PHISHING CONFIRMED", RED
        return "ACCOUNT SAFE", GREEN

    def progress(self):
        return {"INBOX": (0, "OPEN THE EMAIL"), "INVESTIGATION": (1, "FIND THE CLUES"),
                "CLUES_COMPLETE": (2, "CLUES COMPLETE"), "DECISION": (3, "CHOOSE A RESPONSE"),
                "FEEDBACK": (3, "CHOOSE A RESPONSE")}.get(self.state, (4, "MISSION COMPLETE"))

    def draw_bars(self, s):
        label, col = self.status()
        pygame.draw.rect(s, (255, 255, 255), (0, 0, W, 52))
        pygame.draw.line(s, CYAN, (0, 52), (W, 52), 2)
        text(s, "PROJECT ATHENA", font(22, True), CYAN, (20, 13))
        text(s, "|  LEVEL 05  |  PHISHING: SPOT THE FAKE", font(20, True), WHITE, (230, 14))
        pygame.draw.circle(s, col, (790, 26), 6 + int(1.5 * math.sin(self.clock_t * 5)))
        text(s, label, font(16, True), col, (806, 17))
        self.btn_sound.draw(s)
        pygame.draw.rect(s, (255, 255, 255), (0, 680, W, 40))
        pygame.draw.line(s, BLUE, (0, 680), (W, 680), 2)
        n, p = self.progress()
        email = {"INBOX": "UNOPENED", "INVESTIGATION": "UNVERIFIED"}.get(self.state, "PHISHING" if n < 4 else "REPORTED")
        text(s, "EMAIL STATUS: " + email, font(15, True), col, (20, 691))
        text(s, f"CLUES FOUND: {self.clues.count}/3", font(15, True), GREEN if self.clues.count else GREY, (400, 691))
        text(s, f"PROGRESS {n}/4: {p}", font(15, True), WHITE, (700, 691))

    def avatar(self, s, cx, cy, r=28):
        pulse = 3 * math.sin(self.clock_t * 3)
        pygame.draw.circle(s, (229, 235, 238), (cx, cy), int(r + 6 + pulse), 2)
        pygame.draw.circle(s, (230, 233, 236), (cx, cy), r)
        pygame.draw.circle(s, CYAN, (cx, cy), r, 2)
        for dx in (-9, 9):
            pygame.draw.circle(s, CYAN, (cx + dx, cy - 4), 4)
        pygame.draw.arc(s, CYAN, (cx - 12, cy - 2, 24, 16), math.pi * 1.15, math.pi * 1.85, 2)

    def draw_left(self, s):
        panel(s, (15, 70, 185, 590), BLUE)
        text(s, "SIMRAN'S INBOX", font(15, True), CYAN, (107, 95), center=True)
        pygame.draw.line(s, (158, 192, 207), (30, 115), (185, 115))
        for i, name in enumerate(SIDEBAR):
            r = pygame.Rect(27, 130 + i * 46, 161, 38)
            if i == 0:
                pygame.draw.rect(s, (230, 235, 240), r, border_radius=6)
                pygame.draw.rect(s, CYAN, r, 2, border_radius=6)
                unread = 1 if self.state in ("INBOX", "INVESTIGATION", "CLUES_COMPLETE") else 0
                if unread:
                    pygame.draw.circle(s, RED, (r.right - 20, r.centery), 10)
                    text(s, "1", font(13, True), WHITE, (r.right - 20, r.centery), center=True)
            text(s, name, font(17, i == 0), WHITE if i == 0 else GREY, (r.x + 14, r.y + 9))

    def draw_right(self, s):
        inv = self.state == "INVESTIGATION"
        done = self.state == "CLUES_COMPLETE"
        panel(s, (915, 70, 350, 300), CYAN)
        self.avatar(s, 965, 125)
        text(s, "ATHENA", font(24, True), CYAN, (1010, 102))
        text(s, "Virtual Security Assistant", font(14), GREY, (1010, 132))
        pygame.draw.line(s, (158, 192, 207), (930, 172), (1250, 172))
        paragraph(s, self.ath_text, font(17), WHITE, 932, 182, 318, int(self.ath_t * 55), 22)
        panel(s, (915, 382, 350, 278), BLUE)
        text(s, "MISSION OBJECTIVE", font(16, True), CYAN, (932, 392))
        paragraph(s, "OBJECTIVE: Investigate Simran's Funstagram security alert and identify three suspicious "
                  "clues that indicate a phishing attempt.", font(14), WHITE, 932, 416, 318, lh=18)
        n = self.clues.count
        text(s, f"CLUES FOUND: {n}/3", font(20, True), GREEN if n else WHITE, (932, 520))
        for i in range(3):                                   # chips stay generic until the clue is found
            r = pygame.Rect(932 + i * 108, 552, 100, 30)
            found = i < n
            key = self.clues.found[i] if found else None
            pygame.draw.rect(s, (212, 242, 226) if found else (230, 231, 233), r, border_radius=6)
            pygame.draw.rect(s, GREEN if found else (177, 184, 199), r, 2, border_radius=6)
            text(s, CLUES[key]["label"] if found else f"Clue {i + 1}", font(14, True), GREEN if found else GREY,
                 r.center, center=True)
        left = 3 - n
        text(s, f"{left} clue{'s' if left != 1 else ''} remaining" if left else "All clues found!", font(14), GREY, (932, 585))
        if inv:
            self.btn_hint.draw(s)
            text(s, f"Hints used: {self.clues.hints_used}", font(14), GREY, (1100, 617))
        elif done:
            text(s, "Investigation complete", font(15, True), GREEN, (932, 615))

    # ---- master draw
    def draw(self):
        s = self.canvas
        s.blit(self.bg, (0, 0))
        for x, y, _ in self.particles:
            pygame.draw.rect(s, (158, 192, 207), (x, y, 2, 2))
        s.blit(self.scanline, (0, (self.clock_t * 90) % H))
        getattr(self, "draw_" + self.state.lower())(s)
        if self.flash > 0:
            f = pygame.Surface((W, H), pygame.SRCALPHA)
            f.fill((255, 0, 30, int(60 * self.flash)))
            s.blit(f, (0, 0))
        if self.fade > 0:
            f = fade_surface(self.fade)
            s.blit(f, (0, 0))

    # ---- intro: Simran's bedroom in the evening
    def draw_intro(self, s):
        t = self.clock_t
        s.blit(self.room, (0, 0))
        s.blit(self.cone, (0, 0))
        scr = pygame.Rect(725, 185, 230, 132)
        glow = pygame.Surface((scr.w + 80, scr.h + 80), pygame.SRCALPHA)
        for i, a in ((40, 12), (25, 18), (12, 26)):
            pygame.draw.rect(glow, (60, 140, 255, int(a * (0.8 + 0.2 * math.sin(t * 2)))),
                             pygame.Rect(40 - i, 40 - i, scr.w + 2 * i, scr.h + 2 * i), border_radius=12)
        s.blit(glow, (scr.x - 40, scr.y - 40))
        pygame.draw.rect(s, (230, 232, 235), scr)                          # laptop screen: social feed + email
        pygame.draw.rect(s, (180, 196, 234), (scr.x, scr.y, scr.w, 18))
        for i in range(4):
            pygame.draw.rect(s, (233, 235, 240), (scr.x + 10, scr.y + 28 + i * 24, 150 - i * 12, 14), border_radius=3)
            pygame.draw.circle(s, (192, 203, 230), (scr.right - 22, scr.y + 35 + i * 24), 7)
        bx, by = scr.right - 16, scr.y + 9                              # pulsing notification badge
        pygame.draw.circle(s, RED, (bx, by), 8 + int(2 * math.sin(t * 6)))
        text(s, "3", font(11, True), WHITE, (bx, by), center=True)
        warm = pygame.Surface((W, H), pygame.SRCALPHA)
        warm.fill((255, 200, 120, 10))
        s.blit(warm, (0, 0))
        la = int(255 * ease((t - 1.0) / 1.2))                           # logo appears after the fade-in
        text(s, "PROJECT ATHENA", font(46, True), (158, 199, 215), (643, 38), center=True, alpha=la)
        text(s, "PROJECT ATHENA", font(46, True), WHITE, (640, 36), center=True, alpha=la)
        if self.t > INTRO_TYPE_START - 0.5:
            panel(s, (50, 428, 1180, 205), CYAN, alpha=215)
            n, y = int((self.t - INTRO_TYPE_START) * 45), 442
            for txt, col, size, bold in INTRO_PARAS:
                if n <= 0:
                    break
                y = paragraph(s, txt, font(size, bold), col, 76, y, 1130, n) + 8
                n -= len(txt)
        if self.intro_done():
            self.btn_open.draw(s)

    # ---- inbox list with the arriving email
    def draw_inbox(self, s):
        self.draw_bars(s)
        self.draw_left(s)
        self.draw_right(s)
        pulse = 0.5 + 0.5 * math.sin(self.clock_t * 3)
        panel(s, (210, 70, 690, 590), CYAN, glow=0.4 + 0.3 * pulse)       # subtle inbox glow
        text(s, "INBOX", font(24, True), WHITE, (232, 88))
        unread = 1 if self.t > 0.8 else 0
        text(s, f"{unread} unread" if unread else "checking for new mail...", font(15), AMBER if unread else GREY, (330, 97))
        pygame.draw.line(s, (158, 192, 207), (226, 135), (884, 135))
        for i, (who, subj, when) in enumerate(INBOX_ROWS):
            r = self.inbox_row(i)
            if i == 0:
                k = ease((self.t - 0.8) / 0.6)                            # new email slides in
                if k <= 0:
                    a = int(20 + 20 * pulse)
                    pygame.draw.rect(s, (30, 50, 90, a), r, 1, border_radius=8)
                    ang = self.clock_t * 6
                    pygame.draw.arc(s, CYAN, (r.centerx - 12, r.centery - 12, 24, 24), ang, ang + 4, 3)
                    continue
                r = r.move(0, int(-70 * (1 - k)))
                if self.t - 0.8 < 0.05:
                    self.snd.play("scan")
            hover = r.collidepoint(self.mouse) and (i == 0 or True)
            new = i == 0
            fill = (230, 233, 237) if new else (230, 231, 233)
            pygame.draw.rect(s, tuple(min(255, c + (12 if hover else 0)) for c in fill), r, border_radius=8)
            pygame.draw.rect(s, (CYAN if new else (233, 235, 239)), r, 2, border_radius=8)
            if new:
                g = pygame.Surface((r.w + 16, r.h + 16), pygame.SRCALPHA)
                pygame.draw.rect(g, (*CYAN, int(30 + 50 * pulse)), g.get_rect(), 3, border_radius=12)
                s.blit(g, (r.x - 8, r.y - 8))
            pygame.draw.circle(s, (150, 60, 200) if new else (180, 192, 215), (r.x + 32, r.centery), 20)
            text(s, who[0], font(20, True), WHITE, (r.x + 32, r.centery), center=True)
            text(s, who, font(17, new), WHITE, (r.x + 68, r.y + 9))
            text(s, subj, font(15, new), LIGHT if new else GREY, (r.x + 68, r.y + 33))
            text(s, when, font(14), GREY, (r.right - 90, r.y + 10))
            if new:
                pygame.draw.rect(s, RED, (r.right - 66, r.y + 32, 50, 20), border_radius=10)
                text(s, "NEW", font(12, True), WHITE, (r.right - 41, r.y + 42), center=True)
        text(s, "Click the new email to open it.", font(15), GREY, (232, 628))

    # ---- the email itself
    def draw_investigation(self, s):
        self.draw_bars(s)
        self.draw_left(s)
        self.draw_right(s)
        self.draw_email(s)
        hot = [z for z in self.zones if z.rect.collidepoint(self.mouse)]
        if hot and self.state == "INVESTIGATION":                      # magnifying-glass cursor
            mx, my = int(self.mouse[0]) + 18, int(self.mouse[1]) + 18
            pygame.draw.circle(s, WHITE, (mx, my), 8, 2)
            pygame.draw.line(s, WHITE, (mx + 6, my + 6), (mx + 13, my + 13), 3)

    def draw_clues_complete(self, s):
        self.draw_investigation(s)
        r = pygame.Rect(226, 526, 648, 124)                              # success banner; email stays visible
        k = ease(self.done_t / 0.5)
        sweep = ease(self.done_t / 1.2)                                  # green scan line over the email
        if sweep < 1:
            g = pygame.Surface((690, 24), pygame.SRCALPHA)
            g.fill((*GREEN, int(110 * (1 - sweep))))
            s.blit(g, (210, 70 + int(560 * sweep)))
        panel(s, r.move(0, int(40 * (1 - k))), GREEN, alpha=250, glow=0.8 + 0.5 * math.sin(self.clock_t * 4))
        r = r.move(0, int(40 * (1 - k)))
        text(s, "ALL SUSPICIOUS CLUES FOUND!", font(22, True), GREEN, (r.centerx, r.y + 20), center=True)
        paragraph(s, "Athena: Excellent work, Simran! You've identified the warning signs of a phishing email.",
                  font(15), WHITE, r.x + 18, r.y + 40, r.w - 36, int(self.done_t * 60), 20)
        self.btn_continue.rect.center = (r.centerx, r.bottom - 26)
        self.btn_continue.draw(s)

    def draw_email(self, s):
        E, f = EMAIL, font(16)
        done = self.state == "CLUES_COMPLETE"
        panel(s, (210, 70, 690, 590), GREEN if done else CYAN, glow=0.5 + 0.4 * math.sin(self.clock_t * 3))
        # header
        text(s, E["subject"], font(24, True), WHITE, (238, 86))
        rw = font(15).size(E["received"])[0]
        text(s, E["received"], font(15), GREY, (874 - rw, 92))
        pygame.draw.circle(s, (150, 60, 200), (262, 160), 24)
        text(s, "F", font(26, True), WHITE, (262, 160), center=True)
        text(s, E["display_name"], font(19, True), WHITE, (305, 131))
        text(s, f"<{E['address']}>", f, GREY, (305, 161))
        pygame.draw.line(s, (158, 192, 207), (226, 192), (884, 192))
        # highlight layer
        for z in self.zones:
            self.draw_zone_bg(s, z)
        # text layer
        text_for = {"greeting": E["greeting"], "line1": E["line1"], "threat": E["threat"], "line2": E["line2"]}
        for z in self.zones:
            if z.key in text_for:
                paragraph(s, text_for[z.key], f, LIGHT, z.rect.x + 12, z.rect.y + 5, BODY_W, lh=21)
            elif z.key == "sign":
                text(s, E["sign"].split("\n")[0], f, LIGHT, (z.rect.x + 12, z.rect.y + 4))
                text(s, E["sign"].split("\n")[1], f, LIGHT, (z.rect.x + 12, z.rect.y + 26))
        # fake verify button (never opens anything) + link preview
        v = self.zone("verify")
        shake = int(8 * math.sin(self.clock_t * 50) * self.shake)
        vr = v.rect.move(shake, 0)
        col = (200, 40, 55) if v.flash > 0.3 and v.flash_col == RED else (78, 108, 232)
        pygame.draw.rect(s, tuple(min(255, c + int(25 * v.h)) for c in col), vr, border_radius=10)
        text(s, E["link_label"], font(17, True), (255, 255, 255), vr.center, center=True)
        u = self.zone("link_url")
        pygame.draw.rect(s, (230, 231, 233), u.rect, border_radius=6)
        pygame.draw.rect(s, (177, 188, 207), u.rect, 1, border_radius=6)
        text(s, "Link preview:", font(13), GREY, (u.rect.x + 10, u.rect.y + 8))
        text(s, E["link_url"], font(14), CYAN, (u.rect.x + 112, u.rect.y + 7))
        self.draw_zone_bg(s, u, border_only=True)
        # checkmarks outside the text for found clues
        for key in self.clues.found:
            zs = [z for z in self.zones if z.clue == key]
            cy = sum(z.rect.centery for z in zs) // len(zs)
            draw_check(s, 862, cy)
        # message panel (explanations / warnings)
        if not done:
            r = pygame.Rect(226, 586, 648, 64)
            panel(s, r, self.msg_col, alpha=225, glow=0.3)
            paragraph(s, self.msg, font(15), WHITE if self.msg_col != GREY else GREY, r.x + 14, r.y + 8, 620,
                      int(self.msg_t * 100), 19)

    def draw_zone_bg(self, s, z, border_only=False):
        """Hover = cyan glow, found clue = green, wrong pick = yellow flash, fake button = red flash."""
        if z.key == "verify":
            return
        found = z.clue in self.clues.found if z.clue else False
        col, a = None, 0
        if found:
            col, a = GREEN, 45 + int(60 * z.flash)
        elif z.flash > 0:
            col, a = z.flash_col, int(90 * z.flash)
        elif z.h > 0.02:
            col, a = CYAN, int(40 * z.h)
        if col is None:
            return
        if not border_only:
            g = pygame.Surface(z.rect.size, pygame.SRCALPHA)
            pygame.draw.rect(g, (*col, a), g.get_rect(), border_radius=8)
            s.blit(g, z.rect)
        pygame.draw.rect(s, col, z.rect, 2 if (found or z.flash > 0 or z.h > 0.3) else 1, border_radius=8)

    # ---- decision + feedback
    def draw_decision(self, s):
        self.draw_bars(s)
        panel(s, (160, 75, 960, 590), CYAN, glow=0.4 + 0.2 * math.sin(self.clock_t * 3))
        text(s, "ATHENA SECURITY ALERT", font(36, True), RED, (640, 118), center=True)
        text(s, "Simran has identified a suspicious Funstagram security email. What should she do next?",
             font(18), WHITE, (640, 170), center=True)
        text(s, "Choose carefully.", font(14), GREY, (640, 198), center=True)
        for c in self.cards:
            c.draw(s)
        self.avatar(s, 215, 590, 24)
        paragraph(s, "Athena: " + self.ath_text, font(17), WHITE, 265, 568, 810, int(self.ath_t * 55), 24)

    def draw_feedback(self, s):
        self.draw_bars(s)
        ok = self.choice == CORRECT
        col = GREEN if ok else RED
        panel(s, (190, 75, 900, 590), col, glow=0.6 + 0.4 * math.sin(self.clock_t * 3))
        if ok:
            text(s, "CORRECT! PHISHING AVOIDED", font(38, True), GREEN, (640, 125), center=True)
            text(s, "ACCOUNT SAFETY VERIFIED", font(24, True), CYAN, (640, 172), center=True)
            paragraph(s, "Athena: " + self.ath_text, font(18), WHITE, 235, 212, 810, int(self.ath_t * 55), 26)
            text(s, "SAFETY CHECKLIST", font(18, True), CYAN, (235, 372))
            for i, item in enumerate(CHECKLIST):
                y = 406 + i * 32
                k = ease((self.t - 1.5 - i * 0.4) / 0.4)
                pygame.draw.circle(s, GREEN, (252, y + 10), 10, 2)
                if k > 0:
                    pygame.draw.lines(s, GREEN, False, [(246, y + 10), (251, y + 15), (259, y + 5)], 3)
                text(s, item, font(17), WHITE, (275, y), alpha=int(80 + 175 * k))
            self.btn_complete.draw(s)
        else:
            text(s, "SECURITY RISK", font(40, True), RED, (640, 135), center=True)
            paragraph(s, WRONG.get(self.choice, ""), font(22), WHITE, 240, 220, 800, lh=32)
            text(s, "Your three identified clues are kept - reconsider the question.", font(16), GREY, (640, 470), center=True)
            self.btn_retry.draw(s)

    def draw_complete(self, s):
        self.draw_bars(s)
        text(s, "LEVEL 05 COMPLETED", font(40, True), GREEN, (640, 92), center=True)
        text(s, "PHISHING \u2014 SPOT THE FAKE", font(22, True), CYAN, (640, 130), center=True)
        text(s, "PHISHING ATTEMPT AVOIDED", font(20, True), WHITE, (640, 158), center=True)
        panel(s, (50, 180, 560, 440), GREEN)
        text(s, "MISSION REPORT", font(19, True), CYAN, (72, 194))
        rows = ["Suspicious clues identified: 3/3", "Suspicious sender identified", "Suspicious link avoided",
                "Urgent threat recognized", "Correct response selected", "Mission status: COMPLETE"]
        for i, r in enumerate(rows):
            draw_check(s, 82, 240 + i * 28, 9)
            text(s, r, font(17, i in (0, 5)), WHITE, (102, 231 + i * 28))
        paragraph(s, "Simran successfully investigated the suspicious Funstagram email, identified the phishing clues, "
                  "avoided the fraudulent link, and independently checked her account through the official app.",
                  font(15), LIGHT, 72, 410, 520, lh=21)
        ach = pygame.Rect(70, 530, 520, 70)                              # achievement banner (no XP system)
        panel(s, ach, AMBER, alpha=200, glow=0.6 + 0.4 * math.sin(self.clock_t * 3))
        pygame.draw.circle(s, AMBER, (ach.x + 38, ach.centery), 24)
        draw_star(s, ach.x + 38, ach.centery, 17, (110, 70, 0))
        text(s, "ACHIEVEMENT UNLOCKED:", font(15), WHITE, (ach.x + 80, ach.y + 14))
        text(s, "PHISHING DETECTOR", font(24, True), AMBER, (ach.x + 80, ach.y + 34))
        panel(s, (630, 180, 600, 440), CYAN)
        text(s, "WHAT YOU LEARNED", font(19, True), CYAN, (652, 194))
        y = 234
        for i, p in enumerate(LEARNING, 1):
            y = paragraph(s, f"{i}. {p}", font(16), WHITE, 652, y, 560, lh=22) + 14
        self.btn_return.draw(s)

    def draw_menu(self, s):
        self.draw_bars(s)
        self.avatar(s, 640, 190, 44)
        text(s, "LEVEL 05 COMPLETE", font(38, True), GREEN, (640, 290), center=True)
        text(s, "Athena is standing by for the next mission briefing...", font(18), GREY, (640, 340), center=True)
        text(s, "(Integration point: load Level 06 here)", font(14), (130, 140, 165), (640, 365), center=True)
        self.btn_replay.draw(s)
        self.btn_quit.draw(s)

    # ---- main loop
    def run(self):
        clock = pygame.time.Clock()
        while True:
            dt = min(clock.tick(FPS) / 1000, 0.05)
            self.mouse = self.to_canvas(pygame.mouse.get_pos())
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
                    raise BackToHub()
                elif e.type == pygame.KEYDOWN and e.key == pygame.K_m:
                    self.toggle_sound()
                elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1 and self.next is None:
                    self.on_down(self.to_canvas(e.pos))
            self.update(dt)
            self.draw()
            self.present()

if __name__ == "__main__":
    try:
        Game().run()
    except BackToHub:            # ESC / EXIT MISSION when this file is run on its own
        pygame.quit()
    except pygame.error as exc:
        print("Pygame error:", exc)
        sys.exit(1)

import pygame
import random
import sys

# Initialize Pygame
pygame.init()
pygame.font.init()

# Game Window Dimensions
WIDTH, HEIGHT = 1100, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("RAGEBAIT STREAMER TYCOON: HARDCORE")
clock = pygame.time.Clock()

# Color Palette
COLOR_BG = (8, 8, 10)
COLOR_PANEL = (18, 18, 22)
COLOR_CARD = (26, 26, 32)
COLOR_TEXT = (244, 244, 245)
COLOR_MUTED = (113, 113, 122)
COLOR_PURPLE = (168, 85, 247)
COLOR_GOLD = (234, 179, 8)
COLOR_RAGE = (239, 68, 68)
COLOR_STRIKE = (249, 115, 22)
COLOR_CASH = (34, 197, 94)
COLOR_CLIPS = (59, 130, 246)

# Fonts
FONT_SMALL = pygame.font.SysFont("Courier New", 14, bold=True)
FONT_MED = pygame.font.SysFont("Arial", 16, bold=True)
FONT_LARGE = pygame.font.SysFont("Arial", 22, bold=True)
FONT_HEADER = pygame.font.SysFont("Impact", 42)

# Game States
ST_INTRO = 0
ST_LIVE = 1
ST_BAN = 2
ST_RETIRED = 3

# Action Cards Pool
STUNT_POOL = [
    {"title": "Cereal Crime", "desc": "Pour boiling energy drink into Cocoa Puffs.", "type": "RAGE", "val": 20, "risk": 8, "cost": 0},
    {"title": "Retro Destruction", "desc": "Snap a rare mint PS1 disc in half on camera.", "type": "RAGE", "val": 40, "risk": 18, "cost": 60},
    {"title": "Fake Ukulele Tears", "desc": "Sigh heavily, play 3 awful chords to apologize.", "type": "ANTI_STRIKE", "val": 0, "risk": -30, "cost": 40},
    {"title": "Ghost Argue", "desc": "Scream at a completely fictional chat troll.", "type": "CLIPS", "val": 120, "risk": 12, "cost": 20},
    {"title": "GPU Mayo Wash", "desc": "Slather an active RTX 4090 in thick mayonnaise.", "type": "RAGE", "val": 75, "risk": 35, "cost": 300},
    {"title": "Broth Tub Physics", "desc": "Explain quantum mechanics wrong from beef broth.", "type": "CLIPS", "val": 350, "risk": 28, "cost": 180}
]

CHAT_TEMPLATES = [
    "BRO IS AFK?? CHECK HIS PULSE",
    "Booooring. Unsubbing.",
    "LITERALLY RESKINNED CONTENT",
    "MODS BAN THIS PSYCHO NOW",
    "He's running out of ideas lmao",
    "My blood pressure is spiking",
    "Reporting this stream for terrorism",
    "Mass reporting active right now boys!"
]

USERNAMES = ["Xavier_Cyrus", "TwitchCop_9", "KEKW_Andy", "SigmaGrind", "ClipFarmer", "MutedUser_1", "BoomerBob"]

class GameEngine:
    def __init__(self):
        self.state = ST_INTRO
        self.cash = 100.0  # Give them some starting capital to make choices
        self.total_clips = 0
        self.viewers = 20
        
        self.rage_level = 40.0
        self.strike_level = 0.0
        
        self.chat_messages = [
            {"user": "Mod_Karen", "msg": "Keep chat civil guys..."},
            {"user": "GamerX", "msg": "Streamer is unhinged today"}
        ]
        
        self.upgrades = [
            {"id": "mic", "name": "Lip-Smack Desk Mic", "cost": 150, "level": 0, "desc": "Amplifies heavy mouth breathing.", "mod": 0.2},
            {"id": "tts", "name": "AI Smug Text-To-Speech", "cost": 500, "level": 0, "desc": "Reads bait donations out loud.", "mod": 0.3},
            {"id": "vpn", "name": "Layer-7 Proxy VPN", "cost": 1200, "level": 0, "desc": "Slashes automated report detection.", "mod": 0.25}
        ]
        
        self.floating_texts = []
        self.active_stunts = []
        self.cycle_stunts()
        
        self.card_rects = []
        self.upgrade_rects = []
        self.clicker_rect = pygame.Rect(120, 200, 200, 100)
        
        # Hardcore Mechanics
        self.event_timer = 300  # Random crisis trigger ticks
        self.current_event_text = "STREAM STATUS: ONLINE & TOXIC"

    def cycle_stunts(self):
        pool = list(STUNT_POOL)
        self.active_stunts = random.sample(pool, 3)

    def push_chat(self, text, color_override=None):
        user = random.choice(USERNAMES)
        self.chat_messages.append({"user": user, "msg": text, "color": color_override})
        if len(self.chat_messages) > 14:
            self.chat_messages.pop(0)

    def spawn_float(self, text, x, y, color):
        self.floating_texts.append({"text": text, "x": x, "y": y, "life": 50, "color": color})

    def update(self):
        if self.state != ST_LIVE:
            return

        # Upgrades Modifiers Calculation
        rage_mod = 1.0 + (self.upgrades[0]["level"] * self.upgrades[0]["mod"]) + (self.upgrades[1]["level"] * self.upgrades[1]["mod"])
        strike_mod = max(0.15, 1.0 - (self.upgrades[2]["level"] * self.upgrades[2]["mod"]))

        # 1. ANTI-AFK PUNISHMENT: Extreme Rage Decay
        # The higher your viewer count, the faster they get bored if you don't act.
        decay_speed = 0.08 + (self.viewers * 0.001)
        self.rage_level = max(0.0, self.rage_level - decay_speed)

        # 2. INTENSITY CASH SCALING & DEAD STREAM PENALTY
        if self.rage_level > 10:
            # Making money depends entirely on keeping the rage alive
            self.cash += (self.viewers * 0.015) * (self.rage_level / 50.0)
        else:
            # Dead stream means you lose money due to server overhead and mass unsubs
            self.cash -= 0.25
            self.viewers = max(5, self.viewers - 1)
            if random.random() < 0.02:
                self.spawn_float("SERVER COSTS: -$0.25", 220, 150, COLOR_RAGE)

        # 3. SCALING DIFFICULTY: Wealth attracts hate reports (Passive Strike Generation)
        # Sitting on a mountain of cash automatically builds heat.
        passive_heat = (self.cash * 0.0008) * strike_mod
        self.strike_level = min(100.0, self.strike_level + passive_heat)
        
        # Micro natural strike cooling down over time
        if self.strike_level > 0 and self.rage_level < 20:
            self.strike_level -= 0.02

        # Chat Engine Updates
        if random.random() < 0.05:
            if self.rage_level < 15:
                self.push_chat("LITERALLY RESKINNED CONTENT... AFK AND BORING", COLOR_MUTED)
            else:
                self.push_chat(random.choice(CHAT_TEMPLATES))
                
            # Clips generation requires high rage, no free clips for doing nothing
            if self.rage_level > 40 and random.random() < 0.3:
                clips_spawned = int(self.viewers * 0.08) + 1
                self.total_clips += clips_spawned
                self.cash += clips_spawned * 0.50

        # 4. RANDOM CRISIS EVENTS ENGINE
        self.event_timer -= 1
        if self.event_timer <= 0:
            self.trigger_random_crisis()
            self.event_timer = random.randint(400, 700)

        # Update Floating Analytics Nodes
        for f in self.floating_texts[:]:
            f["y"] -= 1
            f["life"] -= 1
            if f["life"] <= 0:
                self.floating_texts.remove(f)

        # Lose/Win Boundaries
        if self.strike_level >= 100 or self.cash <= -50:
            self.state = ST_BAN
        if self.cash >= 25000:
            self.state = ST_RETIRED

    def trigger_random_crisis(self):
        roll = random.random()
        if roll < 0.35:
            self.current_event_text = "EVENT: BOT-NET SPAM ATTACK (STRIKES UP!)"
            self.strike_level = min(100.0, self.strike_level + 15)
            self.push_chat("!!! WARNING: INVALID TRAFFIC INFLUX DETECTED !!!", COLOR_STRIKE)
        elif roll < 0.70:
            self.current_event_text = "EVENT: STREAM SNIPER DDoS (VIEWERS DROPPED)"
            self.viewers = max(5, int(self.viewers * 0.4))
            self.push_chat("Framerates dropping! Chat lags out!", COLOR_RAGE)
        else:
            self.current_event_text = "EVENT: VIRAL TWITTER TREAD (HYPER OUTRAGE BONUS)"
            self.rage_level = min(100.0, self.rage_level + 35)
            self.viewers += 40
            self.push_chat("WE ARE TRENDING ON THE TIMELINE BOYS!", COLOR_CASH)

    def trigger_stunt(self, stunt, mx, my):
        if self.cash < stunt["cost"]:
            self.spawn_float("BANKRUPT FOR THIS CHOICE!", mx, my, COLOR_RAGE)
            return

        self.cash -= stunt["cost"]
        rage_mod = 1.0 + (self.upgrades[0]["level"] * self.upgrades[0]["mod"]) + (self.upgrades[1]["level"] * self.upgrades[1]["mod"])
        strike_mod = max(0.15, 1.0 - (self.upgrades[2]["level"] * self.upgrades[2]["mod"]))

        if stunt["type"] == "RAGE":
            gained = stunt["val"] * rage_mod
            self.rage_level = min(100.0, self.rage_level + gained)
            influx = int(gained * 2.5)
            self.viewers += influx
            self.spawn_float(f"+{int(gained)}% OUTRAGE", mx, my - 20, COLOR_RAGE)
            self.spawn_float(f"+{influx} ENEMIES IN CHAT", mx, my, COLOR_CLIPS)
        elif stunt["type"] == "CLIPS":
            gained_clips = int(stunt["val"] * (1.0 + self.rage_level / 100.0))
            self.total_clips += gained_clips
            payout = gained_clips * 1.2
            self.cash += payout
            self.spawn_float(f"+{gained_clips} BAIT CLIPS", mx, my - 20, COLOR_CLIPS)
            self.spawn_float(f"+${payout:.2f} NET PAYMENT", mx, my, COLOR_CASH)
        elif stunt["type"] == "ANTI_STRIKE":
            clean = stunt["risk"] * (1.0 / strike_mod)  # Apologies work less if your VPN is bad
            self.strike_level = max(0.0, self.strike_level + clean)
            self.spawn_float("STRIKES FORCED DOWN", mx, my, COLOR_CASH)
            self.push_chat("L stream, bro is crying for mercy", COLOR_MUTED)

        if stunt["risk"] > 0 and stunt["type"] != "ANTI_STRIKE":
            self.strike_level += stunt["risk"] * strike_mod

        self.cycle_stunts()

    def buy_upgrade(self, upg, mx, my):
        if self.cash >= upg["cost"]:
            self.cash -= upg["cost"]
            upg["level"] += 1
            upg["cost"] = int(upg["cost"] * 1.9)
            self.spawn_float("RIG UPGRADED!", mx, my, COLOR_CASH)
        else:
            self.spawn_float("LACKING CAPITAL", mx, my, COLOR_RAGE)

    def manual_click(self, mx, my):
        # Spamming clicks keeps the floor alive but adds subtle strike risk
        if self.cash <= -40: return
        rage_mod = 1.0 + (self.upgrades[0]["level"] * self.upgrades[0]["mod"]) + (self.upgrades[1]["level"] * self.upgrades[1]["mod"])
        self.rage_level = min(100.0, self.rage_level + (2.5 * rage_mod))
        self.cash += 0.40
        self.spawn_float("+$0.40 Micro-Donation", mx, my, COLOR_CASH)
        if random.random() < 0.25:
            self.strike_level += 0.8

    def restart(self):
        self.__init__()
        self.state = ST_LIVE

game = GameEngine()

# Core Pygame UI Render Loop Engine
while True:
    mx, my = pygame.mouse.get_pos()
    click_event = False
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            click_event = True

    # 1. INTRO DISPLAY
    if game.state == ST_INTRO:
        screen.fill(COLOR_BG)
        txt = FONT_HEADER.render("RAGEBAIT STREAMER TYCOON: HARDCORE", True, COLOR_RAGE)
        screen.blit(txt, (WIDTH//2 - txt.get_width()//2, 180))
        
        sub1 = FONT_LARGE.render("AFK farming is banned. Inactivity drops outrage and defaults your server costs.", True, COLOR_TEXT)
        sub2 = FONT_MED.render("The wealthier you get, the faster automated moderation bots scan and track your IP address.", True, COLOR_MUTED)
        sub3 = FONT_LARGE.render("GOAL: Cash out $25,000 before you are thrown offline permanently.", True, COLOR_GOLD)
        
        screen.blit(sub1, (WIDTH//2 - sub1.get_width()//2, 280))
        screen.blit(sub2, (WIDTH//2 - sub2.get_width()//2, 320))
        screen.blit(sub3, (WIDTH//2 - sub3.get_width()//2, 380))
        
        btn_rect = pygame.Rect(WIDTH//2 - 150, 480, 300, 50)
        pygame.draw.rect(screen, COLOR_RAGE, btn_rect, border_radius=8)
        btn_txt = FONT_MED.render("ENGAGE LIVESTREAM RIG", True, COLOR_BG)
        screen.blit(btn_txt, (btn_rect.x + (btn_rect.w//2 - btn_txt.get_width()//2), btn_rect.y + 15))
        
        if click_event and btn_rect.collidepoint(mx, my):
            game.state = ST_LIVE

    # 2. LIVING SIMULATOR CORE
    elif game.state == ST_LIVE:
        game.update()
        screen.fill(COLOR_BG)
        
        # Upper Main Statistics Dashboard Panel
        pygame.draw.rect(screen, COLOR_PANEL, (20, 15, 1060, 65), border_radius=8)
        cash_color = COLOR_CASH if game.cash >= 0 else COLOR_RAGE
        cash_t = FONT_LARGE.render(f"NET WALLET: ${game.cash:.2f}", True, cash_color)
        clip_t = FONT_LARGE.render(f"VIRAL CLIPS: {game.total_clips}", True, COLOR_CLIPS)
        view_t = FONT_LARGE.render(f"ENGAGED HATERS: {game.viewers}", True, COLOR_PURPLE)
        screen.blit(cash_t, (40, 33))
        screen.blit(clip_t, (450, 33))
        screen.blit(view_t, (780, 33))

        # Left Column Control Frame 
        pygame.draw.rect(screen, COLOR_PANEL, (20, 100, 400, 390), border_radius=8)
        lbl_c = FONT_MED.render(game.current_event_text, True, COLOR_GOLD)
        screen.blit(lbl_c, (40, 120))
        
        # Macro Interactive Smash Target Box
        hvr_c = game.clicker_rect.collidepoint(mx, my)
        pygame.draw.rect(screen, (55, 20, 25) if hvr_c else (30, 12, 15), game.clicker_rect, border_radius=8)
        pygame.draw.rect(screen, COLOR_RAGE, game.clicker_rect, width=2, border_radius=8)
        c_txt1 = FONT_MED.render("CLICK: MOUTH SMACKS", True, COLOR_TEXT)
        c_txt2 = FONT_SMALL.render("STOPS PASSIVE OUTRAGE DECAY", True, COLOR_MUTED)
        screen.blit(c_txt1, (game.clicker_rect.x + (game.clicker_rect.w//2 - c_txt1.get_width()//2), game.clicker_rect.y + 30))
        screen.blit(c_txt2, (game.clicker_rect.x + (game.clicker_rect.w//2 - c_txt2.get_width()//2), game.clicker_rect.y + 55))
        
        if click_event and hvr_c:
            game.manual_click(mx, my)

        # Dangerous Custom Parameter Bar Trackers
        screen.blit(FONT_MED.render("STREAM OUTRAGE INTENSITY (DECAYING!)", True, COLOR_TEXT), (40, 340))
        pygame.draw.rect(screen, COLOR_CARD, (40, 365, 360, 24), border_radius=4)
        if game.rage_level > 0:
            pygame.draw.rect(screen, COLOR_RAGE, (40, 365, int(360 * (game.rage_level/100)), 24), border_radius=4)
        screen.blit(FONT_SMALL.render(f"{int(game.rage_level)}% Clout Energy", True, COLOR_TEXT), (150, 369))

        screen.blit(FONT_MED.render("AUTOMATED REPORT SCANNERS (SCALES WITH WEALTH)", True, COLOR_TEXT), (40, 410))
        pygame.draw.rect(screen, COLOR_CARD, (40, 435, 360, 24), border_radius=4)
        if game.strike_level > 0:
            pygame.draw.rect(screen, COLOR_STRIKE, (40, 435, int(360 * (game.strike_level/100)), 24), border_radius=4)
        screen.blit(FONT_SMALL.render(f"{int(game.strike_level)}% Detection Threshold", True, COLOR_BG), (80, 439))

        # Center Column Frame: High Stakes Stunt Board Grid
        screen.blit(FONT_LARGE.render("DEPLOY BROADCAST OUTRAGE EVENTS", True, COLOR_PURPLE), (450, 105))
        game.card_rects = []
        for idx, stunt in enumerate(game.active_stunts):
            cx, cy, cw, ch = 450, 140 + (idx * 115), 340, 100
            c_rect = pygame.Rect(cx, cy, cw, ch)
            game.card_rects.append({"rect": c_rect, "stunt": stunt})
            
            hvr_s = c_rect.collidepoint(mx, my)
            pygame.draw.rect(screen, COLOR_CARD, c_rect, border_radius=8)
            pygame.draw.rect(screen, COLOR_PURPLE if hvr_s else COLOR_MUTED, c_rect, width=2, border_radius=8)
            
            screen.blit(FONT_MED.render(stunt["title"], True, COLOR_GOLD), (cx + 15, cy + 12))
            screen.blit(FONT_SMALL.render(stunt["desc"], True, COLOR_TEXT), (cx + 15, cy + 36))
            
            inf = f"Cost: ${stunt['cost']} | Risk Factor: +{stunt['risk']}%"
            screen.blit(FONT_SMALL.render(inf, True, COLOR_MUTED), (cx + 15, cy + 72))
            
            if click_event and hvr_s:
                game.trigger_stunt(stunt, mx, my)

        # Right Column Panel Frame: Dynamic Simulated Chat Stream
        pygame.draw.rect(screen, COLOR_PANEL, (810, 100, 270, 390), border_radius=8)
        screen.blit(FONT_MED.render("LIVE FEED INTEGRATION", True, COLOR_RAGE), (830, 120))
        
        cy_offset = 150
        for m in game.chat_messages:
            col = m.get("color", COLOR_PURPLE) if m.get("color") else COLOR_PURPLE
            u_txt = FONT_SMALL.render(f"{m['user']}: ", True, col)
            m_txt = FONT_SMALL.render(m['msg'], True, COLOR_TEXT)
            screen.blit(u_txt, (830, cy_offset))
            screen.blit(m_txt, (830 + u_txt.get_width(), cy_offset))
            cy_offset += 22

        # Bottom Core Frame Floor Area: Upgrades System Market Stall
        pygame.draw.rect(screen, COLOR_PANEL, (20, 510, 1060, 170), border_radius=8)
        screen.blit(FONT_MED.render("RE-INVEST ILLEGITIMATE AD INCOME INTO HARDWARE UPGRADES", True, COLOR_GOLD), (40, 525))
        
        game.upgrade_rects = []
        for idx, upg in enumerate(game.upgrades):
            ux, uy, uw, uh = 40 + (idx * 345), 555, 325, 110
            u_rect = pygame.Rect(ux, uy, uw, uh)
            game.upgrade_rects.append({"rect": u_rect, "upgrade": upg})
            
            hvr_u = u_rect.collidepoint(mx, my)
            pygame.draw.rect(screen, COLOR_CARD, u_rect, border_radius=6)
            pygame.draw.rect(screen, COLOR_CASH if hvr_u else COLOR_MUTED, u_rect, width=1, border_radius=6)
            
            screen.blit(FONT_MED.render(upg["name"], True, COLOR_TEXT), (ux + 12, uy + 12))
            screen.blit(FONT_SMALL.render(f"Hardware Tier: {upg['level']}", True, COLOR_GOLD), (ux + 12, uy + 34))
            screen.blit(FONT_SMALL.render(upg["desc"], True, COLOR_MUTED), (ux + 12, uy + 56))
            screen.blit(FONT_LARGE.render(f"Upgrade: ${upg['cost']}", True, COLOR_CASH), (ux + 12, uy + 80))
            
            if click_event and hvr_u:
                game.buy_upgrade(upg, mx, my)

        # Draw analytical popping markers overlaying layout elements
        for f in game.floating_texts:
            ft = FONT_SMALL.render(f["text"], True, f["color"])
            screen.blit(ft, (f["x"] - ft.get_width()//2, f["y"]))

    # 3. ENDSTATE CONDITIONAL TERMINATION HANDLER INTERFACES
    elif game.state in [ST_BAN, ST_RETIRED]:
        screen.fill(COLOR_BG)
        if game.state == ST_BAN:
            t = FONT_HEADER.render("TERMINATED: INSTANT PERMANENT IP BAN", True, COLOR_RAGE)
            sub = FONT_LARGE.render("Your metrics zeroed out or automated moderation scripts scrubbed your connection assets.", True, COLOR_TEXT)
        else:
            t = FONT_HEADER.render("THE OUTRAGE KINGPINS ESCAPE SUCCESS", True, COLOR_CASH)
            sub = FONT_LARGE.render("You looted $25,000 from the digital economy before platform management caught your footprint.", True, COLOR_TEXT)
            
        screen.blit(t, (WIDTH//2 - t.get_width()//2, 240))
        screen.blit(sub, (WIDTH//2 - sub.get_width()//2, 320))
        
        score_t = FONT_MED.render(f"Rig Memory Cache Footprint: Accumulated ${game.cash:.2f} ledger totals and {game.total_clips} viral clips.", True, COLOR_MUTED)
        screen.blit(score_t, (WIDTH//2 - score_t.get_width()//2, 370))
        
        r_txt = FONT_LARGE.render("CLICK ANYWHERE TO DISAVOW DATA AND CYCLE BROADCAST IDENTITIES", True, COLOR_GOLD)
        screen.blit(r_txt, (WIDTH//2 - r_txt.get_width()//2, 480))
        
        if click_event:
            game.restart()

    pygame.display.flip()
    clock.tick(60)

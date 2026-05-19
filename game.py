import pygame
import sys
import random

pygame.init()
pygame.font.init()

SCREEN_WIDTH = 1100
SCREEN_HEIGHT = 700
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Ragebait Simulator")
CLOCK = pygame.time.Clock()
FPS = 60

COLOR_BG = (12, 10, 16)         
COLOR_PANEL = (24, 20, 31)      
COLOR_TEXT = (244, 244, 245)    
COLOR_MUTED = (130, 120, 145)   
COLOR_ACCENT = (147, 51, 234)   
COLOR_GOLD = (234, 179, 8)      
COLOR_RAGE = (239, 68, 68)      
COLOR_SUCCESS = (34, 197, 94)   
COLOR_NPC_FACE = (253, 186, 116)

STATE_START = "START"
STATE_PLAYING = "PLAYING"
STATE_WIN = "WIN"
STATE_GAMEOVER = "GAMEOVER"

ALL_ITEMS_POOL = [
    {
        "id": "chocolate", "name": "Chocolate Bar", "color": (115, 68, 41),
        "actions": [
            {"text": "Snap neatly along the lines.", "rage": 8, "suspicion": -35, "tag": "CLEAN", "msg": "NPC nods. 'Thank you.'"},
            {"text": "Lick the side wrapper like a madman.", "rage": 18, "suspicion": 10, "tag": "WET", "msg": "NPC twitches. 'Gross.'"},
            {"text": "Bite aggressively out of the center.", "rage": 26, "suspicion": 30, "tag": "CHAOS", "msg": "NPC veins start popping!"}
        ]
    },
    {
        "id": "ice_cream", "name": "Ice Cream Cone", "color": (244, 143, 177),
        "actions": [
            {"text": "Lick it calmly from the top down.", "rage": 6, "suspicion": -40, "tag": "CLEAN", "msg": "NPC sighs with relief."},
            {"text": "Eat it with a hot metallic soup spoon.", "rage": 19, "suspicion": 15, "tag": "WET", "msg": "NPC squints. 'Why...?'"},
            {"text": "Chomp into it with your front teeth.", "rage": 27, "suspicion": 35, "tag": "CHAOS", "msg": "NPC screams internally!"}
        ]
    },
    {
        "id": "pizza", "name": "Slice of Pizza", "color": (245, 158, 11),
        "actions": [
            {"text": "Fold it and eat it crust-last.", "rage": 7, "suspicion": -30, "tag": "CLEAN", "msg": "NPC enjoys the scenery."},
            {"text": "Eat all cheese off, leave slimy dough.", "rage": 22, "suspicion": 20, "tag": "WET", "msg": "NPC gags. 'Uncultured swine.'"},
            {"text": "Eat it strictly crust-first backwards.", "rage": 26, "suspicion": 30, "tag": "CHAOS", "msg": "NPC: 'Who does that?!'"}
        ]
    },
    {
        "id": "cereal", "name": "Bowl of Cereal", "color": (168, 85, 247),
        "actions": [
            {"text": "Pour cereal first, pour milk second.", "rage": 8, "suspicion": -35, "tag": "CLEAN", "msg": "NPC nods. 'Correct.'"},
            {"text": "Pour milk first, float flakes on top.", "rage": 18, "suspicion": 10, "tag": "WET", "msg": "NPC glares. 'Soggy mess.'"},
            {"text": "Pour orange juice into it instead of milk.", "rage": 28, "suspicion": 40, "tag": "CHAOS", "msg": "NPC gags violently."}
        ]
    },
    {
        "id": "keyboard", "name": "Mechanical Keyboard", "color": (56, 189, 248),
        "actions": [
            {"text": "Type standard programming code cleanly.", "rage": 5, "suspicion": -45, "tag": "CLEAN", "msg": "NPC is content."},
            {"text": "Drip sticky energy drink on the spacebar.", "rage": 23, "suspicion": 20, "tag": "WET", "msg": "NPC winces at the stickiness."},
            {"text": "Pound keys randomly with your skull.", "rage": 27, "suspicion": 35, "tag": "CHAOS", "msg": "NPC jumps back in shock!"}
        ]
    },
    {
        "id": "milk", "name": "Gallon Jug of Milk", "color": (228, 228, 231),
        "actions": [
            {"text": "Pour it cleanly into a glass container.", "rage": 6, "suspicion": -30, "tag": "CLEAN", "msg": "NPC smiles."},
            {"text": "Take a tiny sip, backwash it all back.", "rage": 25, "suspicion": 25, "tag": "WET", "msg": "NPC retches. 'Contaminated!'"},
            {"text": "Cut a hole in the bottom to drink upside down.", "rage": 28, "suspicion": 40, "tag": "CHAOS", "msg": "NPC is hyperventilating!"}
        ]
    },
    {
        "id": "donut", "name": "Glazed Donut", "color": (251, 191, 36),
        "actions": [
            {"text": "Eat it layer by layer starting at the top.", "rage": 7, "suspicion": -30, "tag": "CLEAN", "msg": "NPC approves."},
            {"text": "Squeeze it completely flat like a pancake first.", "rage": 21, "suspicion": 15, "tag": "WET", "msg": "NPC grimaces."},
            {"text": "Unravel it into a single line, lick glaze completely off.", "rage": 28, "suspicion": 35, "tag": "CHAOS", "msg": "NPC gasps."}
        ]
    },
    {
        "id": "smartphone", "name": "Smart Phone", "color": (14, 165, 233),
        "actions": [
            {"text": "Check messages quietly with mute toggled on.", "rage": 5, "suspicion": -35, "tag": "CLEAN", "msg": "NPC pays no mind."},
            {"text": "Type with completely soaked, slimy thumbs.", "rage": 22, "suspicion": 20, "tag": "WET", "msg": "NPC shudders."},
            {"text": "Peel screen protector off halfway, push dust inside.", "rage": 27, "suspicion": 40, "tag": "CHAOS", "msg": "NPC hyperventilates."}
        ]
    },
    {
        "id": "soup", "name": "Can of Hot Soup", "color": (239, 68, 68),
        "actions": [
            {"text": "Pour into a porcelain bowl and use a proper spoon.", "rage": 6, "suspicion": -40, "tag": "CLEAN", "msg": "NPC relaxes."},
            {"text": "Dip your entire hand in to check the thermal state.", "rage": 24, "suspicion": 25, "tag": "WET", "msg": "NPC gags."},
            {"text": "Drink it strictly through an oversized boba straw.", "rage": 28, "suspicion": 35, "tag": "CHAOS", "msg": "NPC looks bewildered."}
        ]
    },
    {
        "id": "book", "name": "Hardcover Novel", "color": (16, 185, 129),
        "actions": [
            {"text": "Read the pages carefully from left to right.", "rage": 5, "suspicion": -35, "tag": "CLEAN", "msg": "NPC feels scholarly."},
            {"text": "Use an oily piece of pepperoni as your bookmark.", "rage": 23, "suspicion": 25, "tag": "WET", "msg": "NPC covers eyes."},
            {"text": "Rip out every page you finish reading immediately.", "rage": 28, "suspicion": 40, "tag": "CHAOS", "msg": "NPC screams. 'SACRILEGE!'"}
        ]
    },
    {
        "id": "chips", "name": "Bag of Potato Chips", "color": (245, 158, 11),
        "actions": [
            {"text": "Open the top seal cleanly, take one chip.", "rage": 7, "suspicion": -30, "tag": "CLEAN", "msg": "NPC nods."},
            {"text": "Lick all the seasoning dust off, return chip to bag.", "rage": 25, "suspicion": 30, "tag": "WET", "msg": "NPC looks horrified."},
            {"text": "Open it upside down from the bottom seal.", "rage": 26, "suspicion": 20, "tag": "CHAOS", "msg": "NPC eye twitches."}
        ]
    },
    {
        "id": "banana_v5", "name": "Yellow Banana", "color": (253, 224, 71),
        "actions": [
            {"text": "Peel it smoothly from the top stem downward.", "rage": 5, "suspicion": -35, "tag": "CLEAN", "msg": "NPC approves."},
            {"text": "Mash it up inside the skin before opening.", "rage": 22, "suspicion": 20, "tag": "WET", "msg": "NPC looks grossed out."},
            {"text": "Bite directly into it sideways with the skin fully on.", "rage": 28, "suspicion": 35, "tag": "CHAOS", "msg": "NPC yells."}
        ]
    },
    {
        "id": "pencil", "name": "Wooden Pencil", "color": (251, 191, 36),
        "actions": [
            {"text": "Write numbers down on standard lined paper.", "rage": 4, "suspicion": -30, "tag": "CLEAN", "msg": "NPC is calm."},
            {"text": "Chew the eraser down until the metallic ring bends.", "rage": 20, "suspicion": 15, "tag": "WET", "msg": "NPC shivers."},
            {"text": "Sharpen the eraser end instead of the lead.", "rage": 27, "suspicion": 30, "tag": "CHAOS", "msg": "NPC boggles."}
        ]
    },
    {
        "id": "socks", "name": "Pair of White Socks", "color": (244, 244, 245),
        "actions": [
            {"text": "Slip them cleanly onto your feet before shoes.", "rage": 6, "suspicion": -40, "tag": "CLEAN", "msg": "NPC rests easy."},
            {"text": "Step into a deep puddle intentionally with them.", "rage": 26, "suspicion": 30, "tag": "WET", "msg": "NPC shudders."},
            {"text": "Wear them on your hands to handle messy dinner food.", "rage": 28, "suspicion": 35, "tag": "CHAOS", "msg": "NPC covers mouth."}
        ]
    },
    {
        "id": "coffee", "name": "Hot Mug of Coffee", "color": (120, 53, 4),
        "actions": [
            {"text": "Take a delicate sip from the brim.", "rage": 5, "suspicion": -35, "tag": "CLEAN", "msg": "NPC blinks peacefuly."},
            {"text": "Blow air into it through a straw to make bubbles.", "rage": 19, "suspicion": 15, "tag": "WET", "msg": "NPC looks annoyed."},
            {"text": "Drop a massive dollop of cold mayo inside.", "rage": 28, "suspicion": 45, "tag": "CHAOS", "msg": "NPC dry heaves."}
        ]
    },
    {
        "id": "glasses", "name": "Reading Glasses", "color": (99, 102, 241),
        "actions": [
            {"text": "Wipe lenses down with microfiber cloths.", "rage": 4, "suspicion": -45, "tag": "CLEAN", "msg": "NPC experiences high clarity."},
            {"text": "Press greasy fingers squarely against center glass.", "rage": 24, "suspicion": 25, "tag": "WET", "msg": "NPC squirms."},
            {"text": "Wear them totally upside down, perched on your chin.", "rage": 26, "suspicion": 20, "tag": "CHAOS", "msg": "NPC sighs heavily."}
        ]
    },
    {
        "id": "watermelon", "name": "Watermelon Wedge", "color": (220, 38, 38),
        "actions": [
            {"text": "Slice it into triangles, eat red flesh.", "rage": 6, "suspicion": -30, "tag": "CLEAN", "msg": "NPC is content."},
            {"text": "Squeeze the juice into your leather shoe first.", "rage": 25, "suspicion": 30, "tag": "WET", "msg": "NPC drops jaw."},
            {"text": "Eat strictly the green hard rind, throw away red fruit.", "rage": 28, "suspicion": 35, "tag": "CHAOS", "msg": "NPC yells."}
        ]
    },
    {
        "id": "pillow", "name": "Fluffy Sleep Pillow", "color": (212, 212, 216),
        "actions": [
            {"text": "Lay your head down flat upon the center.", "rage": 4, "suspicion": -35, "tag": "CLEAN", "msg": "NPC feels drowsy."},
            {"text": "Drool extensively directly over the tag zone.", "rage": 20, "suspicion": 15, "tag": "WET", "msg": "NPC cringes."},
            {"text": "Slice open the side casing to sleep on bare feathers.", "rage": 27, "suspicion": 30, "tag": "CHAOS", "msg": "NPC sneezes."}
        ]
    },
    {
        "id": "toilet_paper", "name": "Toilet Paper Roll", "color": (255, 255, 255),
        "actions": [
            {"text": "Hang it facing outward over the front bar.", "rage": 5, "suspicion": -40, "tag": "CLEAN", "msg": "NPC approves."},
            {"text": "Drop the entire dry roll directly into water.", "rage": 25, "suspicion": 30, "tag": "WET", "msg": "NPC looks horrified."},
            {"text": "Hang it facing backward rolling against the wall.", "rage": 28, "suspicion": 35, "tag": "CHAOS", "msg": "NPC screams."}
        ]
    },
    {
        "id": "cake", "name": "Whole Birthday Cake", "color": (236, 72, 153),
        "actions": [
            {"text": "Cut a clean triangular piece with a wedge knife.", "rage": 7, "suspicion": -30, "tag": "CLEAN", "msg": "NPC smiles."},
            {"text": "Plunge your bare face directly into the middle frosting.", "rage": 24, "suspicion": 25, "tag": "WET", "msg": "NPC groans."},
            {"text": "Cut a square piece directly out of the geometric center.", "rage": 28, "suspicion": 40, "tag": "CHAOS", "msg": "NPC looks homicidal."}
        ]
    }
]

class GameState:
    def __init__(self):
        self.current_state = STATE_START
        self.rage_meter = 0.0
        self.suspicion_meter = 0.0      
        self.selected_item = None
        self.npc_shaking = 0
        self.npc_message = "Keep it civil. I'm watching you."
        self.npc_message_timer = 0
        
        self.chat_demand = "ANYTHING"   
        self.chat_demand_timer = 200    
        self.chat_feed = ["System: Anticheat thresholds expanded slightly."]
        self.chat_usernames = ["Mod_Alpha", "GamerCop", "RuleFollower_1", "StreamPolice", "ToxicHunter"]
        
        self.death_reason = ""
        self.reset_items()

    def reset_items(self):
        self.items = random.sample(ALL_ITEMS_POOL, 6)
        for item in self.items:
            item["used"] = False
        self.selected_item = None

    def update(self):
        if self.chat_demand_timer > 0:
            self.chat_demand_timer -= 1
        else:
            self.chat_demand = random.choice(["CLEAN", "WET", "CHAOS"])
            self.chat_demand_timer = 240
            self.push_chat(f"[ALERT]: Chat demands action tag: [{self.chat_demand}]")

        if self.npc_shaking > 0:
            self.npc_shaking -= 1

        if self.rage_meter >= 100:
            self.rage_meter = 100
            self.current_state = STATE_WIN
            
        if self.suspicion_meter >= 100:
            self.suspicion_meter = 100
            self.death_reason = "MODERATION BAN: Toxicity threshold surpassed!"
            self.current_state = STATE_GAMEOVER
            
        elif all(item["used"] for item in self.items) and self.selected_item is None:
            if self.rage_meter < 100:
                self.death_reason = "STALL: Ran out of materials before breaking target."
                self.current_state = STATE_GAMEOVER

    def push_chat(self, text):
        self.chat_feed.append(text)
        if len(self.chat_feed) > 10:
            self.chat_feed.pop(0)

    def select_item(self, item):
        if not item["used"]:
            self.selected_item = item

    def perform_action(self, action):
        if not self.selected_item:
            return
        
        base_rage = action["rage"]
        suspicion_gain = action["suspicion"]
        
        chat_mult = 1.0
        if action["tag"] == self.chat_demand:
            chat_mult = 1.3
            self.push_chat("★ Chat: Combo matched! Yield increased.")
        elif self.chat_demand != "ANYTHING" and action["tag"] != self.chat_demand:
            chat_mult = 0.8
            self.push_chat("☠ Chat: Unaligned choice. Penalty applied.")

        final_rage_gain = base_rage * chat_mult
        
        if final_rage_gain > 42:
            self.death_reason = "NPC SNAP: Single action burst crossed safety margins!"
            self.current_state = STATE_GAMEOVER
            return

        self.rage_meter += final_rage_gain
        self.suspicion_meter += suspicion_gain
        if self.suspicion_meter < 0: self.suspicion_meter = 0
        
        if base_rage >= 25:
            self.npc_shaking = 25
            self.push_chat(f"{random.choice(self.chat_usernames)}: SPAM THE REPORT BUTTON!!")
        else:
            self.npc_shaking = 5
            
        self.npc_message = action["msg"]
        self.chat_demand = "ANYTHING" 
        
        for item in self.items:
            if item["id"] == self.selected_item["id"]:
                item["used"] = True
                
        self.selected_item = None
        self.update()

    def restart(self):
        self.rage_meter = 0.0
        self.suspicion_meter = 0.0
        self.chat_demand = "ANYTHING"
        self.chat_demand_timer = 200
        self.chat_feed = ["System: Dynamic Loadout Restructured."]
        self.reset_items()
        self.npc_message = "Keep it civil. I'm watching you."
        self.current_state = STATE_PLAYING

class UI:
    def __init__(self):
        self.font_title = pygame.font.SysFont("Impact", 42)
        self.font_header = pygame.font.SysFont("Helvetica", 20, bold=True)
        self.font_body = pygame.font.SysFont("Helvetica", 14)
        self.font_chat = pygame.font.SysFont("Courier New", 14, bold=True)

    def draw_text(self, text, font, color, x, y, center=False):
        surface = font.render(text, True, color)
        rect = surface.get_rect()
        if center:
            rect.center = (x, y)
        else:
            rect.topleft = (x, y)
        SCREEN.blit(surface, rect)

    def render_start_screen(self, state):
        SCREEN.fill(COLOR_BG)
        self.draw_text("RAGEBAIT SIMULATOR", self.font_title, COLOR_RAGE, SCREEN_WIDTH//2, 160, center=True)
        
        rules = [
            "Welcome to Ragebait simulator.",
            "Each session chooses 6 objects from 20 objects.",
            "You must ragebait the person by clicking the objects and choosing a choice.",
            "Don't bot ragebaitng, if you're suspiscion bar fills up, you will die.",
            "Plan well to beat the game, always assume the worst possible things. Follow chat's multiple choice instructions, it will get your more points.",
            "",
            "Press [SPACEBAR] to Launch THE GAME."
        ]
        
        y_offset = 260
        for line in rules:
            color = COLOR_GOLD if "SPACEBAR" in line else COLOR_TEXT
            self.draw_text(line, self.font_body, color, SCREEN_WIDTH//2, y_offset, center=True)
            y_offset += 32

    def render_playing_screen(self, state):
        SCREEN.fill(COLOR_BG)
        
        sx = random.randint(-3, 3) if state.npc_shaking > 0 else 0
        sy = random.randint(-3, 3) if state.npc_shaking > 0 else 0
        
        panel_npc = pygame.Rect(30 + sx, 30 + sy, 420, 220)
        pygame.draw.rect(SCREEN, COLOR_PANEL, panel_npc, border_radius=10)
        
        fx, fy = 85 + sx, 130 + sy
        pygame.draw.circle(SCREEN, COLOR_NPC_FACE, (fx, fy), 42)
        if state.rage_meter >= 75:
            pygame.draw.circle(SCREEN, COLOR_RAGE, (fx-15, fy-5), 6)
            pygame.draw.circle(SCREEN, COLOR_RAGE, (fx+15, fy-5), 6)
            pygame.draw.line(SCREEN, (0,0,0), (fx-15, fy+15), (fx+15, fy+10), 4)
        else:
            pygame.draw.circle(SCREEN, (0,0,0), (fx-12, fy-8), 4)
            pygame.draw.circle(SCREEN, (0,0,0), (fx+12, fy-8), 4)
            pygame.draw.line(SCREEN, (0,0,0), (fx-15, fy+15), (fx+15, fy+15), 3)

        bubble = pygame.Rect(150 + sx, 60 + sy, 280, 130)
        pygame.draw.rect(SCREEN, COLOR_BG, bubble, border_radius=6)
        self.draw_text("TARGET RESPONSE:", self.font_body, COLOR_GOLD, 165 + sx, 75 + sy)
        self.draw_text(state.npc_message, self.font_chat, COLOR_TEXT, 165 + sx, 105 + sy)

        self.draw_text("COMPLIED TARGET RAGE", self.font_header, COLOR_TEXT, 30, 275)
        pygame.draw.rect(SCREEN, COLOR_PANEL, (30, 305, 420, 35), border_radius=6)
        fill = int(420 * (state.rage_meter / 100.0))
        if fill > 0: pygame.draw.rect(SCREEN, COLOR_RAGE, (30, 305, fill, 35), border_radius=6)
        self.draw_text(f"{int(state.rage_meter)}% / 100%", self.font_header, COLOR_TEXT, 185, 312)

        self.draw_text("MODERATION TOXICITY / SUSPICION", self.font_header, COLOR_TEXT, 30, 360)
        pygame.draw.rect(SCREEN, COLOR_PANEL, (30, 390, 420, 35), border_radius=6)
        s_fill = int(420 * (state.suspicion_meter / 100.0))
        if s_fill > 0: pygame.draw.rect(SCREEN, COLOR_GOLD, (30, 390, s_fill, 35), border_radius=6)
        self.draw_text(f"SUSPICION LEVEL: {int(state.suspicion_meter)}% / 100%", self.font_header, COLOR_BG, 110, 397)

        chat_box = pygame.Rect(30, 445, 420, 220)
        pygame.draw.rect(SCREEN, COLOR_PANEL, chat_box, border_radius=8)
        pygame.draw.rect(SCREEN, COLOR_ACCENT, (30, 445, 420, 35), border_radius=8)
        self.draw_text(f"CHAT COMPLIANCE TARGET: [{state.chat_demand}]", self.font_header, COLOR_TEXT, 45, 452)
        
        cy = 495
        for chat_msg in state.chat_feed:
            c_color = COLOR_GOLD if "ALERT" in chat_msg or "★" in chat_msg else COLOR_TEXT
            self.draw_text(chat_msg, self.font_chat, c_color, 40, cy)
            cy += 18

        self.draw_text("DYNAMIC SSELECTION POOL (6 RANDOM)", self.font_header, COLOR_TEXT, 490, 30)
        
        state.item_rects = []
        for idx, item in enumerate(state.items):
            col = idx % 2
            row = idx // 2
            ix = 490 + (col * 290)
            iy = 65 + (row * 65)
            
            box = pygame.Rect(ix, iy, 270, 52)
            state.item_rects.append((box, item))
            
            if item["used"]:
                bg, tx = (20, 16, 26), COLOR_MUTED
            elif state.selected_item and state.selected_item["id"] == item["id"]:
                bg, tx = COLOR_GOLD, COLOR_BG
            else:
                bg, tx = COLOR_PANEL, COLOR_TEXT
                
            pygame.draw.rect(SCREEN, bg, box, border_radius=6)
            if not item["used"]:
                pygame.draw.circle(SCREEN, item["color"], (ix + 20, iy + 26), 9)
            self.draw_text(item["name"], self.font_body, tx, ix + 42, iy + 17)
            if item["used"]:
                self.draw_text("[USED]", self.font_chat, COLOR_RAGE, ix + 200, iy + 17)

        state.action_rects = []
        if state.selected_item:
            pygame.draw.line(SCREEN, COLOR_PANEL, (490, 280), (1050, 280), 2)
            self.draw_text(f"Select Output Level for {state.selected_item['name']}", self.font_body, COLOR_GOLD, 490, 295)
            
            ay = 330
            for idx, act in enumerate(state.selected_item["actions"]):
                act_rect = pygame.Rect(490, ay, 560, 68)
                state.action_rects.append((act_rect, act))
                
                pygame.draw.rect(SCREEN, COLOR_PANEL, act_rect, border_radius=6)
                if act_rect.collidepoint(pygame.mouse.get_pos()):
                    pygame.draw.rect(SCREEN, COLOR_TEXT, act_rect, width=2, border_radius=6)
                    
                lbl_color = COLOR_SUCCESS if act["tag"] == "CLEAN" else (COLOR_GOLD if act["tag"] == "WET" else COLOR_RAGE)
                
                self.draw_text(f"Option {idx+1} Tag: [{act['tag']}] | Suspicion Impact: {act['suspicion']}%", self.font_chat, lbl_color, 505, ay + 10)
                self.draw_text(act["text"], self.font_body, COLOR_TEXT, 505, ay + 36)
                ay += 80

    def render_end_screens(self, state):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(235)
        overlay.fill(COLOR_BG)
        SCREEN.blit(overlay, (0,0))
        
        if state.current_state == STATE_WIN:
            self.draw_text("TACTICAL TRIUMPH", self.font_title, COLOR_SUCCESS, SCREEN_WIDTH//2, 220, center=True)
            self.draw_text("You perfectly played the mental line. Target broken safely.", self.font_header, COLOR_TEXT, SCREEN_WIDTH//2, 290, center=True)
        else:
            self.draw_text("TERMINATED", self.font_title, COLOR_RAGE, SCREEN_WIDTH//2, 180, center=True)
            self.draw_text(state.death_reason, self.font_header, COLOR_TEXT, SCREEN_WIDTH//2, 260, center=True)
            self.draw_text("Failed to weave tactics together under strict system guidelines.", self.font_body, COLOR_MUTED, SCREEN_WIDTH//2, 310, center=True)
            
        self.draw_text("Press [R] to Try Again | Press [ESC] to Quit", self.font_body, COLOR_GOLD, SCREEN_WIDTH//2, 460, center=True)

def main():
    game = GameState()
    ui = UI()
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                if game.current_state == STATE_START and event.key == pygame.K_SPACE:
                    game.current_state = STATE_PLAYING
                elif game.current_state in [STATE_WIN, STATE_GAMEOVER] and event.key == pygame.K_r:
                    game.restart()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_pos = pygame.mouse.get_pos()
                if game.current_state == STATE_PLAYING:
                    for rect, item in game.item_rects:
                        if rect.collidepoint(mouse_pos) and not item["used"]:
                            game.select_item(item)
                    for rect, action in game.action_rects:
                        if rect.collidepoint(mouse_pos):
                            game.perform_action(action)

        if game.current_state == STATE_PLAYING:
            game.update()

        if game.current_state == STATE_START:
            ui.render_start_screen(game)
        elif game.current_state == STATE_PLAYING:
            ui.render_playing_screen(game)
        elif game.current_state in [STATE_WIN, STATE_GAMEOVER]:
            ui.render_playing_screen(game)
            ui.render_end_screens(game)
            
        pygame.display.flip()
        CLOCK.tick(FPS)

if __name__ == "__main__":
    main()

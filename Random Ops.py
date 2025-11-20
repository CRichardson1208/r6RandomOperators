import tkinter as tk
import random
from PIL import Image, ImageTk

# === Operator Lists ===
all_attackers = [
    "Striker", "Sledge", "Thatcher", "Ash", "Thermite", "Montagne", "Twitch", "Blitz", "IQ", "Fuze", "Glaz",
    "Buck", "Blackbeard", "Capitão", "Hibana", "Jackal", "Ying", "Zofia", "Dokkaebi", "Lion",
    "Finka", "Maverick", "Nomad", "Gridlock", "Nøkk", "Amaru", "Kali", "Iana", "Ace", "Zero",
    "Flores", "Osa", "Sens", "Grim", "Brava", "Deimos", "Rauora"
]

all_defenders = [
    "Sentry", "Smoke", "Mute", "Castle", "Pulse", "Doc", "Rook", "Jäger", "Bandit", "Tachanka", "Kapkan",
    "Frost", "Valkyrie", "Caveira", "Echo", "Mira", "Lesion", "Ela", "Vigil", "Maestro", "Alibi",
    "Clash", "Kaid", "Mozzie", "Warden", "Goyo", "Wamai", "Oryx", "Melusi", "Aruni", "Thunderbird",
    "Thorn", "Azami", "Solis", "Fenrir", "Tubarao", "Skopós"
]

# === Operator Info Dictionary (sample entries — add more as needed) ===
operator_info = {
    # === Attackers ===
    "Striker": {"role": "Flexible Recruit", "gadget": "Any two attacker gadgets"},
    "Sledge": {"role": "Soft Breach", "gadget": "Tactical Breaching Hammer"},
    "Thatcher": {"role": "Anti-Gadget", "gadget": "EMP Grenade"},
    "Ash": {"role": "Entry Frag", "gadget": "Breaching Rounds"},
    "Thermite": {"role": "Hard Breach", "gadget": "Exothermic Charge"},
    "Montagne": {"role": "Shield", "gadget": "Extendable Riot Shield"},
    "Twitch": {"role": "Anti-Gadget", "gadget": "Shock Drone"},
    "Blitz": {"role": "Shield / Flash", "gadget": "Flash Shield"},
    "IQ": {"role": "Intel", "gadget": "Electronics Detector"},
    "Fuze": {"role": "Area Denial", "gadget": "Cluster Charges"},
    "Glaz": {"role": "Marksman", "gadget": "Thermal Scope"},
    "Buck": {"role": "Soft Breach", "gadget": "Skeleton Key"},
    "Blackbeard": {"role": "Ranged Hold", "gadget": "Rifle Shield"},
    "Capitão": {"role": "Area Control", "gadget": "Asphyxiating Bolts"},
    "Hibana": {"role": "Hard Breach", "gadget": "X-Kairos Launcher"},
    "Jackal": {"role": "Intel / Roamer Hunt", "gadget": "Eyenox Visor"},
    "Ying": {"role": "Support / Entry", "gadget": "Candela Charges"},
    "Zofia": {"role": "Entry / Utility", "gadget": "KS79 Lifeline"},
    "Dokkaebi": {"role": "Intel", "gadget": "Logic Bomb"},
    "Lion": {"role": "Intel", "gadget": "EE-ONE-D Scan"},
    "Finka": {"role": "Support", "gadget": "Adrenal Surge"},
    "Maverick": {"role": "Hard Breach", "gadget": "Blowtorch"},
    "Nomad": {"role": "Anti-Flank", "gadget": "Airjab Launcher"},
    "Gridlock": {"role": "Area Denial", "gadget": "Trax Stingers"},
    "Nøkk": {"role": "Stealth", "gadget": "Hel Presence Reduction"},
    "Amaru": {"role": "Rapid Entry", "gadget": "Garra Hook"},
    "Kali": {"role": "Sniper / Anti-Gadget", "gadget": "LV Explosive Lance"},
    "Iana": {"role": "Intel / Distraction", "gadget": "Gemini Replicator"},
    "Ace": {"role": "Hard Breach", "gadget": "S.E.L.M.A. Aqua Breacher"},
    "Zero": {"role": "Intel / Utility", "gadget": "Argus Cameras"},
    "Flores": {"role": "Anti-Gadget", "gadget": "RCE-Ratero Drones"},
    "Osa": {"role": "Shield / Vision Control", "gadget": "Talon Shield"},
    "Sens": {"role": "Area Control", "gadget": "R.O.U. Projector"},
    "Grim": {"role": "Intel Denial", "gadget": "Kawan Hive Launcher"},
    "Brava": {"role": "Gadget Hijack", "gadget": "Kludge Drone"},
    "Deimos": {"role": "Intel / Chase", "gadget": "DeathMARK Tracker"},
    "Rauora": {"role": "Entry / Cover", "gadget": "Deployable Panel Shield"},

    # === Defenders ===
    "Sentry": {"role": "Flexible Recruit", "gadget": "Any two defender gadgets"},
    "Smoke": {"role": "Area Denial", "gadget": "Gas Grenades"},
    "Mute": {"role": "Anti-Intel", "gadget": "Signal Disruptors"},
    "Castle": {"role": "Fortification", "gadget": "Armor Panels"},
    "Pulse": {"role": "Intel", "gadget": "Heartbeat Sensor"},
    "Doc": {"role": "Support", "gadget": "Stim Pistol"},
    "Rook": {"role": "Support", "gadget": "Armor Packs"},
    "Jäger": {"role": "Anti-Projectile", "gadget": "ADS System"},
    "Bandit": {"role": "Anti-Hard Breach", "gadget": "Shock Wire"},
    "Tachanka": {"role": "Area Denial", "gadget": "Shumikha Launcher"},
    "Kapkan": {"role": "Trapper", "gadget": "Entry Denial Device"},
    "Frost": {"role": "Trapper", "gadget": "Welcome Mats"},
    "Valkyrie": {"role": "Intel", "gadget": "Black Eye Cameras"},
    "Caveira": {"role": "Stealth / Intel", "gadget": "Silent Step"},
    "Echo": {"role": "Intel / Denial", "gadget": "Yokai Drones"},
    "Mira": {"role": "Vision Control", "gadget": "Black Mirror"},
    "Lesion": {"role": "Roamer / Trap", "gadget": "Gu Mines"},
    "Ela": {"role": "Roamer / Disrupt", "gadget": "Grzmot Mines"},
    "Vigil": {"role": "Stealth / Roamer", "gadget": "ERC-7 Cloak"},
    "Maestro": {"role": "Intel / Denial", "gadget": "Evil Eye Cameras"},
    "Alibi": {"role": "Deception", "gadget": "Prisma Holograms"},
    "Clash": {"role": "Shield / Support", "gadget": "CCE Shield"},
    "Kaid": {"role": "Anti-Hard Breach", "gadget": "Electroclaws"},
    "Mozzie": {"role": "Intel", "gadget": "Pest Launcher"},
    "Warden": {"role": "Anti-Flash", "gadget": "Glance Smart Glasses"},
    "Goyo": {"role": "Area Denial", "gadget": "Volcán Shield"},
    "Wamai": {"role": "Anti-Gadget", "gadget": "Mag-NET System"},
    "Oryx": {"role": "Mobility / Roamer", "gadget": "Remah Dash"},
    "Melusi": {"role": "Area Denial", "gadget": "Banshee Device"},
    "Aruni": {"role": "Entry Denial", "gadget": "Surya Gates"},
    "Thunderbird": {"role": "Healing / Support", "gadget": "Kóna Station"},
    "Thorn": {"role": "Trap / Denial", "gadget": "Razorbloom Shell"},
    "Azami": {"role": "Map Control", "gadget": "Kiba Barriers"},
    "Solis": {"role": "Anti-Gadget / Intel", "gadget": "SPEC-IO Scanner"},
    "Fenrir": {"role": "Area Denial", "gadget": "F-NATT Mines"},
    "Tubarao": {"role": "Trap / Utility", "gadget": "Zoto Canisters"},
    "Skopós": {"role": "Vision Control", "gadget": "Shell Drones"}
}
# === State ===
active_attackers = all_attackers.copy()
active_defenders = all_defenders.copy()
blacklisted_attackers = []
blacklisted_defenders = []
MAX_BLACKLISTS = 3

# === Info Panel ===
def update_info_panel(name, label):
    if name in operator_info:
        data = operator_info[name]
        label.config(text=f"Role: {data['role']}\nGadget: {data['gadget']}")
    else:
        label.config(text="Role: Unknown\nGadget: Unknown")

# === Randomizer ===
def show_random_attacker():
    if active_attackers:
        name = random.choice(active_attackers)
        attacker_label.config(text=name)
        update_info_panel(name, attacker_info_label)

def show_random_defender():
    if active_defenders:
        name = random.choice(active_defenders)
        defender_label.config(text=name)
        update_info_panel(name, defender_info_label)

def show_both():
    show_random_attacker()
    show_random_defender()

# === Blacklist ===
def blacklist_attacker():
    name = attacker_label.cget("text")
    if name in active_attackers and name not in blacklisted_attackers and len(blacklisted_attackers) < MAX_BLACKLISTS:
        blacklisted_attackers.append(name)
        active_attackers.remove(name)
        update_blacklist_label()
        attacker_label.config(text=f"{name} (Blacklisted)")
        attacker_info_label.config(text="")

def blacklist_defender():
    name = defender_label.cget("text")
    if name in active_defenders and name not in blacklisted_defenders and len(blacklisted_defenders) < MAX_BLACKLISTS:
        blacklisted_defenders.append(name)
        active_defenders.remove(name)
        update_blacklist_label()
        defender_label.config(text=f"{name} (Blacklisted)")
        defender_info_label.config(text="")

def update_blacklist_label():
    attacker_blacklist_label.config(text=f"Blacklist used: {len(blacklisted_attackers)}/{MAX_BLACKLISTS}")
    defender_blacklist_label.config(text=f"Blacklist used: {len(blacklisted_defenders)}/{MAX_BLACKLISTS}")

# === Manage Operators ===
def open_operator_manager():
    def save_selection():
        global active_attackers, active_defenders
        active_attackers = [op for op, var in atk_vars.items() if var.get()]
        active_defenders = [op for op, var in def_vars.items() if var.get()]
        update_blacklist_label()
        win.destroy()

    win = tk.Toplevel(root)
    win.title("Manage Operators")
    win.configure(bg="black")

    frame = tk.Frame(win, bg="black")
    frame.pack(padx=10, pady=10)

    atk_vars = {}
    def_vars = {}

    def create_scroll_list(ops, side, column):
        lbl_frame = tk.LabelFrame(frame, text=side, bg="black", fg="white")
        lbl_frame.grid(row=0, column=column, padx=10)
        canvas = tk.Canvas(lbl_frame, height=300, width=250, bg="black", highlightthickness=0)
        scrollbar = tk.Scrollbar(lbl_frame, orient="vertical", command=canvas.yview)
        scroll_frame = tk.Frame(canvas, bg="black")
        canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        var_dict = atk_vars if side == "Attackers" else def_vars
        for op in ops:
            var = tk.BooleanVar(value=op in (active_attackers if side == "Attackers" else active_defenders))
            tk.Checkbutton(scroll_frame, text=op, variable=var, bg="black", fg="white", selectcolor="gray10").pack(anchor="w")
            var_dict[op] = var

    create_scroll_list(all_attackers, "Attackers", 0)
    create_scroll_list(all_defenders, "Defenders", 1)

    tk.Button(win, text="Save", command=save_selection, bg="gray20", fg="white").pack(pady=10)

# === Presets ===
def apply_field_training_preset():
    global active_attackers, active_defenders
    active_attackers = [
        "Striker", "Sledge", "Thatcher", "Ash", "Thermite", "Montagne", "Glaz", "Fuze", "Blitz", "IQ",
        "Buck", "Blackbeard", "Hibana", "Jackal", "Ying", "Lion", "Finka", "Iana", "Ace", "Deimos", "Rauora"
    ]
    active_defenders = [
        "Sentry", "Mute", "Pulse", "Doc", "Rook", "Jäger", "Bandit", "Kapkan", "Valkyrie", "Vigil",
        "Clash", "Kaid", "Warden", "Wamai", "Thunderbird", "Thorn", "Skopós"
    ]
    update_blacklist_label()
    attacker_label.config(text="Field Training Active")
    defender_label.config(text="Field Training Active")
    attacker_info_label.config(text="")
    defender_info_label.config(text="")

def apply_default_preset():
    global active_attackers, active_defenders
    active_attackers = all_attackers.copy()
    active_defenders = all_defenders.copy()
    update_blacklist_label()
    attacker_label.config(text="Default Pool Active")
    defender_label.config(text="Default Pool Active")
    attacker_info_label.config(text="")
    defender_info_label.config(text="")

# === GUI Setup ===
root = tk.Tk()
root.title("R6 Siege Operator Selector")
root.configure(bg="black")
root.geometry("800x500")

# === Image ===
try:
    img = Image.open("placeholder.png").resize((100, 100))
    photo = ImageTk.PhotoImage(img)
except:
    photo = None

# === Attacker Side ===
attacker_frame = tk.Frame(root, bg="black")
attacker_frame.grid(row=0, column=0, padx=20, pady=20)

attacker_label = tk.Label(attacker_frame, text="Attacker", font=("Arial", 14), fg="white", bg="black")
attacker_label.pack()
attacker_info_label = tk.Label(attacker_frame, text="", fg="white", bg="black", font=("Arial", 10))
attacker_info_label.pack()
tk.Label(attacker_frame, image=photo, bg="black").pack()
tk.Button(attacker_frame, text="Random Attacker", command=show_random_attacker, bg="gray20", fg="white").pack()
tk.Button(attacker_frame, text="Blacklist Attacker", command=blacklist_attacker, bg="gray20", fg="white").pack(pady=3)
attacker_blacklist_label = tk.Label(attacker_frame, text="Blacklist used: 0/3", fg="white", bg="black")
attacker_blacklist_label.pack()

# === Middle Buttons ===
middle_frame = tk.Frame(root, bg="black")
middle_frame.grid(row=0, column=1, padx=10)

tk.Button(middle_frame, text="Random Both", command=show_both, width=18, bg="gray20", fg="white").pack(pady=10)
tk.Button(middle_frame, text="Manage Operators", command=open_operator_manager, width=18, bg="gray20", fg="white").pack(pady=5)
tk.Button(middle_frame, text="Field Training Preset", command=apply_field_training_preset, width=18, bg="gray20", fg="white").pack(pady=5)
tk.Button(middle_frame, text="Default Preset", command=apply_default_preset, width=18, bg="gray20", fg="white").pack(pady=5)

# === Defender Side ===
defender_frame = tk.Frame(root, bg="black")
defender_frame.grid(row=0, column=2, padx=20, pady=20)

defender_label = tk.Label(defender_frame, text="Defender", font=("Arial", 14), fg="white", bg="black")
defender_label.pack()
defender_info_label = tk.Label(defender_frame, text="", fg="white", bg="black", font=("Arial", 10))
defender_info_label.pack()
tk.Label(defender_frame, image=photo, bg="black").pack()
tk.Button(defender_frame, text="Random Defender", command=show_random_defender, bg="gray20", fg="white").pack()
tk.Button(defender_frame, text="Blacklist Defender", command=blacklist_defender, bg="gray20", fg="white").pack(pady=3)
defender_blacklist_label = tk.Label(defender_frame, text="Blacklist used: 0/3", fg="white", bg="black")
defender_blacklist_label.pack()

root.mainloop()

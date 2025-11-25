import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, Menu, Toplevel
import webbrowser
import difflib
import random
import math

# =============================================
# IN-MEMORY DATA: EXPANDED PET TIPS
# =============================================
PET_TIPS = {
    "dog": {
        "nutrition": [
            "Provide a balanced diet with high-quality commercial dog food containing proteins, fats, carbohydrates, vitamins, and minerals. Portion control is key to prevent obesity.",
            "Avoid toxic foods such as chocolate (contains theobromine), grapes/raisins (kidney failure), onions/garlic (damages red blood cells), and xylitol (causes hypoglycemia).",
            "Ensure constant access to fresh, clean water. Hydration is crucial, especially after exercise or in hot weather.",
            "For puppies, feed 3-4 times daily; adults 2 times; seniors may need softer food for digestion."
        ],
        "health": [
            "Schedule annual vaccinations for rabies, distemper, parvovirus, and adenovirus. Consult a vet for region-specific needs.",
            "Perform weekly checks for parasites like fleas, ticks, and worms. Use preventive medications as recommended.",
            "Monitor for common signs of illness: lethargy, excessive vomiting, diarrhea, loss of appetite, or unusual behavior. Seek vet care immediately.",
            "Spay or neuter to reduce risks of cancers and behavioral issues. Dental care: brush teeth weekly with pet-safe toothpaste."
        ],
        "grooming": [
            "Brush the coat 2–3 times weekly to reduce shedding and distribute natural oils. Use breed-specific brushes.",
            "Bathe every 4–6 weeks using hypoallergenic shampoo to avoid skin irritation. Dry thoroughly to prevent fungal infections.",
            "Trim nails monthly or when they click on floors. Use guillotine-style clippers and styptic powder for accidents.",
            "Clean ears weekly with a vet-approved solution to prevent infections, especially in floppy-eared breeds."
        ],
        "behavior": [
            "Ensure daily exercise: 30–60 minutes of walks, play, or runs to maintain physical and mental health.",
            "Employ positive reinforcement training with treats and praise. Consistency is essential for commands like sit, stay, and recall.",
            "Socialize from puppyhood to prevent fear-based aggression. Expose to various people, animals, and environments.",
            "Address separation anxiety with crate training and gradual alone time. Provide chew toys to curb destructive chewing."
        ],
        "fun_facts": [
            "Dogs have a sense of smell 10,000 to 100,000 times better than humans.",
            "The Basenji is the only breed that doesn't bark; it yodels.",
            "Puppies are born blind, deaf, and toothless.",
            "Dogs sweat through their paws."
        ]
    },
    "cat": {
        "nutrition": [
            "Offer obligate carnivore diet: high-protein cat food with taurine to prevent heart disease. Avoid plant-based only diets.",
            "Incorporate wet food to aid hydration and prevent urinary tract issues like crystals or blockages.",
            "Steer clear of milk post-weaning as most cats are lactose intolerant, leading to digestive upset.",
            "Feed adults 2-3 small meals daily; kittens more frequently. Monitor weight to avoid obesity in indoor cats."
        ],
        "health": [
            "Spay or neuter by 4-6 months to prevent reproductive cancers and unwanted litters.",
            "Annual veterinary check-ups including vaccinations for feline leukemia, panleukopenia, and calicivirus.",
            "Daily monitor litter box for changes in urine/feces indicating issues like kidney disease or parasites.",
            "Watch for respiratory infections in multi-cat homes; vaccinate and isolate sick cats."
        ],
        "grooming": [
            "Brush long-haired breeds daily to prevent mats; short-haired weekly to reduce hairballs.",
            "Provide self-grooming tools like brushes or posts. Human brushing aids bonding.",
            "Clean ears monthly with cotton balls and solution; avoid deep insertion to prevent injury.",
            "Trim claws every 2-4 weeks if not using scratching posts effectively."
        ],
        "behavior": [
            "Supply scratching posts/surfaces to fulfill natural instincts and protect furniture.",
            "Engage in 15-20 minutes daily interactive play with toys to simulate hunting and prevent boredom.",
            "Respect their sleep cycle: cats average 12–16 hours; provide quiet, elevated resting spots.",
            "Manage multi-cat dynamics: ensure multiple litter boxes and feeding stations to reduce stress."
        ],
        "fun_facts": [
            "Cats can jump up to 5 times their height.",
            "A group of cats is called a clowder.",
            "Cats have over 20 vocalizations.",
            "They spend 70% of their lives sleeping."
        ]
    },
    "bird": {
        "nutrition": [
            "Balance diet with pellets (70%), fresh fruits/veggies (20%), and seeds/nuts (10%) for vitamins and variety.",
            "Avoid toxic foods: avocado (persin toxicity), caffeine, chocolate, and alcohol.",
            "Replace water daily and food bowls to prevent bacterial growth. Use filtered water if possible.",
            "Supplement with cuttlebone or mineral blocks for calcium, especially for egg-laying species."
        ],
        "health": [
            "Observe for illness signs: fluffed feathers, nasal discharge, or tail bobbing. Isolate and consult avian vet.",
            "Annual check-ups with an avian specialist for blood tests and parasite screening.",
            "Maintain clean cage: daily spot clean, weekly deep clean to prevent psittacosis or aspergillosis.",
            "Quarantine new birds for 30-45 days to prevent disease spread in aviaries."
        ],
        "grooming": [
            "Mist birds 2–3 times weekly with room-temperature water for feather health and humidity.",
            "Professional wing clipping if flight risks; never do it yourself without training.",
            "Offer shallow bath dishes for self-bathing; some species prefer showers.",
            "Beak and nail trimming by vet if overgrown; provide perches of varying textures."
        ],
        "behavior": [
            "Daily interaction: talking, whistling, or training for bonding and mental stimulation.",
            "Nightly cage covering for 10–12 hours of uninterrupted sleep to mimic natural cycles.",
            "Rotate toys weekly: puzzles, foragers to prevent plucking from boredom.",
            "Handle gently; respect body language to avoid bites from fear or overstimulation."
        ],
        "fun_facts": [
            "Some parrots can live over 80 years.",
            "Birds have hollow bones for flight.",
            "The peregrine falcon is the fastest animal, diving at 240 mph.",
            "Owls can rotate their heads 270 degrees."
        ]
    },
    "fish": {
        "nutrition": [
            "Feed sparingly: once/twice daily, only what’s consumed in 2-3 minutes to avoid overfeeding and water pollution.",
            "Use species-specific food: flakes for surface feeders, pellets for bottom dwellers, frozen/live for variety.",
            "Implement fasting one day weekly to aid digestion and mimic natural feeding patterns.",
            "Supplement herbivores with algae wafers; carnivores with brine shrimp."
        ],
        "health": [
            "Maintain stable water parameters: temperature 24–28°C for tropical; pH 6.5-7.5; zero ammonia/nitrite.",
            "Weekly water tests using kits; address imbalances promptly to prevent ich or fin rot.",
            "Quarantine new arrivals 2-4 weeks in separate tank to observe for diseases like velvet.",
            "Aerate water with pumps; monitor for gasping at surface indicating low oxygen."
        ],
        "grooming": [
            "Monthly filter cleaning/replacement to maintain biological balance without shocking bacteria.",
            "Weekly partial water changes: 20-30% with dechlorinated water matched to tank temp.",
            "Remove algae from glass/tank decor using scrapers or magnets; avoid chemicals.",
            "Prune live plants regularly to promote growth and oxygenation."
        ],
        "behavior": [
            "Adhere to tank size rules: minimum 1 inch fish per gallon; overcrowding causes stress and aggression.",
            "Incorporate hiding spots: caves, plants for security, especially for shy species.",
            "Observe daily for abnormalities: hiding, flashing (rubbing on objects), or clamped fins.",
            "Compatibility: research species to avoid mixing aggressive (e.g., bettas) with peaceful ones."
        ],
        "fun_facts": [
            "The ocean sunfish is the heaviest bony fish, up to 5,000 lbs.",
            "Clownfish can change gender.",
            "Sharks have been around for 400 million years.",
            "Some fish can live out of water for hours."
        ]
    }
}

# Breed-specific data
BREEDS = {
    "dog": ["Labrador", "German Shepherd", "Bulldog", "Poodle"],
    "cat": ["Siamese", "Persian", "Maine Coon", "Sphynx"],
    "bird": ["Parrot", "Canary", "Cockatiel", "Finch"],
    "fish": ["Goldfish", "Betta", "Guppy", "Tetra"]
}

BREED_TIPS = {
    "dog": {
        "Labrador": ["High energy, needs lots of exercise.", "Prone to obesity, monitor diet."],
        "German Shepherd": ["Intelligent, good for training.", "Hip dysplasia common, regular check-ups."],
        "Bulldog": ["Brachycephalic, watch for breathing issues.", "Low energy, short walks sufficient."],
        "Poodle": ["Hypoallergenic coat, regular grooming.", "Smart, excels in agility."]
    },
    "cat": {
        "Siamese": ["Vocal and social.", "Prone to dental issues."],
        "Persian": ["Long fur, daily brushing.", "Calm temperament."],
        "Maine Coon": ["Large size, gentle giants.", "Heart disease risk."],
        "Sphynx": ["Hairless, needs baths.", "Affectionate."]
    },
    "bird": {
        "Parrot": ["Mimic speech.", "Long lifespan."],
        "Canary": ["Beautiful song.", "Sensitive to air quality."],
        "Cockatiel": ["Friendly, easy to train."],
        "Finch": ["Social, keep in pairs."]
    },
    "fish": {
        "Goldfish": ["Cold water, large tank."],
        "Betta": ["Aggressive, single tank."],
        "Guppy": ["Live bearers, colorful."],
        "Tetra": ["Schooling fish, keep in groups."]
    }
}

# =============================================
# EXPANDED QUIZ DATA
# =============================================
QUIZ = [
    {"q": "Which substance in chocolate is toxic to dogs?", "options": ["Caffeine", "Theobromine", "Sugar"], "a": 1, "explanation": "Theobromine affects the nervous system and heart."},
    {"q": "What percentage of water should be changed weekly in a fish tank?", "options": ["10%", "20-30%", "50%"], "a": 1, "explanation": "Partial changes maintain beneficial bacteria."},
    {"q": "Why is taurine essential in cat food?", "options": ["For vision and heart health", "For bone growth", "For fur shine"], "a": 0, "explanation": "Cats can't synthesize taurine; deficiency leads to cardiomyopathy."},
    {"q": "How many hours should birds sleep nightly?", "options": ["8-10", "10-12", "12-14"], "a": 1, "explanation": "Mimics natural daylight cycles for hormonal balance."},
    {"q": "When should dog nails be trimmed?", "options": ["When they click on floors", "Every week", "Only at vet"], "a": 0, "explanation": "Prevents overgrowth causing pain or injury."},
    {"q": "What causes hairballs in cats?", "options": ["Overeating", "Self-grooming", "Dry food"], "a": 1, "explanation": "Ingested fur from licking; brushing helps reduce."},
    {"q": "Why quarantine new fish?", "options": ["To acclimate temperature", "Prevent disease spread", "For feeding observation"], "a": 1, "explanation": "Allows monitoring for parasites without risking main tank."},
    {"q": "Best training method for dogs?", "options": ["Punishment", "Positive reinforcement", "Isolation"], "a": 1, "explanation": "Builds trust and encourages desired behaviors."},
    {"q": "Sign of illness in birds?", "options": ["Singing more", "Fluffed feathers", "Active flying"], "a": 1, "explanation": "Fluffing conserves heat when unwell."},
    {"q": "Avoid this food for all pets:", "options": ["Carrots", "Avocado", "Rice"], "a": 1, "explanation": "Contains persin, toxic to many animals."},
    {"q": "How many vocalizations do cats have?", "options": ["Over 10", "Over 20", "Over 30"], "a": 1, "explanation": "Cats use various sounds to communicate."},
    {"q": "Fastest bird in dive?", "options": ["Eagle", "Peregrine falcon", "Hawk"], "a": 1, "explanation": "Dives at speeds up to 240 mph."},
    {"q": "Heaviest bony fish?", "options": ["Tuna", "Ocean sunfish", "Shark"], "a": 1, "explanation": "Can weigh up to 5,000 lbs."},
    {"q": "Dogs sweat through?", "options": ["Tongue", "Paws", "Nose"], "a": 1, "explanation": "Paw pads help regulate temperature."}
]

# =============================================
# HELPER FUNCTIONS
# =============================================
def fuzzy_search_tips(pet, keyword):
    if pet not in PET_TIPS:
        return ["Please select a valid pet."]
    results = []
    keyword = keyword.lower()
    for category, tips in PET_TIPS[pet].items():
        for tip in tips:
            if difflib.SequenceMatcher(None, keyword, tip.lower()).ratio() > 0.6 or keyword in tip.lower():
                results.append(f"[{category.upper()}] {tip}")
    return results if results else ["No matching tips found. Try broader keywords."]

def get_random_tip(pet):
    if pet not in PET_TIPS:
        return "No tips available."
    all_tips = [tip for tips in PET_TIPS[pet].values() for tip in tips]
    return random.choice(all_tips)

def open_link(url):
    webbrowser.open_new(url)

def calculate_pet_age(pet_type, age_years):
    if pet_type == "dog":
        return 15 + (age_years - 1) * 7 if age_years > 0 else 0
    elif pet_type == "cat":
        return 15 + (age_years - 1) * 4 if age_years > 0 else 0
    return age_years * 5

def calculate_food_amount(pet_type, weight_kg):
    if pet_type in ["dog", "cat"]:
        return weight_kg * 0.02
    return "Consult vet for accurate amount."

# Tooltip class
class ToolTip:
    def __init__(self, widget, text):
        self.widget = widget
        self.text = text
        self.tip = None
        self.widget.bind("<Enter>", self.show_tip)
        self.widget.bind("<Leave>", self.hide_tip)

    def show_tip(self, event=None):
        x, y, _, _ = self.widget.bbox("insert")
        x += self.widget.winfo_rootx() + 25
        y += self.widget.winfo_rooty() + 25
        self.tip = tk.Toplevel(self.widget)
        self.tip.wm_overrideredirect(True)
        self.tip.wm_geometry(f"+{x}+{y}")
        label = tk.Label(self.tip, text=self.text, bg="#FFFFE0", fg="#000000", relief="solid", borderwidth=1, padx=5, pady=3, font=("Helvetica", 9))
        label.pack()

    def hide_tip(self, event=None):
        if self.tip:
            self.tip.destroy()
            self.tip = None

# =============================================
# MAIN APPLICATION CLASS
# =============================================
class PetCareApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Ultimate Pet Care Advisor")
        self.root.geometry("1000x800")
        self.root.resizable(True, True)
        self.current_pet = tk.StringVar(value="dog")
        self.current_breed = tk.StringVar(value=BREEDS["dog"][0])
        self.pet_profile = {"name": "", "age": 0, "weight": 0, "notes": []}
        self.favorites = []
        self.search_history = []
        self.style = ttk.Style()
        self.setup_themes()
        self.setup_menu()
        self.setup_ui()

    def setup_themes(self):
        self.style.theme_create("light_blue", parent="clam", settings={
            "TNotebook": {"configure": {"tabmargins": [2, 5, 2, 0], "background": "#F0F8FF"}},
            "TNotebook.Tab": {"configure": {"padding": [15, 8], "font": ("Helvetica", 14, "bold"), "background": "#ADD8E6", "foreground": "#00008B"}},
            "TFrame": {"configure": {"background": "#F0F8FF"}},
            "TLabel": {"configure": {"background": "#F0F8FF", "foreground": "#00008B"}},
            "TButton": {"configure": {"padding": [12, 6], "background": "#4682B4", "foreground": "white", "borderwidth": 0}},
            "TRadiobutton": {"configure": {"background": "#F0F8FF", "foreground": "#00008B"}},
            "TEntry": {"configure": {"fieldbackground": "#FFFFFF", "foreground": "#000000"}},
            "TProgressbar": {"configure": {"background": "#87CEEB", "troughcolor": "#ADD8E6"}},
            "Treeview": {"configure": {"background": "#FFFFFF", "fieldbackground": "#FFFFFF", "foreground": "#000000"}},
            "Treeview.Heading": {"configure": {"background": "#4682B4", "foreground": "white"}},
            "TCombobox": {"configure": {"fieldbackground": "#FFFFFF", "arrowcolor": "#00008B"}}
        })
        self.style.map("TButton", background=[("active", "#00008B")])
        self.style.map("TNotebook.Tab", background=[("selected", "#4682B4")], foreground=[("selected", "white")])
        self.style.map("TRadiobutton", foreground=[("selected", "#00008B")])
        self.style.map("TCombobox", fieldbackground=[("readonly", "#F0F8FF")])

    def apply_theme(self):
        self.style.theme_use("light_blue")
        bg_color = "#F0F8FF"
        fg_color = "#00008B"
        self.root.configure(bg=bg_color)

        def get_all_children(widget):
            children = []
            def collect(w):
                children.extend(w.winfo_children())
                for child in w.winfo_children():
                    collect(child)
            collect(widget)
            return children

        for widget in get_all_children(self.root):
            try:
                if isinstance(widget, (scrolledtext.ScrolledText, tk.Text)):
                    widget.configure(
                        bg="#FFFFFF",
                        fg=fg_color,
                        insertbackground=fg_color,
                        relief="flat",
                        borderwidth=1,
                        highlightthickness=1,
                        highlightbackground="#ADD8E6"
                    )
                elif isinstance(widget, tk.Label):
                    widget.configure(bg=bg_color, fg=fg_color)
                elif isinstance(widget, tk.Canvas):
                    widget.configure(bg="#ADD8E6", highlightthickness=0)
            except:
                pass

    def setup_menu(self):
        menubar = Menu(self.root, bg="#4682B4", fg="white", activebackground="#00008B", activeforeground="white")
        self.root.config(menu=menubar)

        file_menu = Menu(menubar, tearoff=0, bg="#ADD8E6", fg="#00008B")
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Export Profile", command=self.export_profile)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)

        view_menu = Menu(menubar, tearoff=0, bg="#ADD8E6", fg="#00008B")
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_command(label="Show Favorites", command=self.show_favorites)
        view_menu.add_command(label="Fullscreen", command=self.toggle_fullscreen)

        tools_menu = Menu(menubar, tearoff=0, bg="#ADD8E6", fg="#00008B")
        menubar.add_cascade(label="Tools", menu=tools_menu)
        tools_menu.add_command(label="Random Tip", command=self.show_random_tip)
        tools_menu.add_command(label="Search History", command=self.show_search_history)
        tools_menu.add_command(label="Age Calculator", command=self.show_age_calculator)

        help_menu = Menu(menubar, tearoff=0, bg="#ADD8E6", fg="#00008B")
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
        help_menu.add_command(label="Feedback", command=self.show_feedback_form)

    def toggle_fullscreen(self):
        self.root.attributes("-fullscreen", not self.root.attributes("-fullscreen"))

    def export_profile(self):
        try:
            with open("pet_profile.txt", "w") as f:
                f.write(f"Pet: {self.current_pet.get()} {self.current_breed.get()}\n")
                f.write(f"Name: {self.pet_profile['name']}\n")
                f.write(f"Age: {self.pet_profile['age']}\n")
                f.write(f"Weight: {self.pet_profile['weight']} kg\n")
                f.write("Notes:\n" + "\n".join(self.pet_profile['notes']))
            messagebox.showinfo("Export", "Profile exported to pet_profile.txt")
        except Exception as e:
            messagebox.showerror("Error", f"Could not export: {e}")

    def show_about(self):
        messagebox.showinfo("About", "Ultimate Pet Care Advisor\nVersion 4.0\nBuilt for @RUDRAKSHARMA18\nNovember 15, 2025")

    def show_feedback_form(self):
        feedback_win = Toplevel(self.root)
        feedback_win.title("Feedback")
        feedback_win.geometry("400x300")
        feedback_win.configure(bg="#F0F8FF")

        tk.Label(feedback_win, text="Your Feedback:", bg="#F0F8FF", fg="#00008B", font=("Helvetica", 14)).pack(pady=10)
        feedback_text = scrolledtext.ScrolledText(feedback_win, height=10, width=40)
        feedback_text.pack(pady=10)
        ttk.Button(feedback_win, text="Submit", command=lambda: messagebox.showinfo("Thank You", "Feedback received!")).pack(pady=10)

    def show_random_tip(self):
        tip = get_random_tip(self.current_pet.get())
        messagebox.showinfo("Random Tip", tip)

    def show_favorites(self):
        fav_win = Toplevel(self.root)
        fav_win.title("My Favorites")
        fav_win.geometry("500x400")
        fav_win.configure(bg="#F0F8FF")
        fav_text = scrolledtext.ScrolledText(fav_win, wrap=tk.WORD, height=20, font=("Helvetica", 12))
        fav_text.pack(fill="both", expand=True, padx=10, pady=10)
        if self.favorites:
            for fav in self.favorites:
                fav_text.insert(tk.END, f"• {fav}\n\n")
        else:
            fav_text.insert(tk.END, "No favorites added yet.")

    def add_to_favorites(self, tip):
        if tip not in self.favorites:
            self.favorites.append(tip)
            messagebox.showinfo("Added", "Tip added to favorites!")

    def show_search_history(self):
        hist_win = Toplevel(self.root)
        hist_win.title("Search History")
        hist_win.geometry("400x300")
        hist_win.configure(bg="#F0F8FF")
        hist_list = tk.Listbox(hist_win, font=("Helvetica", 12), bg="white", fg="#00008B")
        hist_list.pack(fill="both", expand=True, padx=10, pady=10)
        for query in self.search_history[-10:]:
            hist_list.insert(tk.END, query)

    def show_age_calculator(self):
        if self.pet_profile["age"] > 0:
            equiv = calculate_pet_age(self.current_pet.get(), self.pet_profile["age"])
            messagebox.showinfo("Age Calculator", f"Human equivalent age: ~{equiv} years")
        else:
            messagebox.showwarning("No Age", "Enter age in profile first.")

    def setup_ui(self):
        self.home_canvas = tk.Canvas(self.root, height=150, highlightthickness=0)
        self.home_canvas.pack(fill="x", pady=10)
        self.home_canvas.bind("<Configure>", lambda e: self.draw_welcome_graphic())

        title_frame = ttk.Frame(self.root)
        title_frame.pack(fill="x", pady=5)
        title = ttk.Label(title_frame, text="Ultimate Pet Care Advisor", font=("Helvetica", 30, "bold"), foreground="#00008B")
        title.pack()

        toolbar = ttk.Frame(self.root)
        toolbar.pack(fill="x", pady=10, padx=10)
        ttk.Button(toolbar, text="Refresh", command=self.show_tips).pack(side="left", padx=5)
        ttk.Button(toolbar, text="Random Tip", command=self.show_random_tip).pack(side="left", padx=5)
        ttk.Button(toolbar, text="Favorites", command=self.show_favorites).pack(side="left", padx=5)
        ttk.Button(toolbar, text="Profile", command=lambda: self.notebook.select(self.tab_profile)).pack(side="left", padx=5)

        select_frame = ttk.Frame(self.root)
        select_frame.pack(fill="x", pady=10, padx=10)
        pet_frame = ttk.LabelFrame(select_frame, text="Pet Type", padding=10)
        pet_frame.pack(side="left", fill="x", expand=True)
        pets = ["dog", "cat", "bird", "fish"]
        for i, pet in enumerate(pets):
            rb = ttk.Radiobutton(pet_frame, text=f"{pet.capitalize()} {self.get_pet_emoji(pet)}", variable=self.current_pet, value=pet, command=self.update_breed_menu)
            rb.grid(row=0, column=i, padx=15, pady=5, sticky="ew")
        pet_frame.columnconfigure(tuple(range(len(pets))), weight=1)

        breed_frame = ttk.LabelFrame(select_frame, text="Breed", padding=10)
        breed_frame.pack(side="left", fill="x", expand=True, padx=10)
        self.breed_menu = ttk.Combobox(breed_frame, textvariable=self.current_breed, values=BREEDS["dog"], state="readonly", font=("Helvetica", 14))
        self.breed_menu.pack(fill="x")
        self.breed_menu.bind("<<ComboboxSelected>>", lambda e: self.show_tips())
        ToolTip(self.breed_menu, "Select breed for specific tips")

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, pady=10, padx=10)

        self.tab_home = ttk.Frame(self.notebook)
        self.tab_profile = ttk.Frame(self.notebook)
        self.tab_tips = ttk.Frame(self.notebook)
        self.tab_search = ttk.Frame(self.notebook)
        self.tab_quiz = ttk.Frame(self.notebook)
        self.tab_resources = ttk.Frame(self.notebook)
        self.tab_fun = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_home, text="Home")
        self.notebook.add(self.tab_profile, text="My Pet")
        self.notebook.add(self.tab_tips, text="Tips")
        self.notebook.add(self.tab_search, text="Search")
        self.notebook.add(self.tab_quiz, text="Quiz")
        self.notebook.add(self.tab_resources, text="Resources")
        self.notebook.add(self.tab_fun, text="Fun Facts")

        self.setup_home_tab()
        self.setup_profile_tab()
        self.setup_tips_tab()
        self.setup_search_tab()
        self.setup_quiz_tab()
        self.setup_resources_tab()
        self.setup_fun_tab()

        self.status_var = tk.StringVar(value="Welcome! Select a pet to begin.")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief="sunken", padding=5, font=("Helvetica", 12))
        status_bar.pack(fill="x", side="bottom")

        self.apply_theme()
        self.show_tips()

    def get_pet_emoji(self, pet):
        return {"dog": "🐶", "cat": "🐱", "bird": "🐦", "fish": "🐟"}.get(pet, "")

    def update_breed_menu(self):
        pet = self.current_pet.get()
        self.current_breed.set(BREEDS[pet][0])
        self.breed_menu['values'] = BREEDS[pet]
        self.show_tips()
        self.status_var.set(f"Selected {pet.capitalize()} - Ready!")

    def draw_welcome_graphic(self):
        self.home_canvas.delete("all")
        width = self.home_canvas.winfo_width()
        if width < 100:
            return
        self.home_canvas.create_rectangle(0, 0, width, 150, fill="#4682B4", outline="")
        self.home_canvas.create_text(width/2, 75, text="Welcome to Pet Care Advisor!", font=("Helvetica", 32, "bold"), fill="white")

    def setup_home_tab(self):
        home_frame = ttk.Frame(self.tab_home)
        home_frame.pack(fill="both", expand=True, padx=20, pady=20)
        ttk.Label(home_frame, text="Overview", font=("Helvetica", 18, "bold")).pack(pady=10)
        overview_text = scrolledtext.ScrolledText(home_frame, wrap=tk.WORD, height=20, font=("Helvetica", 12))
        overview_text.pack(fill="both", expand=True)
        overview_text.insert(tk.END, "This app provides comprehensive pet care tips, quizzes, and more.\n\nFeatures:\n• Personalized profiles\n• Breed-specific advice\n• Interactive quizzes\n• Fun facts and tools")
        overview_text.configure(state="disabled")

    def setup_profile_tab(self):
        prof_frame = ttk.Frame(self.tab_profile)
        prof_frame.pack(pady=20, padx=20, fill="both", expand=True)

        ttk.Label(prof_frame, text="Pet Name:", font=("Helvetica", 14)).grid(row=0, column=0, sticky="w", pady=5)
        self.name_entry = ttk.Entry(prof_frame, width=30, font=("Helvetica", 14))
        self.name_entry.grid(row=0, column=1, pady=5)

        ttk.Label(prof_frame, text="Age (years):", font=("Helvetica", 14)).grid(row=1, column=0, sticky="w", pady=5)
        self.age_entry = ttk.Entry(prof_frame, width=30, font=("Helvetica", 14))
        self.age_entry.grid(row=1, column=1, pady=5)

        ttk.Label(prof_frame, text="Weight (kg):", font=("Helvetica", 14)).grid(row=2, column=0, sticky="w", pady=5)
        self.weight_entry = ttk.Entry(prof_frame, width=30, font=("Helvetica", 14))
        self.weight_entry.grid(row=2, column=1, pady=5)

        ttk.Button(prof_frame, text="Save Profile", command=self.save_profile).grid(row=3, column=0, columnspan=2, pady=10)

        ttk.Label(prof_frame, text="Notes:", font=("Helvetica", 14)).grid(row=4, column=0, sticky="w", pady=5)
        self.note_entry = ttk.Entry(prof_frame, width=50, font=("Helvetica", 14))
        self.note_entry.grid(row=4, column=1, pady=5)
        ttk.Button(prof_frame, text="Add Note", command=self.add_note).grid(row=5, column=0, columnspan=2, pady=5)

        self.profile_display = scrolledtext.ScrolledText(prof_frame, height=10, font=("Helvetica", 12))
        self.profile_display.grid(row=6, column=0, columnspan=2, sticky="ew", pady=10)

        calc_frame = ttk.LabelFrame(prof_frame, text="Tools")
        calc_frame.grid(row=7, column=0, columnspan=2, sticky="ew", pady=10)
        ttk.Button(calc_frame, text="Human Age", command=self.show_age_calculator).pack(side="left", padx=5)
        ttk.Button(calc_frame, text="Food Amount", command=self.calc_food).pack(side="left", padx=5)

    def save_profile(self):
        self.pet_profile["name"] = self.name_entry.get()
        try:
            self.pet_profile["age"] = float(self.age_entry.get())
            self.pet_profile["weight"] = float(self.weight_entry.get())
        except ValueError:
            messagebox.showerror("Input Error", "Age and weight must be numbers.")
            return
        self.update_profile_display()
        self.status_var.set("Profile saved!")

    def add_note(self):
        note = self.note_entry.get().strip()
        if note:
            self.pet_profile["notes"].append(note)
            self.note_entry.delete(0, tk.END)
            self.update_profile_display()

    def update_profile_display(self):
        self.profile_display.delete(1.0, tk.END)
        pet = self.current_pet.get()
        breed = self.current_breed.get()
        self.profile_display.insert(tk.END, f"{pet.capitalize()} Profile: {breed}\n\n")
        self.profile_display.insert(tk.END, f"Name: {self.pet_profile['name']}\n")
        self.profile_display.insert(tk.END, f"Age: {self.pet_profile['age']} years\n")
        self.profile_display.insert(tk.END, f"Weight: {self.pet_profile['weight']} kg\n\n")
        self.profile_display.insert(tk.END, "Notes:\n")
        for note in self.pet_profile["notes"]:
            self.profile_display.insert(tk.END, f"• {note}\n")

        if self.pet_profile["name"]:
            tip = get_random_tip(pet)
            self.profile_display.insert(tk.END, f"\nPersonalized Tip for {self.pet_profile['name']}: {tip}")

    def calc_food(self):
        if self.pet_profile["weight"] > 0:
            amount = calculate_food_amount(self.current_pet.get(), self.pet_profile["weight"])
            messagebox.showinfo("Food Calculator", f"Daily food: ~{amount:.2f} kg (consult vet)")
        else:
            messagebox.showwarning("No Weight", "Enter weight in profile first.")

    def setup_tips_tab(self):
        tips_frame = ttk.Frame(self.tab_tips)
        tips_frame.pack(fill="both", expand=True, padx=10, pady=10)

        category_var = tk.StringVar(value="all")
        categories = ["all"] + list(PET_TIPS["dog"].keys())
        ttk.Label(tips_frame, text="Select Category:", font=("Helvetica", 14)).pack(anchor="w", pady=5)
        category_menu = ttk.OptionMenu(tips_frame, category_var, "all", *categories, command=lambda x: self.show_tips(category=x if x != "all" else None))
        category_menu.pack(anchor="w", pady=5)

        self.tips_text = scrolledtext.ScrolledText(tips_frame, wrap=tk.WORD, height=20, font=("Helvetica", 12))
        self.tips_text.pack(fill="both", expand=True)
        self.tips_text.tag_config("header", font=("Helvetica", 14, "bold"), foreground="#00008B")
        self.tips_text.tag_config("bullet", foreground="#4682B4")
        self.tips_text.bind("<Button-3>", self.show_tip_menu)

    def show_tip_menu(self, event):
        try:
            index = self.tips_text.index("@%s,%s" % (event.x, event.y))
            line = self.tips_text.get(f"{index} linestart", f"{index} lineend")
            if line.startswith("• "):
                tip = line[2:].strip()
                menu = Menu(self.root, tearoff=0)
                menu.add_command(label="Add to Favorites", command=lambda: self.add_to_favorites(tip))
                menu.post(event.x_root, event.y_root)
        except:
            pass

    def show_tips(self, category=None):
        pet = self.current_pet.get()
        breed = self.current_breed.get()
        self.tips_text.delete(1.0, tk.END)
        if pet in PET_TIPS:
            categories = [category] if category else PET_TIPS[pet].keys()
            for cat in categories:
                if cat in PET_TIPS[pet]:
                    self.tips_text.insert(tk.END, f"\n{cat.upper()}\n", "header")
                    self.tips_text.insert(tk.END, "-" * 50 + "\n")
                    for tip in PET_TIPS[pet][cat]:
                        self.tips_text.insert(tk.END, f"• {tip}\n\n", "bullet")
            if pet in BREED_TIPS and breed in BREED_TIPS[pet]:
                self.tips_text.insert(tk.END, f"\n{breed.upper()} TIPS\n", "header")
                self.tips_text.insert(tk.END, "-" * 50 + "\n")
                for tip in BREED_TIPS[pet][breed]:
                    self.tips_text.insert(tk.END, f"• {tip}\n\n", "bullet")

    def setup_search_tab(self):
        search_frame = ttk.Frame(self.tab_search)
        search_frame.pack(pady=20, padx=20, fill="x")

        ttk.Label(search_frame, text="Keyword for Fuzzy Search:", font=("Helvetica", 14)).pack(anchor="w")
        self.search_entry = ttk.Entry(search_frame, width=50, font=("Helvetica", 14))
        self.search_entry.pack(pady=5, fill="x")
        self.search_entry.bind("<Return>", lambda e: self.perform_search())

        search_btn = ttk.Button(search_frame, text="Search", command=self.perform_search)
        search_btn.pack(pady=5, anchor="w")

        self.search_results = scrolledtext.ScrolledText(self.tab_search, height=18, font=("Helvetica", 12))
        self.search_results.pack(fill="both", expand=True, padx=10, pady=10)
        self.search_results.tag_config("header", font=("Helvetica", 13, "bold"), foreground="#00008B")

    def perform_search(self):
        keyword = self.search_entry.get().strip()
        pet = self.current_pet.get()
        if not keyword:
            messagebox.showwarning("Input Required", "Enter a keyword.")
            return
        self.search_history.append(keyword)
        results = fuzzy_search_tips(pet, keyword)
        self.search_results.delete(1.0, tk.END)
        for res in results:
            self.search_results.insert(tk.END, res + "\n\n", "header" if res.startswith("[") else "")

    def setup_quiz_tab(self):
        self.quiz_frame = ttk.Frame(self.tab_quiz)
        self.quiz_frame.pack(pady=20, padx=20, fill="both", expand=True)

        self.progress = ttk.Progressbar(self.quiz_frame, orient="horizontal", length=500, mode="determinate", maximum=len(QUIZ))
        self.progress.pack(pady=10)

        self.quiz_index = 0
        self.score = 0
        self.show_quiz_question()

    def show_quiz_question(self):
        for widget in self.quiz_frame.winfo_children():
            if widget != self.progress:
                widget.destroy()

        if self.quiz_index >= len(QUIZ):
            self.show_quiz_result()
            return

        q = QUIZ[self.quiz_index]
        question_label = ttk.Label(self.quiz_frame, text=f"Q{self.quiz_index + 1}/{len(QUIZ)}: {q['q']}", font=("Helvetica", 14, "bold"), wraplength=800)
        question_label.pack(pady=10, anchor="w")

        self.selected_answer = tk.IntVar(value=-1)
        opt_frame = ttk.Frame(self.quiz_frame)
        opt_frame.pack(anchor="w", padx=20)
        for i, opt in enumerate(q["options"]):
            ttk.Radiobutton(opt_frame, text=opt, variable=self.selected_answer, value=i).pack(anchor="w", pady=3)

        btn_frame = ttk.Frame(self.quiz_frame)
        btn_frame.pack(pady=15, anchor="w", padx=20)
        ttk.Button(btn_frame, text="Submit", command=self.check_answer).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Skip", command=self.skip_question).pack(side="left", padx=5)

        self.progress["value"] = self.quiz_index

    def skip_question(self):
        self.quiz_index += 1
        self.show_quiz_question()

    def check_answer(self):
        user_ans = self.selected_answer.get()
        if user_ans == -1:
            messagebox.showwarning("Select", "Choose an option.")
            return
        q = QUIZ[self.quiz_index]
        if user_ans == q["a"]:
            self.score += 1
            messagebox.showinfo("Correct!", f"Yes! {q['explanation']}")
        else:
            correct_opt = q["options"][q["a"]]
            messagebox.showinfo("Incorrect", f"Correct: {correct_opt}\n{q['explanation']}")
        self.quiz_index += 1
        self.show_quiz_question()

    def show_quiz_result(self):
        for widget in self.quiz_frame.winfo_children():
            if widget != self.progress:
                widget.destroy()
        self.progress["value"] = len(QUIZ)
        result_label = ttk.Label(self.quiz_frame, text="Quiz Done!", font=("Helvetica", 18, "bold"))
        result_label.pack(pady=20)
        score_label = ttk.Label(self.quiz_frame, text=f"Score: {self.score}/{len(QUIZ)} ({(self.score / len(QUIZ)) * 100:.1f}%)", font=("Helvetica", 16))
        score_label.pack(pady=10)
        feedback = "Outstanding!" if self.score / len(QUIZ) > 0.8 else "Well Done!" if self.score / len(QUIZ) > 0.5 else "Practice More!"
        ttk.Label(self.quiz_frame, text=feedback, font=("Helvetica", 14, "italic")).pack(pady=5)
        ttk.Button(self.quiz_frame, text="Restart Quiz", command=self.reset_quiz).pack(pady=10)

    def reset_quiz(self):
        self.quiz_index = 0
        self.score = 0
        self.progress["value"] = 0
        self.show_quiz_question()

    def setup_resources_tab(self):
        res_frame = ttk.Frame(self.tab_resources)
        res_frame.pack(pady=20, padx=20, fill="both", expand=True)

        ttk.Label(res_frame, text="Trusted Resources", font=("Helvetica", 16, "bold")).pack(pady=10)

        resources = [
            ("ASPCA Pet Care", "https://www.aspca.org/pet-care"),
            ("AVMA Resources", "https://www.avma.org/resources/pet-owners"),
            ("PetMD Articles", "https://www.petmd.com"),
            ("RSPCA Advice", "https://www.rspca.org.uk/adviceandwelfare"),
            ("AKC Dog Care", "https://www.akc.org/expert-advice/health"),
            ("CFA Cat Care", "https://cfa.org/cat-care")
        ]

        tree = ttk.Treeview(res_frame, columns=("Name",), show="headings", height=12)
        tree.heading("Name", text="Resource")
        tree.pack(fill="both", expand=True, pady=10)

        for name, url in resources:
            tree.insert("", "end", values=(name,), tags=(url,))

        tree.bind("<Double-1>", lambda e: self.open_resource(tree))

        scrollbar = ttk.Scrollbar(res_frame, orient="vertical", command=tree.yview)
        scrollbar.pack(side="right", fill="y")
        tree.configure(yscrollcommand=scrollbar.set)

    def open_resource(self, tree):
        item = tree.selection()
        if item:
            url = tree.item(item, "tags")[0]
            open_link(url)

    def setup_fun_tab(self):
        fun_frame = ttk.Frame(self.tab_fun)
        fun_frame.pack(pady=20, padx=20, fill="both", expand=True)

        self.fun_text = scrolledtext.ScrolledText(fun_frame, wrap=tk.WORD, height=20, font=("Helvetica", 12))
        self.fun_text.pack(fill="both", expand=True)
        self.fun_text.tag_config("fact", font=("Helvetica", 13, "italic"), foreground="#D81B60")

        ttk.Button(fun_frame, text="Load Fun Facts", command=self.show_fun_facts).pack(pady=10)

    def show_fun_facts(self):
        pet = self.current_pet.get()
        self.fun_text.delete(1.0, tk.END)
        if "fun_facts" in PET_TIPS[pet]:
            self.fun_text.insert(tk.END, f"Fun Facts about {pet.capitalize()}s:\n\n", "header")
            for fact in PET_TIPS[pet]["fun_facts"]:
                self.fun_text.insert(tk.END, f"★ {fact}\n\n", "fact")

# =============================================
# LAUNCH APPLICATION
# =============================================
if __name__ == "__main__":
    root = tk.Tk()
    app = PetCareApp(root)
    root.mainloop()
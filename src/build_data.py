"""Build the kettlebell movement library + sample workout templates as JSON."""
import json, re

# ---------------------------------------------------------------------------
# Muscle groups (match the body map regions in the app)
MUSCLES = {
    "shoulders": "Shoulders", "chest": "Chest", "biceps": "Biceps", "triceps": "Triceps",
    "forearms": "Forearms & grip", "abs": "Abs", "obliques": "Obliques",
    "upper_back": "Upper back & traps", "lats": "Lats", "lower_back": "Lower back",
    "glutes": "Glutes", "quads": "Quads", "hamstrings": "Hamstrings",
    "adductors": "Inner thighs", "calves": "Calves", "hip_flexors": "Hip flexors",
}

PATTERNS = {
    "hinge": ("Hinge", "lower"), "squat": ("Squat", "lower"), "lunge": ("Lunge", "lower"),
    "push_v": ("Overhead push", "upper"), "push_h": ("Chest push", "upper"),
    "pull": ("Pull", "upper"), "arms": ("Arms", "upper"),
    "rotation": ("Rotation", "core"), "core": ("Core", "core"),
    "flow": ("Flow", "core"), "carry": ("Carry", "core"), "getup": ("Get-up", "core"),
}

# id, name, aliases, pattern, primary, secondary, side, mode, level, grip, reps, unit, kneel_ok, cue, verify
# side: bi = both arms/legs together, uni = one side at a time, alt = alternating
# mode: ballistic / grind / hold      level 1-3      grip 0-2 (forearm load)
# unit: total / side / dir / sec
M = [
 # --- Hinge
 ("swing","Two-Hand Swing",["Kettlebell Swing","Swing","Russian Swing"],"hinge",["glutes","hamstrings"],["lower_back","lats","abs","forearms"],"bi","ballistic",1,2,15,"total",False,"Hike the bell back between your thighs, snap the hips forward and let it float to chest height. Arms are just ropes.",False),
 ("swing_1a","One-Arm Swing",["Single-Arm Swing"],"hinge",["glutes","hamstrings"],["obliques","lower_back","lats","forearms"],"uni","ballistic",2,2,10,"side",False,"Same hip snap as the two-hand swing; keep shoulders square and resist the twist.",False),
 ("swing_h2h","Hand-to-Hand Swing",["Alternating Swing","Alternating Swings"],"hinge",["glutes","hamstrings"],["obliques","forearms","lats"],"alt","ballistic",2,2,20,"total",False,"Switch hands at the top when the bell floats weightless.",False),
 ("high_swing_1a","High Swing + Rotation",["Single-Arm High Swing + Rotation"],"hinge",["glutes","hamstrings","obliques"],["shoulders","forearms"],"uni","ballistic",2,2,10,"side",False,"One-arm swing driven higher, rotating the torso toward the working side at the top.",True),
 ("woodchop_swing","Rotational Woodchop Swing",["Woodchop Swing"],"hinge",["glutes","obliques"],["hamstrings","shoulders","abs"],"alt","ballistic",2,1,16,"total",False,"Swing on a diagonal: from outside one knee up across the body, pivoting the back foot.",True),
 ("atlas_swing","Atlas Swing",[],"hinge",["glutes","hamstrings","shoulders"],["abs","forearms"],"bi","ballistic",2,2,16,"total",False,"Creator-named swing variation; check the reference video for the exact path.",True),
 ("deadlift","Deadlift",["Kettlebell Deadlift","Sumo Deadlift"],"hinge",["glutes","hamstrings"],["quads","lower_back","forearms"],"bi","grind",1,1,12,"total",False,"Bell between the feet, push hips back, flat back, stand tall by driving through the floor.",False),
 ("suitcase_deadlift","Suitcase Deadlift",["Groceries"],"hinge",["glutes","hamstrings","obliques"],["forearms","quads"],"uni","grind",1,2,12,"side",False,"Bell beside one foot; stand up without leaning toward or away from it.",False),
 ("rdl","Romanian Deadlift",["RDL"],"hinge",["hamstrings","glutes"],["lower_back","forearms"],"bi","grind",1,1,12,"total",False,"Soft knees, slide the bell down the thighs until the hamstrings stretch, then drive hips forward.",False),
 ("sl_rdl","Single-Leg RDL",["Single-Leg Deadlift"],"hinge",["hamstrings","glutes"],["lower_back","obliques","calves"],"uni","grind",2,1,10,"side",False,"Hinge on one leg, back leg reaching long behind you, hips square to the floor.",False),
 ("glute_bridge","Glute Bridge",["Elevated Glute Bridge","Hip Bridge"],"hinge",["glutes"],["hamstrings","abs"],"bi","grind",1,0,15,"total",False,"Bell on the hips, drive up through the heels and squeeze the glutes at the top; ribs down.",False),
 ("clean","Clean",["Kettlebell Clean"],"hinge",["glutes","hamstrings"],["lats","biceps","forearms","abs"],"uni","ballistic",2,1,8,"side",False,"Swing the bell back, then zip it up close to the body so it rolls softly into the rack. No banging the forearm.",False),
 ("dead_clean","Dead Clean",[],"hinge",["glutes","hamstrings","quads"],["upper_back","forearms"],"uni","ballistic",2,1,5,"side",False,"Clean from a dead stop on the floor every rep, no backswing.",False),
 ("high_pull","High Pull",["Two-Hand High Pull"],"pull",["upper_back","glutes"],["shoulders","hamstrings","forearms"],"bi","ballistic",1,2,12,"total",False,"Swing, then pull the elbows high and back so the bell floats to chest height.",False),
 ("high_pull_1a","Single-Arm High Pull",[],"pull",["upper_back","glutes"],["shoulders","hamstrings","forearms","obliques"],"uni","ballistic",2,2,10,"side",False,"Hip snap, then pull the elbow high and back; the bell stops at chest height.",False),
 ("cross_body_high_pull","Cross-Body High Pull",[],"pull",["upper_back","shoulders","obliques"],["glutes","forearms"],"alt","ballistic",2,1,16,"total",True,"Pull the bell from outside one hip diagonally up toward the opposite shoulder.",True),
 ("rotational_high_pull","Rotational High Pull",[],"pull",["upper_back","obliques","glutes"],["shoulders","forearms"],"uni","ballistic",2,1,10,"side",False,"High pull with a pivot so the torso rotates toward the working arm.",True),
 ("ballistic_upright_row","Ballistic Upright Row",[],"pull",["shoulders","upper_back"],["glutes","biceps"],"bi","ballistic",1,1,20,"total",False,"Hip drive pops the bell up; guide it to chest height with elbows leading.",True),
 ("snatch","Snatch",["Kettlebell Snatch"],"hinge",["glutes","hamstrings","shoulders"],["upper_back","forearms","obliques"],"uni","ballistic",3,2,8,"side",False,"High-pull path, then punch the hand through so the bell lands softly overhead.",False),
 ("figure_8","Figure 8",[],"flow",["hamstrings","glutes","forearms"],["obliques"],"bi","ballistic",1,2,10,"total",False,"Stay hinged and pass the bell hand to hand through the legs in a figure-eight.",False),
 # --- Squat
 ("goblet_squat","Goblet Squat",["Squat","Kettlebell Squat"],"squat",["quads","glutes"],["adductors","abs","upper_back"],"bi","grind",1,0,12,"total",False,"Hold the bell by the horns at your chest; sit between your heels, elbows inside the knees.",False),
 ("sumo_squat","Sumo Squat",[],"squat",["quads","adductors","glutes"],["forearms"],"bi","grind",1,1,12,"total",False,"Wide stance, toes out, bell hanging at arm's length between the legs.",False),
 ("split_squat","Split-Stance Squat",["Split Squat","Split-Stance Lunge"],"lunge",["quads","glutes"],["adductors","abs"],"uni","grind",1,0,10,"side",False,"Staggered stance, drop the back knee straight down, keep the torso tall.",False),
 ("cossack_squat","Cossack Squat",[],"squat",["adductors","quads","glutes"],["hamstrings"],"alt","grind",2,0,8,"side",False,"Wide stance, sit deep into one hip while the other leg stays straight, toes up.",False),
 ("rack_squat","Front Rack Squat",["Single Rack Squat"],"squat",["quads","glutes"],["abs","obliques"],"uni","grind",2,0,8,"side",False,"Bell in the rack position on one side; squat without leaning toward it.",False),
 ("thruster","Thruster",[],"squat",["quads","glutes","shoulders"],["triceps","abs"],"bi","ballistic",2,0,10,"total",False,"Squat, then drive out of the bottom straight into a press overhead in one motion.",False),
 # --- Lunge
 ("reverse_lunge","Reverse Lunge",["Lunge"],"lunge",["quads","glutes"],["adductors","abs"],"alt","grind",1,0,10,"total",False,"Step back, lower the back knee toward the floor, drive through the front foot to stand.",False),
 ("pivot_lunge","Pivot Lunge",[],"lunge",["quads","glutes","obliques"],["adductors"],"alt","grind",2,0,12,"total",False,"Pivot on the back foot and turn the hips into a lunge facing the side.",True),
 ("lateral_lunge","Lateral Lunge",["Side Lunge"],"lunge",["adductors","quads","glutes"],["hamstrings"],"alt","grind",1,0,8,"side",False,"Step wide to one side and sit into that hip, other leg straight.",False),
 ("reverse_lunge_swing","Reverse Lunge Swing",[],"lunge",["glutes","quads","hamstrings"],["forearms","obliques"],"alt","ballistic",3,2,16,"total",False,"Swing the bell as you step back into a lunge; creator variation, check the reference video.",True),
 # --- Overhead push
 ("shoulder_press","Shoulder Press",["Press","Strict Press","Vertical Press","KB Press","Kneeling Press"],"push_v",["shoulders","triceps"],["upper_back","abs"],"uni","grind",1,0,8,"side",True,"From the rack, press straight up until the biceps is by your ear; glutes and abs tight.",False),
 ("push_press","Push Press",[],"push_v",["shoulders","triceps","quads"],["calves","abs"],"uni","ballistic",2,0,6,"side",False,"Short dip of the knees, drive up and use that pop to finish the press.",False),
 ("bottoms_up_press","Bottoms-Up Press",[],"push_v",["shoulders","forearms"],["triceps","abs"],"uni","grind",3,2,6,"side",True,"Hold the bell upside down, crush the handle and press slowly with the forearm vertical.",False),
 ("jackknife_bu_press","Jackknife Bottoms-Up Press",[],"push_v",["shoulders","forearms","abs"],["triceps"],"uni","grind",3,2,10,"total",False,"Creator variation of the bottoms-up press; check the reference video.",True),
 ("offset_press","Offset Press",[],"push_v",["shoulders","triceps","obliques"],["abs"],"uni","grind",2,0,10,"side",True,"Press with the load off-centre so the trunk has to resist leaning.",True),
 ("press_out","Press-Out",["Squat Press-Out"],"push_h",["shoulders","chest"],["abs","triceps"],"bi","grind",1,0,10,"total",True,"Hold the bell by the horns at your chest and press it straight out, then pull it back.",False),
 # --- Chest push
 ("floor_press","Chest Press",["Floor Press","Lying Chest Press","Single-Arm Chest Press","Horizontal Chest Press"],"push_h",["chest","triceps"],["shoulders"],"uni","grind",1,0,10,"side",False,"Lying on your back, press the bell up over the shoulder; pause with the triceps on the floor.",False),
 ("seated_chest_press","45° Seated Chest Press",[],"push_h",["chest","shoulders","triceps"],["abs"],"bi","grind",1,0,10,"total",False,"Sit leaning back about 45° and press the bell up and away from the chest.",True),
 ("side_to_side_chest_press","Side-to-Side Chest Press",[],"push_h",["chest","triceps","obliques"],["abs"],"alt","grind",2,0,10,"total",False,"Lying press that alternates which side the bell travels to.",True),
 ("horizontal_twist_press","Horizontal Twist Press",[],"push_h",["chest","shoulders","obliques"],["triceps"],"alt","grind",2,0,10,"total",True,"Press the bell out from the chest while rotating the torso to one side.",True),
 ("reverse_grip_chest_press","Reverse-Grip Chest Press",[],"push_h",["chest","triceps"],["biceps","shoulders"],"bi","grind",2,1,15,"total",False,"Lying chest press holding the handle with palms facing you.",False),
 ("crush_grip_press","Crush-Grip Press",["Squeeze Press","Crush Press"],"push_h",["chest","shoulders","triceps"],["forearms"],"bi","grind",1,1,10,"total",True,"Squeeze the bell body between both palms and press it out; keep squeezing the whole time.",False),
 ("pushup","Push-Up",[],"push_h",["chest","triceps"],["shoulders","abs"],"bi","grind",1,0,10,"total",False,"Plank from head to heel, chest to the floor, push away.",False),
 ("kb_pushup","Kettlebell Push-Up",["KB Push-Up","KB Grip Push-Up"],"push_h",["chest","triceps"],["shoulders","abs","forearms"],"bi","grind",1,1,10,"total",False,"Hands on the bell handle(s) for extra depth; keep the plank tight.",False),
 ("crush_grip_pushup","Crush-Grip Push-Up",[],"push_h",["chest","triceps"],["forearms","abs"],"bi","grind",2,1,10,"total",False,"Both hands squeezing the bell body under your chest; elbows close to the ribs.",False),
 ("offset_pushup","Offset Push-Up",[],"push_h",["chest","triceps","obliques"],["shoulders"],"uni","grind",2,0,8,"side",False,"One hand on the bell, one on the floor; switch sides between sets.",False),
 ("pushup_pull_through","Push-Up Pull-Through",["Push-up Pull Thru"],"push_h",["chest","triceps","abs","obliques"],["lats","shoulders"],"alt","grind",2,1,10,"side",False,"Push-up, then reach under your body and drag the bell to the other side without twisting the hips.",False),
 # --- Pull
 ("row","One-Arm Row",["Row","Bent-Over Row","Single-Arm Row","Split-Stance Row","Kickstand Row"],"pull",["lats","upper_back"],["biceps","forearms"],"uni","grind",1,1,10,"side",True,"Hinge, flat back, pull the elbow toward your hip and squeeze the shoulder blade.",False),
 ("ballistic_row","Ballistic Row",[],"pull",["lats","upper_back"],["glutes","hamstrings","forearms"],"alt","ballistic",2,2,20,"total",True,"From a hinge, swing the bell back and row it explosively toward the hip.",True),
 ("cross_body_row","Cross-Body Row",[],"pull",["lats","upper_back","obliques"],["biceps"],"uni","grind",2,1,8,"side",False,"Row the bell from outside the opposite foot across the body toward your hip.",True),
 ("rotational_row","Rotational Row",["Row + Rotation"],"pull",["lats","upper_back","obliques"],["biceps"],"uni","grind",2,1,8,"side",True,"Row, then open the chest and rotate toward the working side at the top.",True),
 ("renegade_row","Renegade Row",[],"pull",["lats","abs","obliques"],["chest","triceps"],"alt","grind",2,1,8,"side",False,"From a plank with one hand on the bell, row it up without the hips rotating.",False),
 ("plank_row","Elevated Plank Row",["Plank Row"],"pull",["lats","abs","obliques"],["shoulders"],"uni","grind",2,1,8,"side",False,"Hands elevated in a plank, row the bell with one arm; add a rotation at the top.",True),
 ("high_row","High Row",["Rear-Delt Row"],"pull",["upper_back","shoulders"],["biceps"],"bi","grind",1,1,10,"total",True,"Row with the elbows flared wide toward shoulder height.",False),
 ("upright_row","Upright Row",[],"pull",["shoulders","upper_back"],["biceps"],"bi","grind",1,1,12,"total",True,"Pull the bell straight up the body, elbows leading, no higher than the shoulders.",False),
 ("pullover","Pullover",["Kneeling Pullover","Explosive Pullover"],"pull",["lats","chest"],["triceps","abs"],"bi","grind",1,0,12,"total",True,"Hold the bell by the horns and arc it from over the chest to behind the head with ribs down.",False),
 ("cross_body_pullover","Cross-Body Pullover",[],"pull",["lats","chest","obliques"],["triceps","abs"],"alt","grind",2,0,12,"total",True,"Pullover that travels diagonally over one shoulder, then the other.",True),
 ("side_pull","Side Pull",[],"pull",["lats","obliques"],["forearms"],"uni","grind",2,1,8,"side",False,"Creator variation; check the reference video.",True),
 # --- Arms
 ("bicep_curl","Bicep Curl",["Curl","Kneeling Curl","Slow Curl"],"arms",["biceps"],["forearms"],"bi","grind",1,1,10,"total",True,"Hold the bell by the horns or handle, elbows pinned to the ribs, curl without swinging.",False),
 ("crush_curl","Crush Curl",[],"arms",["biceps","forearms"],["chest"],"bi","grind",1,2,10,"total",True,"Squeeze the bell body between your palms and curl it.",False),
 ("reverse_curl","Reverse Curl",["Kneeling Reverse Curl"],"arms",["forearms","biceps"],[],"bi","grind",1,2,12,"total",True,"Curl with an overhand grip on the handle.",False),
 ("switch_grip_curl","Switch-Grip Curl",["Explosive Switch-Grip Curl"],"arms",["biceps","forearms"],[],"alt","ballistic",2,2,10,"total",True,"Curl, release and catch the handle with the other hand at the top.",True),
 ("tricep_extension","Tricep Extension",["Overhead Tricep Extension","Tri Extension","Standing Tricep Extension"],"arms",["triceps"],["abs","lats"],"bi","grind",1,0,10,"total",True,"Hold the bell overhead by the horns, lower it behind your head, elbows pointing forward.",False),
 ("front_raise","Front Raise",[],"arms",["shoulders"],["upper_back","abs"],"bi","grind",1,1,10,"total",True,"Raise the bell straight out in front to shoulder height with soft elbows.",False),
 ("lateral_raise","Side Raise",["Lateral Raise","KB Side Raise"],"arms",["shoulders"],["upper_back"],"uni","grind",1,1,10,"side",True,"Raise the bell out to the side up to shoulder height.",False),
 # --- Rotation / flow
 ("halo","Halo",["Wide Halo","Extended Halo","Halos to Hips"],"flow",["shoulders","upper_back"],["abs","triceps"],"bi","grind",1,0,10,"total",True,"Hold the bell upside down by the horns and circle it close around your head; alternate directions.",False),
 ("around_the_world","Around the World",["ATW","Slingshot","Around the World Catch"],"flow",["forearms","abs"],["obliques","shoulders"],"bi","ballistic",1,2,16,"total",True,"Pass the bell around your hips hand to hand; alternate directions.",False),
 ("atw_chop","Around-the-World Chop",["ATW Chop","Alternating ATW Chop"],"rotation",["obliques","abs","shoulders"],["forearms","glutes"],"alt","ballistic",2,1,16,"total",True,"Pass the bell around the body, then chop it diagonally across.",True),
 ("wood_chop","Wood Chop",["Woodchop","Cross-Body Wood Chop","Low-to-High Wood Chop"],"rotation",["obliques","abs"],["shoulders","glutes"],"uni","ballistic",1,0,10,"side",True,"Bell travels diagonally from outside one knee to above the opposite shoulder; pivot the back foot.",False),
 ("sword_chop","Sword Chop",[],"rotation",["obliques","shoulders","abs"],["forearms"],"alt","ballistic",2,1,10,"total",True,"Creator variation of the chop, swung like drawing a sword; check the reference video.",True),
 ("russian_twist","Russian Twist",[],"rotation",["obliques","abs"],[],"alt","grind",1,0,20,"total",False,"Seated, feet light or off the floor; rotate through the ribs, tapping the bell beside each hip.",False),
 ("trunk_twist","Trunk Twist",[],"rotation",["obliques","abs"],["shoulders"],"alt","grind",1,0,20,"total",True,"Standing, bell at the chest, rotate side to side through the torso.",False),
 ("explosive_rotation","Explosive Rotation",["Explosive Twist"],"rotation",["obliques","abs"],["shoulders","glutes"],"alt","ballistic",2,0,16,"total",True,"Fast rotations with the bell held out in front, hips and feet pivoting with it.",True),
 ("body_rotation","Body Rotation",["Pivot Rotation"],"rotation",["obliques","abs"],["shoulders","glutes"],"alt","grind",1,0,12,"total",True,"Controlled rotations with the bell at the chest, pivoting on the back foot.",True),
 ("corkscrew","Corkscrew",[],"rotation",["obliques","shoulders","abs"],["forearms"],"uni","ballistic",2,1,10,"side",True,"Creator variation; the bell spirals from low to high. Check the reference video.",True),
 ("orbit","Orbit",["KB Orbit"],"flow",["shoulders","obliques","abs"],["forearms"],"bi","grind",2,1,8,"dir",True,"The bell orbits around the body; check the reference video.",True),
 ("uppercut","Uppercut",["Rotational Uppercut","Explosive Uppercut","Kneeling Uppercut"],"rotation",["obliques","shoulders"],["glutes","biceps"],"uni","ballistic",2,1,8,"side",True,"Drive the bell up and across like an uppercut, rotating the hips into it.",True),
 ("grave_digger","Grave Digger",["Rotational Grave Digger","Explosive Grave Digger"],"rotation",["obliques","abs","shoulders"],["glutes","quads"],"alt","ballistic",2,1,10,"total",True,"Shovel-like scoop of the bell from low on one side up across the body.",True),
 ("rainbow","Rainbow",["Kneeling Rainbow"],"rotation",["obliques","shoulders","abs"],[],"alt","grind",2,0,12,"total",True,"Arc the bell overhead from one hip to the other like a rainbow.",True),
 ("core_sweeper","Core Sweeper",["KB Core Sweeper"],"rotation",["abs","obliques"],["shoulders"],"alt","ballistic",2,0,20,"total",True,"Creator variation; check the reference video.",True),
 ("iron_trident","Iron Trident",[],"rotation",["shoulders","abs","obliques"],["triceps"],"bi","grind",2,1,12,"total",True,"Creator variation; check the reference video.",True),
 ("hip_sweep","Hip Sweep",[],"rotation",["obliques","glutes"],["forearms"],"alt","ballistic",2,1,8,"side",True,"Creator variation; check the reference video.",True),
 ("over_the_shoulder","Over-the-Shoulder",["Over the Shoulder"],"rotation",["obliques","shoulders","upper_back"],["glutes"],"alt","ballistic",2,1,12,"total",False,"Lift the bell from low across the body and over the opposite shoulder.",True),
 ("carryover","Carryover",["Kneeling Carryover","Upright Carryover"],"flow",["shoulders","abs","obliques"],["triceps"],"alt","grind",2,0,12,"total",True,"Pass the bell over your head from one side to the other with straight-ish arms.",True),
 ("windmill","Windmill",[],"rotation",["obliques","hamstrings","shoulders"],["glutes"],"uni","grind",3,0,5,"side",False,"Bell locked overhead, push the hip out and slide the free hand down the leg, eyes on the bell.",False),
 # --- Core
 ("sit_up","Kettlebell Sit-Up",["Sit-Up","Crunch"],"core",["abs"],[],"bi","grind",1,0,15,"total",False,"Bell at the chest or pressed up, sit up with control and lower slowly.",False),
 ("leg_raise","Leg Raise",[],"core",["abs"],["lats"],"bi","grind",2,0,12,"total",False,"Lying, bell held overhead as an anchor, raise straight legs and lower slowly.",False),
 ("knee_tuck","Knee Tuck",["Kettlebell Knee Tuck"],"core",["abs"],[],"bi","grind",1,0,20,"total",False,"Seated or lying, pull the knees to the chest while holding the bell.",True),
 ("dead_bug","Dead Bug",[],"core",["abs"],[],"alt","grind",1,0,10,"side",False,"On your back, bell pressed up, lower opposite arm and leg with the low back pinned.",False),
 ("plank_pull_through","Plank Pull-Through",[],"core",["abs","obliques"],["shoulders"],"alt","grind",2,1,10,"side",False,"In a plank, drag the bell under your body to the other side without the hips moving.",False),
 ("knee_drive","Knee Drive",[],"core",["abs","quads"],[],"alt","grind",1,0,10,"total",True,"Bell at the chest or overhead, drive one knee up toward it.",True),
 ("calf_raise","Calf Raise",["Goblet Calf Raise"],"squat",["calves"],["forearms"],"bi","grind",1,1,15,"total",False,"Hold the bell at the chest or by your side, rise onto the balls of the feet and pause at the top.",False),
 ("jump_squat","Goblet Jump Squat",["Jump Squat"],"squat",["quads","glutes","calves"],["hamstrings"],"bi","ballistic",2,0,10,"total",False,"Goblet hold, squat, jump and land softly back into the squat.",False),
 # --- Carry
 ("suitcase_march","Suitcase March",[],"carry",["obliques","abs"],["forearms","glutes"],"uni","hold",1,2,15,"side",False,"Bell in one hand at your side, march knees high without leaning.",False),
 ("suitcase_carry","Suitcase Carry",[],"carry",["obliques","forearms"],["upper_back"],"uni","hold",1,2,30,"sec",False,"Walk tall with the bell in one hand; don't lean.",False),
 ("rack_carry","Rack Carry",[],"carry",["abs","obliques"],["upper_back","biceps"],"uni","hold",1,0,30,"sec",False,"Bell in the rack, walk tall and breathe behind the brace.",False),
 # --- Get-up
 ("turkish_get_up","Turkish Get-Up",["TGU"],"getup",["abs","obliques","shoulders"],["glutes","triceps"],"uni","grind",3,0,2,"side",False,"Floor to standing with the bell locked overhead; eyes on the bell throughout.",False),
]

MODIFIERS = {
    "kneeling": "Kneeling", "half_kneeling": "Half-kneeling", "seated": "Seated",
    "split_stance": "Split-stance", "kickstand": "Kickstand", "elevated": "Elevated",
    "slow": "Slow", "explosive": "Explosive", "alternating": "Alternating", "wide": "Wide",
    "single_arm": "Single-arm", "low_to_high": "Low-to-high", "plus_rotation": "+ rotation",
    "to_hips": "to hips", "catch": "Catch", "rotational": "Rotational",
}

from patches import PATCH, REMOVE
from docs import DOCS
MV2 = json.load(open("muscles_v2.json"))
KEYS = ["id","name","aliases","pattern","primary","secondary","side","mode","level","grip","reps","unit","kneel_ok","cue","verify"]

def illustration_prompt(m):
    return (f"Clean line illustration of a person doing a kettlebell {m['name'].lower()}: "
            f"show start and end positions side by side with a motion arrow. {m['cue']}")

movements = []
for row in M:
    m = dict(zip(KEYS, row))
    if m["id"] in REMOVE: continue
    m.update(PATCH.get(m["id"], {}))
    m["docs"] = DOCS[m["id"]]
    v2 = MV2["moves"].get(m["id"])
    if v2:
        m["primary_detail"], m["secondary_detail"] = v2["primary"], v2["secondary"]
        zp = list(dict.fromkeys(MV2["tags"][t]["zone"] for t in v2["primary"]))
        zs = [z for z in dict.fromkeys(MV2["tags"][t]["zone"] for t in v2["secondary"]) if z not in zp]
        m["primary"], m["secondary"] = zp, zs
    m["verify"] = m["docs"]["status"] == "confirm"
    if m["side"] == "alt" and m["unit"] == "side":   # convention: alternating moves count total reps
        m["unit"] = "total"; m["reps"] = m["reps"] * 2
    for k in ("primary","secondary"):
        for mu in m[k]:
            assert mu in MUSCLES, (m["id"], mu)
    assert m["pattern"] in PATTERNS, m["id"]
    q = ("kettlebell " + m["name"].replace("Kettlebell ", "") + " exercise").replace(" ", "+")
    m["references"] = {"images": "https://www.google.com/search?tbm=isch&q=" + q, "video": "https://www.youtube.com/results?search_query=" + q + "+form"}
    m["illustration"] = {"status": "todo", "file": None, "prompt": illustration_prompt(m)}
    movements.append(m)
ids = {m["id"] for m in movements}
assert len(ids) == len(movements), "duplicate ids"

# ---------------------------------------------------------------------------
# Workout templates. Item syntax: "<reps> <step> > <step>"  step = "mod,mod:move_id"
# reps: 10 | 8/side | 6-8/side | 10/dir | 16t (total across both sides)
T = [
 # colbyshelton
 dict(id="cs-10min", source="colbyshelton", day=None, title="Strength & endurance complex", fmt=("amrap",10), result=None,
      items=["6/side halo > reverse_lunge","8/side kickstand:row","10 kb_pushup","10 goblet_squat > press_out"]),
 dict(id="cs-49", source="colbyshelton", day=49, title="Curl to pullover day", fmt=("rounds",4), result=None,
      items=["10 bicep_curl > pullover","10/side lateral_raise","10/side swing_h2h","10 high_row","10 goblet_squat > shoulder_press"]),
 dict(id="cs-1", source="colbyshelton", day=1, title="The basics, 5 x 5", fmt=("amrap",20), result=None, note="Aim for 5–8 rounds",
      items=["5 row","5 clean","5 swing","5 goblet_squat","5 shoulder_press"]),
 dict(id="cs-core", source="colbyshelton", day=None, title="Love-handle rotation circuit", fmt=("rounds",4), result=None,
      items=["10/side wood_chop","10/side russian_twist","10 tricep_extension","10/dir catch:around_the_world","10/side pushup_pull_through"]),
 dict(id="cs-full", source="colbyshelton", day=None, title="Full-body fundamentals", fmt=("rounds",4), result=None,
      items=["10 swing","10 goblet_squat","10 row","10 clean","10 kb_pushup"]),
 dict(id="cs-78", source="colbyshelton", day=78, title="Uppercuts & clean squat press", fmt=("amrap",30), result=None, note="Aim for 3–5 rounds",
      items=["8/side catch:around_the_world > reverse_lunge","8/side uppercut","10 kneeling:shoulder_press","10/side ballistic_row","10/side clean > rack_squat > shoulder_press"]),
 dict(id="cs-79", source="colbyshelton", day=79, title="Orbits & twists", fmt=("amrap",30), result=None, note="Aim for 3–5 rounds",
      items=["8/dir orbit","8/side wood_chop","10/side russian_twist","10 tricep_extension","6/side pushup_pull_through"]),
 # dailyrepsvasyl
 dict(id="dv-12", source="dailyrepsvasyl", day=12, kg=12, title="Upper body cooked", fmt=("amrap",30), result=7,
      items=["10 kneeling:bicep_curl > shoulder_press","12 rdl > high_pull","8/side halo > wood_chop","12 goblet_squat > press_out","20 alternating:around_the_world"]),
 dict(id="dv-13", source="dailyrepsvasyl", day=13, kg=12, title="Sneaks up fast", fmt=("amrap",30), result=None,
      items=["10/side kneeling:wood_chop","10 swing > goblet_squat","10 bicep_curl > shoulder_press > tricep_extension","12 high_pull","10 seated_chest_press"]),
 dict(id="dv-14", source="dailyrepsvasyl", day=14, kg=12, title="Simple on paper", fmt=("amrap",30), result=None,
      items=["10 horizontal_twist_press","10 goblet_squat > front_raise","20 ballistic_row","6/side split_squat","10 bicep_curl > halo"]),
 dict(id="dv-15", source="dailyrepsvasyl", day=15, kg=16, title="First day on the heavier bell", fmt=("amrap",30), result=None, note="Reps kept lower for the new weight",
      items=["12 swing","10 goblet_squat > knee_drive","5/side dead_clean > push_press","10 kneeling:carryover","10 high_pull"]),
 dict(id="dv-16", source="dailyrepsvasyl", day=16, kg=16, title="Beginner upper body + arms", fmt=("amrap",30), result=None, finisher="Abs with the time left",
      items=["8 bicep_curl","8 slow,kneeling,plus_rotation:halo","10 tricep_extension","6-8/side kneeling:wood_chop","10 crush_grip_pushup"]),
 dict(id="dv-17", source="dailyrepsvasyl", day=17, kg=16, title="New bell makes everything harder", fmt=("amrap",30), result=4,
      items=["10/side row","8/side reverse_lunge > shoulder_press","10 seated_chest_press","10 pullover","8 goblet_squat > thruster"]),
 dict(id="dv-18", source="dailyrepsvasyl", day=18, kg=16, title="Arms cooked", fmt=("amrap",30), result=5,
      items=["10 bicep_curl > shoulder_press","16 explosive_rotation","20 ballistic_row","10 tricep_extension","8/side offset_pushup"]),
 dict(id="dv-19", source="dailyrepsvasyl", day=19, kg=16, title="Core sweepers", fmt=("amrap",30), result=7, note="Original included 10 Explosive Switch-Grip Curls (removed from the library)",
      items=["16 around_the_world > wood_chop","12 pullover","15 swing","20 core_sweeper"]),
 dict(id="dv-20", source="dailyrepsvasyl", day=20, kg=16, title="Rotation and core", fmt=("amrap",30), result=None,
      items=["10/side rotational_high_pull","10/side half_kneeling:wood_chop > pullover","20 kneeling:ballistic_row","8/side cossack_squat > high_row","16 sit_up > halo"]),
 dict(id="dv-21", source="dailyrepsvasyl", day=21, kg=16, title="Cooked everything", fmt=("amrap",30), result=5, note="Original chained the curls into Over-the-Shoulders (removed from the library)", finisher="20 kettlebell push-ups",
      items=["15 swing > shoulder_press","8/side bicep_curl","12/side row","12 sumo_squat > goblet_squat","12 iron_trident"]),
 dict(id="dv-22", source="dailyrepsvasyl", day=22, kg=16, title="Half-kneeling day", fmt=("amrap",30), result=None,
      items=["8/side half_kneeling:pullover","8/side half_kneeling:wood_chop","10 kneeling:bicep_curl > crush_grip_press","20 alternating,kneeling:around_the_world","8/side floor_press > sit_up"]),
 dict(id="dv-23", source="dailyrepsvasyl", day=23, kg=16, title="10 lbs down", fmt=("amrap",30), result=8,
      items=["10 goblet_squat > clean","10 tricep_extension","8/side bicep_curl > halo","20 core_sweeper","12 floor_press > sit_up"]),
 dict(id="dv-24", source="dailyrepsvasyl", day=24, kg=16, title="Hit pretty much everything", fmt=("amrap",30), result=4, note="Original chained the squats into Over-the-Shoulders (removed from the library)",
      items=["12 deadlift > high_pull","6/side clean > reverse_lunge","6-8/side press_out > halo","15/side suitcase_march","12 goblet_squat"]),
 dict(id="dv-26", source="dailyrepsvasyl", day=26, kg=16, title="Shoulder builder", fmt=("amrap",30), result=None,
      items=["20 ballistic_upright_row","12 alternating,to_hips:halo","8 front_raise > crush_grip_press","12 kneeling:carryover","20 swing_h2h"]),
 dict(id="dv-27", source="dailyrepsvasyl", day=27, kg=16, title="Groceries day", fmt=("amrap",30), result=4,
      items=["10/side shoulder_press","10/side high_pull_1a","12/side suitcase_deadlift","10 pullover > tricep_extension","20 trunk_twist"]),
 dict(id="dv-28", source="dailyrepsvasyl", day=28, kg=16, title="Sword chops", fmt=("amrap",30), result=None,
      items=["16 cross_body_high_pull","12 halo > reverse_lunge","10 sword_chop","10 side_to_side_chest_press","8/side plus_rotation:plank_row"]),
 dict(id="dv-29", source="dailyrepsvasyl", day=29, kg=16, title="Core destroyer", fmt=("amrap",30), result=None, finisher="Max kettlebell sit-ups",
      items=["15/side around_the_world","16 alternating:around_the_world > wood_chop","12 cross_body_pullover","8/side kneeling:uppercut","12 kneeling:rainbow","20 core_sweeper"]),
 dict(id="dv-30", source="dailyrepsvasyl", day=30, kg=16, title="Thrusters & renegades", fmt=("amrap",30), result=4,
      items=["10 thruster","8/side pushup > renegade_row","10/side high_swing_1a","10t wide:halo > reverse_lunge","20 russian_twist"]),
 dict(id="dv-32", source="dailyrepsvasyl", day=32, kg=16, title="Squats to halos", fmt=("amrap",30), result=None,
      items=["12 goblet_squat > halo","10/side split_stance:row","12 bicep_curl > tricep_extension","12 plus_rotation:reverse_lunge","12 shoulder_press > leg_raise"]),
 dict(id="dv-33", source="dailyrepsvasyl", day=33, kg=16, title="Corkscrews & wide halos", fmt=("amrap",30), result=None,
      note="Original opened with 12/side Corkscrews (removed from the library)", items=["15 pullover","12/side wide:halo","30 core_sweeper","15 crush_grip_pushup"]),
 dict(id="dv-34", source="dailyrepsvasyl", day=34, kg=16, title="Forearm burner", fmt=("amrap",30), result=4, note="Forearms were wrecked the next day",
      items=["15 goblet_squat > pullover","10/side kneeling,wide:wood_chop","12 kneeling:reverse_curl","16 reverse_lunge_swing","12 clean > crush_grip_press"]),
 dict(id="dv-35", source="dailyrepsvasyl", day=35, kg=16, title="Easier recovery day", fmt=("amrap",30), result=None, note="Lighter on grip after day 34",
      items=["16 around_the_world > reverse_lunge","10/side offset_press","10/side rotational_row","12 tricep_extension","25 swing"]),
 dict(id="dv-36", source="dailyrepsvasyl", day=36, kg=16, title="Felt like progress", fmt=("amrap",30), result=None,
      items=["10/side split_squat > row","8/side single_arm:bicep_curl","8/side goblet_squat > shoulder_press","20 slow:bicep_curl > halo","15 elevated:glute_bridge"]),
 dict(id="dv-37", source="dailyrepsvasyl", day=37, kg=16, title="Carryovers", fmt=("amrap",30), result=None,
      items=["10 bicep_curl > pullover","12 around_the_world > shoulder_press","10/side floor_press","16 kneeling:carryover","12 alternating:kb_pushup"]),
 dict(id="dv-38", source="dailyrepsvasyl", day=38, kg=16, title="Woodchop swings", fmt=("amrap",30), result=None,
      items=["16 woodchop_swing","12 tricep_extension","30 core_sweeper","10/side split_stance:row","20 alternating,wide:halo"]),
 dict(id="dv-39", source="dailyrepsvasyl", day=39, kg=16, title="New favourites", fmt=("amrap",30), result=None,
      note="Original included 12/side Corkscrews (removed from the library)", items=["12 halo > pivot_lunge","10 crush_grip_press","20 reverse_lunge > atw_chop","10/side explosive_rotation > grave_digger"]),
 dict(id="dv-40", source="dailyrepsvasyl", day=40, kg=16, title="Slow day on the clock", fmt=("amrap",30), result=3,
      items=["12 goblet_squat > halo","12 explosive_rotation > pullover","8/side half_kneeling,low_to_high:wood_chop > press_out","8/side reverse_lunge > shoulder_press","8/side elevated:pushup > renegade_row"]),
 dict(id="dv-41", source="dailyrepsvasyl", day=41, kg=16, title="Atlas swings", fmt=("amrap",30), result=5,
      items=["12 cross_body_pullover","8-10/side floor_press","10/side sl_rdl","8/side bicep_curl > shoulder_press","16 atlas_swing"]),
 dict(id="dv-42", source="dailyrepsvasyl", day=42, kg=16, title="Hit basically everything", fmt=("amrap",30), result=None,
      items=["12 cossack_squat > halo","8-10/side cross_body_row","15 reverse_grip_chest_press > tricep_extension +10","20 knee_tuck","16 goblet_squat > rotational:grave_digger"]),
 dict(id="dv-43", source="dailyrepsvasyl", day=43, title="Simple moves, whole body", fmt=("amrap",30), result=6, rest=60,
      items=["10 split_squat > halo","10 reverse_lunge > pullover","10 wood_chop","10 side_to_side_chest_press"]),
 dict(id="dv-44", source="dailyrepsvasyl", day=44, title="Fully kneeling workout", fmt=("amrap",30), result=9, rest=60,
      items=["10 kneeling:grave_digger","10 kneeling:tricep_extension","10 kneeling:bicep_curl","10 kneeling:atw_chop","10 kneeling:cross_body_high_pull"]),
 dict(id="dv-46", source="dailyrepsvasyl", day=46, title="3 exercises, 420 reps", fmt=("amrap",30), result=7,
      note="Original opened with 10/side Corkscrews (removed from the library)", items=["20 alternating:halo","20 swing"]),
 dict(id="dv-48", source="dailyrepsvasyl", day=48, title="New kettlebell", fmt=("amrap",30), result=None, note="Kept simple to get used to the new weight",
      items=["10 goblet_squat > grave_digger","8 tricep_extension","8/side uppercut","10 reverse_lunge > halo","10 bicep_curl"]),
 dict(id="dv-49", source="dailyrepsvasyl", day=49, title="Arms speak to management", fmt=("amrap",30), result=3,
      items=["8 front_raise > bicep_curl","8/side side_pull","8/side shoulder_press","20 swing","10 offset_pushup"]),
 dict(id="dv-50", source="dailyrepsvasyl", day=50, title="Day 50", fmt=("amrap",30), result=None,
      items=["10 clean > halo","10 kneeling:pullover","8/side row > rotational_row","10t reverse_lunge > front_raise","20 around_the_world > atw_chop"]),
 dict(id="dv-51", source="dailyrepsvasyl", day=51, title="Upper body from every direction", fmt=("amrap",30), result=None,
      items=["16 explosive_rotation","8/side uppercut > shoulder_press","8 bicep_curl > pullover","8 high_pull > crush_grip_press","15 sit_up > tricep_extension"]),
 dict(id="dv-52", source="dailyrepsvasyl", day=52, title="Fatigue stacks fast", fmt=("amrap",30), result=None, rest=60,
      items=["12 alternating:split_squat > pullover","10 deadlift > row","8/side explosive:uppercut","12 reverse_lunge > halo"]),
 dict(id="dv-53", source="dailyrepsvasyl", day=53, title="Exercise 3 fried me", fmt=("amrap",30), result=None,
      items=["16 explosive:grave_digger","8/side floor_press","8/side row > clean","15 explosive:pullover","12 crush_grip_pushup"]),
 dict(id="dv-54", source="dailyrepsvasyl", day=54, title="Core did not enjoy this", fmt=("amrap",30), result=None, note="Original was Corkscrews → Presses (Corkscrew removed from the library)",
      items=["8/side shoulder_press","16t reverse_lunge > atw_chop","8/side explosive:uppercut","20 ballistic_row","15 sit_up > tricep_extension"]),
]

REP_RE = re.compile(r"^(\d+)(?:-(\d+))?(t|/side|/dir)?$")

def parse_item(s):
    bonus = None
    m = re.search(r"\s\+(\d+)$", s)
    if m:
        bonus = int(m.group(1)); s = s[:m.start()]
    reps_tok, chain = s.split(" ", 1)
    r = REP_RE.match(reps_tok); assert r, s
    lo = int(r.group(1)); hi = int(r.group(2)) if r.group(2) else None
    unit = {"t": "total", "/side": "side", "/dir": "dir", None: "total"}[r.group(3)]
    steps = []
    for st in chain.split(" > "):
        st = st.strip()
        mods, mv = (st.split(":") if ":" in st else ("", st))
        mods = [x for x in mods.split(",") if x]
        assert mv in ids, (s, mv)
        for x in mods: assert x in MODIFIERS, (s, x)
        steps.append({"move": mv, "mods": mods})
    out = {"reps": lo, "reps_max": hi, "unit": unit, "steps": steps}
    if bonus: out["bonus"] = {"reps": bonus, "move": steps[0]["move"]}
    return out

templates = []
for t in T:
    fmt_type, n = t["fmt"]
    templates.append({
        "id": t["id"], "source": t["source"], "day": t["day"], "title": t["title"],
        "format": {"type": fmt_type, ("minutes" if fmt_type == "amrap" else "rounds"): n,
                   "rest_between_rounds_sec": t.get("rest")},
        "bell_kg": t.get("kg"), "rounds_done": t.get("result"),
        "note": t.get("note"), "finisher": t.get("finisher"),
        "items": [parse_item(i) for i in t["items"]],
    })

used = {st["move"] for t in templates for it in t["items"] for st in it["steps"]}
data = {
    "version": 1,
    "muscles": MUSCLES,
    "muscle_detail": MV2["tags"],
    "patterns": {k: {"label": v[0], "region": v[1]} for k, v in PATTERNS.items()},
    "modifiers": MODIFIERS,
    "movements": movements,
    "templates": templates,
}
json.dump(data, open("kettlebell_data.json", "w"), indent=1, ensure_ascii=False)
print("missing docs", [m["id"] for m in movements if m["id"] not in DOCS])
print("confirm", [m["name"] for m in movements if m["docs"]["status"]=="confirm"])
print("movements", len(movements), "templates", len(templates),
      "items", sum(len(t["items"]) for t in templates),
      "combos", sum(1 for t in templates for it in t["items"] if len(it["steps"]) > 1),
      "moves used in templates", len(used), "to verify", sum(m["verify"] for m in movements))

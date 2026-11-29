# Movement documentation: setup, steps, cues (best practices), mistakes.
# status: "ok" = standard, well-documented move; "confirm" = creator-named move, best-guess draft to confirm with Hugo.
CONFIRM = set()
def d(id, setup, steps, cues, mistakes, confirm=False):
    if confirm: CONFIRM.add(id)
    DOCS[id] = {"setup": setup, "steps": steps, "cues": cues, "mistakes": mistakes,
                "status": "confirm" if confirm else "ok"}
DOCS = {}

# ---------------- HINGE / BALLISTIC ----------------
d("swing","Feet a bit wider than hips, bell about a foot in front of you. Hinge, grab the handle with both hands, tilt it toward you.",
  ["Hike the bell back high between your thighs like a football snap.",
   "Stand up hard: drive the hips forward and squeeze the glutes; the bell floats up to chest height.",
   "Let it fall; hinge only when your forearms touch your inner thighs, then repeat.",
   "To stop, hike it back once more and park it on the floor in front of you."],
  ["Hips move the bell, arms are just ropes.","Squeeze glutes and brace abs hard at the top: standing plank.",
   "Keep the shoulders packed down, away from the ears.","Exhale sharply at the top, inhale on the way down.",
   "Shins stay roughly vertical: it's a hinge, not a squat."],
  ["Squatting the bell up instead of snapping the hips.","Leaning back or overextending the lower back at the top.",
   "Lifting the bell with the arms or shoulders."])
d("swing_1a","Same setup as the two-hand swing, one hand on the middle of the handle, free arm loose by your side or out for balance.",
  ["Hike the bell back with one hand, thumb pointing back.","Snap the hips; the bell floats to chest height.",
   "Let it drop back between the legs and repeat; finish all reps then switch hands."],
  ["Keep both shoulders square to the front; don't let the bell twist you.","Pull the working shoulder down and back.",
   "Brace your core harder than in the two-hand swing: the load is off-centre.","Grip firmly but let the handle rotate slightly at the bottom."],
  ["Rotating the torso toward the bell.","Shrugging the working shoulder up at the top."])
d("swing_h2h","One-arm swing setup.",
  ["Swing with one hand.","At the top, when the bell feels weightless, let go and grab it with the other hand.",
   "Swing down with the new hand and keep alternating each rep."],
  ["Only switch at the float point, never while the bell is pulling down.","Keep your eyes on the handle during the switch.",
   "Same hip snap and glute squeeze every rep.","Start light and practise the switch slowly."],
  ["Switching too early or late and fumbling the catch.","Letting the bell drift wide of the body."])
d("high_swing_1a","One-arm swing setup.",
  ["Swing one-handed with a stronger hip drive so the bell rises above chest height.",
   "At the top, rotate your torso toward the working arm, pivoting the opposite foot.",
   "Rotate back to square as the bell drops and hike it back."],
  ["Rotation comes from the hips and mid-back, not the lower back.","Pivot the back foot so the knee doesn't twist.",
   "Keep the arm long and relaxed; the hips throw the bell.","Control the drop: guide the bell back to centre."],
  ["Twisting from the lower back with feet planted.","Muscling the bell up with the shoulder."], confirm=True)
d("woodchop_swing","Feet wide, bell held with both hands by the handle, outside one knee.",
  ["Hinge and load the bell outside your right knee.","Drive the hips and swing the bell diagonally up across the body to above the left shoulder.",
   "Pivot the right foot as you rotate.","Bring it back down the same diagonal and alternate sides."],
  ["Hips and glutes create the power; arms stay long.","Pivot the back foot every rep to protect the knees.",
   "Brace your core through the rotation.","Keep a tight grip; the bell travels on an arc."],
  ["Rounding the back at the bottom.","Rotating only the arms and not the hips."], confirm=True)
d("atlas_swing","Draft: swing stance, both hands on the bell.",
  ["Swing as normal.","Creator-specific finish at the top (needs confirming)."],
  ["Hips drive the bell.","Brace your core at the top."],
  ["(to be completed once the move is confirmed)"], confirm=True)
d("deadlift","Stand with the bell between your feet, under the middle of your feet. Feet hip-to-shoulder width.",
  ["Push the hips back, slight knee bend, grab the handle with both hands.","Flatten your back and pull the slack out of the arms.",
   "Drive through your whole foot and stand tall, squeezing the glutes.","Lower by pushing the hips back again."],
  ["Chest proud, back flat, neck in line with the spine.","Lats tight: 'bend the handle' or 'shoulders back and down'.",
   "Brace your core before every lift.","Finish tall; don't lean back."],
  ["Rounding the lower back.","Squatting down instead of hinging.","Jerking the bell off the floor."])
d("suitcase_deadlift","Bell on the floor beside one foot, like a suitcase.",
  ["Hinge and grab the handle with the hand on that side.","Brace, then stand up straight.",
   "Lower it back down beside the foot with control.","Finish the reps, then switch sides."],
  ["Shoulders stay level; don't lean toward the bell.","Squeeze the core and the opposite obliques.",
   "Pull the working shoulder down and back.","Grip hard: it's a grip exercise too."],
  ["Side-bending toward the bell.","Rounding the back to reach it."])
d("rdl","Stand holding the bell by the handle in front of your thighs.",
  ["Soften the knees and keep them still.","Push the hips back, sliding the bell down the front of your thighs.",
   "Stop when you feel a strong stretch in the hamstrings (around the knees or just below).","Drive the hips forward to stand up."],
  ["Back flat, chest proud.","Keep the bell close to your legs.","Shoulders back and down, lats engaged.",
   "Squeeze the glutes at the top."],
  ["Bending the knees more and turning it into a squat.","Rounding the back to go lower."])
d("sl_rdl","Stand on one leg with a soft knee, bell in the opposite hand (or both hands).",
  ["Hinge forward on the standing leg while the free leg reaches straight back.",
   "Lower the bell toward the floor until your torso is near parallel.","Drive through the standing heel to come back up."],
  ["Hips stay square to the floor: point the back toes down.","One straight line from head to back heel.",
   "Brace your core to stay balanced.","Move slowly; balance before speed."],
  ["Opening the hip of the free leg.","Rounding the back to reach lower."])
d("glute_bridge","Lie on your back, knees bent, feet flat. Bell resting on your hips, held with both hands. For the elevated version, feet or shoulders on a bench or couch.",
  ["Press through your heels and lift the hips.","Squeeze the glutes hard at the top for a second.","Lower with control."],
  ["Ribs down: the glutes lift, not the lower back.","Push through the heels; toes can lift slightly.",
   "Knees point forward, not inward.","Pause at the top every rep."],
  ["Arching the lower back to get higher.","Pushing through the toes."])
d("clean","Swing stance, one hand on the handle.",
  ["Hike the bell back.","Drive the hips and pull the elbow back close to the body.",
   "Rotate the hand around the handle so the bell rolls over your wrist into the rack position.",
   "Rack: bell resting on the forearm and chest, elbow tucked to the ribs. Drop it back into the swing and repeat."],
  ["Keep the bell close: 'zip up your jacket'.","Spear the hand through instead of flipping the bell over.",
   "Wrist straight in the rack.","Glutes and abs tight when the bell lands."],
  ["Swinging the bell wide and banging the forearm.","Bent wrist in the rack."])
d("dead_clean","Bell on the floor between your feet.",
  ["Hinge and grab the handle.","Explode up with the hips, pulling the bell close to the body.",
   "Roll it into the rack position.","Lower it back to the floor with control each rep."],
  ["Back flat at the start.","Hips do the work.","Soft landing in the rack."],
  ["Rounding the back off the floor.","Curling the bell up."])
d("high_pull","Swing stance, both hands on the handle.",
  ["Swing the bell back.","Drive the hips, then pull the elbows high and back.",
   "The bell stops around chest height, elbows above the handle.","Let it fall back into the next swing."],
  ["Hips first, then arms.","Squeeze the shoulder blades together at the top.","Keep the bell close to the body.",
   "Shoulders away from the ears."],
  ["Pulling with the arms only.","Shrugging up at the top."])
d("high_pull_1a","One-arm swing setup.",
  ["Swing one-handed.","At the top of the hip drive, pull the elbow high and back.","Let it fall back into the swing."],
  ["Square shoulders.","Squeeze the shoulder blade at the top.","Core tight against the rotation."],
  ["Twisting toward the bell.","Shrugging."])
d("cross_body_high_pull","Wide stance, bell held in one or both hands outside one hip.",
  ["Load the bell outside one hip.","Drive the hips and pull the bell diagonally up toward the opposite shoulder, elbows high.",
   "Pivot the back foot.","Lower along the same path and switch sides."],
  ["Power comes from hips and rotation.","Elbows lead the pull.","Pivot the feet to protect the knees."],
  ["Rounding the back at the bottom.","Arm-only pull."], confirm=True)
d("rotational_high_pull","One-arm swing setup.",
  ["Swing one-handed.","As the hips drive, rotate toward the working side and pull the elbow high.",
   "Rotate back as the bell drops."],
  ["Pivot the opposite foot.","Rotation from the hips and mid-back.","Elbow high and back at the top."],
  ["Twisting from the lower back.","Arm-only pull."], confirm=True)
d("ballistic_upright_row","Narrow stance, both hands on the handle, bell hanging in front.",
  ["Small dip of the hips and knees.","Pop the hips to send the bell up the front of your body.",
   "Guide it with the elbows to chest height.","Let it drop back down and repeat rhythmically."],
  ["Elbows lead and stay at or below shoulder height.","Hips create the momentum.","Keep the bell close to the body."],
  ["Pulling higher than the shoulders.","Leaning back."], confirm=True)
d("snatch","One-arm swing setup.",
  ["Swing and high-pull the bell close to the body.","As it rises past the face, punch the hand up through the handle.",
   "Bell lands softly on the back of the forearm, arm locked overhead.","Drop it back down into the swing."],
  ["Punch through, don't let it flop over.","Lock the arm overhead, biceps by the ear.","Keep the bell close all the way up."],
  ["Swinging wide and slamming the forearm.","Soft, bent arm overhead."])
d("figure_8","Wide stance, hinged position, bell in one hand.",
  ["Pass the bell between your legs from front to back.","Take it with the other hand behind the leg.",
   "Bring it around the outside of that leg and pass it back through.","Keep tracing a figure-eight."],
  ["Stay hinged with a flat back the whole time.","Keep the movement smooth and rhythmic.","Soft knees."],
  ["Standing up between passes.","Rounding the back."])

# ---------------- SQUAT / LUNGE ----------------
d("goblet_squat","Hold the bell upside down by the horns (or by the handle) at chest height, elbows down. Feet shoulder-width, toes slightly out.",
  ["Take a breath and brace.","Sit down between your heels, elbows travelling inside your knees.",
   "Go as deep as you can with a flat back.","Drive up through the whole foot to stand."],
  ["Chest up, bell tight to the chest.","Knees track over the toes, push them out.","Heels stay on the floor.",
   "Squeeze the glutes at the top."],
  ["Knees caving in.","Heels lifting.","Bell drifting away from the body."])
d("sumo_squat","Wide stance, toes turned out, bell hanging at arm's length by the handle.",
  ["Keep the torso upright.","Squat straight down until the bell nearly touches the floor.","Drive up, pushing knees out."],
  ["Knees follow the toes.","Chest up, back flat.","Arms relaxed, no lifting with them."],
  ["Knees caving in.","Leaning forward."])
d("split_squat","Staggered stance, one foot forward, back heel up. Bell at the chest (goblet) or in one hand.",
  ["Lower the back knee straight down toward the floor.","Front shin stays roughly vertical.",
   "Push through the front foot to rise.","Finish the reps, then switch legs."],
  ["Torso tall, core braced.","Weight mainly on the front foot.","Hips square to the front."],
  ["Front knee caving in.","Bouncing off the back knee."])
d("cossack_squat","Very wide stance, toes slightly out, bell at the chest.",
  ["Shift your weight to one side and sit deep into that hip.","The other leg stays straight, toes pointing up.",
   "Push back to centre and go to the other side."],
  ["Chest up, heel of the bent leg on the floor.","Go only as deep as you can with a flat back.","Move slowly."],
  ["Heel lifting.","Rounding the back to get lower."])
d("rack_squat","Clean the bell to the rack position on one side.",
  ["Brace and squat down with the bell in the rack.","Drive up to stand.","Finish the reps, switch sides."],
  ["Stay level: don't lean toward or away from the bell.","Elbow tucked, wrist straight.","Core tight."],
  ["Leaning to one side.","Elbow flaring out."])
d("thruster","Bell in the rack (one hand) or held by the horns at the chest.",
  ["Squat down.","Drive up explosively.","Use the momentum to press the bell overhead as you stand.",
   "Bring it back to the chest as you sink into the next squat."],
  ["One smooth motion: legs launch, arms finish.","Lock out overhead with the biceps by the ear.","Ribs down at the top."],
  ["Pressing before you've stood up.","Arching the back overhead."])
d("calf_raise","Stand tall holding the bell at the chest or by your side; optional: balls of the feet on a step.",
  ["Rise up onto the balls of your feet.","Pause at the top.","Lower slowly."],
  ["Full range, slow lowering.","Keep the knees straight but soft.","Stay tall."],
  ["Bouncing.","Rolling onto the outer edge of the feet."])
d("jump_squat","Goblet hold.",
  ["Squat down.","Jump up explosively.","Land softly and sink straight into the next squat."],
  ["Land quietly on the whole foot.","Knees track over the toes.","Keep the bell tight to the chest."],
  ["Landing stiff-legged.","Knees caving in on landing."])
d("reverse_lunge","Stand tall with the bell at the chest (goblet), in the rack, or in one hand.",
  ["Step one foot back.","Lower the back knee toward the floor.","Drive through the front foot to step back up.",
   "Alternate legs (or do all reps on one side)."],
  ["Torso tall, core braced.","Front knee stays over the foot.","Control the descent; don't drop."],
  ["Front knee caving in.","Leaning far forward."])
d("pivot_lunge","Draft: stand with the bell at the chest.",
  ["Pivot on one foot and step into a lunge facing the side.","Push back to the start.","Alternate sides."],
  ["Pivot the back foot so the knee stays aligned.","Chest up."],
  ["Twisting the knee."], confirm=True)
d("lateral_lunge","Stand with feet together, bell at the chest.",
  ["Step wide to one side.","Sit back into that hip, keeping the other leg straight.","Push back to standing."],
  ["Chest up, back flat.","Knee follows the toes.","Push the hips back."],
  ["Knee collapsing inward.","Heel lifting."])
d("reverse_lunge_swing","Draft: swing setup.",
  ["Swing the bell and step back into a lunge as it travels.","Return to standing on the next swing."],
  ["Brace your core."],["(to be completed once the move is confirmed)"], confirm=True)

# ---------------- PUSH ----------------
d("shoulder_press","Clean the bell to the rack position (or hold it at the shoulder). Kneeling and half-kneeling versions use the same press.",
  ["Squeeze the glutes and brace the abs.","Press straight up, letting the bell rotate so the palm faces forward at the top.",
   "Lock out with the biceps by your ear.","Pull it back down to the rack under control."],
  ["Ribs down: no leaning back.","Wrist straight, forearm vertical.","Exhale as you press.","Squeeze the fist hard."],
  ["Arching the lower back.","Pressing the bell out in front instead of up."])
d("push_press","Bell in the rack position.",
  ["Quick, short dip of the knees.","Drive up through the legs.","Use that pop to drive the bell overhead and finish with the arm.",
   "Lower back to the rack."],
  ["Dip straight down, chest stays up.","Legs start it, arm finishes it.","Lock out overhead."],
  ["Dipping too deep.","Pressing before the legs drive."])
d("bottoms_up_press","Hold the bell upside down (bottom up) at the shoulder.",
  ["Crush the handle hard.","Press slowly straight up, keeping the bell balanced.","Lower under control."],
  ["Forearm vertical the whole time.","Squeeze the grip as hard as possible.","Go light; it's about control."],
  ["Using a weight that's too heavy.","Letting the wrist bend."])
d("jackknife_bu_press","Draft: bell held bottoms-up.",
  ["Press the bell in a bottoms-up position (exact position needs confirming)."],
  ["Crush the handle.","Forearm vertical."],["(to be completed once the move is confirmed)"], confirm=True)
d("offset_press","Draft: bell at the shoulder.",
  ["Press overhead with an offset load (exact grip needs confirming)."],
  ["Brace against leaning."],["(to be completed once the move is confirmed)"], confirm=True)
d("press_out","Stand (or kneel) holding the bell by the horns or by the bell body at the chest.",
  ["Brace your core.","Press the bell straight out in front of you until the arms are long.","Pull it back to the chest."],
  ["Ribs down: don't lean back as the bell moves out.","Shoulders down, away from the ears.","Slow and controlled."],
  ["Leaning back to counterbalance.","Shrugging."])
d("floor_press","Lie on your back, knees bent. Bell in one hand by the chest, upper arm on the floor at about 45° from the body.",
  ["Press the bell straight up over your shoulder.","Lock out.","Lower until the back of the arm touches the floor; pause.","Press again."],
  ["Wrist straight, bell resting on the forearm.","Shoulder blade pulled back into the floor.","Don't bounce off the floor."],
  ["Flaring the elbow out to 90°.","Bent wrist."])
d("seated_chest_press","Sit on the floor, leaning back about 45°, knees bent. Bell held by the horns at the chest.",
  ["Brace your core to hold the lean.","Press the bell up and away from the chest.","Bring it back."],
  ["Hold the 45° angle; don't let the back round.","Exhale as you press.","Slow return."],
  ["Collapsing backward.","Rounding the lower back."], confirm=True)
d("side_to_side_chest_press","Draft: lying on your back, bell held at the chest.",
  ["Press the bell up toward one side.","Lower and press toward the other side."],
  ["Core tight to stay stable."],["(to be completed once the move is confirmed)"], confirm=True)
d("horizontal_twist_press","Draft: stand with the bell at the chest.",
  ["Press the bell out while rotating the torso to one side.","Return and alternate."],
  ["Pivot the back foot.","Core braced."],["(to be completed once the move is confirmed)"], confirm=True)
d("reverse_grip_chest_press","Lie on your back, knees bent. Hold the handle with both hands, palms facing you.",
  ["Press the bell up over the chest.","Lower it to the chest with control."],
  ["Elbows close to the body.","Wrists straight.","Squeeze the chest at the top."],
  ["Flaring the elbows.","Letting the bell drift over the face."])
d("crush_grip_press","Stand or kneel, holding the bell body squeezed between both palms at chest height.",
  ["Squeeze the bell as hard as you can.","Press it straight out from the chest.","Pull it back, never releasing the squeeze."],
  ["Constant squeeze = constant chest work.","Shoulders down and back.","Core braced, no leaning."],
  ["Relaxing the squeeze at the chest.","Leaning back."])
d("pushup","High plank, hands under the shoulders (elevated version: hands on the bell or a raised surface).",
  ["Lower your chest to the floor as one unit.","Push the floor away to come back up."],
  ["Squeeze glutes and abs: body in one straight line.","Elbows at about 45° from the body.","Full range, chest close to the floor."],
  ["Sagging hips.","Elbows flared to 90°."])
d("kb_pushup","Hands on the bell handle (one bell, both hands) or on the handles of two bells.",
  ["Lower the chest toward the handle.","Push back up."],
  ["Same tight plank as a push-up.","Grip the handle firmly; keep the bell steady.","Use the extra depth slowly."],
  ["Bell wobbling or tipping.","Hips sagging."])
d("crush_grip_pushup","Bell on its side (or upright) under your chest; hands squeezing the bell body.",
  ["Squeeze the bell between your palms.","Lower your chest toward your hands.","Push back up."],
  ["Elbows stay tucked to the ribs (triceps focus).","Constant squeeze.","Tight plank."],
  ["Flaring the elbows.","Letting the hips sag."])
d("offset_pushup","Push-up position with one hand on the bell handle and one on the floor.",
  ["Lower down, keeping both shoulders level.","Push back up.","Switch sides each set (or each rep)."],
  ["Body stays straight, no twisting.","Brace your core.","Grip the bell so it doesn't roll."],
  ["Rotating toward the low hand.","Sagging hips."])
d("pushup_pull_through","High plank with the bell on the floor beside one hand.",
  ["Do a push-up.","Reach under your body with the opposite hand and drag the bell to the other side.",
   "Do another push-up and drag it back."],
  ["Hips stay square and still during the drag.","Feet a little wider for stability.","Slow, controlled drag."],
  ["Hips rotating or lifting.","Rushing the push-up."])

# ---------------- PULL ----------------
d("row","Hinge forward with a flat back (bent-over), or use a staggered split stance, or kickstand stance (weight on the front leg, back foot on its toes). Bell in one hand.",
  ["Let the bell hang under the shoulder.","Pull the elbow back toward your hip.","Squeeze the shoulder blade at the top.","Lower slowly."],
  ["Flat back, chest proud.","Pull with the elbow, not the hand.","Shoulder down and back, not shrugged.","Torso doesn't twist."],
  ["Jerking the bell up with the body.","Rounding the back."])
d("ballistic_row","Hinge position, bell in one or both hands hanging below.",
  ["Swing the bell slightly back between the legs.","Use a small hip pop to row it explosively toward the hip.",
   "Let it drop back and keep a steady rhythm."],
  ["Back stays flat and torso still.","Elbow drives back.","Control the drop."],
  ["Standing up during the row.","Rounding the back."], confirm=True)
d("cross_body_row","Staggered stance, hinged, bell starting outside the opposite foot.",
  ["Row the bell diagonally across the body toward your hip.","Lower it back to the start."],
  ["Lead with the elbow.","Rotate through the mid-back, not the lower back.","Flat back."],
  ["Twisting from the lower back."], confirm=True)
d("rotational_row","Hinge or split stance, bell in one hand.",
  ["Row the bell to the hip.","At the top, open the chest and rotate toward the working side.","Rotate back and lower."],
  ["Rotation from the upper back.","Hips stay mostly still.","Eyes follow the elbow."],
  ["Swinging the whole body."], confirm=True)
d("renegade_row","High plank, one hand on the bell handle, other on the floor (or both hands on two bells). Feet wide.",
  ["Brace the plank.","Row the bell to your hip.","Place it back down with control.","Switch sides."],
  ["Hips stay square to the floor: no rotation.","Wide feet for stability.","Squeeze glutes and abs."],
  ["Hips twisting up with the row.","Feet too close together."])
d("plank_row","Plank with hands elevated (on a bench, couch or box), bell under one shoulder.",
  ["Row the bell to the hip.","Optionally rotate the chest open at the top.","Lower and repeat."],
  ["Plank stays rigid.","Shoulder down and back.","Slow rotation if added."],
  ["Sagging hips."], confirm=True)
d("high_row","Hinge with flat back, both hands on the handle, or one hand.",
  ["Row with the elbows flared out wide.","Pull up toward the lower chest.","Squeeze the rear shoulders and upper back.","Lower slowly."],
  ["Elbows wide and high.","Shoulders down.","Flat back."],
  ["Shrugging.","Rounding the back."])
d("upright_row","Stand tall, both hands on the handle, bell in front of the thighs.",
  ["Pull the bell straight up the body.","Elbows lead and stop at shoulder height.","Lower slowly."],
  ["Bell close to the body.","Stop at shoulder height.","No leaning back."],
  ["Pulling above shoulder height (pinches the shoulders).","Using the hips."])
d("pullover","Lie on your back (or kneel), holding the bell by the horns over your chest, arms nearly straight.",
  ["Keep the ribs down and lower the bell in an arc behind your head.","Stop when you feel the lats stretch.","Pull it back over the chest."],
  ["Ribs down, lower back flat.","Slight bend in the elbows, fixed.","Slow and controlled."],
  ["Arching the back to go deeper.","Bending the elbows into a tricep extension."])
d("cross_body_pullover","Same setup as the pullover.",
  ["Lower the bell diagonally behind one shoulder.","Pull it back over the chest.","Alternate to the other shoulder."],
  ["Ribs down.","Control the diagonal.","Core stays tight."],
  ["Arching the back."], confirm=True)
d("side_pull","Draft.",["(needs confirming)"],["Core tight."],["(to be completed once the move is confirmed)"], confirm=True)

# ---------------- ARMS ----------------
d("bicep_curl","Stand tall (or kneel) holding the bell by the horns or by the handle, arms long.",
  ["Curl the bell up toward the chest.","Squeeze the biceps at the top.","Lower slowly to full extension."],
  ["Elbows pinned to your sides.","No swinging the hips.","Slow lowering = more work."],
  ["Swinging the bell up.","Elbows drifting forward."])
d("crush_curl","Hold the bell body between your palms, arms long.",
  ["Squeeze hard.","Curl to the chest.","Lower slowly."],
  ["Constant squeeze.","Elbows pinned.","Stay tall."],
  ["Relaxing the squeeze."])
d("reverse_curl","Hold the handle with an overhand grip (knuckles up).",
  ["Curl the bell up.","Lower slowly."],
  ["Wrists straight.","Elbows pinned.","Go lighter than a normal curl."],
  ["Bending the wrists."])
d("switch_grip_curl","Bell in one hand by the handle.",
  ["Curl up explosively.","At the top, let go and catch the handle with the other hand.","Lower and repeat."],
  ["Practise light first.","Eyes on the handle.","Elbow stays pinned."],
  ["Throwing the bell too high."], confirm=True)
d("tricep_extension","Hold the bell upside down by the horns overhead, arms straight.",
  ["Bend the elbows and lower the bell behind your head.","Extend the arms back up."],
  ["Elbows point forward and stay close.","Ribs down, don't arch the back.","Squeeze glutes for stability."],
  ["Elbows flaring out.","Arching the lower back."])
d("front_raise","Stand tall, both hands on the handle (or horns), bell in front of the thighs.",
  ["Raise the bell straight out in front to shoulder height.","Lower slowly."],
  ["Soft elbows.","No leaning back or swinging.","Shoulders down."],
  ["Using the hips to swing it up."])
d("lateral_raise","Bell in one hand by your side.",
  ["Raise the arm out to the side to shoulder height.","Lower slowly."],
  ["Lead with the elbow.","Don't shrug.","Go light."],
  ["Swinging.","Raising above shoulder height."])

# ---------------- FLOW / ROTATION ----------------
d("halo","Hold the bell upside down by the horns at chest height.",
  ["Circle the bell around your head, close to the head.","Return to the chest.","Alternate directions each rep."],
  ["Core and glutes tight: the torso shouldn't move.","Keep the bell close to your head and neck.","Smooth and slow.",
   "Wide halo: arms more extended for a bigger circle."],
  ["Leaning or arching the back.","Bell too far from the head."])
d("around_the_world","Stand tall, bell in one hand by the hips.",
  ["Pass the bell around your body at hip height, switching hands in front and behind.","Change direction after half the reps.",
   "Catch version: release and catch the bell during the pass."],
  ["Hips and torso stay still and square.","Brace your core.","Firm grip on every pass."],
  ["Swaying the hips with the bell."])
d("atw_chop","Stand tall, bell in hand at the hips.",
  ["Pass the bell around the body.","Then chop it diagonally across.","Alternate the direction each rep."],
  ["Core braced through the rotation.","Pivot the feet on the chop."],
  ["Twisting from the lower back."], confirm=True)
d("wood_chop","Wide stance, holding the bell with both hands. Can be done standing, kneeling or half-kneeling.",
  ["Start with the bell outside one knee (or hip).","Pull it diagonally up across the body to above the opposite shoulder.",
   "Pivot the back foot as you rotate.","Return along the same line. Low-to-high and high-to-low versions both work."],
  ["Rotate from the hips and mid-back.","Arms stay fairly long.","Brace your core.","Control the bell back down."],
  ["Rotating only with the arms.","Rounding the back at the bottom."])
d("sword_chop","Draft: stand with the bell in both hands.",
  ["Chop the bell like drawing a sword (exact path needs confirming)."],["Brace your core."],["(to be completed once the move is confirmed)"], confirm=True)
d("russian_twist","Sit on the floor, knees bent, lean back slightly. Bell held at the chest.",
  ["Rotate the torso and bring the bell beside one hip.","Rotate to the other side."],
  ["Chest up, back long: don't round.","Rotate the ribs, not just the arms.","Feet up for a harder version."],
  ["Rounding the back.","Only moving the arms."])
d("trunk_twist","Stand tall, feet hip-width, bell at the chest.",
  ["Rotate the torso to one side.","Rotate back through the centre to the other side."],
  ["Hips stay mostly facing forward.","Controlled speed.","Core braced."],
  ["Swinging wildly."])
d("explosive_rotation","Stand with the bell held out in front at chest height.",
  ["Rotate quickly to one side, pivoting the feet.","Stop it, then rotate to the other side."],
  ["Pivot the feet.","Brace hard to stop the bell.","Arms stay extended."],
  ["Twisting the knees."], confirm=True)
d("body_rotation","Stand with the bell at the chest.",
  ["Rotate to one side, pivoting the back foot.","Rotate back to the other side."],
  ["Slow and controlled.","Pivot the feet."],
  ["Twisting the knees."], confirm=True)
d("corkscrew","Draft.",["(needs confirming)"],["Brace your core."],["(to be completed once the move is confirmed)"], confirm=True)
d("orbit","Draft.",["(needs confirming)"],["Brace your core."],["(to be completed once the move is confirmed)"], confirm=True)
d("uppercut","Stand in a staggered stance, holding the bell low on one side.",
  ["Drive the bell up and across like an uppercut punch.","Rotate the hips into it.","Bring it back down."],
  ["Hips drive the punch.","Pivot the back foot.","Brace your core."],
  ["Arm-only movement."], confirm=True)
d("grave_digger","Draft.",["(needs confirming)"],["Brace your core."],["(to be completed once the move is confirmed)"], confirm=True)
d("rainbow","Draft.",["(needs confirming)"],["Brace your core."],["(to be completed once the move is confirmed)"], confirm=True)
d("core_sweeper","Draft.",["(needs confirming)"],["Brace your core."],["(to be completed once the move is confirmed)"], confirm=True)
d("iron_trident","Draft.",["(needs confirming)"],["Brace your core."],["(to be completed once the move is confirmed)"], confirm=True)
d("hip_sweep","Draft.",["(needs confirming)"],["Brace your core."],["(to be completed once the move is confirmed)"], confirm=True)
d("over_the_shoulder","Draft.",["(needs confirming)"],["Brace your core."],["(to be completed once the move is confirmed)"], confirm=True)
d("carryover","Draft.",["(needs confirming)"],["Brace your core."],["(to be completed once the move is confirmed)"], confirm=True)
d("windmill","Feet angled about 45° away from the working side. Bell locked out overhead in one hand.",
  ["Push the hip out toward the bell side.","Hinge sideways, sliding the free hand down the inside of the front leg.",
   "Go as low as you can with the arm locked.","Drive back up."],
  ["Eyes on the bell.","Arm vertical, locked.","Hinge at the hip, not the waist.","Go light."],
  ["Bending the locked arm.","Rounding the back."])

# ---------------- CORE / CARRY / GETUP ----------------
d("sit_up","Lie on your back, knees bent, bell held at the chest (or pressed straight up).",
  ["Brace and sit up.","Lower back down slowly."],
  ["Chin tucked, neck relaxed.","Slow on the way down.","Don't yank with the arms."],
  ["Pulling on the neck.","Dropping back to the floor."])
d("leg_raise","Lie on your back, bell held overhead by the handle, arms locked (anchor).",
  ["Keep the lower back flat.","Raise straight legs to vertical.","Lower slowly without the back arching."],
  ["Lower back stays pressed into the floor.","Slow lowering.","Bend the knees to make it easier."],
  ["Arching the lower back."])
d("knee_tuck","Seated, leaning back on your hands, or lying on your back holding the bell.",
  ["Pull the knees toward the chest.","Extend the legs back out."],
  ["Keep the core tight.","Control the extension."],
  ["Rounding the back."], confirm=True)
d("dead_bug","Lie on your back, bell pressed up over the chest, knees bent at 90° over the hips.",
  ["Lower the opposite arm and leg toward the floor.","Return and switch."],
  ["Lower back flat on the floor.","Breathe out as you extend.","Slow."],
  ["Arching the back."])
d("plank_pull_through","High plank, bell beside one hand.",
  ["Reach under with the opposite hand and drag the bell across.","Plant and repeat from the other side."],
  ["Hips stay still and square.","Wide feet.","Slow drag."],
  ["Hips rocking."])
d("knee_drive","Stand tall with the bell at the chest or overhead.",
  ["Drive one knee up toward the bell.","Lower and alternate."],
  ["Stay tall.","Brace your core.","Controlled tempo."],
  ["Leaning back."], confirm=True)
d("suitcase_march","Bell in one hand by your side.",
  ["March on the spot, knees to hip height.","Switch hands after the reps."],
  ["Don't lean toward or away from the bell.","Shoulders level.","Tall posture."],
  ["Leaning."])
d("suitcase_carry","Bell in one hand by your side.",["Walk tall for the time."],["Shoulders level.","Short steps.","Brace."],["Leaning toward the bell."])
d("rack_carry","Bell in the rack position.",["Walk tall for the time.","Switch sides."],["Elbow tucked.","Breathe behind a braced core."],["Leaning away."])
d("turkish_get_up","Lie on your back, bell pressed up in one hand, same-side knee bent.",
  ["Roll to the opposite elbow, then hand.","Bridge the hips up.","Sweep the straight leg under into a half-kneel.",
   "Stand up. Reverse every step to return to the floor."],
  ["Eyes on the bell the whole time.","Arm locked and vertical.","Go slowly; learn without weight first."],
  ["Bending the arm.","Rushing the steps."])

# ======== Confirmed from Hugo's descriptions (30 Oct 2026) — override the drafts above ========
d("atlas_swing","Swing stance, both hands on the handle (or one hand).",
  ["Hike the bell back between your legs.","Drive the hips and swing the bell out to one side, up to chest height.",
   "At the same time, step back with the opposite leg.","Bring the foot back in as the bell drops; alternate sides."],
  ["Hips power the swing, arms stay long.","Brace your core as the bell travels sideways.","Step back softly onto the ball of the foot.","Stop at chest height."],
  ["Swinging higher than the chest and losing control.","Twisting from the lower back instead of turning with the hips."])
d("reverse_lunge_swing","Stand tall, bell in both hands in front of the hips.",
  ["Step back into a reverse lunge.","As you lower, swing the bell to the side opposite the leg that steps back.",
   "Drive through the front foot to stand, bringing the bell back to the centre.","Alternate legs and sides."],
  ["Torso stays tall in the lunge.","Front knee stays over the foot.","The core resists the bell pulling you sideways.","Smooth rhythm, no rushing."],
  ["Leaning toward the bell.","Front knee collapsing inward."])
d("pivot_lunge","Stand facing forward, feet about squat width, bell at the chest.",
  ["Pivot on both feet to face left and drop into a lunge, back knee toward the floor.","Rise up and pivot back through the centre.",
   "Pivot to face right and lunge.","Keep alternating; the feet never step wider."],
  ["Pivot on the balls of the feet so knees and toes point the same way.","Torso tall, bell tight to the chest.","Control the drop into each lunge.","Brace your core through the turn."],
  ["Twisting the knee while the foot stays planted.","Feet creeping wider over the set."])
d("offset_press","Stand tall. Hold the bell by its ball with one hand over that shoulder; the other hand holds the handle.",
  ["Brace and squeeze the glutes.","Press the bell straight up with the hand under the ball.",
   "The handle hand follows and steadies the bell; it doesn't do the pressing.","Lower back to the shoulder. Finish the reps, switch sides."],
  ["The pressing arm does the work; the other arm only stabilises.","Ribs down, no leaning back.","Wrist straight under the bell.","Biceps by the ear at the top."],
  ["Pushing with both arms equally.","Arching the lower back."])
d("side_to_side_chest_press","Stand tall, holding the bell upside down by the horns at the chest.",
  ["Start with the bell near the left shoulder.","Push it outward and forward in a big circle in front of you.","Finish near the right shoulder.","Reverse the circle back to the left."],
  ["Arms push outward through the circle; feel the chest work.","Core tight, hips and torso stay still.","Smooth, controlled circle.","Shoulders down, away from the ears."],
  ["Leaning or swaying with the bell.","Letting the circle get small and lazy."])
d("horizontal_twist_press","Stand tall, holding the bell upside down by the horns close to the chest.",
  ["Twist your torso to the left.","Twist to the right.","Back to centre, press the bell straight out in front.","Pull it back to the chest. That's one rep."],
  ["Twist from the ribs and upper back; pivot the feet slightly if needed.","Keep the bell close to the chest during the twists.","Ribs down when you press; don't lean back.","Exhale on the press."],
  ["Twisting only the arms.","Leaning back on the press-out."])
d("corkscrew","Stand with feet about shoulder width, bell in one hand.",
  ["Hinge forward as if setting the bell down between your feet.","Drive the hips and stand back up.",
   "Bring the bell up to the side of your head, by your ear.","Reach the other hand under the bell to support its bottom. Lower and repeat; switch sides."],
  ["Hinge at the hips with a flat back; this is not a squat.","Hips power the bell up.","Keep the bell close to the body as it rises.","Core tight at the top."],
  ["Rounding the back at the bottom.","Curling the bell up with the arm only."])
d("orbit","Stand tall, holding the bell upside down by the horns in front of the chest.",
  ["Push the bell out and draw a large circle in front of you, like stirring a big pot.","Keep circling outward.","Switch direction for the second half of the reps."],
  ["Core braced; the torso stays still while the arms circle.","Make the circles big but controlled.","Shoulders down."],
  ["Swaying the hips.","Making the circles tiny."])
d("grave_digger","Stand with feet wider than shoulders, holding the bell upside down by the horns, low and outside one knee.",
  ["Hinge and load the bell low on one side, like a shovel full of dirt.","Drive the hips and swing the bell up and over the opposite shoulder, like throwing the dirt behind you.",
   "Pivot the back foot as you rotate.","Bring it back down and alternate sides."],
  ["Power from the hips and rotation, not the arms.","Pivot the feet to protect the knees.","Brace your core through the throw.","Control the bell at the top; don't let it pull you."],
  ["Rounding the back at the bottom.","Twisting from the lower back with planted feet."])
d("rainbow","Stand (or kneel) holding the bell with both hands beside one hip.",
  ["Raise the bell up from the hip.","Pass it behind your head.","Bring it down to the other hip.","Go back the other way."],
  ["Core and glutes tight; don't arch the back as the bell passes overhead.","Keep the bell close behind the head.","Slow and controlled.","Shoulders down."],
  ["Arching the lower back.","Hitting your head (go slowly at first)."])
d("core_sweeper","Stand with feet wider than shoulders, bell held in front of you with both hands.",
  ["Swing the bell across to one side in front of your body.","Turn your torso and pivot your feet toward the swing.","Swing it back across to the other side.","Keep a steady side-to-side rhythm."],
  ["Turn the body with the bell; pivot the feet.","Arms long, core does the work.","Control the stop at each side.","Soft knees."],
  ["Twisting from the lower back.","Swinging so hard the bell pulls you off balance."])
d("iron_trident","Sit on the floor with your legs apart, holding the bell with both hands.",
  ["Lean back slightly and tap the bell down on one side of your body.","Tap it on the floor between your legs.","Tap it down on the other side.","Three taps is one rep."],
  ["Chest up, back long; don't round.","Rotate through the ribs.","Keep the taps controlled, not slammed.","Brace your core the whole time."],
  ["Collapsing into a rounded back.","Only moving the arms."])
d("hip_sweep","Stand with feet shoulder width, holding the bell with both hands beside one hip.",
  ["Sweep the bell up across your body.","Finish above the opposite shoulder.","Bring it back down to the start hip.","Switch sides."],
  ["Rotate the torso and pivot the back foot.","Arms fairly long.","Core braced.","Control it on the way down."],
  ["Lifting with the arms only.","Twisting the knee."])
d("sword_chop","Stand tall, holding the handle lengthways with both hands, like a sword grip.",
  ["Raise the bell overhead.","Chop it straight down in front of you, like swinging a sword.","Stop it in front of the hips, then raise it again."],
  ["Ribs down when the bell is overhead; no arching.","Brace your core to stop the bell at the bottom.","Arms long and in control.","Shoulders down."],
  ["Arching the back overhead.","Letting the bell fly past the hips."])
d("carryover","Usually kneeling (both knees) or standing. Bell on one side of your body, held with both hands.",
  ["Lift the bell from one side.","Carry it over to the other side, as if clearing an obstacle in the middle.","Set it down (or stop) on the other side and come back."],
  ["Core braced; hips stay still when kneeling.","Shoulders down.","Smooth, controlled arc."],
  ["Leaning or rocking the hips.","Rushing the arc."])
d("side_pull","Stand tall, holding the bell with both hands in front of you, elbows slightly bent.",
  ["Raise the bell to one side.","Bring it back through the centre and raise it to the other side.","Your body keeps facing forward the whole time."],
  ["Hips and chest stay square to the front.","Elbows keep the same slight bend.","Core resists the rotation.","Slow and controlled."],
  ["Turning the torso with the bell.","Swinging the bell."])
d("high_swing_1a","Same setup as the one-arm swing.",
  ["Hike the bell back with one hand.","Snap the hips harder so the bell rises above chest height.","Let it drop back into the next swing.","Finish the reps, then switch hands."],
  ["Hips power the bell; the arm only guides it.","Square shoulders.","Brace hard at the top.","Exhale sharply at the top."],
  ["Lifting with the shoulder.","Leaning back at the top."])
for _id in ("woodchop_swing","rotational_high_pull","cross_body_row"):
    DOCS[_id]["status"] = "ok"
d("cross_body_high_pull","Kneel on both knees with the bell on the floor in front of you.",
  ["Grab the bell with the hand opposite to the side it sits on.","High-pull it across your body, elbow leading high and wide.","Set it back down.","Grab it with the other hand and pull across the other way."],
  ["Elbow leads the pull and finishes high.","Hips stay still and tall: kneel upright.","Squeeze the upper back at the top.","Set the bell down with control."],
  ["Rocking the hips to get momentum.","Shrugging the shoulder."])
d("ballistic_upright_row","Stand tall, bell hanging in front of you in one hand.",
  ["Pull the bell up the front of your body, elbow leading.","At the top, pass it to the other hand.","Let it travel back down with a slight twist of the torso.","Pull up with the new hand and keep alternating."],
  ["Elbow leads and stops at about shoulder height.","Eyes on the handle for the hand-off.","Small twist on the way down, not a big rotation.","Core braced."],
  ["Fumbling the hand-off: start light.","Pulling higher than the shoulders."])
d("ballistic_row","Hinge forward with a flat back, bell hanging below the chest in one hand.",
  ["Row the bell up toward your hip.","At the top, pass it to the other hand.","Lower it and row again with the new hand."],
  ["Flat back and still torso throughout.","Pull with the elbow.","Eyes on the hand-off.","Squeeze the shoulder blade at the top."],
  ["Standing up during the row.","Rounding the back."])
d("rotational_row","Hinge or split stance, bell in one hand.",
  ["Row the bell to the hip.","At the top, rotate the chest open toward the working side.","You can place the other hand under the bottom of the bell to support the rotation.","Rotate back and lower."],
  ["Rotation comes from the upper back.","Hips stay mostly still.","Eyes follow the elbow."],
  ["Swinging the whole body."])

# ======== round 2 from Hugo (30 Oct 2026) ========
d("seated_chest_press","Sit on the floor with your legs slightly bent, holding the bell with both hands at your chest.",
  ["Brace your core and sit tall, leaning back a little.","Press the bell up and forward, at about 45°.","Bring it back to the chest with control."],
  ["Chest up, back long; don't slump.","Exhale as you press.","Keep the core tight so the press doesn't rock you backward.","Slow on the way back."],
  ["Rounding the lower back.","Rocking the torso to move the bell."])
d("plank_row","Get into a plank with one hand on a chair, bench or couch, bell on the floor under your other shoulder.",
  ["Brace the plank: body in a straight line.","Row the bell up toward your hip with the free arm.","Lower it with control.","Finish the reps, then switch sides."],
  ["Hips stay square to the floor; don't let them rotate.","Feet a bit wider for stability.","Pull with the elbow, squeeze the shoulder blade.","Supporting arm stays straight and strong."],
  ["Hips sagging or twisting up with the row.","Shrugging the rowing shoulder."])
d("cross_body_pullover","Stand tall, holding the bell with both hands behind your head.",
  ["Pull the bell up and over your head.","Bring it down and across the body toward one hip.","Bring it back up overhead and behind the head.","Pull it down toward the other hip. Keep alternating."],
  ["Ribs down when the bell is behind the head; don't arch.","Lats and core pull the bell down.","Smooth, controlled arcs.","Soft knees."],
  ["Arching the lower back with the bell overhead.","Letting the bell's weight yank you off balance."])
d("switch_grip_curl","Stand tall, holding the bell by the handle in one or both hands, arms long.",
  ["Curl the bell up explosively.","At the top, let go for a split second and re-grab it.","Lower it slowly with control and repeat."],
  ["Elbows pinned to your sides.","Eyes on the handle during the release.","Start light until the catch feels safe.","Slow on the way down."],
  ["Throwing the bell too high.","Swinging the hips to get it up."])
d("atw_chop","Stand (or kneel) tall, bell in one hand by the hips.",
  ["Pass the bell around your body, as in an around the world.","As it comes to the front, chop it up across your body.","Catch it with the other hand at shoulder height.","Bring it down and keep going; alternate directions."],
  ["Core braced, hips stay square.","Eyes on the bell for the catch.","Controlled chop, not a wild throw.","Start light."],
  ["Swaying the hips.","Fumbling the catch from throwing too hard."])
d("explosive_rotation","Stand with feet shoulder width. Hold the bell upside down, weight facing out, with both hands; elbows bent about 45°.",
  ["Brace your core.","Rotate quickly to the left, turning from your core.","Stop it and rotate to the right.","Keep a fast but controlled rhythm."],
  ["The rotation comes from the core and mid-back.","Pivot the feet slightly if you need to so the knees don't twist.","Keep the elbow angle the same throughout.","Brace hard to stop the bell at each side."],
  ["Swinging only the arms.","Twisting the knees with planted feet."])
d("uppercut","Stand in a slightly staggered stance. One hand around the bell's ball, the other hand on the handle; bell low on one side.",
  ["Drive the bell up and across your body like an uppercut.","Rotate the hips and pivot the back foot into it.","Bring it back down to the start.","Finish the reps, then switch sides."],
  ["Hips drive the punch, not the arms.","Pivot the back foot.","Brace your core at the top.","Control the bell back down."],
  ["Arm-only movement.","Twisting the knee."])
d("knee_tuck","Sit on your butt with your hands holding the bell at your chest, feet lifted off the floor and legs extended.",
  ["Bring your knees to your chest while you bring your chest to your knees.","Squeeze at the middle.","Extend the legs and lean back again, without your feet or shoulders touching the floor."],
  ["Keep the back long; move from the abs.","Exhale as you tuck.","Control the extension.","Feet down lightly to make it easier."],
  ["Rounding the back hard.","Using momentum instead of the abs."])
d("knee_drive","Stand tall with the bell at the chest (goblet hold).",
  ["Drive one knee up toward the bell.","Lower the foot and drive the other knee.","In a combo like Goblet Squat → Knee Drive: squat, and on the way up drive one knee up; alternate legs each rep."],
  ["Stay tall; don't lean back.","Brace your core as the knee comes up.","Controlled, not stomping."],
  ["Leaning back to get the knee higher.","Losing balance from rushing."])

# ======== round 3: Hugo's audit (29 Nov 2026) ========
_d = DOCS["dead_clean"]; _d["steps"][2] = "Roll it into the rack position: elbow tucked, bell resting on the forearm and chest."
DOCS["glute_bridge"]["setup"] = "Lie on your back, knees bent, feet flat. Bell resting on your hips, held with both hands. For the elevated version, put your feet on a bench or couch."
DOCS["thruster"]["setup"] = "Hold the bell by the horns at your chest with both hands, feet shoulder width."
d("reverse_lunge_swing","Stand tall, bell in both hands in front of the hips.",
  ["Step back into a reverse lunge.","As you lower, swing the bell to the outside of the front knee.",
   "Drive through the front foot to stand, bringing the bell back to the centre.","Alternate legs; the bell always goes to the outside of the front knee."],
  ["Torso stays tall in the lunge.","Front knee stays over the foot.","The core resists the bell pulling you sideways.","Smooth rhythm, no rushing."],
  ["Leaning toward the bell.","Front knee collapsing inward."])
d("crush_grip_pushup","No kettlebell needed. High plank with your hands close together under your chest.",
  ["Squeeze the hands toward each other, as if crushing the floor inward.","Lower your chest to your hands, elbows tucked to the ribs.","Push back up, keeping the squeeze."],
  ["Constant inward squeeze = more chest and triceps.","Elbows stay tucked.","Body in one straight line: glutes and abs tight."],
  ["Flaring the elbows.","Letting the hips sag."])
d("kb_pushup","Bell upright on the floor under your chest. Both hands on the handle, in a high plank.",
  ["Lower your chest toward your hands, elbows close to the body.","Push back up."],
  ["Grip the handle firmly and keep the bell from wobbling or tipping.","Tight plank: glutes and abs squeezed.","Slow and controlled; this is a close-grip push-up, so the triceps work hard."],
  ["Bell wobbling or tipping.","Hips sagging."])
d("side_to_side_chest_press","Stand tall, holding the bell upside down by the horns at the chest.",
  ["Start with the bell near the left shoulder.","Push it outward and forward in an arc in front of you.","Finish near the right shoulder.","Arc back to the left. Unlike the Orbit, it travels between the shoulders and doesn't go all the way round."],
  ["Front shoulders move the bell; keep the arms pushing out through the arc.","Core tight, hips and torso stay still.","Smooth, controlled arc.","Shoulders down, away from the ears."],
  ["Leaning or swaying with the bell.","Letting the arc get small and lazy."])
d("orbit","Stand tall, holding the bell upside down by the horns in front of the chest.",
  ["Push the bell out and draw a full, large circle in front of you, like stirring a big pot.","Keep circling outward.","Switch direction for the second half of the reps."],
  ["Core braced; the torso stays still while the arms circle.","Make full circles, big but controlled (not just a side-to-side arc).","Shoulders down."],
  ["Swaying the hips.","Making the circles tiny."])
DOCS["cross_body_pullover"]["steps"][0] = "Pull the bell from behind your head up and over."
d("dead_bug","Lie on your back. Hold the bell with both hands pressed straight up over your chest. Knees bent at 90° over the hips.",
  ["Keep the bell still overhead.","Lower one leg until the heel almost touches the floor.","Bring it back and switch legs."],
  ["Low back stays pinned to the floor.","Breathe out as the leg lowers.","Slow and controlled; the bell doesn't move."],
  ["Arching the lower back.","Letting the bell drift toward the face."])
d("figure_8","Feet slightly wider than hip width. Half-squat hinge with a flat back and chest up, bell in one hand.",
  ["Pass the bell between your legs from front to back.","Take it with the other hand behind the leg.","Bring it around the outside of that leg and pass it back through.","Keep tracing a figure-eight."],
  ["Hips drive the bell; arms just guide it like a pendulum.","Stay in the hinge with a flat back the whole time.","Chest up, soft knees.","Smooth, rhythmic passes."],
  ["Standing too upright: no room for the bell between the legs.","Narrow stance.","Rounding the back."])
d("turkish_get_up","Lie on your back with the bell pressed up in one hand, same-side knee bent, other leg and arm out at 45°.",
  ["Roll to the opposite elbow, then press up onto that hand.","Bridge the hips up.","Sweep the straight leg back under you and place that knee on the floor (half-kneel).",
   "Lift the hand off the floor so the torso is upright.","Turn the back leg in line (windshield wiper) and stand up.","Reverse every step to return to the floor."],
  ["Eyes on the bell the whole time.","Arm locked and vertical.","Go slowly; learn the steps without weight first."],
  ["Bending the arm.","Rushing the steps."])

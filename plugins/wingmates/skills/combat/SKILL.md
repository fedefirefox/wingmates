---
name: combat
description: "Debug attack chains, mounted weapon aim, projectile visibility and melee footwork with captured gameplay."
---

# Follow the entire strike

1. Reproduce with real inputs. Film both fighters head to foot from the side and behind. Start with a 12 fps contact sheet, then scrutinize suspect transitions at source frame rate.
2. Trace hand speed, foot slips, hips, root displacement and hit windows. A hit can register while the attacker snaps upright. Continue into the matching captured recovery. Retain contact frames when compressing idle keys.
3. Blend a guarded torso over directional steps. Align approach travel to measured clip displacement. Budget simultaneous attackers and keep waiting actors out of the camera lane.
4. For bows, compare camera aim to the actual muzzle path. Check nearby cover, release socket, swept impact and attachment to a moving target. Test on foot and mounted.
5. Verify hit, miss, interruption and chain under repeated input. Save footage across impact and recovery together with the event trace.

Run [strike_trace.py](scripts/strike_trace.py) on one continuous take. Compare foot drift and blade speed against event times. Review apparent spikes from the player camera.

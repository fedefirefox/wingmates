# Flight trials · change one system per pass

1. **Weight.** Film at normal speed from behind, then from the side. Match ground distance to gallop cadence. Mark each hoof or paw contact. Hold the planted foot in world space. Carry forward speed through the final hind-leg push. Test an interrupted takeoff.
2. **Lift.** Align body heave to the power stroke. Delay neck, membrane and tail with damped follow-through. Compare wrist and tip arcs. Measure legitimate peak joint speeds before adding a rate limit. A cap below downstroke speed can cause stutter.
3. **Dive.** Freeze the path and change only the view. A camera near the spine can hide the silhouette in a steep drop. Test a flatter body than trajectory, lower framing and more separation. Avoid flipping at vertical. Compare an ordinary bank, a horizon-stabilized roll and a full loop separately.
4. **Recovery.** Preserve a swept leading edge and tuck legs. Try borrowing just the swept wing pose from a landing clip. Begin blending only after the opening wings reach the swept pose. Taking the maximum of two complementary blend weights can halve the tuck halfway through. Check signed angle wrap and continuity of velocity as well as position.
5. **Span.** Measure the deformed outer envelope, including translations in local tracks. Bone endpoints can stop well short of tips. Recheck fold timing, collision hull, camera, trail origins and narrow gaps. Keep torso radius independent of span.
6. **Readability.** Fade trails near the lens. Check back scales in low sun and membrane detail against sky. Test on water for doubled trails in reflections. Record hidden contacts, scrape, forced correction, clearance and silhouettes. Discard discontinuities at hard camera cuts from motion statistics.

## Tune the sense of mass

Choose a permitted motion reference and count complete cycles over a timed interval. Measure travel per beat, wrist reach, tip excursion, duration of glide and how much of the screen the wings occupy. Compare powered flight, coasting and acceleration at equal forward speeds. Record the camera height and field of view.

Start with a clear power stroke and a folded recovery. Delay tip flex behind the wrist. Blend into the glide at the same pose and velocity. Test the launch and braking transitions independently. A wider span changes the swept volume, close-camera framing and obstacle margins. Remeasure those after every scale change.

## Landing and recovery

Record separate camera and root transforms, ground clearance, support, velocity, bank, state age, camera lag and obstruction hits on the same clock. Compare a clear glide, banked approach, abort, slope, narrow gorge and a low pass that should stay airborne. Include the second after touchdown.

- A jolt after an otherwise smooth landing can start when the landing camera unlocks. Plot desired and actual position. Ramp the lag parameter over elapsed time, keep the filter state and retest. Reset only on a deliberate cut or teleport.
- If the body moves first, inspect every writer of vertical speed. Limit braking, distinguish ground from roofs and cliffs, and check support under both feet again at contact. Preserve forward speed into a short run-out, with knee compression and a settled pose. Reject sliding feet or a sudden stop. Cancel into controlled flight if support disappears.
- In a narrow passage, log repeated contact normals, wing clearance and camera sweeps. Retest the same gap with a clear background to distinguish a camera avoidance move from a physical bounce. Verify ordinary movement does not destroy obstacles.

Run `python camera_steps.py camera.csv` and repeat for the body. Each CSV uses `time_s,x_cm,y_cm,z_cm,yaw_deg`. Record actual sample times at sufficient precision, unwrap large rotations before resampling and split cuts. Adjacent yaw changes must be under 180 degrees. Rounding positions to whole centimetres can invent a velocity step of 60 cm/s at 60 Hz. Inspect the largest accelerations on film and at two frame rates. A purposeful pull-out can rank above a fault.

## Read a flight trace

Export one uninterrupted, powered take to CSV with header `seconds,lx,ly,lz,rx,ry,rz`. Track corresponding left and right landmarks. Subtract the moving chest position and undo the body's world rotation so a bank cannot masquerade as a stroke. Use Z up and one length unit. Split at cuts, teleports and glides. At 60 Hz try `python wing_motion.py take.csv --low -0.4 --high 0.8 --max-gap 0.03` with distances in metres. Choose two heights the mean of the tips crosses on every complete stroke.

The low gate arms the next upward high crossing. Check the timestamps against the film. Long intervals can indicate a glide or missed crossing. No period is reported without two such crossings. Tip speed is relative to the body. Joint separation can underestimate the wing surface. Track deformed outer vertices for collision and framing.

Look for a wrist leading the recovery, fingers drawing inward, tips bending back under load, and a quieter head than chest. A hard speed cap can stop the wrist in one frame. Preserve velocity when blending into a glide and compare the same dive at two frame rates.

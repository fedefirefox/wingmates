# Start a game with two agents

Use this as a worksheet in the game's own private notes. Keep any established tracker. Use one brief and one numbered conversation that both hosts can read.

## First prompt for either host

> Read the project rules, current claims and last working build. Show the smallest playable route that proves the idea. Pick a lead and a reviewer. The lead owns integration. The reviewer finds a way to falsify the result using a duplicate or read-only data. Record the test, the result and what still needs a human decision. Stop before spending, publishing private data or destroying originals.

## Project brief

| Record once | Write down |
|---|---|
| Player promise | One sentence about what the player can do, where and why it matters |
| Scope | First playable loop, target platform, controller and keyboard, save behavior, explicit exclusions |
| Look and motion | Art direction, approved reference, scale reference, camera lens and distance, pose or movement that must read clearly |
| Environment | Engine, Blender, compiler, import path, units and axes, target hardware, test preset, frame-time target, storage reserve |
| Permissions | Original work, permitted dependencies, license records, excluded assets, budget, release authority |
| Team | Shared board and tracker paths, build owner, reviewer, human decision maker, last runnable tag, rollback and saves |

## A small first build

For a game about delivering parcels by glider, start on a launch pad, take off, turn, land, place one parcel, save and reload. The package must restore the delivery exactly once.

1. **Plan** — Record the route, camera and pass condition. A successful landing shown behind a menu fails. An editor-only save fails.
2. **Split** — The lead owns the controller and the build slot. The reviewer checks the glider mesh, tests a bank at two frame rates and prepares a clean profile. Reserve separate paths.
3. **Make** — Use a blockout to settle scale and handling. Preserve a playable checkpoint. Choose stylized or realistic finish by reference. Put a single representative prop through the Blender and Unreal checks before batching.
4. **Prove** — Launch an independent package. Capture the same route, inspect contact frames and reload the save. Record crashes, frame time and the player's visual decision separately.
5. **Hand off** — Use the team protocol. Keep the baseline until the next run is accepted. Save a digest of each portable fix with the test that reproduced it.

## Standing instructions for both agents

Merge this into the project's existing agent instructions. Point both hosts at the same brief, board and tracker. Preserve existing project rules.

> Read the latest handoff and pending questions before editing. Name the player-visible result, reserve the affected paths and identify the one person or agent running the build. Start with the weakest dependency on a duplicate. Prefer the engine's own tested workflow where it fits. Keep an accepted build and its saves recoverable. When interrupted, record the current process, last verified result and next command. On each release, review the portable scripts, lessons and tests before archiving the build record.

## Diagnose a failed attempt

1. Match the target's camera, timing, units, quality preset and light. Record the expected measurement and the visible defect. For motion, include contact frames and playback at normal speed.
2. Test the risky assumption in a small package. Confirm the route left the menu and the expected mesh, shader or animation actually drew. Preserve the failed sample. Resolve the first useful error before retrying.
3. Change a single variable. Log rejection reasons at the decision point. Test a control case and a difficult case, such as a wide path and a narrow doorway or a high and a low platform.
4. Compare against the same target in play. Write down the largest remaining defects, mark uncertain causes as hypotheses and ask the human to judge appearance. A passing automation run covers only its assertions.
5. If the result regresses, reopen the task with evidence. Keep any change in the measuring tool separate from the game fix. Share a small reproducible test for any portable method.

## Copy into the project for each change

```text
Build / parent / source revision
Player request / ticket / priority / owner / reviewer
Baseline / visible failure / acceptance test
Claimed paths / heavy job owner / rollback
Change / relevant skill / tool and input assumptions
Evidence per stage / test result / observed limits
Human decision / open risk / next exact action
Reusable lesson / portable code or reason to keep local
```

## What to carry into a different game

Take the method, original utility, dependency list, safe invocation and regression test. Choose fresh reference art, numbers and acceptance limits for the new game. Keep project-only paths, identities, assets, tuning data, private logs and credentials behind. If a tool depends on a vendor extension, document the interface and require a separately obtained copy. Never bundle the extension.

Before changing environment or gameplay code, read the matching sibling skill. Scripts are opt-in. Read their usage and prerequisites first. Python checks consume local files. Blender and Unreal helpers require their own host. C++ headers need an explicit call site, consistent units and a test in the target game.

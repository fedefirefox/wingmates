# C++17 quick start

Open [example.cpp](example.cpp) to see all three tools in one executable. Each implementation lives alongside the skill that explains it, so both agent plugins and the example use the same code. Each header uses only the standard library.

| Implementation | Integration |
|---|---|
| [Flight camera](../plugins/wingmates/skills/flight/scripts/chase.hpp) | Keep a ChaseRoll per camera. Feed seconds, degrees and metres per second. Convert Unreal speeds from cm/s by dividing by 100. Reset on cuts. |
| [Map projection](../plugins/wingmates/skills/terrain-water/scripts/atlas.hpp) | Calibrate Atlas to your world centre, image dimensions and centimetres per pixel. Verify the north and east axes with known landmarks. |
| [Speech animation](../plugins/wingmates/skills/voice/scripts/mouth.hpp) | Call mouth_at with short ASCII text and the playback clock in seconds. Bind its four outputs to your face rig. Use phoneme timings where available. |

## Run from the repository root

In a Windows Visual Studio developer prompt

```bat
cl /nologo /EHsc /std:c++17 /W4 /WX cpp\example.cpp
example.exe
```

With a C++17 compiler on macOS or Linux

```sh
c++ -std=c++17 -Wall -Wextra -Werror cpp/example.cpp -o example
./example
```

The second camera angle should be closer to zero. The waypoint should appear at (532, 244). Speech produces four weights. See [test_motion.cpp](../tools/test_motion.cpp) for assertions and [the toolkit](../TOOLKIT.md) for test instructions. No game files, third-party assets or engine installation are required.

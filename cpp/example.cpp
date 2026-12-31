// From the repository root, build as C++17. No engine or asset dependencies.
#include "../plugins/wingmates/skills/flight/scripts/chase.hpp"
#include "../plugins/wingmates/skills/terrain-water/scripts/atlas.hpp"
#include "../plugins/wingmates/skills/voice/scripts/mouth.hpp"
#include <iomanip>
#include <iostream>

int main() {
    // Simulate a one-second turn, then level the camera during a stunt.
    wingmates::ChaseRoll camera;
    for (int frame = 0; frame < 60; ++frame)
        camera.update(1.0/60, 40.0, 45.0, 1.0, false);
    std::cout << std::fixed << std::setprecision(2)
              << "Camera roll during turn (degrees): " << camera.degrees << '\n';
    for (int frame = 0; frame < 60; ++frame)
        camera.update(1.0/60, 40.0, 45.0, 1.0, true);
    std::cout << "Camera roll after leveling: " << camera.degrees << '\n';

    // A waypoint 12 metres north and 20 metres east of the centre.
    const wingmates::Atlas map{{0, 0}, 1024, 512, 100};
    if (!map.valid()) return 1;
    const auto pin = map.project({1200, 2000});
    const auto uv = map.viewport(pin, {512, 256}, 2);
    std::cout << "Waypoint in pixels: " << pin.x << ", " << pin.y
              << "  Normalized at 2x: " << uv.x << ", " << uv.y << '\n';

    // A half-second cue sampled at playback time 0.2 seconds.
    const auto face = wingmates::mouth_at("map", 0.2, 0.5);
    std::cout << "Open / round / wide / press: " << face.open << " / "
              << face.round << " / " << face.wide << " / " << face.press << '\n';
}

#include "../plugins/wingmates/skills/flight/scripts/chase.hpp"
#include "../plugins/wingmates/skills/voice/scripts/mouth.hpp"
#include "../plugins/wingmates/skills/terrain-water/scripts/atlas.hpp"
#include <cassert>
#include <iostream>
#include <limits>

using namespace wingmates;
static double simulate(int fps, double bank, double speed) {
    ChaseRoll camera;
    for (int frame = 0; frame < fps; ++frame) {
        camera.update(1.0/fps, bank, speed, 1.0, false);
        assert(std::abs(camera.degrees) <= 55.0);
    }
    return camera.degrees;
}

int main() {
    const double angle = simulate(30, 45, 60);
    assert(std::abs(angle - simulate(120, 45, 60)) < 1e-9);
    assert(std::abs(angle + simulate(60, -45, 60)) < 1e-9);
    assert(angle > simulate(30, 45, 10) && angle < 45);
    ChaseRoll camera;
    for (int i = 0; i < 120; ++i) camera.update(.02, 180, 100, 1, false);
    assert(camera.degrees > 54 && camera.degrees <= 55);
    assert(camera.update(.02, 180, 100, .2, false) <= 11);
    for (int i = 0; i < 120; ++i) camera.update(.02, 90, 60, 1, true);
    assert(std::abs(camera.degrees) < .01);
    assert(camera.update(.02, 15, 34, 0, false) == 0 && camera.rate == 0);
    assert(camera.update(std::numeric_limits<double>::quiet_NaN(), 15, 34, 1, false) == 0);
    assert(shape('M').press == 1 && shape('A').open > .6 && shape('w').round > .9);
    assert(mouth_at("mmm", .5, 1).press > .8);
    assert(mouth_at("", .5, 1).open == 0 && mouth_at("hello", .1, 0).open == 0);
    assert(mouth_at("hello", 1, 1).wide == 0 && mouth_at("hey", 0, 1).open == 0);
    Mouth last;
    for (int i = 1; i <= 500; ++i) {
        auto m = mouth_at("map, move!", i/500.0, 1);
        for (double x : {m.open, m.round, m.wide, m.press}) assert(x >= 0 && x <= 1);
        if (i > 1 && i < 500) assert(std::abs(m.open - last.open) < .04);
        last = m;
    }
    const Atlas map{{1200.0, -4400.0}, 1000, 500, 50};
    assert(map.valid());
    const WorldPoint p{1700, -3400};
    const auto pin = map.project(p);
    assert(pin.x == 520 && pin.y == 240);
    const auto back = map.unproject(pin);
    assert(back.north_cm == p.north_cm && back.east_cm == p.east_cm);
    auto at = map.viewport(pin, pin, 4);
    assert(std::abs(at.x-.5) < 1e-9 && std::abs(at.y-.5) < 1e-9);
    assert(map.viewport({0,0}, {2,2}, 3).x == 0);
    assert(map.viewport({1000,500}, {997,498}, 4).y == 1);
    assert(map.viewport({0,0}, pin, 2).x < 0);
    std::cout << "C++17 camera, atlas and mouth tests passed\n";
}

#pragma once
#include <algorithm>
#include <cmath>

// Camera offsets only. Feed the actual aircraft or creature bank, excluding stunt rotation.
// Keep one instance per viewpoint and clear it on teleports, camera cuts and view switches.
namespace wingmates {
struct ChaseRoll {
    double degrees = 0.0;
    double rate = 0.0;

    void reset() { degrees = rate = 0.0; }

    // Example tuning. Speed in metres per second, right bank positive, comfort gain in [0, 1].
    double update(double dt, double bank, double speed, double gain, bool stunt) {
        if (!std::isfinite(dt) || !std::isfinite(bank) || !std::isfinite(speed)
                || !std::isfinite(gain) || dt <= 0.0) return degrees;
        if (gain <= 0.0) {
            reset();
            return degrees;
        }
        const double t = std::clamp((speed - 24.0) / 42.0, 0.0, 1.0);
        const double weight = 0.50 + 0.32 * t * t * (3.0 - 2.0 * t);
        const double limit = 55.0 * (std::min)(gain, 1.0);
        const double target = stunt ? 0.0 : std::clamp(bank * weight, -55.0, 55.0) * (limit / 55.0);

        // Exact critically damped response to a constant target. Limit catch-up after a hitch.
        const double step = (std::min)(dt, 0.1);
        const double pull = stunt ? 5.0 : 3.4;
        const double delta = degrees - target;
        const double impulse = (rate + pull * delta) * step;
        const double decay = std::exp(-pull * step);
        const double angle = target + (delta + impulse) * decay;
        degrees = std::clamp(angle, -limit, limit);
        rate = degrees == angle ? (rate - pull * impulse) * decay : 0.0;
        return degrees;
    }
};
} // namespace wingmates

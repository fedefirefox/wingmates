#pragma once
#include <cmath>
#include <string_view>

namespace wingmates {
// A fallback for short ASCII cues without phoneme timing. Map and calibrate for the target rig.
// Inputs are letters, not phonetic symbols. Supply transliterated text and keep it alive per cue.
struct Mouth {
    double open = 0, round = 0, wide = 0, press = 0;
};

inline Mouth shape(char c) {
    if (c >= 'A' && c <= 'Z') c = static_cast<char>(c - 'A' + 'a');
    switch (c) {
        case 'a': return {.72, 0, .16, 0};
        case 'e': return {.44, 0, .42, 0};
        case 'i': case 'y': return {.28, 0, .60, 0};
        case 'o': return {.56, .62, 0, 0};
        case 'u': case 'w': case 'q': return {.26, .95, 0, 0};
        case 'r': return {.24, .38, 0, 0};
        case 's': case 'z': case 'c': case 'x': return {.12, 0, .38, 0};
        case 'f': case 'v': return {.12, 0, .16, .45};
        case 'm': case 'b': case 'p': return {0, .10, 0, 1};
        case ' ': return {.16, 0, .06, 0};
        default: return c >= 'a' && c <= 'z' ? Mouth{.25, 0, .18, 0} : Mouth{0, 0, 0, .5};
    }
}

// Sample from the audio clock, never a frame counter. Stop or interrupt by writing a neutral pose.
inline Mouth mouth_at(std::string_view line, double elapsed, double duration) {
    if (line.empty() || !std::isfinite(elapsed) || !std::isfinite(duration)
            || elapsed <= 0 || elapsed >= duration) return {};
    const double length = static_cast<double>(line.size());
    const double cursor = elapsed / duration * (length + 2.0) - 1.0;
    Mouth out;
    double total = 0;
    for (int j = -2; j <= 3; ++j) {
        const double index = std::floor(cursor) + j;
        const double x = (index - cursor) / 1.05;
        const double weight = std::exp(-x * x);
        total += weight;
        if (index < 0 || index >= length) continue;
        const auto m = shape(line[static_cast<std::size_t>(index)]);
        out.open += m.open * weight;
        out.round += m.round * weight;
        out.wide += m.wide * weight;
        out.press += m.press * weight;
    }
    return {out.open/total, out.round/total, out.wide/total, out.press/total};
}
} // namespace wingmates

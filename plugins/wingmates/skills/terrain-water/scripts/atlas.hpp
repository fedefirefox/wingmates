#pragma once
#include <algorithm>
#include <cmath>

// World X = north and Y = east, in cm. Image origin at top left. East is right.
// Give the survey's world centre and scale. Draw the map and its pins in the same rectangle.
namespace wingmates {
struct WorldPoint { double north_cm, east_cm; };
struct Pixel { double x, y; };

struct Atlas {
    WorldPoint center;
    double width, height, cm_per_pixel;
    bool valid() const {
        return std::isfinite(center.north_cm) && std::isfinite(center.east_cm)
            && std::isfinite(width) && std::isfinite(height) && std::isfinite(cm_per_pixel)
            && width > 0 && height > 0 && cm_per_pixel > 0;
    }
    Pixel project(WorldPoint p) const {
        return {width/2 + (p.east_cm-center.east_cm)/cm_per_pixel,
                height/2 - (p.north_cm-center.north_cm)/cm_per_pixel};
    }
    WorldPoint unproject(Pixel p) const {
        return {center.north_cm + (height/2-p.y)*cm_per_pixel,
                center.east_cm + (p.x-width/2)*cm_per_pixel};
    }
    // Normalized visible position in the map widget. Values outside [0,1] are offscreen.
    Pixel viewport(Pixel pin, Pixel focus, double zoom) const {
        const double span = 1.0 / (std::max)(1.0, zoom);
        const double left = std::clamp(focus.x/width-span/2, 0.0, 1.0-span);
        const double top = std::clamp(focus.y/height-span/2, 0.0, 1.0-span);
        return {(pin.x/width-left)/span, (pin.y/height-top)/span};
    }
};
} // namespace wingmates

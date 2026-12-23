#pragma once
// Is the sun up? NOAA's general solar position equations, good to a couple of minutes.
// Plain C++ so it can be tested on a computer: see test/solar_test.cpp.
#include <math.h>
#include <stdint.h>

struct SunTimes {
  double noon;       // solar noon, minutes after 00:00 UTC
  double halfDay;    // minutes from sunrise to noon; 0 = polar night, 720 = midnight sun
};

inline SunTimes sunTimes(int64_t utc, double lat, double lon) {
  const double RAD = 3.14159265358979 / 180.0;
  // Day of a mean year counted from 2000-01-01, so leap years need no special case.
  double days = (utc - 946684800LL) / 86400.0;
  double g = 2 * 3.14159265358979 * fmod(days, 365.2425) / 365.2425;
  double eqt = 229.18 * (0.000075 + 0.001868 * cos(g) - 0.032077 * sin(g)
                         - 0.014615 * cos(2 * g) - 0.040849 * sin(2 * g));
  double decl = 0.006918 - 0.399912 * cos(g) + 0.070257 * sin(g) - 0.006758 * cos(2 * g)
              + 0.000907 * sin(2 * g) - 0.002697 * cos(3 * g) + 0.00148 * sin(3 * g);
  double c = (cos(90.833 * RAD) - sin(lat * RAD) * sin(decl)) / (cos(lat * RAD) * cos(decl));
  if (c > 1) c = 1;
  if (c < -1) c = -1;
  return {720.0 - 4.0 * lon - eqt, 4.0 * acos(c) / RAD};
}

// Open between sunrise + after and sunset - before (minutes).
inline bool sunIsUp(int64_t utc, double lat, double lon, double after, double before) {
  SunTimes s = sunTimes(utc, lat, lon);
  double fromNoon = fmod((double)(utc % 86400) / 60.0 - s.noon, 1440.0);
  if (fromNoon < -720) fromNoon += 1440;
  if (fromNoon >= 720) fromNoon -= 1440;
  return fromNoon >= -s.halfDay + after && fromNoon < s.halfDay - before;
}

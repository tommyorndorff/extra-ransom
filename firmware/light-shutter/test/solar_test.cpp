// c++ -std=c++17 -I include test/solar_test.cpp -o /tmp/solar_test && /tmp/solar_test
#include "solar.h"
#include <cstdio>
#include <cstdlib>

static int bad = 0;
static void near(const char* what, double got, double want, double tol) {
  bool ok = fabs(got - want) <= tol;
  printf("%s %s: %.1f, want %.1f\n", ok ? "ok  " : "FAIL", what, got, want);
  bad += !ok;
}
static void is(const char* what, bool got, bool want) {
  printf("%s %s\n", got == want ? "ok  " : "FAIL", what);
  bad += got != want;
}

int main() {
  // Greenwich (51.48 N, 0): almanac times, UTC, in minutes. Tolerance 3 minutes.
  const int64_t JUN21 = 1782000000 / 86400 * 86400;     // 2026-06-21 00:00 UTC
  const int64_t DEC21 = 1797811200;                     // 2026-12-21 00:00 UTC
  SunTimes j = sunTimes(JUN21 + 43200, 51.48, 0), d = sunTimes(DEC21 + 43200, 51.48, 0);
  near("June sunrise 03:43", j.noon - j.halfDay, 223, 3);
  near("June sunset 20:21", j.noon + j.halfDay, 1221, 3);
  near("December sunrise 08:04", d.noon - d.halfDay, 484, 3);
  near("December sunset 15:53", d.noon + d.halfDay, 953, 3);

  is("up at noon", sunIsUp(DEC21 + 43200, 51.48, 0, 15, 15), true);
  is("down at midnight", sunIsUp(DEC21, 51.48, 0, 15, 15), false);
  is("shut 5 min after sunrise", sunIsUp(DEC21 + (484 + 5) * 60, 51.48, 0, 15, 15), false);
  is("open 20 min after sunrise", sunIsUp(DEC21 + (484 + 20) * 60, 51.48, 0, 15, 15), true);
  is("shut 10 min before sunset", sunIsUp(DEC21 + (953 - 10) * 60, 51.48, 0, 15, 15), false);
  // Longitude 150 W: local noon is 22:00 UTC and the afternoon crosses 00:00 UTC.
  is("150 W, 00:30 UTC in June is afternoon", sunIsUp(JUN21 + 1800, 40, -150, 15, 15), true);
  is("150 W, 10:00 UTC is night", sunIsUp(JUN21 + 36000, 40, -150, 15, 15), false);
  is("polar night", sunIsUp(DEC21 + 43200, 80, 0, 0, 0), false);
  is("midnight sun", sunIsUp(JUN21, 80, 0, 0, 0), true);
  printf(bad ? "%d FAILED\n" : "all passed\n", bad);
  return bad ? EXIT_FAILURE : EXIT_SUCCESS;
}

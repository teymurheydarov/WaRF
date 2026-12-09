Cataclysm-DDA: a C++17 roguelike; content is JSON in data/, loaded at runtime.
CI: GCC 9 and 16, Clang 14 and 22, Apple Clang 17 (libc++), MSVC 2022, Android NDK (build only). Linux/macOS: -Werror -Wall -Wextra -Wpedantic -Wmissing-declarations -Wold-style-cast -Wsuggest-override etc.; MSVC: /W1.
CI builds are release: make and MSVC keep cata_assert live; CMake MinSizeRel and Android define NDEBUG, so it is not evaluated.
Tiles (SDL3) and curses, GCC LTO (ODR) and Clang ASan are built; a PCH hides missing #includes on Linux make jobs, not on macOS, CMake or MSVC.
Tests run on all but Android with --rng-seed time (one job adds Magiclysm, Xedra Evolved, all mods); any debugmsg (e.g. an unread JSON field) fails a run.
clang-tidy 22 (cata-* checks: rng.h only, no long) fails on any finding.

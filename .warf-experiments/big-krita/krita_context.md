Krita: a C++17 digital painting application on Qt and KDE Frameworks.
Merge requests build and test Linux GCC/Qt 5.15 and Windows Clang 21/Qt 6 (Release); macOS, Android (incl. 32-bit ARM) and ASAN are manual or weekly.
Code must build in both jobs: CTAD on QVector and implicit smart-pointer-to-bool conversions fail on Clang/Qt 6.
Global defines: QT_NO_SIGNALS_SLOTS_KEYWORDS (write Q_SIGNALS/Q_SLOTS), QT_NO_URL_CAST_FROM_STRING; Qt 6 adds QT_NO_CONTEXTLESS_CONNECT.
Krita's CMake adds no -Werror: most warnings do not fail the build.
No CI build is Debug: Q_ASSERT and assert() are compiled out; KIS_ASSERT* are always evaluated (abort in release packages), KIS_SAFE_ASSERT_RECOVER* warn and run the recovery branch.
Symbols used from another shared library need its *_EXPORT macro.

Blender: a C++20 3D creation suite with embedded Python 3.13; Cycles kernels must also compile for CUDA, OptiX, HIP, oneAPI and Metal.
CI builds the release feature set: Linux (Rocky 8, glibc 2.28, GCC 14), macOS arm64 (Xcode 26, min 13.0), Windows x64/arm64 (MSVC 2022 clang-cl).
No global -Werror or /WX; -Werror=return-type (GCC), unguarded-availability-new (Clang) and float-conversion/double-promotion in Cycles CPU kernels fail.
Release builds define NDEBUG: BLI_assert, assert and DCHECK skip their expressions; BLI_assert_unreachable only prints; CLOG_FATAL always aborts.
Tests abort on a MEM_* block unfreed at exit; Blender tests (--debug-exit-on-error) also on any CLOG_ERROR.
Node libraries are unity builds: file-local names can clash and a missing #include can go unnoticed.

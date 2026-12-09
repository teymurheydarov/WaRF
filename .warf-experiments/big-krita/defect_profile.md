Krita defect profile (40 past defects). Check a diff for:
- Wrong index, range, offset or condition (~9): global id or currentIndex() as index, cell-local from/to as range, unbraced if, no button/modifier check, writes via read-only createRectIterator, 0.0 spacing: endless loop.
- Unchecked null, empty or absent state (~8): keyframeChannel() when not animated, setCanvas(0), parent() before layout, removed null check, KIS_ASSERT on uncached thumbnail, empty preset settings, surfaceColorManagedByOS() always true.
- Rewrites/ports dropping old behavior (~7): projection->clear(rect), adjustLayout(), recursive visible(true), a factory's TextVariable type, a frame default style; stale SIGNAL()/SLOT() connects.
- Build breaks (~6): MSVC <intrin.h>, x86 <immintrin.h> on arm64, std::memcpy without <cstring>, Qt 5.11 QScopedPointer::get() (min 5.9), unclosed parenthesis, test calling old signature.
- Contract mismatches (~5): Kross slot returning PaintLayer*, 'fixed' read but 'id' set, double painting (KoShapeContainer, KoShapeManager), KPresenter hack in shared setPage, tooltip keyed to a bare enum.
- Ownership and lifetime (~5): empty destructors over owned QList<Edge*>/new[], getScanDialog() never deleted, uncommitted getTileLazy parent, cancelStroke() after endStroke().

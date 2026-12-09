Blender defect profile (40 past defects). Check a diff for:
- Mismatch with related code (~9): store vs lookup path (raw vs relative), pick vs draw rule, redefined start_frame/TXT_OFFSET, port losing BLENDER_ZMAX check, node_copy vs callers, CTX_data_scene vs CTX_data_sequencer_scene, early-out ignoring new size.
- Compile failures (~7): misspelled/invisible symbol, dlerror() on Windows, Metal-only macro, __cplusplus true in MSL, GLSL layout without extension, DNA misalignment on 32-bit.
- Unguarded edge values (~7): glGetString NULL, normalize of parallel axes (NaN), one-sided clamp (size <= 0), negative selsta - ofs, uninitialized index at length 0, nullptr in recursion.
- Wrong condition or name (~7): misgrouped || isRendering(), case-sensitive extensions, fallback skipping fill filter, sign flip, unchecked socket types, colliding/renamed ids (translate_id, RGB to XYZ).
- Wrong buffer size or index (~5): int8 layer read as int*, bytes as count (BLO_read_float_array), sizeof on array parameter, offsets span one too long (drop_front), me vs mr->me.
- Lifetime and ordering (~5): erase from sock->links while iterating, read after copy-on-write (transforms_for_write), write access before field evaluation, shared ImageCache destroyed, PyDict_SetItemString leak.

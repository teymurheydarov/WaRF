# Batch blender_fix: 32 candidates

## base: 58c88bc:BKE_smoke.h

commit 58c88bcf7636abce291168af189284181f2f7033 (2009-07-30): BF2.5: First commit of smoke code.
file: source/blender/blenkernel/BKE_smoke.h

### The change
```
diff --git a/source/blender/blenkernel/BKE_smoke.h b/source/blender/blenkernel/BKE_smoke.h
new file mode 100644
index 00000000000..b37e1d08fcc
--- /dev/null
+++ b/source/blender/blenkernel/BKE_smoke.h
@@ -0,0 +1,55 @@
+/**
+ * BKE_cloth.h
+ *
+ * $Id$
+ *
+ * ***** BEGIN GPL LICENSE BLOCK *****
+ *
+ * This program is free software; you can redistribute it and/or
+ * modify it under the terms of the GNU General Public License
+ * as published by the Free Software Foundation; either version 2
+ * of the License, or (at your option) any later version.
+ *
+ * This program is distributed in the hope that it will be useful,
+ * but WITHOUT ANY WARRANTY; without even the implied warranty of
+ * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+ * GNU General Public License for more details.
+ *
+ * You should have received a copy of the GNU General Public License
+ * along with this program; if not, write to the Free Software Foundation,
+ * Inc., 59 Temple Place - Suite 330, Boston, MA  02111-1307, USA.
+ *
+ * The Original Code is Copyright (C) Blender Foundation.
+ * All rights reserved.
+ *
+ * The Original Code is: all of this file.
+ *
+ * Contributor(s): Daniel Genrich
+ *
+ * ***** END GPL LICENSE BLOCK *****
+ */
+
+#ifndef BKE_SMOKE_H_
+#define BKE_SMOKE_H_
+
+void smokeModifier_do(struct SmokeModifierData *smd, struct Scene *scene, struct Object *ob, struct DerivedMesh *dm);
+
+void smokeModifier_free (struct SmokeModifierData *smd);
+void smokeModifier_reset(struct SmokeModifierData *smd);
+void smokeModifier_createType(struct SmokeModifierData *smd);
+
+void smoke_set_tray(struct SmokeModifierData *smd, size_t index, float transparency);
+float smoke_get_tray(struct SmokeModifierData *smd, size_t index);
+float smoke_get_tvox(struct SmokeModifierData *smd, size_t index);
+void smoke_set_tvox(struct SmokeModifierData *smd, size_t index, float tvox);
+
+void smoke_set_bigtray(struct SmokeModifierData *smd, size_t index, float transparency);
+float smoke_get_bigtray(struct SmokeModifierData *smd, size_t index);
+float smoke_get_bigtvox(struct SmokeModifierData *smd, size_t index);
+void smoke_set_bigtvox(struct SmokeModifierData *smd, size_t index, float tvox);
+
+long long smoke_get_mem_req(int xres, int yres, int zres, int amplify);
+void smoke_prepare_View(struct SmokeModifierData *smd, float *light);
+void smoke_prepare_bigView(struct SmokeModifierData *smd, float *light);
+
+#endif /* BKE_SMOKE_H_ */


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 * Contributor(s): Daniel Genrich
 *
 * ***** END GPL LICENSE BLOCK *****
 */

#ifndef BKE_SMOKE_H_
#define BKE_SMOKE_H_

void smokeModifier_do(struct SmokeModifierData *smd, struct Scene *scene, struct Object *ob, struct DerivedMesh *dm);

void smokeModifier_free (struct SmokeModifierData *smd);
void smokeModifier_reset(struct SmokeModifierData *smd);
void smokeModifier_createType(struct SmokeModifierData *smd);

void smoke_set_tray(struct SmokeModifierData *smd, size_t index, float transparency);
float smoke_get_tray(struct SmokeModifierData *smd, size_t index);
float smoke_get_tvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_tvox(struct SmokeModifierData *smd, size_t index, float tvox);

void smoke_set_bigtray(struct SmokeModifierData *smd, size_t index, float transparency);
float smoke_get_bigtray(struct SmokeModifierData *smd, size_t index);
float smoke_get_bigtvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_bigtvox(struct SmokeModifierData *smd, size_t index, float tvox);

long long smoke_get_mem_req(int xres, int yres, int zres, int amplify);
void smoke_prepare_View(struct SmokeModifierData *smd, float *light);
void smoke_prepare_bigView(struct SmokeModifierData *smd, float *light);

#endif /* BKE_SMOKE_H_ */

void smokeModifier_do(struct SmokeModifierData *smd, struct Scene *scene, struct Object *ob, struct DerivedMesh *dm);

void smokeModifier_free (struct SmokeModifierData *smd);
void smokeModifier_reset(struct SmokeModifierData *smd);
void smokeModifier_createType(struct SmokeModifierData *smd);

void smoke_set_tray(struct SmokeModifierData *smd, size_t index, float transparency);
float smoke_get_tray(struct SmokeModifierData *smd, size_t index);
float smoke_get_tvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_tvox(struct SmokeModifierData *smd, size_t index, float tvox);

void smoke_set_bigtray(struct SmokeModifierData *smd, size_t index, float transparency);
float smoke_get_bigtray(struct SmokeModifierData *smd, size_t index);
float smoke_get_bigtvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_bigtvox(struct SmokeModifierData *smd, size_t index, float tvox);

long long smoke_get_mem_req(int xres, int yres, int zres, int amplify);
void smoke_prepare_View(struct SmokeModifierData *smd, float *light);
void smoke_prepare_bigView(struct SmokeModifierData *smd, float *light);

#endif /* BKE_SMOKE_H_ */

void smokeModifier_free (struct SmokeModifierData *smd);
void smokeModifier_reset(struct SmokeModifierData *smd);
void smokeModifier_createType(struct SmokeModifierData *smd);

void smoke_set_tray(struct SmokeModifierData *smd, size_t index, float transparency);
float smoke_get_tray(struct SmokeModifierData *smd, size_t index);
float smoke_get_tvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_tvox(struct SmokeModifierData *smd, size_t index, float tvox);

void smoke_set_bigtray(struct SmokeModifierData *smd, size_t index, float transparency);
float smoke_get_bigtray(struct SmokeModifierData *smd, size_t index);
float smoke_get_bigtvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_bigtvox(struct SmokeModifierData *smd, size_t index, float tvox);

long long smoke_get_mem_req(int xres, int yres, int zres, int amplify);
void smoke_prepare_View(struct SmokeModifierData *smd, float *light);
void smoke_prepare_bigView(struct SmokeModifierData *smd, float *light);

#endif /* BKE_SMOKE_H_ */

void smokeModifier_reset(struct SmokeModifierData *smd);
void smokeModifier_createType(struct SmokeModifierData *smd);

void smoke_set_tray(struct SmokeModifierData *smd, size_t index, float transparency);
float smoke_get_tray(struct SmokeModifierData *smd, size_t index);
float smoke_get_tvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_tvox(struct SmokeModifierData *smd, size_t index, float tvox);

void smoke_set_bigtray(struct SmokeModifierData *smd, size_t index, float transparency);
float smoke_get_bigtray(struct SmokeModifierData *smd, size_t index);
float smoke_get_bigtvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_bigtvox(struct SmokeModifierData *smd, size_t index, float tvox);

long long smoke_get_mem_req(int xres, int yres, int zres, int amplify);
void smoke_prepare_View(struct SmokeModifierData *smd, float *light);
void smoke_prepare_bigView(struct SmokeModifierData *smd, float *light);

#endif /* BKE_SMOKE_H_ */

void smokeModifier_createType(struct SmokeModifierData *smd);

void smoke_set_tray(struct SmokeModifierData *smd, size_t index, float transparency);
float smoke_get_tray(struct SmokeModifierData *smd, size_t index);
float smoke_get_tvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_tvox(struct SmokeModifierData *smd, size_t index, float tvox);

void smoke_set_bigtray(struct SmokeModifierData *smd, size_t index, float transparency);
float smoke_get_bigtray(struct SmokeModifierData *smd, size_t index);
float smoke_get_bigtvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_bigtvox(struct SmokeModifierData *smd, size_t index, float tvox);

long long smoke_get_mem_req(int xres, int yres, int zres, int amplify);
void smoke_prepare_View(struct SmokeModifierData *smd, float *light);
void smoke_prepare_bigView(struct SmokeModifierData *smd, float *light);

#endif /* BKE_SMOKE_H_ */

void smoke_set_tray(struct SmokeModifierData *smd, size_t index, float transparency);
float smoke_get_tray(struct SmokeModifierData *smd, size_t index);
float smoke_get_tvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_tvox(struct SmokeModifierData *smd, size_t index, float tvox);

void smoke_set_bigtray(struct SmokeModifierData *smd, size_t index, float transparency);
float smoke_get_bigtray(struct SmokeModifierData *smd, size_t index);
float smoke_get_bigtvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_bigtvox(struct SmokeModifierData *smd, size_t index, float tvox);

long long smoke_get_mem_req(int xres, int yres, int zres, int amplify);
void smoke_prepare_View(struct SmokeModifierData *smd, float *light);
void smoke_prepare_bigView(struct SmokeModifierData *smd, float *light);

#endif /* BKE_SMOKE_H_ */

float smoke_get_tray(struct SmokeModifierData *smd, size_t index);
float smoke_get_tvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_tvox(struct SmokeModifierData *smd, size_t index, float tvox);

void smoke_set_bigtray(struct SmokeModifierData *smd, size_t index, float transparency);
float smoke_get_bigtray(struct SmokeModifierData *smd, size_t index);
float smoke_get_bigtvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_bigtvox(struct SmokeModifierData *smd, size_t index, float tvox);

long long smoke_get_mem_req(int xres, int yres, int zres, int amplify);
void smoke_prepare_View(struct SmokeModifierData *smd, float *light);
void smoke_prepare_bigView(struct SmokeModifierData *smd, float *light);

#endif /* BKE_SMOKE_H_ */

float smoke_get_tvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_tvox(struct SmokeModifierData *smd, size_t index, float tvox);

void smoke_set_bigtray(struct SmokeModifierData *smd, size_t index, float transparency);
float smoke_get_bigtray(struct SmokeModifierData *smd, size_t index);
float smoke_get_bigtvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_bigtvox(struct SmokeModifierData *smd, size_t index, float tvox);

long long smoke_get_mem_req(int xres, int yres, int zres, int amplify);
void smoke_prepare_View(struct SmokeModifierData *smd, float *light);
void smoke_prepare_bigView(struct SmokeModifierData *smd, float *light);

#endif /* BKE_SMOKE_H_ */

void smoke_set_tvox(struct SmokeModifierData *smd, size_t index, float tvox);

void smoke_set_bigtray(struct SmokeModifierData *smd, size_t index, float transparency);
float smoke_get_bigtray(struct SmokeModifierData *smd, size_t index);
float smoke_get_bigtvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_bigtvox(struct SmokeModifierData *smd, size_t index, float tvox);

long long smoke_get_mem_req(int xres, int yres, int zres, int amplify);
void smoke_prepare_View(struct SmokeModifierData *smd, float *light);
void smoke_prepare_bigView(struct SmokeModifierData *smd, float *light);

#endif /* BKE_SMOKE_H_ */

void smoke_set_bigtray(struct SmokeModifierData *smd, size_t index, float transparency);
float smoke_get_bigtray(struct SmokeModifierData *smd, size_t index);
float smoke_get_bigtvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_bigtvox(struct SmokeModifierData *smd, size_t index, float tvox);

long long smoke_get_mem_req(int xres, int yres, int zres, int amplify);
void smoke_prepare_View(struct SmokeModifierData *smd, float *light);
void smoke_prepare_bigView(struct SmokeModifierData *smd, float *light);

#endif /* BKE_SMOKE_H_ */

float smoke_get_bigtray(struct SmokeModifierData *smd, size_t index);
float smoke_get_bigtvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_bigtvox(struct SmokeModifierData *smd, size_t index, float tvox);

long long smoke_get_mem_req(int xres, int yres, int zres, int amplify);
void smoke_prepare_View(struct SmokeModifierData *smd, float *light);
void smoke_prepare_bigView(struct SmokeModifierData *smd, float *light);

#endif /* BKE_SMOKE_H_ */

float smoke_get_bigtvox(struct SmokeModifierData *smd, size_t index);
void smoke_set_bigtvox(struct SmokeModifierData *smd, size_t index, float tvox);

long long smoke_get_mem_req(int xres, int yres, int zres, int amplify);
void smoke_prepare_View(struct SmokeModifierData *smd, float *light);
void smoke_prepare_bigView(struct SmokeModifierData *smd, float *light);

#endif /* BKE_SMOKE_H_ */

void smoke_set_bigtvox(struct SmokeModifierData *smd, size_t index, float tvox);

long long smoke_get_mem_req(int xres, int yres, int zres, int amplify);
void smoke_prepare_View(struct SmokeModifierData *smd, float *light);
void smoke_prepare_bigView(struct SmokeModifierData *smd, float *light);

#endif /* BKE_SMOKE_H_ */

void smoke_prepare_View(struct SmokeModifierData *smd, float *light);
void smoke_prepare_bigView(struct SmokeModifierData *smd, float *light);

#endif /* BKE_SMOKE_H_ */

void smoke_prepare_bigView(struct SmokeModifierData *smd, float *light);

#endif /* BKE_SMOKE_H_ */

```

### The later fix (ee92957b363950f49a562632d42494cb35f0e8ed, 4 days later): Smoke: fix crash with collisions + flows
```
ee92957b363950f49a562632d42494cb35f0e8ed
2009-08-03
Smoke: fix crash with collisions + flows



diff --git a/source/blender/blenkernel/BKE_smoke.h b/source/blender/blenkernel/BKE_smoke.h
index b37e1d08fcc..b1b42286788 100644
--- a/source/blender/blenkernel/BKE_smoke.h
+++ b/source/blender/blenkernel/BKE_smoke.h
@@ -30,11 +30,11 @@
  */
 
 #ifndef BKE_SMOKE_H_
 #define BKE_SMOKE_H_
 
-void smokeModifier_do(struct SmokeModifierData *smd, struct Scene *scene, struct Object *ob, struct DerivedMesh *dm);
+void smokeModifier_do(struct SmokeModifierData *smd, struct Scene *scene, struct Object *ob, struct DerivedMesh *dm, int useRenderParams, int isFinalCalc);
 
 void smokeModifier_free (struct SmokeModifierData *smd);
 void smokeModifier_reset(struct SmokeModifierData *smd);
 void smokeModifier_createType(struct SmokeModifierData *smd);
 

```


## base: 78b5d66:BLI_hash.h

commit 78b5d66af8e29ddfd234fb07bd36be785702901e (2017-04-14): Object Info node support for GLSL mode and the internal render
file: source/blender/blenlib/BLI_hash.h

### The change
```
diff --git a/source/blender/blenlib/BLI_hash.h b/source/blender/blenlib/BLI_hash.h
new file mode 100644
index 00000000000..551143f5d72
--- /dev/null
+++ b/source/blender/blenlib/BLI_hash.h
@@ -0,0 +1,66 @@
+/*
+ * ***** BEGIN GPL LICENSE BLOCK *****
+ *
+ * This program is free software; you can redistribute it and/or
+ * modify it under the terms of the GNU General Public License
+ * as published by the Free Software Foundation; either version 2
+ * of the License, or (at your option) any later version.
+ *
+ * This program is distributed in the hope that it will be useful,
+ * but WITHOUT ANY WARRANTY; without even the implied warranty of
+ * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+ * GNU General Public License for more details.
+ *
+ * You should have received a copy of the GNU General Public License
+ * along with this program; if not, write to the Free Software Foundation,
+ * Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
+ *
+ * ***** END GPL LICENSE BLOCK *****
+ */
+
+#ifndef __BLI_HASH_H__
+#define __BLI_HASH_H__
+
+/** \file BLI_hash.h
+ *  \ingroup bli
+ */
+
+static inline unsigned int BLI_hash_int_2d(unsigned int kx, unsigned int ky)
+{
+#define rot(x,k) (((x)<<(k)) | ((x)>>(32-(k))))
+
+	unsigned int a, b, c;
+
+	a = b = c = 0xdeadbeef + (2 << 2) + 13;
+	a += kx;
+	b += ky;
+
+	c ^= b; c -= rot(b,14);
+	a ^= c; a -= rot(c,11);
+	b ^= a; b -= rot(a,25);
+	c ^= b; c -= rot(b,16);
+	a ^= c; a -= rot(c,4);
+	b ^= a; b -= rot(a,14);
+	c ^= b; c -= rot(b,24);
+
+	return c;
+
+#undef rot
+}
+
+static inline unsigned int BLI_hash_string(const char *str)
+{
+	unsigned int i = 0, c;
+
+	while((c = *str++))
+		i = i * 37 + c;
+
+	return i;
+}
+
+static inline  unsigned int BLI_hash_int(unsigned int k)
+{
+	return BLI_hash_int_2d(k, 0);
+}
+
+#endif // __BLI_HASH_H__


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

	return BLI_hash_int_2d(k, 0);
}

#endif // __BLI_HASH_H__

```

### The later fix (11f4b407d4b5b5295cbbef577ec4aac2acf24b49, 3 days later): Fix build error on Windows introduced in D2425
```
11f4b407d4b5b5295cbbef577ec4aac2acf24b49
2017-04-17
Fix build error on Windows introduced in D2425



diff --git a/source/blender/blenlib/BLI_hash.h b/source/blender/blenlib/BLI_hash.h
index 551143f5d72..50c7a7f9f0f 100644
--- a/source/blender/blenlib/BLI_hash.h
+++ b/source/blender/blenlib/BLI_hash.h
@@ -23,11 +23,11 @@
 
 /** \file BLI_hash.h
  *  \ingroup bli
  */
 
-static inline unsigned int BLI_hash_int_2d(unsigned int kx, unsigned int ky)
+BLI_INLINE unsigned int BLI_hash_int_2d(unsigned int kx, unsigned int ky)
 {
 #define rot(x,k) (((x)<<(k)) | ((x)>>(32-(k))))
 
 	unsigned int a, b, c;
 
@@ -46,21 +46,21 @@ static inline unsigned int BLI_hash_int_2d(unsigned int kx, unsigned int ky)
 	return c;
 
 #undef rot
 }
 
-static inline unsigned int BLI_hash_string(const char *str)
+BLI_INLINE unsigned int BLI_hash_string(const char *str)
 {
 	unsigned int i = 0, c;
 
 	while((c = *str++))
 		i = i * 37 + c;
 
 	return i;
 }
 
-static inline  unsigned int BLI_hash_int(unsigned int k)
+BLI_INLINE unsigned int BLI_hash_int(unsigned int k)
 {
 	return BLI_hash_int_2d(k, 0);
 }
 
 #endif // __BLI_HASH_H__

```


## base: b4881f6:grease_pencil.cc

commit b4881f6b0afc74bceba3821ff6824899c9d99132 (2024-10-01): GPv3: Layer `Tint Color`, `Radius Offset` and `Adjustments` panel.
file: source/blender/blenkernel/intern/grease_pencil.cc

### The change
```
diff --git a/source/blender/blenkernel/intern/grease_pencil.cc b/source/blender/blenkernel/intern/grease_pencil.cc
index 533c905bcf6..cc3c539a52b 100644
--- a/source/blender/blenkernel/intern/grease_pencil.cc
+++ b/source/blender/blenkernel/intern/grease_pencil.cc
@@ -1942,70 +1942,146 @@ static void grease_pencil_evaluate_modifiers(Depsgraph *depsgraph,
         ModifierType(tmd->type) != eModifierType_GreasePencilTime)
     {
       continue;
     }
 
     blender::bke::ScopedModifierTimer modifier_timer{*md};
 
     if (mti->modify_geometry_set != nullptr) {
       mti->modify_geometry_set(tmd, &mectx, &geometry_set);
     }
   }
 
   /* Evaluate drawing modifiers. */
   for (; md; md = md->next) {
     const ModifierTypeInfo *mti = BKE_modifier_get_info(ModifierType(md->type));
 
     if (!BKE_modifier_is_enabled(scene, md, required_mode) ||
         ModifierType(md->type) == eModifierType_GreasePencilTime)
     {
       continue;
     }
 
     blender::bke::ScopedModifierTimer modifier_timer{*md};
 
     if (mti->modify_geometry_set != nullptr) {
       mti->modify_geometry_set(md, &mectx, &geometry_set);
     }
   }
 }
 
+static void grease_pencil_do_layer_adjustments(GreasePencil &grease_pencil)
+{
+  using namespace blender;
+  using namespace bke::greasepencil;
+
+  const bke::AttributeAccessor layer_attributes = grease_pencil.attributes();
+  if (!layer_attributes.contains("tint_color") && !layer_attributes.contains("radius_offset")) {
+    return;
+  }
+
+  struct LayerDrawingInfo {
+    Drawing *drawing;
+    const int layer_index;
+  };
+
+  Set<Drawing *> all_drawings;
+  Vector<LayerDrawingInfo> drawing_infos;
+  for (const int layer_i : grease_pencil.layers().index_range()) {
+    const Layer &layer = grease_pencil.layer(layer_i);
+    /* Set of owned drawings, ignore drawing references to other data blocks. */
+    if (Drawing *drawing = grease_pencil.get_eval_drawing(layer)) {
+      if (all_drawings.add(drawing)) {
+        drawing_infos.append({drawing, layer_i});
+      }
+    }
+  }
+
+  if (layer_attributes.contains("radius_offset")) {
+    const VArray<float> radius_offsets = *layer_attributes.lookup_or_default<float>(
+        "radius_offset", bke::AttrDomain::Layer, 0.0f);
+    threading::parallel_for_each(drawing_infos, [&](LayerDrawingInfo &info) {
+      if (radius_offsets[info.layer_index] == 0.0f) {
+        return;
+      }
+      MutableSpan<float> radii = info.drawing->radii_for_write();
+      threading::parallel_for(radii.index_range(), 4096, [&](const IndexRange range) {
+        for (const int i : range) {
+          radii[i] += radius_offsets[info.layer_index];
+        }
+      });
+    });
+  }
+
+  if (layer_attributes.contains("tint_color")) {
+    auto mix_tint = [](const float4 base, const float4 tint) -> float4 {
+      return base * (1.0 - tint.w) + tint * tint.w;
+    };
+    const VArray<ColorGeometry4f> tint_colors =
+        *layer_attributes.lookup_or_default<ColorGeometry4f>(
+            "tint_color", bke::AttrDomain::Layer, ColorGeometry4f(0.0f, 0.0f, 0.0f, 0.0f));
+    threading::parallel_for_each(drawing_infos, [&](LayerDrawingInfo &info) {
+      if (tint_colors[info.layer_index].a == 0.0f) {
+        return;
+      }
+      MutableSpan<ColorGeometry4f> vertex_colors = info.drawing->vertex_colors_for_write();
+      threading::parallel_for(vertex_colors.index_range(), 4096, [&](const IndexRange range) {
+        for (const int i : range) {
+          vertex_colors[i] = ColorGeometry4f(
+              mix_tint(float4(vertex_colors[i]), float4(tint_colors[info.layer_index])));
+        }
+      });
+      MutableSpan<ColorGeometry4f> fill_colors = info.drawing->fill_colors_for_write();
+      threading::parallel_for(fill_colors.index_range(), 4096, [&](const IndexRange range) {
+        for (const int i : range) {
+          fill_colors[i] = ColorGeometry4f(
+              mix_tint(float4(fill_colors[i]), float4(tint_colors[info.layer_index])));
+        }
+      });
+    });
+  }
+}
+
 void BKE_grease_pencil_data_update(Depsgraph *depsgraph, Scene *scene, Object *object)
 {
   using namespace blender::bke;
   /* Free any evaluated data and restore original data. */
   BKE_object_free_derived_caches(object);
 
   /* Evaluate modifiers. */
   GreasePencil *grease_pencil = static_cast<GreasePencil *>(object->data);
   /* Store the frame that this grease pencil is evaluated on. */
   grease_pencil->runtime->eval_frame = int(DEG_get_ctime(depsgraph));
+  /* The layer adjustments for tinting and radii offsets are applied before modifier evaluation.
+   * This ensures that the evaluated geometry contains the modifications. In the future, it would
+   * be better to move these into modifiers. For now, these are hardcoded. */
+  grease_pencil_do_layer_adjustments(*grease_pencil);
   GeometrySet geometry_set = GeometrySet::from_grease_pencil(grease_pencil,
                                                              GeometryOwnershipType::ReadOnly);
   /* Only add the edit hint component in edit mode for now so users can properly select deformed
    * drawings. */
   if (object->mode == OB_MODE_EDIT) {
     GeometryComponentEditData &edit_component =
         geometry_set.get_component_for_write<GeometryComponentEditData>();
     edit_component.grease_pencil_edit_hints_ = std::make_unique<GreasePencilEditHints>(
         *static_cast<const GreasePencil *>(DEG_get_original_object(object)->data));
   }
   grease_pencil_evaluate_modifiers(depsgraph, scene, object, geometry_set);
 
   if (geometry_set.has_grease_pencil()) {
     /* Output geometry set may be different from the input,
      * set the frame again to ensure a correct value. */
     geometry_set.get_grease_pencil()->runtime->eval_frame = int(DEG_get_ctime(depsgraph));
   }
   else {
     GreasePencil *empty_grease_pencil = BKE_grease_pencil_new_nomain();
     empty_grease_pencil->runtime->eval_frame = int(DEG_get_ctime(depsgraph));
     geometry_set.replace_grease_pencil(empty_grease_pencil);
   }
 
   /* For now the evaluated data is not const. We could use #get_grease_pencil_for_write, but that
    * would result in a copy when it's shared. So for now, we use a const_cast here. */
   GreasePencil *grease_pencil_eval = const_cast<GreasePencil *>(geometry_set.get_grease_pencil());
 
   /* Assign evaluated object. */
   BKE_object_eval_assign_data(object, &grease_pencil_eval->id, false);
   object->runtime->geometry_set_eval = new GeometrySet(std::move(geometry_set));
@@ -3144,61 +3220,70 @@ static std::string unique_node_name(const GreasePencil &grease_pencil,
 {
   using namespace blender;
   char unique_name[MAX_NAME];
   STRNCPY(unique_name, name.c_str());
   VectorSet<StringRefNull> names = get_node_names(grease_pencil);
   unique_node_name_ex(names, default_name, unique_name);
   return unique_name;
 }
 
 static std::string unique_layer_name(const GreasePencil &grease_pencil,
                                      blender::StringRefNull name)
 {
   return unique_node_name(grease_pencil, DATA_("Layer"), name);
 }
 
 static std::string unique_layer_group_name(const GreasePencil &grease_pencil,
                                            blender::StringRefNull name)
 {
   return unique_node_name(grease_pencil, DATA_("Group"), name);
 }
 
 blender::bke::greasepencil::Layer &GreasePencil::add_layer(const blender::StringRefNull name)
 {
   using namespace blender;
   std::string unique_name = unique_layer_name(*this, name);
   const int numLayers = layers().size();
   CustomData_realloc(&layers_data, numLayers, numLayers + 1);
   bke::greasepencil::Layer *new_layer = MEM_new<bke::greasepencil::Layer>(__func__, unique_name);
   /* Hide masks by default. */
   new_layer->base.flag |= GP_LAYER_TREE_NODE_HIDE_MASKS;
-  return root_group().add_node(new_layer->as_node()).as_layer();
+  bke::greasepencil::Layer &layer = root_group().add_node(new_layer->as_node()).as_layer();
+
+  /* Initialize the attributes with default values. */
+  bke::MutableAttributeAccessor attributes = this->attributes_for_write();
+  bke::fill_attribute_range_default(attributes,
+                                    bke::AttrDomain::Layer,
+                                    bke::attribute_filter_from_skip_ref({"name"}),
+                                    IndexRange::from_single(numLayers));
+
+  return layer;
 }
 
 blender::bke::greasepencil::Layer &GreasePencil::add_layer(
     blender::bke::greasepencil::LayerGroup &parent_group, const blender::StringRefNull name)
 {
   using namespace blender;
   blender::bke::greasepencil::Layer &new_layer = this->add_layer(name);
   move_node_into(new_layer.as_node(), parent_group);
   return new_layer;
 }
 
 void GreasePencil::add_layers_for_eval(const int num_new_layers)
 {
   using namespace blender;
   const int num_layers = this->layers().size();
   CustomData_realloc(&layers_data, num_layers, num_layers + num_new_layers);
   for ([[maybe_unused]] const int i : IndexRange(num_new_layers)) {
     bke::greasepencil::Layer *new_layer = MEM_new<bke::greasepencil::Layer>(__func__);
     /* Hide masks by default. */
     new_layer->base.flag |= GP_LAYER_TREE_NODE_HIDE_MASKS;
     this->root_group().add_node(new_layer->as_node());
   }
 }
 
 blender::bke::greasepencil::Layer &GreasePencil::duplicate_layer(
     const blender::bke::greasepencil::Layer &duplicate_layer)
 {
   using namespace blender;
   std::string unique_name = unique_layer_name(*this, duplicate_layer.name());
   const int numLayers = layers().size();


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

void BKE_grease_pencil_data_update(Depsgraph *depsgraph, Scene *scene, Object *object)
{
  using namespace blender::bke;
  /* Free any evaluated data and restore original data. */
  BKE_object_free_derived_caches(object);

  /* Evaluate modifiers. */
  GreasePencil *grease_pencil = static_cast<GreasePencil *>(object->data);
  /* Store the frame that this grease pencil is evaluated on. */
  grease_pencil->runtime->eval_frame = int(DEG_get_ctime(depsgraph));
  /* The layer adjustments for tinting and radii offsets are applied before modifier evaluation.
   * This ensures that the evaluated geometry contains the modifications. In the future, it would
   * be better to move these into modifiers. For now, these are hardcoded. */
  grease_pencil_do_layer_adjustments(*grease_pencil);
  GeometrySet geometry_set = GeometrySet::from_grease_pencil(grease_pencil,
                                                             GeometryOwnershipType::ReadOnly);
  /* Only add the edit hint component in edit mode for now so users can properly select deformed
   * drawings. */
  if (object->mode == OB_MODE_EDIT) {
    GeometryComponentEditData &edit_component =
        geometry_set.get_component_for_write<GeometryComponentEditData>();
    edit_component.grease_pencil_edit_hints_ = std::make_unique<GreasePencilEditHints>(
        *static_cast<const GreasePencil *>(DEG_get_original_object(object)->data));
  }
  grease_pencil_evaluate_modifiers(depsgraph, scene, object, geometry_set);

  if (geometry_set.has_grease_pencil()) {
    /* Output geometry set may be different from the input,
     * set the frame again to ensure a correct value. */
    geometry_set.get_grease_pencil()->runtime->eval_frame = int(DEG_get_ctime(depsgraph));
  }
  else {
    GreasePencil *empty_grease_pencil = BKE_grease_pencil_new_nomain();
    empty_grease_pencil->runtime->eval_frame = int(DEG_get_ctime(depsgraph));
    geometry_set.replace_grease_pencil(empty_grease_pencil);
  }

  /* For now the evaluated data is not const. We could use #get_grease_pencil_for_write, but that
   * would result in a copy when it's shared. So for now, we use a const_cast here. */
  GreasePencil *grease_pencil_eval = const_cast<GreasePencil *>(geometry_set.get_grease_pencil());

  /* Assign evaluated object. */
  BKE_object_eval_assign_data(object, &grease_pencil_eval->id, false);
  object->runtime->geometry_set_eval = new GeometrySet(std::move(geometry_set));
}

  return unique_node_name(grease_pencil, DATA_("Group"), name);
}

blender::bke::greasepencil::Layer &GreasePencil::add_layer(const blender::StringRefNull name)
{
  using namespace blender;
  std::string unique_name = unique_layer_name(*this, name);
  const int numLayers = layers().size();
  CustomData_realloc(&layers_data, numLayers, numLayers + 1);
  bke::greasepencil::Layer *new_layer = MEM_new<bke::greasepencil::Layer>(__func__, unique_name);
  /* Hide masks by default. */
  new_layer->base.flag |= GP_LAYER_TREE_NODE_HIDE_MASKS;
  bke::greasepencil::Layer &layer = root_group().add_node(new_layer->as_node()).as_layer();

  /* Initialize the attributes with default values. */
  bke::MutableAttributeAccessor attributes = this->attributes_for_write();
  bke::fill_attribute_range_default(attributes,
                                    bke::AttrDomain::Layer,
                                    bke::attribute_filter_from_skip_ref({"name"}),
                                    IndexRange::from_single(numLayers));

  return layer;
}

blender::bke::greasepencil::Layer &GreasePencil::add_layer(
    blender::bke::greasepencil::LayerGroup &parent_group, const blender::StringRefNull name)
{
  using namespace blender;
  blender::bke::greasepencil::Layer &new_layer = this->add_layer(name);
  move_node_into(new_layer.as_node(), parent_group);
  return new_layer;
}

void GreasePencil::add_layers_for_eval(const int num_new_layers)
{
  using namespace blender;
  const int num_layers = this->layers().size();
  CustomData_realloc(&layers_data, num_layers, num_layers + num_new_layers);
  for ([[maybe_unused]] const int i : IndexRange(num_new_layers)) {
    bke::greasepencil::Layer *new_layer = MEM_new<bke::greasepencil::Layer>(__func__);
    /* Hide masks by default. */
    new_layer->base.flag |= GP_LAYER_TREE_NODE_HIDE_MASKS;
    this->root_group().add_node(new_layer->as_node());
  }

```

### The later fix (9d09362c0ccd42f1b54ecc5ac534d42a7e419893, 6 days later): Fix #128698: GPv3: Layer adjustments are applied to original geometry
```
9d09362c0ccd42f1b54ecc5ac534d42a7e419893
2024-10-07
Fix #128698: GPv3: Layer adjustments are applied to original geometry

Mistake in b4881f6b0afc74bceba3821ff6824899c9d99132.
The function `grease_pencil_do_layer_adjustments` needs
to be called *after* creating the geometry set for
evaluation.

Pull Request: https://projects.blender.org/blender/blender/pulls/128706


diff --git a/source/blender/blenkernel/intern/grease_pencil.cc b/source/blender/blenkernel/intern/grease_pencil.cc
index 881eee57f49..44afcfc9eb2 100644
--- a/source/blender/blenkernel/intern/grease_pencil.cc
+++ b/source/blender/blenkernel/intern/grease_pencil.cc
@@ -1954,13 +1954,10 @@ static void grease_pencil_do_layer_adjustments(GreasePencil &grease_pencil)
 {
   using namespace blender;
   using namespace bke::greasepencil;
 
   const bke::AttributeAccessor layer_attributes = grease_pencil.attributes();
-  if (!layer_attributes.contains("tint_color") && !layer_attributes.contains("radius_offset")) {
-    return;
-  }
 
   struct LayerDrawingInfo {
     Drawing *drawing;
     const int layer_index;
   };
@@ -2022,24 +2019,28 @@ static void grease_pencil_do_layer_adjustments(GreasePencil &grease_pencil)
   }
 }
 
 void BKE_grease_pencil_data_update(Depsgraph *depsgraph, Scene *scene, Object *object)
 {
+  using namespace blender;
   using namespace blender::bke;
   /* Free any evaluated data and restore original data. */
   BKE_object_free_derived_caches(object);
 
   /* Evaluate modifiers. */
   GreasePencil *grease_pencil = static_cast<GreasePencil *>(object->data);
   /* Store the frame that this grease pencil is evaluated on. */
   grease_pencil->runtime->eval_frame = int(DEG_get_ctime(depsgraph));
+  GeometrySet geometry_set = GeometrySet::from_grease_pencil(grease_pencil,
+                                                             GeometryOwnershipType::ReadOnly);
   /* The layer adjustments for tinting and radii offsets are applied before modifier evaluation.
    * This ensures that the evaluated geometry contains the modifications. In the future, it would
    * be better to move these into modifiers. For now, these are hardcoded. */
-  grease_pencil_do_layer_adjustments(*grease_pencil);
-  GeometrySet geometry_set = GeometrySet::from_grease_pencil(grease_pencil,
-                                                             GeometryOwnershipType::ReadOnly);
+  const bke::AttributeAccessor layer_attributes = grease_pencil->attributes();
+  if (layer_attributes.contains("tint_color") || layer_attributes.contains("radius_offset")) {
+    grease_pencil_do_layer_adjustments(*geometry_set.get_grease_pencil_for_write());
+  }
   /* Only add the edit hint component in edit mode for now so users can properly select deformed
    * drawings. */
   if (object->mode == OB_MODE_EDIT) {
     GeometryComponentEditData &edit_component =
         geometry_set.get_component_for_write<GeometryComponentEditData>();

```


## base: d4029de:kernel_types.h

commit d4029de0d640633365b884f0330f02e864aed41e (2012-08-07): Fix for endiantest, xcode condition interferred with other os
file: intern/cycles/kernel/kernel_types.h

### The change
```
diff --git a/intern/cycles/kernel/kernel_types.h b/intern/cycles/kernel/kernel_types.h
index 30d45ad1118..7eab2176fa6 100644
--- a/intern/cycles/kernel/kernel_types.h
+++ b/intern/cycles/kernel/kernel_types.h
@@ -34,66 +34,66 @@ CCL_NAMESPACE_BEGIN
 #define FILTER_TABLE_SIZE	256
 #define RAMP_TABLE_SIZE		256
 #define PARTICLE_SIZE 		1
 #define TIME_INVALID		FLT_MAX
 
 /* device capabilities */
 #ifdef __KERNEL_CPU__
 #define __KERNEL_SHADING__
 #define __KERNEL_ADV_SHADING__
 #ifdef WITH_OSL
 #define __OSL__
 #endif
 #define __NON_PROGRESSIVE__
 #endif
 
 #ifdef __KERNEL_CUDA__
 #define __KERNEL_SHADING__
 #if __CUDA_ARCH__ >= 200
 #define __KERNEL_ADV_SHADING__
 #endif
 #endif
 
 #ifdef __KERNEL_OPENCL__
 
 #ifdef __KERNEL_OPENCL_NVIDIA__
 #define __KERNEL_SHADING__
 #define __MULTI_CLOSURE__
 #endif
 
 #ifdef __KERNEL_OPENCL_APPLE__
-//#define __SVM__
-//#define __EMISSION__
-//#define __IMAGE_TEXTURES__
-//#define __HOLDOUT__
-//#define __PROCEDURAL_TEXTURES__
-//#define __EXTRA_NODES__
+#define __SVM__
+#define __EMISSION__
+#define __IMAGE_TEXTURES__
+#define __HOLDOUT__
+#define __PROCEDURAL_TEXTURES__
+#define __EXTRA_NODES__
 #endif
 
 #ifdef __KERNEL_OPENCL_AMD__
 #define __SVM__
 #define __EMISSION__
 #define __IMAGE_TEXTURES__
 #define __HOLDOUT__
 #define __PROCEDURAL_TEXTURES__
 #define __EXTRA_NODES__
 #endif
 
 #endif
 
 /* kernel features */
 #define __SOBOL__
 #define __INSTANCING__
 #define __DPDU__
 #define __UV__
 #define __BACKGROUND__
 #define __CAUSTICS_TRICKS__
 #define __VISIBILITY_FLAG__
 #define __RAY_DIFFERENTIALS__
 #define __CAMERA_CLIPPING__
 #define __INTERSECTION_REFINE__
 #define __CLAMP_SAMPLE__
 
 #ifdef __KERNEL_SHADING__
 #define __SVM__
 #define __EMISSION__
 #define __PROCEDURAL_TEXTURES__

```

### The later fix (9ee3a8655fe35af2fdca6c54953da93ed42111a3, 0 days later): Fix for fix, now nested
```
9ee3a8655fe35af2fdca6c54953da93ed42111a3
2012-08-07
Fix for fix, now nested



diff --git a/intern/cycles/kernel/kernel_types.h b/intern/cycles/kernel/kernel_types.h
index 7eab2176fa6..30d45ad1118 100644
--- a/intern/cycles/kernel/kernel_types.h
+++ b/intern/cycles/kernel/kernel_types.h
@@ -59,16 +59,16 @@ CCL_NAMESPACE_BEGIN
 #define __KERNEL_SHADING__
 #define __MULTI_CLOSURE__
 #endif
 
 #ifdef __KERNEL_OPENCL_APPLE__
-#define __SVM__
-#define __EMISSION__
-#define __IMAGE_TEXTURES__
-#define __HOLDOUT__
-#define __PROCEDURAL_TEXTURES__
-#define __EXTRA_NODES__
+//#define __SVM__
+//#define __EMISSION__
+//#define __IMAGE_TEXTURES__
+//#define __HOLDOUT__
+//#define __PROCEDURAL_TEXTURES__
+//#define __EXTRA_NODES__
 #endif
 
 #ifdef __KERNEL_OPENCL_AMD__
 #define __SVM__
 #define __EMISSION__

```


## base: 65803f2:node_group_operator.cc

commit 65803f262fc788de4c59c0d1b27ada1e3ad7bea4 (2024-04-29): Node Tools: Basic support for data-block inputs
file: source/blender/editors/geometry/node_group_operator.cc

### The change
```
diff --git a/source/blender/editors/geometry/node_group_operator.cc b/source/blender/editors/geometry/node_group_operator.cc
index e575fbf2759..be1e48d749a 100644
--- a/source/blender/editors/geometry/node_group_operator.cc
+++ b/source/blender/editors/geometry/node_group_operator.cc
@@ -267,101 +267,167 @@ static void store_result_geometry(
       }
 
       if (object.mode == OB_MODE_SCULPT) {
         sculpt_paint::undo::geometry_end(&object);
       }
       break;
     }
   }
 }
 
 /**
  * Gather IDs used by the node group, and the node group itself if there are any. We need to use
  * *all* IDs because the only mechanism we have to replace the socket ID pointers with their
  * evaluated counterparts is evaluating the node group data-block itself.
  */
 static void gather_node_group_ids(const bNodeTree &node_tree, Set<ID *> &ids)
 {
   const int orig_size = ids.size();
 
   bool needs_own_transform_relation = false;
   bool needs_scene_camera_relation = false;
   nodes::find_node_tree_dependencies(
       node_tree, ids, needs_own_transform_relation, needs_scene_camera_relation);
   if (ids.size() != orig_size) {
     /* Only evaluate the node group if it references data-blocks. In that case it needs to be
      * evaluated so that ID pointers are switched to point to evaluated data-blocks. */
     ids.add(const_cast<ID *>(&node_tree.id));
   }
 }
 
+static const bNodeTreeInterfaceSocket *find_group_input_by_identifier(const bNodeTree &node_group,
+                                                                      const StringRef identifier)
+{
+  for (const bNodeTreeInterfaceSocket *input : node_group.interface_inputs()) {
+    if (input->identifier == identifier) {
+      return input;
+    }
+  }
+  return nullptr;
+}
+
+static std::optional<ID_Type> socket_type_to_id_type(const eNodeSocketDatatype socket_type)
+{
+  switch (socket_type) {
+    case SOCK_CUSTOM:
+    case SOCK_FLOAT:
+    case SOCK_VECTOR:
+    case SOCK_RGBA:
+    case SOCK_SHADER:
+    case SOCK_BOOLEAN:
+    case SOCK_INT:
+    case SOCK_STRING:
+    case SOCK_GEOMETRY:
+    case SOCK_ROTATION:
+    case SOCK_MENU:
+    case SOCK_MATRIX:
+      return std::nullopt;
+    case SOCK_OBJECT:
+      return ID_OB;
+    case SOCK_IMAGE:
+      return ID_IM;
+    case SOCK_COLLECTION:
+      return ID_GR;
+    case SOCK_TEXTURE:
+      return ID_TE;
+    case SOCK_MATERIAL:
+      return ID_MA;
+  }
+  return std::nullopt;
+}
+
 /**
- * Gather IDs referenced from node group input properties (the redo panel). Skip IDs that are
- * already fully evaluated in the active depsgraph. In the end, the group input properties will be
- * copied to contain evaluated data-blocks from the active and/or an extra depsgraph.
+ * Gather IDs referenced from node group input properties (the redo panel). In the end, the group
+ * input properties will be copied to contain evaluated data-blocks from the active and/or an extra
+ * depsgraph.
  */
-static void gather_input_ids(const Depsgraph &depsgraph_active,
-                             const IDProperty &properties,
-                             Set<ID *> &ids)
+static Map<StringRef, ID *> gather_input_ids(const Main &bmain,
+                                             const bNodeTree &node_group,
+                                             const IDProperty &properties)
 {
+  Map<StringRef, ID *> ids;
   IDP_foreach_property(
-      &const_cast<IDProperty &>(properties), IDP_TYPE_FILTER_ID, [&](IDProperty *property) {
-        if (ID *id = IDP_Id(property)) {
-          if (!DEG_id_is_fully_evaluated(&depsgraph_active, id)) {
-            ids.add(id);
-          }
+      &const_cast<IDProperty &>(properties), IDP_TYPE_FILTER_STRING, [&](IDProperty *prop) {
+        const bNodeTreeInterfaceSocket *input = find_group_input_by_identifier(node_group,
+                                                                               prop->name);
+        if (!input) {
+          return;
+        }
+        const std::optional<ID_Type> id_type = socket_type_to_id_type(
+            eNodeSocketDatatype(input->socket_typeinfo()->type));
+        if (!id_type) {
+          return;
+        }
+        const char *id_name = IDP_String(prop);
+        ID *id = BKE_libblock_find_name(&const_cast<Main &>(bmain), *id_type, id_name);
+        if (!id) {
+          return;
         }
+        ids.add(prop->name, id);
       });
+  return ids;
 }
 
 static Depsgraph *build_extra_depsgraph(const Depsgraph &depsgraph_active, const Set<ID *> &ids)
 {
   Depsgraph *depsgraph = DEG_graph_new(DEG_get_bmain(&depsgraph_active),
                                        DEG_get_input_scene(&depsgraph_active),
                                        DEG_get_input_view_layer(&depsgraph_active),
                                        DEG_get_mode(&depsgraph_active));
   DEG_graph_build_from_ids(depsgraph, Vector<ID *>(ids.begin(), ids.end()));
   DEG_evaluate_on_refresh(depsgraph);
   return depsgraph;
 }
 
-static IDProperty *replace_inputs_evaluated_data_blocks(
-    const IDProperty &op_properties, const nodes::GeoNodesOperatorDepsgraphs &depsgraphs)
+static IDProperty *replace_strings_with_id_pointers(const IDProperty &op_properties,
+                                                    const Map<StringRef, ID *> &input_ids)
 {
-  /* We just create a temporary copy, so don't adjust data-block user count. */
-  IDProperty *properties = IDP_CopyProperty_ex(&op_properties, LIB_ID_CREATE_NO_USER_REFCOUNT);
-  IDP_foreach_property(properties, IDP_TYPE_FILTER_ID, [&](IDProperty *property) {
+  IDProperty *properties = bke::idprop::create_group("Exec Properties").release();
+  IDP_foreach_property(&const_cast<IDProperty &>(op_properties), 0, [&](IDProperty *prop) {
+    if (ID *id = input_ids.lookup_default(prop->name, nullptr)) {
+      IDP_AddToGroup(properties, bke::idprop::create(prop->name, id).release());
+    }
+    else {
+      IDP_AddToGroup(properties, IDP_CopyProperty(prop));
+    }
+  });
+  return properties;
+}
+
+static void replace_inputs_evaluated_data_blocks(
+    IDProperty &properties, const nodes::GeoNodesOperatorDepsgraphs &depsgraphs)
+{
+  IDP_foreach_property(&properties, IDP_TYPE_FILTER_ID, [&](IDProperty *property) {
     if (ID *id = IDP_Id(property)) {
       property->data.pointer = const_cast<ID *>(depsgraphs.get_evaluated_id(*id));
     }
   });
-  return properties;
 }
 
 static bool object_has_editable_data(const Main &bmain, const Object &object)
 {
   if (!ELEM(object.type, OB_CURVES, OB_POINTCLOUD, OB_MESH)) {
     return false;
   }
   if (!BKE_id_is_editable(&bmain, static_cast<const ID *>(object.data))) {
     return false;
   }
   return true;
 }
 
 static Vector<Object *> gather_supported_objects(const bContext &C,
                                                  const Main &bmain,
                                                  const eObjectMode mode)
 {
   Vector<Object *> objects;
   Set<const ID *> unique_object_data;
 
   auto handle_object = [&](Object *object) {
     if (object->mode != mode) {
       return;
     }
     if (!unique_object_data.add(static_cast<const ID *>(object->data))) {
       return;
     }
     if (!object_has_editable_data(bmain, *object)) {
       return;
     }
@@ -385,101 +451,99 @@ static Vector<Object *> gather_supported_objects(const bContext &C,
       }
       FOREACH_OBJECT_IN_MODE_END;
     }
   }
   return objects;
 }
 
 static int run_node_group_exec(bContext *C, wmOperator *op)
 {
   Main *bmain = CTX_data_main(C);
   Scene *scene = CTX_data_scene(C);
   Object *active_object = CTX_data_active_object(C);
   /* Note: `region` and `rv3d` may be null when called from a script. */
   const ARegion *region = CTX_wm_region(C);
   const RegionView3D *rv3d = CTX_wm_region_view3d(C);
   if (!active_object) {
     return OPERATOR_CANCELLED;
   }
   const eObjectMode mode = eObjectMode(active_object->mode);
 
   const bNodeTree *node_tree_orig = get_node_group(*C, *op->ptr, op->reports);
   if (!node_tree_orig) {
     return OPERATOR_CANCELLED;
   }
 
   const Vector<Object *> objects = gather_supported_objects(*C, *bmain, mode);
 
   Depsgraph *depsgraph_active = CTX_data_ensure_evaluated_depsgraph(C);
   Set<ID *> extra_ids;
   gather_node_group_ids(*node_tree_orig, extra_ids);
-  gather_input_ids(*depsgraph_active, *op->properties, extra_ids);
+  const Map<StringRef, ID *> input_ids = gather_input_ids(
+      *bmain, *node_tree_orig, *op->properties);
+  for (ID *id : input_ids.values()) {
+    /* Skip IDs that are already fully evaluated in the active depsgraph. */
+    if (!DEG_id_is_fully_evaluated(depsgraph_active, id)) {
+      return extra_ids.add(id);
+    }
+  }
+
   const nodes::GeoNodesOperatorDepsgraphs depsgraphs{
       depsgraph_active,
       extra_ids.is_empty() ? nullptr : build_extra_depsgraph(*depsgraph_active, extra_ids),
   };
 
-  IDProperty *properties = replace_inputs_evaluated_data_blocks(*op->properties, depsgraphs);
+  IDProperty *properties = replace_strings_with_id_pointers(*op->properties, input_ids);
   BLI_SCOPED_DEFER([&]() { IDP_FreeProperty_ex(properties, false); });
 
+  replace_inputs_evaluated_data_blocks(*properties, depsgraphs);
+
   const bNodeTree *node_tree = nullptr;
   if (depsgraphs.extra) {
     node_tree = reinterpret_cast<const bNodeTree *>(
         DEG_get_evaluated_id(depsgraphs.extra, const_cast<ID *>(&node_tree_orig->id)));
   }
   else {
     node_tree = node_tree_orig;
   }
 
   const nodes::GeometryNodesLazyFunctionGraphInfo *lf_graph_info =
       nodes::ensure_geometry_nodes_lazy_function_graph(*node_tree);
   if (lf_graph_info == nullptr) {
     BKE_report(op->reports, RPT_ERROR, "Cannot evaluate node group");
     return OPERATOR_CANCELLED;
   }
 
   if (!node_tree->group_output_node()) {
     BKE_report(op->reports, RPT_ERROR, "Node group must have a group output node");
     return OPERATOR_CANCELLED;
   }
-  for (const bNodeTreeInterfaceSocket *input : node_tree->interface_inputs()) {
-    if (STR_ELEM(input->socket_type,
-                 "NodeSocketObject",
-                 "NodeSocketImage",
-                 "NodeSocketCollection",
-                 "NodeSocketTexture",
-                 "NodeSocketMaterial"))
-    {
-      BKE_report(op->reports, RPT_ERROR, "Data-block inputs are unsupported");
-      return OPERATOR_CANCELLED;
-    }
-  }
   if (node_tree->interface_outputs().is_empty() ||
       !STREQ(node_tree->interface_outputs()[0]->socket_type, "NodeSocketGeometry"))
   {
     BKE_report(op->reports, RPT_ERROR, "Node group's first output must be a geometry");
     return OPERATOR_CANCELLED;
   }
 
   bke::OperatorComputeContext compute_context;
   Set<ComputeContextHash> socket_log_contexts;
   GeoOperatorLog &eval_log = get_static_eval_log();
   eval_log.log = std::make_unique<geo_log::GeoModifierLog>();
   eval_log.node_group_name = node_tree->id.name + 2;
   find_socket_log_contexts(*bmain, socket_log_contexts);
 
   for (Object *object : objects) {
     nodes::GeoNodesOperatorData operator_eval_data{};
     operator_eval_data.mode = mode;
     operator_eval_data.depsgraphs = &depsgraphs;
     operator_eval_data.self_object_orig = object;
     operator_eval_data.scene_orig = scene;
     RNA_int_get_array(op->ptr, "mouse_position", operator_eval_data.mouse_position);
     operator_eval_data.region_size = region ? int2(region->sizex, region->sizey) : int2(0);
     operator_eval_data.rv3d = rv3d;
 
     nodes::GeoNodesCallData call_data{};
     call_data.operator_data = &operator_eval_data;
     call_data.eval_log = eval_log.log.get();
     if (object == active_object) {
       /* Only log values from the active object. */
       call_data.socket_log_contexts = &socket_log_contexts;
@@ -492,61 +556,61 @@ static int run_node_group_exec(bContext *C, wmOperator *op)
 
     store_result_geometry(*op, *bmain, *scene, *object, std::move(new_geometry));
 
     DEG_id_tag_update(static_cast<ID *>(object->data), ID_RECALC_GEOMETRY);
     WM_event_add_notifier(C, NC_GEOM | ND_DATA, object->data);
   }
 
   geo_log::GeoTreeLog &tree_log = eval_log.log->get_tree_log(compute_context.hash());
   tree_log.ensure_node_warnings();
   for (const geo_log::NodeWarning &warning : tree_log.all_warnings) {
     if (warning.type == geo_log::NodeWarningType::Info) {
       BKE_report(op->reports, RPT_INFO, warning.message.c_str());
     }
     else {
       BKE_report(op->reports, RPT_WARNING, warning.message.c_str());
     }
   }
 
   return OPERATOR_FINISHED;
 }
 
 static int run_node_group_invoke(bContext *C, wmOperator *op, const wmEvent *event)
 {
   const bNodeTree *node_tree = get_node_group(*C, *op->ptr, op->reports);
   if (!node_tree) {
     return OPERATOR_CANCELLED;
   }
 
   RNA_int_set_array(op->ptr, "mouse_position", event->mval);
 
-  nodes::update_input_properties_from_node_tree(*node_tree, op->properties, *op->properties);
+  nodes::update_input_properties_from_node_tree(*node_tree, op->properties, *op->properties, true);
   nodes::update_output_properties_from_node_tree(*node_tree, op->properties, *op->properties);
 
   return run_node_group_exec(C, op);
 }
 
 static std::string run_node_group_get_description(bContext *C,
                                                   wmOperatorType * /*ot*/,
                                                   PointerRNA *ptr)
 {
   const asset_system::AssetRepresentation *asset =
       asset::operator_asset_reference_props_get_asset_from_all_library(*C, *ptr, nullptr);
   if (!asset) {
     return "";
   }
   if (!asset->get_metadata().description) {
     return "";
   }
   return asset->get_metadata().description;
 }
 
 static void add_attribute_search_or_value_buttons(uiLayout *layout,
                                                   PointerRNA *md_ptr,
                                                   const bNodeTreeInterfaceSocket &socket)
 {
   bNodeSocketType *typeinfo = nodeSocketTypeFind(socket.socket_type);
   const eNodeSocketDatatype socket_type = eNodeSocketDatatype(typeinfo->type);
 
   char socket_id_esc[MAX_NAME * 2];
   BLI_str_escape(socket_id_esc, socket.identifier, sizeof(socket_id_esc));
   const std::string rna_path = "[\"" + std::string(socket_id_esc) + "\"]";
@@ -578,61 +642,61 @@ static void add_attribute_search_or_value_buttons(uiLayout *layout,
 
   if (use_attribute) {
     /* TODO: Add attribute search. */
     uiItemR(prop_row, md_ptr, rna_path_attribute_name.c_str(), UI_ITEM_NONE, "", ICON_NONE);
   }
   else {
     const char *name = socket_type == SOCK_BOOLEAN ? (socket.name ? socket.name : "") : "";
     uiItemR(prop_row, md_ptr, rna_path.c_str(), UI_ITEM_NONE, name, ICON_NONE);
   }
 
   uiItemR(
       prop_row, md_ptr, rna_path_use_attribute.c_str(), UI_ITEM_R_ICON_ONLY, "", ICON_SPREADSHEET);
 }
 
 static void draw_property_for_socket(const bNodeTree &node_tree,
                                      uiLayout *layout,
                                      IDProperty *op_properties,
                                      PointerRNA *bmain_ptr,
                                      PointerRNA *op_ptr,
                                      const bNodeTreeInterfaceSocket &socket,
                                      const int socket_index)
 {
   bNodeSocketType *typeinfo = nodeSocketTypeFind(socket.socket_type);
   const eNodeSocketDatatype socket_type = eNodeSocketDatatype(typeinfo->type);
 
   /* The property should be created in #MOD_nodes_update_interface with the correct type. */
   IDProperty *property = IDP_GetPropertyFromGroup(op_properties, socket.identifier);
 
   /* IDProperties can be removed with python, so there could be a situation where
    * there isn't a property for a socket or it doesn't have the correct type. */
-  if (property == nullptr || !nodes::id_property_type_matches_socket(socket, *property)) {
+  if (property == nullptr || !nodes::id_property_type_matches_socket(socket, *property, true)) {
     return;
   }
 
   char socket_id_esc[MAX_NAME * 2];
   BLI_str_escape(socket_id_esc, socket.identifier, sizeof(socket_id_esc));
 
   char rna_path[sizeof(socket_id_esc) + 4];
   SNPRINTF(rna_path, "[\"%s\"]", socket_id_esc);
 
   uiLayout *row = uiLayoutRow(layout, true);
   uiLayoutSetPropDecorate(row, false);
 
   /* Use #uiItemPointerR to draw pointer properties because #uiItemR would not have enough
    * information about what type of ID to select for editing the values. This is because
    * pointer IDProperties contain no information about their type. */
   const char *name = socket.name ? socket.name : "";
   switch (socket_type) {
     case SOCK_OBJECT:
       uiItemPointerR(row, op_ptr, rna_path, bmain_ptr, "objects", name, ICON_OBJECT_DATA);
       break;
     case SOCK_COLLECTION:
       uiItemPointerR(
           row, op_ptr, rna_path, bmain_ptr, "collections", name, ICON_OUTLINER_COLLECTION);
       break;
     case SOCK_MATERIAL:
       uiItemPointerR(row, op_ptr, rna_path, bmain_ptr, "materials", name, ICON_MATERIAL);
       break;
     case SOCK_TEXTURE:
       uiItemPointerR(row, op_ptr, rna_path, bmain_ptr, "textures", name, ICON_TEXTURE);
       break;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

  return run_node_group_exec(C, op);
}

static std::string run_node_group_get_description(bContext *C,
                                                  wmOperatorType * /*ot*/,
                                                  PointerRNA *ptr)
{
  const asset_system::AssetRepresentation *asset =
      asset::operator_asset_reference_props_get_asset_from_all_library(*C, *ptr, nullptr);
  if (!asset) {
    return "";
  }

```

### The later fix (b785484917379039619c03614f6c1010e37e04e1, 172 days later): Fix: Extra return in node tools data-block handling
```
b785484917379039619c03614f6c1010e37e04e1
2024-10-18
Fix: Extra return in node tools data-block handling

Pull Request: https://projects.blender.org/blender/blender/pulls/128457


diff --git a/source/blender/editors/geometry/node_group_operator.cc b/source/blender/editors/geometry/node_group_operator.cc
index 8723f68beb8..0d24dd4ae91 100644
--- a/source/blender/editors/geometry/node_group_operator.cc
+++ b/source/blender/editors/geometry/node_group_operator.cc
@@ -486,11 +486,11 @@ static int run_node_group_exec(bContext *C, wmOperator *op)
   const Map<StringRef, ID *> input_ids = gather_input_ids(
       *bmain, *node_tree_orig, *op->properties);
   for (ID *id : input_ids.values()) {
     /* Skip IDs that are already fully evaluated in the active depsgraph. */
     if (!DEG_id_is_fully_evaluated(depsgraph_active, id)) {
-      return extra_ids.add(id);
+      extra_ids.add(id);
     }
   }
 
   const nodes::GeoNodesOperatorDepsgraphs depsgraphs{
       depsgraph_active,

```


## base: 35cd639:object_relations.cc

commit 35cd6397d5bc8c45b8ef84f43cd8a3e46735146f (2023-11-16): Fix 'Make LibOverride' from 3DView failing in some trivial cases.
file: source/blender/editors/object/object_relations.cc

### The change
```
diff --git a/source/blender/editors/object/object_relations.cc b/source/blender/editors/object/object_relations.cc
index a658788d8a0..576305feb99 100644
--- a/source/blender/editors/object/object_relations.cc
+++ b/source/blender/editors/object/object_relations.cc
@@ -10,60 +10,61 @@
 #include <cstdlib>
 #include <cstring>
 
 #include "MEM_guardedalloc.h"
 
 #include "DNA_anim_types.h"
 #include "DNA_armature_types.h"
 #include "DNA_camera_types.h"
 #include "DNA_collection_types.h"
 #include "DNA_constraint_types.h"
 #include "DNA_gpencil_legacy_types.h"
 #include "DNA_key_types.h"
 #include "DNA_lattice_types.h"
 #include "DNA_light_types.h"
 #include "DNA_material_types.h"
 #include "DNA_mesh_types.h"
 #include "DNA_meta_types.h"
 #include "DNA_object_types.h"
 #include "DNA_particle_types.h"
 #include "DNA_scene_types.h"
 #include "DNA_vfont_types.h"
 #include "DNA_world_types.h"
 
 #include "BLI_kdtree.h"
 #include "BLI_linklist.h"
 #include "BLI_listbase.h"
 #include "BLI_math_matrix.h"
 #include "BLI_math_vector.h"
 #include "BLI_string.h"
 #include "BLI_utildefines.h"
+#include "BLI_vector_set.hh"
 
 #include "BLT_translation.h"
 
 #include "BKE_DerivedMesh.hh"
 #include "BKE_action.h"
 #include "BKE_anim_data.h"
 #include "BKE_armature.hh"
 #include "BKE_camera.h"
 #include "BKE_collection.h"
 #include "BKE_constraint.h"
 #include "BKE_context.hh"
 #include "BKE_curve.hh"
 #include "BKE_curves.h"
 #include "BKE_displist.h"
 #include "BKE_editmesh.hh"
 #include "BKE_fcurve.h"
 #include "BKE_gpencil_legacy.h"
 #include "BKE_idprop.h"
 #include "BKE_idtype.h"
 #include "BKE_lattice.hh"
 #include "BKE_layer.h"
 #include "BKE_lib_id.h"
 #include "BKE_lib_override.hh"
 #include "BKE_lib_query.h"
 #include "BKE_lib_remap.h"
 #include "BKE_light.h"
 #include "BKE_lightprobe.h"
 #include "BKE_main.h"
 #include "BKE_material.h"
 #include "BKE_mball.h"
@@ -2541,87 +2542,122 @@ static int make_override_library_exec(bContext *C, wmOperator *op)
 }
 
 /* Set the object to override. */
 static int make_override_library_invoke(bContext *C, wmOperator *op, const wmEvent * /*event*/)
 {
   Main *bmain = CTX_data_main(C);
   Scene *scene = CTX_data_scene(C);
   ViewLayer *view_layer = CTX_data_view_layer(C);
   Object *obact = ED_object_active_context(C);
 
   /* Sanity checks. */
   if (!scene || ID_IS_LINKED(scene) || !obact) {
     return OPERATOR_CANCELLED;
   }
 
   if ((!ID_IS_LINKED(obact) && obact->instance_collection != nullptr &&
        ID_IS_OVERRIDABLE_LIBRARY(obact->instance_collection)) ||
       make_override_library_object_overridable_check(bmain, obact))
   {
     return make_override_library_exec(C, op);
   }
 
   if (!ID_IS_LINKED(obact)) {
     if (ID_IS_OVERRIDE_LIBRARY_REAL(obact)) {
       return make_override_library_exec(C, op);
     }
     BKE_report(op->reports, RPT_ERROR, "Cannot make library override from a local object");
     return OPERATOR_CANCELLED;
   }
 
-  int potential_root_collections_num = 0;
-  uint collection_session_uuid = MAIN_ID_SESSION_UUID_UNSET;
+  blender::VectorSet<Collection *> potential_root_collections;
   LISTBASE_FOREACH (Collection *, collection, &bmain->collections) {
-    /* Only check for directly linked collections. */
-    if (!ID_IS_LINKED(&collection->id) || (collection->id.tag & LIB_TAG_INDIRECT) != 0 ||
+    /* Only check for linked collections from the same library, in the current viewlayer. */
+    if (!ID_IS_LINKED(&collection->id) || collection->id.lib != obact->id.lib ||
         !BKE_view_layer_has_collection(view_layer, collection))
     {
       continue;
     }
-    if (BKE_collection_has_object_recursive(collection, obact)) {
-      if (potential_root_collections_num == 0) {
-        collection_session_uuid = collection->id.session_uuid;
+    if (!BKE_collection_has_object_recursive(collection, obact)) {
+      continue;
+    }
+    if (potential_root_collections.is_empty()) {
+      potential_root_collections.add_new(collection);
+    }
+    else {
+      bool has_parents_in_potential_roots = false;
+      bool is_potential_root = false;
+      for (auto collection_root_iter : potential_root_collections) {
+        if (BKE_collection_has_collection(collection_root_iter, collection)) {
+          BLI_assert_msg(!BKE_collection_has_collection(collection, collection_root_iter),
+                         "Invalid loop in collection hierarchy");
+          /* Current potential root is already 'better' (higher up in the collection hierarchy)
+           * than current collection, nothing else to do. */
+          has_parents_in_potential_roots = true;
+        }
+        else if (BKE_collection_has_collection(collection, collection_root_iter)) {
+          BLI_assert_msg(!BKE_collection_has_collection(collection_root_iter, collection),
+                         "Invalid loop in collection hierarchy");
+          /* Current potential root is in the current collection's hierarchy, so the later is a
+           * better candidate as root collection. */
+          is_potential_root = true;
+          potential_root_collections.remove(collection_root_iter);
+        }
+        else {
+          /* Current potential root is not found in current collection's hierarchy, so the later is
+           * a potential candidate as root collection. */
+          is_potential_root = true;
+        }
+      }
+      /* Only add the current collection as potential root if it is not a descendant of any already
+       * known potential root collections. */
+      if (is_potential_root && !has_parents_in_potential_roots) {
+        potential_root_collections.add_new(collection);
       }
-      potential_root_collections_num++;
     }
   }
 
-  if (potential_root_collections_num <= 1) {
-    RNA_property_int_set(op->ptr, op->type->prop, *((int *)&collection_session_uuid));
+  if (potential_root_collections.is_empty()) {
+    RNA_property_int_set(op->ptr, op->type->prop, MAIN_ID_SESSION_UUID_UNSET);
+    return make_override_library_exec(C, op);
+  }
+  if (potential_root_collections.size() == 1) {
+    Collection *collection_root = potential_root_collections.pop();
+    RNA_property_int_set(op->ptr, op->type->prop, *((int *)&collection_root->id.session_uuid));
     return make_override_library_exec(C, op);
   }
 
   BKE_reportf(op->reports,
               RPT_ERROR,
-              "Too many potential root collections (%d) for the override hierarchy, "
+              "Too many potential root collections (%ld) for the override hierarchy, "
               "please use the Outliner instead",
-              potential_root_collections_num);
+              potential_root_collections.size());
   return OPERATOR_CANCELLED;
 }
 
 static bool make_override_library_poll(bContext *C)
 {
   Object *obact = CTX_data_active_object(C);
 
   /* Object must be directly linked to be overridable. */
   return (
       ED_operator_objectmode(C) && obact != nullptr &&
       (ID_IS_LINKED(obact) || ID_IS_OVERRIDE_LIBRARY(obact) ||
        (obact->instance_collection != nullptr &&
         ID_IS_OVERRIDABLE_LIBRARY(obact->instance_collection) && !ID_IS_OVERRIDE_LIBRARY(obact))));
 }
 
 void OBJECT_OT_make_override_library(wmOperatorType *ot)
 {
   /* identifiers */
   ot->name = "Make Library Override";
   ot->description =
       "Create a local override of the selected linked objects, and their hierarchy of "
       "dependencies";
   ot->idname = "OBJECT_OT_make_override_library";
 
   /* api callbacks */
   ot->invoke = make_override_library_invoke;
   ot->exec = make_override_library_exec;
   ot->poll = make_override_library_poll;
 
   /* flags */


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

      return make_override_library_exec(C, op);
    }
    BKE_report(op->reports, RPT_ERROR, "Cannot make library override from a local object");
    return OPERATOR_CANCELLED;
  }

  blender::VectorSet<Collection *> potential_root_collections;
  LISTBASE_FOREACH (Collection *, collection, &bmain->collections) {
    /* Only check for linked collections from the same library, in the current viewlayer. */
    if (!ID_IS_LINKED(&collection->id) || collection->id.lib != obact->id.lib ||
        !BKE_view_layer_has_collection(view_layer, collection))
    {
      continue;
    }
    if (!BKE_collection_has_object_recursive(collection, obact)) {
      continue;
    }
    if (potential_root_collections.is_empty()) {
      potential_root_collections.add_new(collection);
    }
    else {
      bool has_parents_in_potential_roots = false;
      bool is_potential_root = false;
      for (auto collection_root_iter : potential_root_collections) {
        if (BKE_collection_has_collection(collection_root_iter, collection)) {
          BLI_assert_msg(!BKE_collection_has_collection(collection, collection_root_iter),
                         "Invalid loop in collection hierarchy");
          /* Current potential root is already 'better' (higher up in the collection hierarchy)
           * than current collection, nothing else to do. */
          has_parents_in_potential_roots = true;
        }
        else if (BKE_collection_has_collection(collection, collection_root_iter)) {
          BLI_assert_msg(!BKE_collection_has_collection(collection_root_iter, collection),
                         "Invalid loop in collection hierarchy");
          /* Current potential root is in the current collection's hierarchy, so the later is a
           * better candidate as root collection. */
          is_potential_root = true;
          potential_root_collections.remove(collection_root_iter);
        }
        else {
          /* Current potential root is not found in current collection's hierarchy, so the later is
           * a potential candidate as root collection. */
          is_potential_root = true;
        }
      }

        else if (BKE_collection_has_collection(collection, collection_root_iter)) {
          BLI_assert_msg(!BKE_collection_has_collection(collection_root_iter, collection),
                         "Invalid loop in collection hierarchy");
          /* Current potential root is in the current collection's hierarchy, so the later is a
           * better candidate as root collection. */
          is_potential_root = true;
          potential_root_collections.remove(collection_root_iter);
        }

    return make_override_library_exec(C, op);
  }
  if (potential_root_collections.size() == 1) {
    Collection *collection_root = potential_root_collections.pop();
    RNA_property_int_set(op->ptr, op->type->prop, *((int *)&collection_root->id.session_uuid));
    return make_override_library_exec(C, op);
  }

  BKE_reportf(op->reports,
              RPT_ERROR,
              "Too many potential root collections (%ld) for the override hierarchy, "
              "please use the Outliner instead",
              potential_root_collections.size());
  return OPERATOR_CANCELLED;
}

static bool make_override_library_poll(bContext *C)
{
  Object *obact = CTX_data_active_object(C);

  /* Object must be directly linked to be overridable. */
  return (
      ED_operator_objectmode(C) && obact != nullptr &&
      (ID_IS_LINKED(obact) || ID_IS_OVERRIDE_LIBRARY(obact) ||
       (obact->instance_collection != nullptr &&
        ID_IS_OVERRIDABLE_LIBRARY(obact->instance_collection) && !ID_IS_OVERRIDE_LIBRARY(obact))));
}

void OBJECT_OT_make_override_library(wmOperatorType *ot)
{
  /* identifiers */
  ot->name = "Make Library Override";
  ot->description =
      "Create a local override of the selected linked objects, and their hierarchy of "
      "dependencies";
  ot->idname = "OBJECT_OT_make_override_library";

  /* api callbacks */
  ot->invoke = make_override_library_invoke;
  ot->exec = make_override_library_exec;
  ot->poll = make_override_library_poll;

  /* flags */
  ot->flag = OPTYPE_REGISTER | OPTYPE_UNDO;

  /* properties */
  PropertyRNA *prop;
  prop = RNA_def_int(ot->srna,
                     "collection",
                     MAIN_ID_SESSION_UUID_UNSET,
                     INT_MIN,
                     INT_MAX,
                     "Override Collection",
                     "Session UUID of the directly linked collection containing the selected "
                     "object, to make an override from",
                     INT_MIN,
                     INT_MAX);
  RNA_def_property_flag(prop, PROP_HIDDEN | PROP_SKIP_SAVE);
  ot->prop = prop;
}

/** \} */

/* ------------------------------------------------------------------- */
/** \name Reset Library Override Operator
 * \{ */

static bool reset_clear_override_library_poll(bContext *C)
{
  Object *obact = CTX_data_active_object(C);

  /* Object must be local and an override. */
  return (ED_operator_objectmode(C) && obact != nullptr && !ID_IS_LINKED(obact) &&
          ID_IS_OVERRIDE_LIBRARY(obact));
}

static int reset_override_library_exec(bContext *C, wmOperator * /*op*/)
{
  Main *bmain = CTX_data_main(C);

  /* Make already existing selected liboverrides editable. */
  FOREACH_SELECTED_OBJECT_BEGIN (CTX_data_view_layer(C), CTX_wm_view3d(C), ob_iter) {
    if (ID_IS_OVERRIDE_LIBRARY_REAL(ob_iter) && !ID_IS_LINKED(ob_iter)) {
      BKE_lib_override_library_id_reset(bmain, &ob_iter->id, false);
    }

    return make_override_library_exec(C, op);
  }

  BKE_reportf(op->reports,
              RPT_ERROR,
              "Too many potential root collections (%ld) for the override hierarchy, "
              "please use the Outliner instead",
              potential_root_collections.size());
  return OPERATOR_CANCELLED;
}

static bool make_override_library_poll(bContext *C)
{
  Object *obact = CTX_data_active_object(C);

  /* Object must be directly linked to be overridable. */
  return (
      ED_operator_objectmode(C) && obact != nullptr &&
      (ID_IS_LINKED(obact) || ID_IS_OVERRIDE_LIBRARY(obact) ||
       (obact->instance_collection != nullptr &&
        ID_IS_OVERRIDABLE_LIBRARY(obact->instance_collection) && !ID_IS_OVERRIDE_LIBRARY(obact))));
}

void OBJECT_OT_make_override_library(wmOperatorType *ot)
{
  /* identifiers */
  ot->name = "Make Library Override";
  ot->description =
      "Create a local override of the selected linked objects, and their hierarchy of "
      "dependencies";
  ot->idname = "OBJECT_OT_make_override_library";

  /* api callbacks */
  ot->invoke = make_override_library_invoke;
  ot->exec = make_override_library_exec;
  ot->poll = make_override_library_poll;

  /* flags */
  ot->flag = OPTYPE_REGISTER | OPTYPE_UNDO;

  /* properties */
  PropertyRNA *prop;
  prop = RNA_def_int(ot->srna,
                     "collection",
                     MAIN_ID_SESSION_UUID_UNSET,
                     INT_MIN,
                     INT_MAX,
                     "Override Collection",
                     "Session UUID of the directly linked collection containing the selected "
                     "object, to make an override from",
                     INT_MIN,
                     INT_MAX);
  RNA_def_property_flag(prop, PROP_HIDDEN | PROP_SKIP_SAVE);
  ot->prop = prop;
}

/** \} */

/* ------------------------------------------------------------------- */
/** \name Reset Library Override Operator
 * \{ */

static bool reset_clear_override_library_poll(bContext *C)
{
  Object *obact = CTX_data_active_object(C);

  /* Object must be local and an override. */
  return (ED_operator_objectmode(C) && obact != nullptr && !ID_IS_LINKED(obact) &&
          ID_IS_OVERRIDE_LIBRARY(obact));
}

static int reset_override_library_exec(bContext *C, wmOperator * /*op*/)
{
  Main *bmain = CTX_data_main(C);

  /* Make already existing selected liboverrides editable. */
  FOREACH_SELECTED_OBJECT_BEGIN (CTX_data_view_layer(C), CTX_wm_view3d(C), ob_iter) {
    if (ID_IS_OVERRIDE_LIBRARY_REAL(ob_iter) && !ID_IS_LINKED(ob_iter)) {
      BKE_lib_override_library_id_reset(bmain, &ob_iter->id, false);
    }

```

### The later fix (98ed3d3538a7abe6f869036d38266aa2de2fca96, 4 days later): Fix print format warning with `int64_t` value.
```
98ed3d3538a7abe6f869036d38266aa2de2fca96
2023-11-20
Fix print format warning with `int64_t` value.

There is no portable I18N-compatoible way to printf-format an `int64_t`
value, so convert it back into an `int`.


diff --git a/source/blender/editors/object/object_relations.cc b/source/blender/editors/object/object_relations.cc
index 6855885fc61..33223c2acf7 100644
--- a/source/blender/editors/object/object_relations.cc
+++ b/source/blender/editors/object/object_relations.cc
@@ -2627,13 +2627,13 @@ static int make_override_library_invoke(bContext *C, wmOperator *op, const wmEve
     return make_override_library_exec(C, op);
   }
 
   BKE_reportf(op->reports,
               RPT_ERROR,
-              "Too many potential root collections (%ld) for the override hierarchy, "
+              "Too many potential root collections (%d) for the override hierarchy, "
               "please use the Outliner instead",
-              potential_root_collections.size());
+              int(potential_root_collections.size()));
   return OPERATOR_CANCELLED;
 }
 
 static bool make_override_library_poll(bContext *C)
 {

```


## base: 37f9ec7:gpencil_antialiasing.cc

commit 37f9ec7235f507ecf157db9bf1bc31038b38189b (2024-12-10): Refactor: Grease Pencil: Remove legacy texture pool API usage
file: source/blender/draw/engines/gpencil/gpencil_antialiasing.cc

### The change
```
diff --git a/source/blender/draw/engines/gpencil/gpencil_antialiasing.cc b/source/blender/draw/engines/gpencil/gpencil_antialiasing.cc
index 132e5337c24..d4e8ff13e17 100644
--- a/source/blender/draw/engines/gpencil/gpencil_antialiasing.cc
+++ b/source/blender/draw/engines/gpencil/gpencil_antialiasing.cc
@@ -1,134 +1,118 @@
 /* SPDX-FileCopyrightText: 2019 Blender Authors
  *
  * SPDX-License-Identifier: GPL-2.0-or-later */
 
 /** \file
  * \ingroup draw
  */
 
 #include "DRW_render.hh"
 
 #include "gpencil_engine.h"
 
 #include "BLI_smaa_textures.h"
 
-void GPENCIL_antialiasing_init(GPENCIL_Data *vedata)
+void GPENCIL_antialiasing_init(GPENCIL_Instance *inst, GPENCIL_PrivateData *pd)
 {
-  GPENCIL_Instance *inst = vedata->instance;
-  GPENCIL_PrivateData *pd = vedata->stl->pd;
-  GPENCIL_FramebufferList *fbl = vedata->fbl;
-
-  const float *size = DRW_viewport_size_get();
-  const float *sizeinv = DRW_viewport_invert_size_get();
-  const float4 metrics = {sizeinv[0], sizeinv[1], size[0], size[1]};
+  const float *size_f = DRW_viewport_size_get();
+  const int2 size(size_f[0], size_f[1]);
+  const float4 metrics = {1.0f / size[0], 1.0f / size[1], float(size[0]), float(size[1])};
 
   if (pd->simplify_antialias) {
     /* No AA fallback. */
     blender::draw::PassSimple &pass = inst->smaa_resolve_ps;
     pass.init();
     pass.state_set(DRW_STATE_WRITE_COLOR | DRW_STATE_BLEND_CUSTOM);
     pass.shader_set(GPENCIL_shader_antialiasing(2));
-    pass.bind_texture("blendTex", pd->color_tx);
-    pass.bind_texture("colorTex", pd->color_tx);
-    pass.bind_texture("revealTex", pd->reveal_tx);
+    pass.bind_texture("blendTex", inst->color_tx);
+    pass.bind_texture("colorTex", inst->color_tx);
+    pass.bind_texture("revealTex", inst->reveal_tx);
     pass.push_constant("doAntiAliasing", false);
     pass.push_constant("onlyAlpha", pd->draw_wireframe);
     pass.push_constant("viewportMetrics", metrics);
     pass.draw_procedural(GPU_PRIM_TRIS, 1, 3);
     return;
   }
 
   if (!inst->smaa_search_tx.is_valid()) {
     eGPUTextureUsage usage = GPU_TEXTURE_USAGE_SHADER_READ;
     inst->smaa_search_tx.ensure_2d(GPU_R8, int2(SEARCHTEX_WIDTH, SEARCHTEX_HEIGHT), usage);
     GPU_texture_update(inst->smaa_search_tx, GPU_DATA_UBYTE, searchTexBytes);
 
     inst->smaa_area_tx.ensure_2d(GPU_RG8, int2(AREATEX_WIDTH, AREATEX_HEIGHT), usage);
     GPU_texture_update(inst->smaa_area_tx, GPU_DATA_UBYTE, areaTexBytes);
 
     GPU_texture_filter_mode(inst->smaa_search_tx, true);
     GPU_texture_filter_mode(inst->smaa_area_tx, true);
   }
 
   {
     eGPUTextureUsage usage = GPU_TEXTURE_USAGE_SHADER_READ | GPU_TEXTURE_USAGE_ATTACHMENT;
-    pd->smaa_edge_tx = DRW_texture_pool_query_2d_ex(
-        size[0], size[1], GPU_RG8, usage, &draw_engine_gpencil_type);
-    pd->smaa_weight_tx = DRW_texture_pool_query_2d_ex(
-        size[0], size[1], GPU_RGBA8, usage, &draw_engine_gpencil_type);
-
-    GPU_framebuffer_ensure_config(&fbl->smaa_edge_fb,
-                                  {
-                                      GPU_ATTACHMENT_NONE,
-                                      GPU_ATTACHMENT_TEXTURE(pd->smaa_edge_tx),
-                                  });
-
-    GPU_framebuffer_ensure_config(&fbl->smaa_weight_fb,
-                                  {
-                                      GPU_ATTACHMENT_NONE,
-                                      GPU_ATTACHMENT_TEXTURE(pd->smaa_weight_tx),
-                                  });
+    inst->smaa_edge_tx.acquire(size, GPU_RG8, usage);
+    inst->smaa_weight_tx.acquire(size, GPU_RGBA8, usage);
+
+    inst->smaa_edge_fb.ensure(GPU_ATTACHMENT_NONE, GPU_ATTACHMENT_TEXTURE(inst->smaa_edge_tx));
+    inst->smaa_weight_fb.ensure(GPU_ATTACHMENT_NONE, GPU_ATTACHMENT_TEXTURE(inst->smaa_weight_tx));
   }
 
   {
     /* Stage 1: Edge detection. */
     blender::draw::PassSimple &pass = inst->smaa_edge_ps;
     pass.init();
     pass.state_set(DRW_STATE_WRITE_COLOR);
     pass.shader_set(GPENCIL_shader_antialiasing(0));
-    pass.bind_texture("colorTex", pd->color_tx);
-    pass.bind_texture("revealTex", pd->reveal_tx);
+    pass.bind_texture("colorTex", &inst->color_tx);
+    pass.bind_texture("revealTex", &inst->reveal_tx);
     pass.push_constant("viewportMetrics", metrics);
     pass.push_constant("lumaWeight", pd->scene->grease_pencil_settings.smaa_threshold);
     pass.clear_color(float4(0.0f));
     pass.draw_procedural(GPU_PRIM_TRIS, 1, 3);
   }
   {
     /* Stage 2: Blend Weight/Coord. */
     blender::draw::PassSimple &pass = inst->smaa_weight_ps;
     pass.init();
     pass.state_set(DRW_STATE_WRITE_COLOR);
     pass.shader_set(GPENCIL_shader_antialiasing(1));
-    pass.bind_texture("edgesTex", pd->smaa_edge_tx);
-    pass.bind_texture("areaTex", inst->smaa_area_tx);
-    pass.bind_texture("searchTex", inst->smaa_search_tx);
+    pass.bind_texture("edgesTex", &inst->smaa_edge_tx);
+    pass.bind_texture("areaTex", &inst->smaa_area_tx);
+    pass.bind_texture("searchTex", &inst->smaa_search_tx);
     pass.push_constant("viewportMetrics", metrics);
     pass.clear_color(float4(0.0f));
     pass.draw_procedural(GPU_PRIM_TRIS, 1, 3);
   }
   {
     /* Stage 3: Resolve. */
     blender::draw::PassSimple &pass = inst->smaa_resolve_ps;
     pass.init();
     pass.state_set(DRW_STATE_WRITE_COLOR | DRW_STATE_BLEND_CUSTOM);
     pass.shader_set(GPENCIL_shader_antialiasing(2));
-    pass.bind_texture("blendTex", pd->smaa_weight_tx);
-    pass.bind_texture("colorTex", pd->color_tx);
-    pass.bind_texture("revealTex", pd->reveal_tx);
+    pass.bind_texture("blendTex", &inst->smaa_weight_tx);
+    pass.bind_texture("colorTex", &inst->color_tx);
+    pass.bind_texture("revealTex", &inst->reveal_tx);
     pass.push_constant("doAntiAliasing", true);
     pass.push_constant("onlyAlpha", pd->draw_wireframe);
     pass.push_constant("viewportMetrics", metrics);
     pass.draw_procedural(GPU_PRIM_TRIS, 1, 3);
   }
 }
 
 void GPENCIL_antialiasing_draw(GPENCIL_Data *vedata)
 {
   GPENCIL_Instance *inst = vedata->instance;
 
   blender::draw::Manager *manager = DRW_manager_get();
 
-  GPENCIL_FramebufferList *fbl = vedata->fbl;
   GPENCIL_PrivateData *pd = vedata->stl->pd;
 
   if (!pd->simplify_antialias) {
-    GPU_framebuffer_bind(fbl->smaa_edge_fb);
+    GPU_framebuffer_bind(inst->smaa_edge_fb);
     manager->submit(inst->smaa_edge_ps);
 
-    GPU_framebuffer_bind(fbl->smaa_weight_fb);
+    GPU_framebuffer_bind(inst->smaa_weight_fb);
     manager->submit(inst->smaa_weight_ps);
   }
 
   GPU_framebuffer_bind(pd->scene_fb);
   manager->submit(inst->smaa_resolve_ps);
 }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

void GPENCIL_antialiasing_init(GPENCIL_Instance *inst, GPENCIL_PrivateData *pd)
{
  const float *size_f = DRW_viewport_size_get();
  const int2 size(size_f[0], size_f[1]);
  const float4 metrics = {1.0f / size[0], 1.0f / size[1], float(size[0]), float(size[1])};

  if (pd->simplify_antialias) {
    /* No AA fallback. */
    blender::draw::PassSimple &pass = inst->smaa_resolve_ps;
    pass.init();
    pass.state_set(DRW_STATE_WRITE_COLOR | DRW_STATE_BLEND_CUSTOM);
    pass.shader_set(GPENCIL_shader_antialiasing(2));
    pass.bind_texture("blendTex", inst->color_tx);
    pass.bind_texture("colorTex", inst->color_tx);
    pass.bind_texture("revealTex", inst->reveal_tx);
    pass.push_constant("doAntiAliasing", false);
    pass.push_constant("onlyAlpha", pd->draw_wireframe);
    pass.push_constant("viewportMetrics", metrics);
    pass.draw_procedural(GPU_PRIM_TRIS, 1, 3);
    return;
  }

  if (!inst->smaa_search_tx.is_valid()) {
    eGPUTextureUsage usage = GPU_TEXTURE_USAGE_SHADER_READ;
    inst->smaa_search_tx.ensure_2d(GPU_R8, int2(SEARCHTEX_WIDTH, SEARCHTEX_HEIGHT), usage);
    GPU_texture_update(inst->smaa_search_tx, GPU_DATA_UBYTE, searchTexBytes);

    inst->smaa_area_tx.ensure_2d(GPU_RG8, int2(AREATEX_WIDTH, AREATEX_HEIGHT), usage);
    GPU_texture_update(inst->smaa_area_tx, GPU_DATA_UBYTE, areaTexBytes);

    GPU_texture_filter_mode(inst->smaa_search_tx, true);
    GPU_texture_filter_mode(inst->smaa_area_tx, true);
  }

  {
    eGPUTextureUsage usage = GPU_TEXTURE_USAGE_SHADER_READ | GPU_TEXTURE_USAGE_ATTACHMENT;
    inst->smaa_edge_tx.acquire(size, GPU_RG8, usage);
    inst->smaa_weight_tx.acquire(size, GPU_RGBA8, usage);

    inst->smaa_edge_fb.ensure(GPU_ATTACHMENT_NONE, GPU_ATTACHMENT_TEXTURE(inst->smaa_edge_tx));
    inst->smaa_weight_fb.ensure(GPU_ATTACHMENT_NONE, GPU_ATTACHMENT_TEXTURE(inst->smaa_weight_tx));
  }

  {
    /* Stage 1: Edge detection. */
    blender::draw::PassSimple &pass = inst->smaa_edge_ps;
    pass.init();
    pass.state_set(DRW_STATE_WRITE_COLOR);
    pass.shader_set(GPENCIL_shader_antialiasing(0));
    pass.bind_texture("colorTex", &inst->color_tx);
    pass.bind_texture("revealTex", &inst->reveal_tx);
    pass.push_constant("viewportMetrics", metrics);
    pass.push_constant("lumaWeight", pd->scene->grease_pencil_settings.smaa_threshold);
    pass.clear_color(float4(0.0f));
    pass.draw_procedural(GPU_PRIM_TRIS, 1, 3);
  }
  {
    /* Stage 2: Blend Weight/Coord. */
    blender::draw::PassSimple &pass = inst->smaa_weight_ps;
    pass.init();
    pass.state_set(DRW_STATE_WRITE_COLOR);
    pass.shader_set(GPENCIL_shader_antialiasing(1));
    pass.bind_texture("edgesTex", &inst->smaa_edge_tx);
    pass.bind_texture("areaTex", &inst->smaa_area_tx);
    pass.bind_texture("searchTex", &inst->smaa_search_tx);
    pass.push_constant("viewportMetrics", metrics);
    pass.clear_color(float4(0.0f));
    pass.draw_procedural(GPU_PRIM_TRIS, 1, 3);
  }
  {
    /* Stage 3: Resolve. */
    blender::draw::PassSimple &pass = inst->smaa_resolve_ps;
    pass.init();
    pass.state_set(DRW_STATE_WRITE_COLOR | DRW_STATE_BLEND_CUSTOM);
    pass.shader_set(GPENCIL_shader_antialiasing(2));
    pass.bind_texture("blendTex", &inst->smaa_weight_tx);
    pass.bind_texture("colorTex", &inst->color_tx);
    pass.bind_texture("revealTex", &inst->reveal_tx);
    pass.push_constant("doAntiAliasing", true);
    pass.push_constant("onlyAlpha", pd->draw_wireframe);
    pass.push_constant("viewportMetrics", metrics);
    pass.draw_procedural(GPU_PRIM_TRIS, 1, 3);
  }
}

void GPENCIL_antialiasing_draw(GPENCIL_Data *vedata)
{
  GPENCIL_Instance *inst = vedata->instance;

  blender::draw::Manager *manager = DRW_manager_get();

  GPENCIL_PrivateData *pd = vedata->stl->pd;

  if (!pd->simplify_antialias) {
    GPU_framebuffer_bind(inst->smaa_edge_fb);
    manager->submit(inst->smaa_edge_ps);

    GPU_framebuffer_bind(inst->smaa_weight_fb);
    manager->submit(inst->smaa_weight_ps);
  }

  GPU_framebuffer_bind(pd->scene_fb);
  manager->submit(inst->smaa_resolve_ps);
}

```

### The later fix (8c014d0a32ff6128835f4211ca300050ab1e3bd5, 48 days later): Fix #133646: Grease Pencil: Crash when disabling simplified anti-aliasing
```
8c014d0a32ff6128835f4211ca300050ab1e3bd5
2025-01-27
Fix #133646: Grease Pencil: Crash when disabling simplified anti-aliasing

Uninitialized textures are bound when simplified anti-aliasing is disabled.
The textures are initialized later. Fixing by referencing the textures
similar to the other passes.

Pull Request: https://projects.blender.org/blender/blender/pulls/133648


diff --git a/source/blender/draw/engines/gpencil/gpencil_antialiasing.cc b/source/blender/draw/engines/gpencil/gpencil_antialiasing.cc
index d4e8ff13e17..c20d37754d0 100644
--- a/source/blender/draw/engines/gpencil/gpencil_antialiasing.cc
+++ b/source/blender/draw/engines/gpencil/gpencil_antialiasing.cc
@@ -22,13 +22,13 @@ void GPENCIL_antialiasing_init(GPENCIL_Instance *inst, GPENCIL_PrivateData *pd)
     /* No AA fallback. */
     blender::draw::PassSimple &pass = inst->smaa_resolve_ps;
     pass.init();
     pass.state_set(DRW_STATE_WRITE_COLOR | DRW_STATE_BLEND_CUSTOM);
     pass.shader_set(GPENCIL_shader_antialiasing(2));
-    pass.bind_texture("blendTex", inst->color_tx);
-    pass.bind_texture("colorTex", inst->color_tx);
-    pass.bind_texture("revealTex", inst->reveal_tx);
+    pass.bind_texture("blendTex", &inst->color_tx);
+    pass.bind_texture("colorTex", &inst->color_tx);
+    pass.bind_texture("revealTex", &inst->reveal_tx);
     pass.push_constant("doAntiAliasing", false);
     pass.push_constant("onlyAlpha", pd->draw_wireframe);
     pass.push_constant("viewportMetrics", metrics);
     pass.draw_procedural(GPU_PRIM_TRIS, 1, 3);
     return;

```


## base: 5f6fb5b:gpu_texture.cc

commit 5f6fb5bb41ed0057f0e2f0ccded717fbf04e55e2 (2020-07-29): Cleanup: Split gpu_texture_image.c into BKE and IMB modules
file: source/blender/gpu/intern/gpu_texture.cc

### The change
```
diff --git a/source/blender/gpu/intern/gpu_texture.cc b/source/blender/gpu/intern/gpu_texture.cc
index db9d961e2e3..7237cbd8999 100644
--- a/source/blender/gpu/intern/gpu_texture.cc
+++ b/source/blender/gpu/intern/gpu_texture.cc
@@ -1091,79 +1091,79 @@ GPUTexture *GPU_texture_create_buffer(eGPUTextureFormat tex_format, const GLuint
         // ELEM(tex_format, GPU_RGB32F, GPU_RGB32I, GPU_RGB32UI) ||
         ELEM(tex_format, GPU_RGBA8, GPU_RGBA16) || ELEM(tex_format, GPU_RGBA16F, GPU_RGBA32F) ||
         ELEM(tex_format, GPU_RGBA8I, GPU_RGBA16I, GPU_RGBA32I) ||
         ELEM(tex_format, GPU_RGBA8UI, GPU_RGBA16UI, GPU_RGBA32UI))) {
     fprintf(stderr, "GPUTexture: invalid format for texture buffer\n");
     GPU_texture_free(tex);
     return NULL;
   }
 
   /* Generate Texture object */
   tex->bindcode = GPU_tex_alloc();
 
   if (!tex->bindcode) {
     fprintf(stderr, "GPUTexture: texture create failed\n");
     GPU_texture_free(tex);
     BLI_assert(
         0 && "glGenTextures failed: Are you sure a valid OGL context is active on this thread?\n");
     return NULL;
   }
 
   glBindTexture(tex->target, tex->bindcode);
   glTexBuffer(tex->target, internalformat, buffer);
   glGetTexLevelParameteriv(tex->target, 0, GL_TEXTURE_WIDTH, &tex->w);
   glBindTexture(tex->target, 0);
 
   gpu_texture_memory_footprint_add(tex);
 
   return tex;
 }
 
-static GLenum convert_target_to_gl(eGPUTextureTarget target)
-{
-  switch (target) {
-    case TEXTARGET_2D:
-      return GL_TEXTURE_2D;
-    case TEXTARGET_2D_ARRAY:
-      return GL_TEXTURE_2D_ARRAY;
-    case TEXTARGET_TILE_MAPPING:
-      return GL_TEXTURE_1D_ARRAY;
+static GLenum convert_target_to_gl(int dimension, bool is_array)
+{
+  switch (dimension) {
+    case 1:
+      return is_array ? GL_TEXTURE_1D : GL_TEXTURE_1D_ARRAY;
+    case 2:
+      return is_array ? GL_TEXTURE_2D : GL_TEXTURE_2D_ARRAY;
+    case 3:
+      return GL_TEXTURE_3D;
     default:
       BLI_assert(0);
       return GL_TEXTURE_2D;
   }
 }
 
 /* Create an error texture that will bind an invalid texture (pink) at draw time. */
-GPUTexture *GPU_texture_create_error(eGPUTextureTarget target)
+GPUTexture *GPU_texture_create_error(int dimension, bool is_array)
 {
-  GLenum textarget = convert_target_to_gl(target);
+  GLenum textarget = convert_target_to_gl(dimension, is_array);
 
   GPUTexture *tex = (GPUTexture *)MEM_callocN(sizeof(GPUTexture), __func__);
   tex->bindcode = 0;
   tex->refcount = 1;
   tex->target = textarget;
   tex->target_base = textarget;
   tex->samples = 0;
   tex->sampler_state = GPU_SAMPLER_DEFAULT;
   tex->number = -1;
 
   GPU_print_error_debug("Blender Texture Not Loaded");
   return tex;
 }
 
 /* DDS texture loading. Return NULL if support is not available. */
 GPUTexture *GPU_texture_create_compressed(
     int w, int h, int miplen, eGPUTextureFormat tex_format, const void *data)
 {
   if (!GLEW_EXT_texture_compression_s3tc) {
     return NULL;
   }
 
   GPUTexture *tex = (GPUTexture *)MEM_callocN(sizeof(GPUTexture), __func__);
   tex->w = w;
   tex->h = h;
   tex->refcount = 1;
   tex->target = tex->target_base = GL_TEXTURE_2D;
   tex->format_flag = static_cast<eGPUTextureFormatFlag>(0);
   tex->components = gpu_get_component_count(tex_format);
   tex->mipmaps = miplen - 1;

```

### The later fix (999667a8c5f6746ff84f269977d4abb8a20f33b5, 27 days later): Fix T79494 Refrence Image reflects object after source got deleted
```
999667a8c5f6746ff84f269977d4abb8a20f33b5
2020-08-25
Fix T79494 Refrence Image reflects object after source got deleted

Silly typo was causing the error texture to not be bound.


diff --git a/source/blender/gpu/intern/gpu_texture.cc b/source/blender/gpu/intern/gpu_texture.cc
index 3d84ca14423..e70eeece104 100644
--- a/source/blender/gpu/intern/gpu_texture.cc
+++ b/source/blender/gpu/intern/gpu_texture.cc
@@ -1156,13 +1156,13 @@ GPUTexture *GPU_texture_create_buffer(eGPUTextureFormat tex_format, const GLuint
 
 static GLenum convert_target_to_gl(int dimension, bool is_array)
 {
   switch (dimension) {
     case 1:
-      return is_array ? GL_TEXTURE_1D : GL_TEXTURE_1D_ARRAY;
+      return is_array ? GL_TEXTURE_1D_ARRAY : GL_TEXTURE_1D;
     case 2:
-      return is_array ? GL_TEXTURE_2D : GL_TEXTURE_2D_ARRAY;
+      return is_array ? GL_TEXTURE_2D_ARRAY : GL_TEXTURE_2D;
     case 3:
       return GL_TEXTURE_3D;
     default:
       BLI_assert(0);
       return GL_TEXTURE_2D;

```


## base: e2df195:BKE_blender_version.h

commit e2df1958449ae94c9178686795e889cead7b960a (2022-09-29): Fix wrong version bump to 3.4.1, we are still on 3.4.0
file: source/blender/blenkernel/BKE_blender_version.h

### The change
```
diff --git a/source/blender/blenkernel/BKE_blender_version.h b/source/blender/blenkernel/BKE_blender_version.h
index b6dd25d9f29..4bbe3ab8596 100644
--- a/source/blender/blenkernel/BKE_blender_version.h
+++ b/source/blender/blenkernel/BKE_blender_version.h
@@ -1,44 +1,44 @@
 /* SPDX-License-Identifier: GPL-2.0-or-later */
 #pragma once
 
 #ifdef __cplusplus
 extern "C" {
 #endif
 
 /** \file
  * \ingroup bke
  */
 
 /**
  * The lines below use regex from scripts to extract their values,
  * Keep this in mind when modifying this file and keep this comment above the defines.
  *
  * \note Use #STRINGIFY() rather than defining with quotes.
  */
 
 /* Blender major and minor version. */
 #define BLENDER_VERSION 304
 /* Blender patch version for bugfix releases. */
-#define BLENDER_VERSION_PATCH 1
+#define BLENDER_VERSION_PATCH 0
 /** Blender release cycle stage: alpha/beta/rc/release. */
 #define BLENDER_VERSION_CYCLE alpha
 
 /* Blender file format version. */
 #define BLENDER_FILE_VERSION BLENDER_VERSION
 #define BLENDER_FILE_SUBVERSION 2
 
 /* Minimum Blender version that supports reading file written with the current
  * version. Older Blender versions will test this and show a warning if the file
  * was written with too new a version. */
 #define BLENDER_FILE_MIN_VERSION 304
 #define BLENDER_FILE_MIN_SUBVERSION 1
 
 /** User readable version string. */
 const char *BKE_blender_version_string(void);
 
 /* Returns true when version cycle is alpha, otherwise (beta, rc) returns false. */
 bool BKE_blender_version_is_alpha(void);
 
 #ifdef __cplusplus
 }
 #endif

```

### The later fix (e2030fbc339b0669a10edaf732ac31a2f49d8c63, 164 days later): Fix: Add missing default versioning for retopology overlay color
```
e2030fbc339b0669a10edaf732ac31a2f49d8c63
2023-03-12
Fix: Add missing default versioning for retopology overlay color

This is something we missed in #104599.
Without it, the default color isn't always set.
Thanks to user roman-13 for pointing out the problem,
and thanks to Hans Goudey for telling me the solution.

Pull Request: https://projects.blender.org/blender/blender/pulls/105539


diff --git a/source/blender/blenkernel/BKE_blender_version.h b/source/blender/blenkernel/BKE_blender_version.h
index e7888c0d3dc..70dc65bd925 100644
--- a/source/blender/blenkernel/BKE_blender_version.h
+++ b/source/blender/blenkernel/BKE_blender_version.h
@@ -17,11 +17,11 @@ extern "C" {
  */
 
 /* Blender major and minor version. */
 #define BLENDER_VERSION 306
 /* Blender patch version for bugfix releases. */
-#define BLENDER_VERSION_PATCH 0
+#define BLENDER_VERSION_PATCH 1
 /** Blender release cycle stage: alpha/beta/rc/release. */
 #define BLENDER_VERSION_CYCLE alpha
 
 /* Blender file format version. */
 #define BLENDER_FILE_VERSION BLENDER_VERSION

```


## base: fc890cd:EXP_PyObjectPlus.h

commit fc890cdae254b68edad9306d18ab485db328dca7 (2017-08-20): Fix Windows build error after recent Python changes in a10a7f42.
file: source/gameengine/Expressions/EXP_PyObjectPlus.h

### The change
```
diff --git a/source/gameengine/Expressions/EXP_PyObjectPlus.h b/source/gameengine/Expressions/EXP_PyObjectPlus.h
index 32dc79cf6eb..504d79f7cbb 100644
--- a/source/gameengine/Expressions/EXP_PyObjectPlus.h
+++ b/source/gameengine/Expressions/EXP_PyObjectPlus.h
@@ -17,61 +17,62 @@
  *
  * The Original Code is Copyright (C) 2001-2002 by NaN Holding BV.
  * All rights reserved.
  *
  * The Original Code is: all of this file.
  *
  * Contributor(s): none yet.
  *
  * ***** END GPL LICENSE BLOCK *****
  */
 
 /** \file EXP_PyObjectPlus.h
  *  \ingroup expressions
  */
 
 #ifndef __EXP_PYOBJECTPLUS_H__
 #define __EXP_PYOBJECTPLUS_H__
 
 /* for now keep weakrefs optional */
 #define USE_WEAKREFS
 
 
 #ifndef __cplusplus				// c++ only
 #error Must be compiled with C++
 #endif
 
 #include "EXP_Python.h"
 #include "STR_String.h"
 #include "MT_Vector3.h"
 #include "SG_QList.h"
-#include <stddef.h>
+#include <cstddef>
+#include <cstdint>
 
 #ifdef WITH_PYTHON
 #ifdef USE_MATHUTILS
 extern "C" {
 #include "../../blender/python/mathutils/mathutils.h" /* so we can have mathutils callbacks */
 #include "../../blender/python/generic/py_capi_utils.h" /* for PyC_LineSpit only */
 }
 #endif
 
 #define MAX_PROP_NAME 64
 
 /* Use with ShowDeprecationWarning macro */
 typedef struct {
 	bool warn_done;
 	void *link;
 } WarnLink;
 
 #define ShowDeprecationWarning(old_way, new_way)                              \
 {                                                                             \
 	static WarnLink wlink = {false, NULL};                                    \
 	if ((PyObjectPlus::m_ignore_deprecation_warnings || wlink.warn_done)==0)  \
 	{                                                                         \
 		PyObjectPlus::ShowDeprecationWarning_func(old_way, new_way);          \
 		                                                                      \
 		WarnLink *wlink_last= PyObjectPlus::GetDeprecationWarningLinkLast();  \
 		wlink.warn_done = true;                                               \
 		wlink.link = NULL;                                                    \
 		                                                                      \
 		if (wlink_last) {                                                     \
 			wlink_last->link= (void *)&(wlink);                               \


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 * Contributor(s): none yet.
 *
 * ***** END GPL LICENSE BLOCK *****
 */

/** \file EXP_PyObjectPlus.h
 *  \ingroup expressions
 */

#ifndef __EXP_PYOBJECTPLUS_H__
#define __EXP_PYOBJECTPLUS_H__

/* for now keep weakrefs optional */
#define USE_WEAKREFS


#ifndef __cplusplus				// c++ only
#error Must be compiled with C++
#endif

#include "EXP_Python.h"
#include "STR_String.h"
#include "MT_Vector3.h"
#include "SG_QList.h"
#include <cstddef>
#include <cstdint>

#ifdef WITH_PYTHON
#ifdef USE_MATHUTILS
extern "C" {
#include "../../blender/python/mathutils/mathutils.h" /* so we can have mathutils callbacks */
#include "../../blender/python/generic/py_capi_utils.h" /* for PyC_LineSpit only */
}

```

### The later fix (81a76469ca05a47a7471f92be3e0e257107de141, 1 days later): Fix for recent fix in fc890cd, cstdint is c++11 only so don't use it yet.
```
81a76469ca05a47a7471f92be3e0e257107de141
2017-08-21
Fix for recent fix in fc890cd, cstdint is c++11 only so don't use it yet.



diff --git a/source/gameengine/Expressions/EXP_PyObjectPlus.h b/source/gameengine/Expressions/EXP_PyObjectPlus.h
index 504d79f7cbb..32dc79cf6eb 100644
--- a/source/gameengine/Expressions/EXP_PyObjectPlus.h
+++ b/source/gameengine/Expressions/EXP_PyObjectPlus.h
@@ -42,12 +42,11 @@
 
 #include "EXP_Python.h"
 #include "STR_String.h"
 #include "MT_Vector3.h"
 #include "SG_QList.h"
-#include <cstddef>
-#include <cstdint>
+#include <stddef.h>
 
 #ifdef WITH_PYTHON
 #ifdef USE_MATHUTILS
 extern "C" {
 #include "../../blender/python/mathutils/mathutils.h" /* so we can have mathutils callbacks */

```


## base: 5508b41:shade_surface.h

commit 5508b41a403d6b5b81a2d1d4c6ab4162f823bf5c (2024-05-10): Cycles: MetalRT optimisations (scene_intersect_shadow + random_walk)
file: intern/cycles/kernel/integrator/shade_surface.h

### The change
```
diff --git a/intern/cycles/kernel/integrator/shade_surface.h b/intern/cycles/kernel/integrator/shade_surface.h
index 9a094b8612d..185ec4a427d 100644
--- a/intern/cycles/kernel/integrator/shade_surface.h
+++ b/intern/cycles/kernel/integrator/shade_surface.h
@@ -32,82 +32,91 @@ ccl_device_forceinline void integrate_surface_shader_setup(KernelGlobals kg,
   Ray ray ccl_optional_struct_init;
   integrator_state_read_ray(state, &ray);
 
   shader_setup_from_ray(kg, sd, &ray, &isect);
 }
 
 ccl_device_forceinline float3 integrate_surface_ray_offset(KernelGlobals kg,
                                                            const ccl_private ShaderData *sd,
                                                            const float3 ray_P,
                                                            const float3 ray_D)
 {
   /* No ray offset needed for other primitive types. */
   if (!(sd->type & PRIMITIVE_TRIANGLE)) {
     return ray_P;
   }
 
   /* Self intersection tests already account for the case where a ray hits the
    * same primitive. However precision issues can still cause neighboring
    * triangles to be hit. Here we test if the ray-triangle intersection with
    * the same primitive would miss, implying that a neighboring triangle would
    * be hit instead.
    *
    * This relies on triangle intersection to be watertight, and the object inverse
    * object transform to match the one used by ray intersection exactly.
    *
    * Potential improvements:
    * - It appears this happens when either barycentric coordinates are small,
    *   or dot(sd->Ng, ray_D)  is small. Detect such cases and skip test?
    * - Instead of ray offset, can we tweak P to lie within the triangle?
    */
+
+#ifndef __METALRT__
+  /* MetalRT and Cycles triangle tests aren't numerically identical, meaning this method
+   * isn't robust for MetalRT. In this case, just applying the ray offset uniformly gives
+   * identical looking results.
+   */
+
   float3 verts[3];
   if (sd->type == PRIMITIVE_TRIANGLE) {
     triangle_vertices(kg, sd->prim, verts);
   }
   else {
     kernel_assert(sd->type == PRIMITIVE_MOTION_TRIANGLE);
     motion_triangle_vertices(kg, sd->object, sd->prim, sd->time, verts);
   }
 
   float3 local_ray_P = ray_P;
   float3 local_ray_D = ray_D;
 
   if (!(sd->object_flag & SD_OBJECT_TRANSFORM_APPLIED)) {
     const Transform itfm = object_get_inverse_transform(kg, sd);
     local_ray_P = transform_point(&itfm, local_ray_P);
     local_ray_D = transform_direction(&itfm, local_ray_D);
   }
 
   if (ray_triangle_intersect_self(local_ray_P, local_ray_D, verts)) {
     return ray_P;
   }
-  else {
+  else
+#endif
+  {
     return ray_offset(ray_P, sd->Ng);
   }
 }
 
 ccl_device_forceinline bool integrate_surface_holdout(KernelGlobals kg,
                                                       ConstIntegratorState state,
                                                       ccl_private ShaderData *sd,
                                                       ccl_global float *ccl_restrict render_buffer)
 {
   /* Write holdout transparency to render buffer and stop if fully holdout. */
   const uint32_t path_flag = INTEGRATOR_STATE(state, path, flag);
 
   if (((sd->flag & SD_HOLDOUT) || (sd->object_flag & SD_OBJECT_HOLDOUT_MASK)) &&
       (path_flag & PATH_RAY_TRANSPARENT_BACKGROUND))
   {
     const Spectrum holdout_weight = surface_shader_apply_holdout(kg, sd);
     const Spectrum throughput = INTEGRATOR_STATE(state, path, throughput);
     const float transparent = average(holdout_weight * throughput);
     film_write_holdout(kg, state, path_flag, transparent, render_buffer);
     if (isequal(holdout_weight, one_spectrum())) {
       return false;
     }
   }
 
   return true;
 }
 
 ccl_device_forceinline void integrate_surface_emission(KernelGlobals kg,
                                                        IntegratorState state,
                                                        ccl_private const ShaderData *sd,

```

### The later fix (6b522c5e3067e512bb00ffa7c12b1b523e2c3204, 89 days later): Fix #125307: Precision issues with MetalRT
```
6b522c5e3067e512bb00ffa7c12b1b523e2c3204
2024-08-07
Fix #125307: Precision issues with MetalRT

Reverts a change in 5508b41a403d6b5b81a2d1d4c6ab4162f823bf5c that
disabled ray offsetting on MetalRT, which lead to rendering artifacts
in scenes far away from the origin.

Pull Request: https://projects.blender.org/blender/blender/pulls/126003


diff --git a/intern/cycles/kernel/integrator/shade_surface.h b/intern/cycles/kernel/integrator/shade_surface.h
index e69adf97a5f..e1b39981cb7 100644
--- a/intern/cycles/kernel/integrator/shade_surface.h
+++ b/intern/cycles/kernel/integrator/shade_surface.h
@@ -58,15 +58,11 @@ ccl_device_forceinline float3 integrate_surface_ray_offset(KernelGlobals kg,
    * - It appears this happens when either barycentric coordinates are small,
    *   or dot(sd->Ng, ray_D)  is small. Detect such cases and skip test?
    * - Instead of ray offset, can we tweak P to lie within the triangle?
    */
 
-#ifndef __METALRT__
-  /* MetalRT and Cycles triangle tests aren't numerically identical, meaning this method
-   * isn't robust for MetalRT. In this case, just applying the ray offset uniformly gives
-   * identical looking results.
-   */
+  /* TODO: Investigate if there are better ray offsetting algorithms for each BVH/device. */
 
   float3 verts[3];
   if (sd->type == PRIMITIVE_TRIANGLE) {
     triangle_vertices(kg, sd->prim, verts);
   }
@@ -85,15 +81,11 @@ ccl_device_forceinline float3 integrate_surface_ray_offset(KernelGlobals kg,
   }
 
   if (ray_triangle_intersect_self(local_ray_P, local_ray_D, verts)) {
     return ray_P;
   }
-  else
-#endif
-  {
-    return ray_offset(ray_P, sd->Ng);
-  }
+  return ray_offset(ray_P, sd->Ng);
 }
 
 ccl_device_forceinline bool integrate_surface_holdout(KernelGlobals kg,
                                                       ConstIntegratorState state,
                                                       ccl_private ShaderData *sd,

```


## base: fb6687a:draw_common_shader_shared.h

commit fb6687a79043fb00e2dcaa3478a547917be2a63a (2023-08-28): Viewport: Add toggle for edit mode overlays fresnel
file: source/blender/draw/intern/draw_common_shader_shared.h

### The change
```
diff --git a/source/blender/draw/intern/draw_common_shader_shared.h b/source/blender/draw/intern/draw_common_shader_shared.h
index 900545f9af2..d7a9f43dec8 100644
--- a/source/blender/draw/intern/draw_common_shader_shared.h
+++ b/source/blender/draw/intern/draw_common_shader_shared.h
@@ -107,60 +107,62 @@ struct GlobalsUboStorage {
 
   float4 color_bundle_solid;
 
   float4 color_mball_radius;
   float4 color_mball_radius_select;
   float4 color_mball_stiffness;
   float4 color_mball_stiffness_select;
 
   float4 color_current_frame;
 
   float4 color_grid;
   float4 color_grid_emphasis;
   float4 color_grid_axis_x;
   float4 color_grid_axis_y;
   float4 color_grid_axis_z;
 
   float4 color_face_back;
   float4 color_face_front;
 
   float4 color_uv_shadow;
 
   /* NOTE: Put all color before #UBO_LAST_COLOR. */
   float4 size_viewport; /* Packed as vec4. */
 
   /* Pack individual float at the end of the buffer to avoid alignment errors */
   float size_pixel, pixel_fac;
   float size_object_center, size_light_center, size_light_circle, size_light_circle_shadow;
   float size_vertex, size_edge, size_edge_fix, size_face_dot;
   float size_checker;
   float size_vertex_gpencil;
+  float fresnel_mix_edit; 
+  float _pad[3];
 };
 BLI_STATIC_ASSERT_ALIGN(GlobalsUboStorage, 16)
 
 #ifdef GPU_SHADER
 /* Keep compatibility_with old global scope syntax. */
 /* TODO(@fclem) Mass rename and remove the camel case. */
 #  define colorWire globalsBlock.color_wire
 #  define colorWireEdit globalsBlock.color_wire_edit
 #  define colorActive globalsBlock.color_active
 #  define colorSelect globalsBlock.color_select
 #  define colorLibrarySelect globalsBlock.color_library_select
 #  define colorLibrary globalsBlock.color_library
 #  define colorTransform globalsBlock.color_transform
 #  define colorLight globalsBlock.color_light
 #  define colorSpeaker globalsBlock.color_speaker
 #  define colorCamera globalsBlock.color_camera
 #  define colorCameraPath globalsBlock.color_camera_path
 #  define colorEmpty globalsBlock.color_empty
 #  define colorVertex globalsBlock.color_vertex
 #  define colorVertexSelect globalsBlock.color_vertex_select
 #  define colorVertexUnreferenced globalsBlock.color_vertex_unreferenced
 #  define colorVertexMissingData globalsBlock.color_vertex_missing_data
 #  define colorEditMeshActive globalsBlock.color_edit_mesh_active
 #  define colorEdgeSelect globalsBlock.color_edge_select
 #  define colorEdgeSeam globalsBlock.color_edge_seam
 #  define colorEdgeSharp globalsBlock.color_edge_sharp
 #  define colorEdgeCrease globalsBlock.color_edge_crease
 #  define colorEdgeBWeight globalsBlock.color_edge_bweight
 #  define colorEdgeFaceSelect globalsBlock.color_edge_face_select
 #  define colorEdgeFreestyle globalsBlock.color_edge_freestyle
@@ -217,54 +219,55 @@ BLI_STATIC_ASSERT_ALIGN(GlobalsUboStorage, 16)
 #  define colorText globalsBlock.color_text
 #  define colorTextHi globalsBlock.color_text_hi
 #  define colorBundleSolid globalsBlock.color_bundle_solid
 #  define colorMballRadius globalsBlock.color_mball_radius
 #  define colorMballRadiusSelect globalsBlock.color_mball_radius_select
 #  define colorMballStiffness globalsBlock.color_mball_stiffness
 #  define colorMballStiffnessSelect globalsBlock.color_mball_stiffness_select
 #  define colorCurrentFrame globalsBlock.color_current_frame
 #  define colorGrid globalsBlock.color_grid
 #  define colorGridEmphasis globalsBlock.color_grid_emphasis
 #  define colorGridAxisX globalsBlock.color_grid_axis_x
 #  define colorGridAxisY globalsBlock.color_grid_axis_y
 #  define colorGridAxisZ globalsBlock.color_grid_axis_z
 #  define colorFaceBack globalsBlock.color_face_back
 #  define colorFaceFront globalsBlock.color_face_front
 #  define colorUVShadow globalsBlock.color_uv_shadow
 #  define sizeViewport globalsBlock.size_viewport.xy
 #  define sizeViewportInv globalsBlock.size_viewport.zw
 #  define sizePixel globalsBlock.size_pixel
 #  define pixelFac globalsBlock.pixel_fac
 #  define sizeObjectCenter globalsBlock.size_object_center
 #  define sizeLightCenter globalsBlock.size_light_center
 #  define sizeLightCircle globalsBlock.size_light_circle
 #  define sizeLightCircleShadow globalsBlock.size_light_circle_shadow
 #  define sizeVertex globalsBlock.size_vertex
 #  define sizeEdge globalsBlock.size_edge
 #  define sizeEdgeFix globalsBlock.size_edge_fix
 #  define sizeFaceDot globalsBlock.size_face_dot
 #  define sizeChecker globalsBlock.size_checker
 #  define sizeVertexGpencil globalsBlock.size_vertex_gpencil
+#  define fresnelMixEdit globalsBlock.fresnel_mix_edit
 #endif
 
 /* See: 'draw_cache_impl.hh' for matching includes. */
 #define VERT_GPENCIL_BEZT_HANDLE (1u << 30)
 /* data[0] (1st byte flags) */
 #define FACE_ACTIVE (1u << 0)
 #define FACE_SELECTED (1u << 1)
 #define FACE_FREESTYLE (1u << 2)
 #define VERT_UV_SELECT (1u << 3)
 #define VERT_UV_PINNED (1u << 4)
 #define EDGE_UV_SELECT (1u << 5)
 #define FACE_UV_ACTIVE (1u << 6)
 #define FACE_UV_SELECT (1u << 7)
 /* data[1] (2st byte flags) */
 #define VERT_ACTIVE (1u << 0)
 #define VERT_SELECTED (1u << 1)
 #define VERT_SELECTED_BEZT_HANDLE (1u << 2)
 #define EDGE_ACTIVE (1u << 3)
 #define EDGE_SELECTED (1u << 4)
 #define EDGE_SEAM (1u << 5)
 #define EDGE_SHARP (1u << 6)
 #define EDGE_FREESTYLE (1u << 7)
 
 #define COMMON_GLOBALS_LIB

```

### The later fix (39e67766896ab5ec27ba927837891a036a0f5760, 22 days later): Fix: GPU Incorrect Padding For Globals
```
39e67766896ab5ec27ba927837891a036a0f5760
2023-09-19
Fix: GPU Incorrect Padding For Globals

A float array use different alignment and reservation rules on
GPU versus CPU. Before this change the _pad1 was aligned to 16 bytes as
it was defined as an array, but on CPU this alignment doesn't
happen.

This is fixed by using 3 floats in stead of a float array for padding.

Pull Request: https://projects.blender.org/blender/blender/pulls/112565


diff --git a/source/blender/draw/intern/draw_common_shader_shared.h b/source/blender/draw/intern/draw_common_shader_shared.h
index 2805fc1283a..6384808787e 100644
--- a/source/blender/draw/intern/draw_common_shader_shared.h
+++ b/source/blender/draw/intern/draw_common_shader_shared.h
@@ -133,11 +133,11 @@ struct GlobalsUboStorage {
   float size_object_center, size_light_center, size_light_circle, size_light_circle_shadow;
   float size_vertex, size_edge, size_edge_fix, size_face_dot;
   float size_checker;
   float size_vertex_gpencil;
   float fresnel_mix_edit;
-  float _pad[3];
+  float _pad1, _pad2, _pad3;
 };
 BLI_STATIC_ASSERT_ALIGN(GlobalsUboStorage, 16)
 
 #ifdef GPU_SHADER
 /* Keep compatibility_with old global scope syntax. */

```


## base: 65f8211:sequencer_select.cc

commit 65f821139f19123cb15f1df49278985afa4218c6 (2025-05-19): VSE: Copy handles to selected strips
file: source/blender/editors/space_sequencer/sequencer_select.cc

### The change
```
diff --git a/source/blender/editors/space_sequencer/sequencer_select.cc b/source/blender/editors/space_sequencer/sequencer_select.cc
index 61beed03b0b..a2a6c93a394 100644
--- a/source/blender/editors/space_sequencer/sequencer_select.cc
+++ b/source/blender/editors/space_sequencer/sequencer_select.cc
@@ -853,60 +853,78 @@ static bool element_already_selected(const StripSelection &selection)
   }
 
   /* If we are here, the strip selection is dual handle. */
   const bool strip2_already_selected = ((selection.strip2->flag & SELECT) != 0);
   const int strip1_handle = selection.strip1->flag & (SEQ_RIGHTSEL | SEQ_LEFTSEL);
   const int strip2_handle = selection.strip2->flag & (SEQ_RIGHTSEL | SEQ_LEFTSEL);
   /* Handles must be selected in XOR fashion, with `strip1` matching `handle_clicked`. */
   const bool both_handles_selected = strip1_handle == selection.handle && strip2_handle != 0 &&
                                      strip1_handle != strip2_handle;
   return strip1_already_selected && strip2_already_selected && both_handles_selected;
 }
 
 static void sequencer_select_connected_strips(const StripSelection &selection)
 {
   blender::VectorSet<Strip *> sources;
   sources.add(selection.strip1);
   if (selection.strip2) {
     sources.add(selection.strip2);
   }
 
   for (Strip *source : sources) {
     blender::VectorSet<Strip *> connections = seq::connected_strips_get(source);
     for (Strip *connection : connections) {
       /* Copy selection settings exactly for connected strips. */
       connection->flag &= ~(STRIP_ALLSEL);
       connection->flag |= source->flag & (STRIP_ALLSEL);
     }
   }
 }
 
+static void sequencer_copy_handles_to_selected_strips(const StripSelection &selection,
+                                                      const VectorSet<Strip *> prev_selection)
+{
+  /* TODO(john): Dual handle propagation is not supported for now due to its complexity,
+   * but once we simplify selection assumptions in 5.0 we can add support for it. */
+  if (selection.strip2) {
+    return;
+  }
+
+  Strip *source = selection.strip1;
+  /* For left or right handle selection only, simply copy selection state. */
+  /* NOTE that this must be `ALLSEL` since `prev_selection` was deselected earlier. */
+  for (Strip *strip : prev_selection) {
+    strip->flag &= ~(STRIP_ALLSEL);
+    strip->flag |= source->flag & (STRIP_ALLSEL);
+  }
+}
+
 static void sequencer_select_strip_impl(const Editing *ed,
                                         Strip *strip,
                                         const eStripHandle handle_clicked,
                                         const bool extend,
                                         const bool deselect,
                                         const bool toggle)
 {
   const bool is_active = (ed->act_strip == strip);
 
   /* Exception for active strip handles. */
   if ((handle_clicked != STRIP_HANDLE_NONE) && (strip->flag & SELECT) && is_active && toggle) {
     if (handle_clicked == STRIP_HANDLE_LEFT) {
       strip->flag ^= SEQ_LEFTSEL;
     }
     else if (handle_clicked == STRIP_HANDLE_RIGHT) {
       strip->flag ^= SEQ_RIGHTSEL;
     }
     return;
   }
 
   /* Select strip. */
   /* Match object selection behavior. */
   int action = -1;
   if (extend) {
     action = 1;
   }
   else if (deselect) {
     action = 0;
   }
   else {
@@ -1277,89 +1295,110 @@ wmOperatorStatus sequencer_select_exec(bContext *C, wmOperator *op)
 
   /* On Alt selection, select the strip and bordering handles. */
   if (selection.strip1 && RNA_boolean_get(op->ptr, "linked_handle")) {
     if (!extend && !toggle) {
       deselect_all_strips(scene);
     }
     sequencer_select_linked_handle(C, selection.strip1, selection.handle);
     sequencer_select_do_updates(C, scene);
     sequencer_select_set_active(scene, selection.strip1);
     return OPERATOR_FINISHED;
   }
 
   const bool wait_to_deselect_others = RNA_boolean_get(op->ptr, "wait_to_deselect_others");
   const bool already_selected = element_already_selected(selection);
 
   SpaceSeq *sseq = CTX_wm_space_seq(C);
   if (selection.handle != STRIP_HANDLE_NONE && already_selected) {
     sseq->flag &= ~SPACE_SEQ_DESELECT_STRIP_HANDLE;
   }
   else {
     sseq->flag |= SPACE_SEQ_DESELECT_STRIP_HANDLE;
   }
   const bool ignore_connections = RNA_boolean_get(op->ptr, "ignore_connections");
 
   /* Clicking on already selected element falls on modal operation.
    * All strips are deselected on mouse button release unless extend mode is used. */
   if (already_selected && wait_to_deselect_others && !toggle && !ignore_connections) {
     return OPERATOR_RUNNING_MODAL;
   }
 
+  VectorSet<Strip *> copy_to;
+  /* True if the user selects either handle of a strip that is already selected, meaning that
+   * handles should be propagated to all currently selected strips. */
+  bool copy_handles_to_sel = (U.sequencer_editor_flag & USER_SEQ_ED_SIMPLE_TWEAKING) &&
+                             (selection.handle != STRIP_HANDLE_NONE) &&
+                             (selection.strip1->flag & SELECT);
+
+  /* TODO(john): Dual handle propagation is not supported for now due to its complexity,
+   * but once we simplify selection assumptions in 5.0 we can add support for it. */
+  copy_handles_to_sel &= (selection.strip2 == nullptr);
+
+  if (copy_handles_to_sel) {
+    copy_to = seq::query_selected_strips(seq::active_seqbase_get(scene->ed));
+    copy_to.remove(selection.strip1);
+    copy_to.remove_if([](Strip *strip) { return strip->type == STRIP_TYPE_EFFECT; });
+  }
+
   bool changed = false;
-  /* Deselect everything for now. NOTE that this condition runs for almost all clicks with no
+  /* Deselect everything for now. NOTE that this condition runs for almost every click with no
    * modifiers. `sequencer_select_strip_impl` expects this and will reselect any strips in
    * `selection`. */
   if (deselect_all ||
       (selection.strip1 && (extend == false && deselect == false && toggle == false)))
   {
     changed |= deselect_all_strips(scene);
   }
 
   /* Nothing to select, but strips might have been deselected, in which case we should update. */
   if (!selection.strip1) {
     if (changed) {
       sequencer_select_do_updates(C, scene);
     }
     return changed ? OPERATOR_FINISHED : OPERATOR_CANCELLED;
   }
 
   /* Do actual selection. */
   sequencer_select_strip_impl(ed, selection.strip1, selection.handle, extend, deselect, toggle);
   if (selection.strip2 != nullptr) {
     /* Invert handle selection for second strip. */
     eStripHandle strip2_handle_clicked = (selection.handle == STRIP_HANDLE_LEFT) ?
                                              STRIP_HANDLE_RIGHT :
                                              STRIP_HANDLE_LEFT;
     sequencer_select_strip_impl(
         ed, selection.strip2, strip2_handle_clicked, extend, deselect, toggle);
   }
 
+  if (copy_handles_to_sel) {
+    sequencer_copy_handles_to_selected_strips(selection, copy_to);
+  }
+
   if (!ignore_connections) {
     sequencer_select_connected_strips(selection);
   }
 
   sequencer_select_do_updates(C, scene);
   sequencer_select_set_active(scene, selection.strip1);
   return OPERATOR_FINISHED;
 }
 
 static wmOperatorStatus sequencer_select_invoke(bContext *C, wmOperator *op, const wmEvent *event)
 {
   const wmOperatorStatus retval = WM_generic_select_invoke(C, op, event);
   ARegion *region = CTX_wm_region(C);
   if (region && (region->regiontype == RGN_TYPE_PREVIEW)) {
     return WM_operator_flag_only_pass_through_on_press(retval, event);
   }
   return retval;
 }
 
 static std::string sequencer_select_get_name(wmOperatorType *ot, PointerRNA *ptr)
 {
   if (RNA_boolean_get(ptr, "ignore_connections")) {
     return CTX_IFACE_(BLT_I18NCONTEXT_OPERATOR_DEFAULT, "Select (Unconnected)");
   }
   if (RNA_boolean_get(ptr, "linked_time")) {
     return CTX_IFACE_(BLT_I18NCONTEXT_OPERATOR_DEFAULT, "Select (Linked Time)");
   }
   if (RNA_boolean_get(ptr, "linked_handle")) {
     return CTX_IFACE_(BLT_I18NCONTEXT_OPERATOR_DEFAULT, "Select (Linked Handle)");
   }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

bool handle_is_selected(const Strip *strip, const eStripHandle handle)
{
  return ((strip->flag & SEQ_LEFTSEL) && (handle == STRIP_HANDLE_LEFT)) ||
         ((strip->flag & SEQ_RIGHTSEL) && (handle == STRIP_HANDLE_RIGHT));
}

    return sequencer_retiming_key_select_exec(C, op, key, strip_key_owner);
  }

  /* We should only reach here if no retiming selection is happening. */
  if (was_retiming) {
    seq::retiming_selection_clear(ed);
    WM_event_add_notifier(C, NC_SCENE | ND_SEQUENCER, scene);
  }

  const bool extend = RNA_boolean_get(op->ptr, "extend");
  const bool deselect = RNA_boolean_get(op->ptr, "deselect");
  const bool deselect_all = RNA_boolean_get(op->ptr, "deselect_all");
  const bool toggle = RNA_boolean_get(op->ptr, "toggle");
  const bool center = RNA_boolean_get(op->ptr, "center");

  StripSelection selection;
  if (region->regiontype == RGN_TYPE_PREVIEW) {
    selection.strip1 = strip_select_from_preview(C, mouse_co.region, toggle, extend, center);
  }
  else {
    selection = pick_strip_and_handle(scene, v2d, mouse_co.view);
  }

  /* NOTE: `side_of_frame` and `linked_time` functionality is designed to be shared on one
   * keymap, therefore both properties can be true at the same time. */
  if (selection.strip1 && RNA_boolean_get(op->ptr, "linked_time")) {
    if (!extend && !toggle) {
      deselect_all_strips(scene);
    }

```

### The later fix (28ff392b190d0cff9fe0752dd781f6ffaaef2ad4, 66 days later): Fix: VSE: Copy to selected would interfere with dual handles
```
28ff392b190d0cff9fe0752dd781f6ffaaef2ad4
2025-07-24
Fix: VSE: Copy to selected would interfere with dual handles

After #139075, since dual handle translation always selects two strips
at a time, any later handle movement on one of the strips would affect
both, which is unintuitive and likely not what the user intended.

We can fix this for now by checking for strips that directly border one
another and removing them from the `copy_to` list.

But in the future, if we change selection logic so that strip and handle
selection states are mutually incompatible, we could also fix this by
making sure that dual handle tweaking only selects the handles and not
the strips themselves.

Pull Request: https://projects.blender.org/blender/blender/pulls/142916


diff --git a/source/blender/editors/space_sequencer/sequencer_select.cc b/source/blender/editors/space_sequencer/sequencer_select.cc
index 2910dc5a272..ff1756c7128 100644
--- a/source/blender/editors/space_sequencer/sequencer_select.cc
+++ b/source/blender/editors/space_sequencer/sequencer_select.cc
@@ -853,23 +853,48 @@ static void sequencer_select_connected_strips(const StripSelection &selection)
       connection->flag |= source->flag & (STRIP_ALLSEL);
     }
   }
 }
 
-static void sequencer_copy_handles_to_selected_strips(const StripSelection &selection,
-                                                      const VectorSet<Strip *> prev_selection)
+static void sequencer_copy_handles_to_selected_strips(const Scene *scene,
+                                                      const StripSelection &selection,
+                                                      VectorSet<Strip *> copy_to)
 {
   /* TODO(john): Dual handle propagation is not supported for now due to its complexity,
    * but once we simplify selection assumptions in 5.0 we can add support for it. */
   if (selection.strip2) {
     return;
   }
 
   Strip *source = selection.strip1;
-  /* For left or right handle selection only, simply copy selection state. */
-  /* NOTE that this must be `ALLSEL` since `prev_selection` was deselected earlier. */
-  for (Strip *strip : prev_selection) {
+  /* Test for neighboring strips in the `copy_to` list. If any border one another, remove them,
+   * since we don't want to mess with dual handles. */
+  blender::VectorSet<Strip *> test(copy_to);
+  test.add(source);
+  for (Strip *strip_a : test) {
+    for (Strip *strip_b : test) {
+      if (strip_a == strip_b || strip_a->channel != strip_b->channel) {
+        continue;
+      }
+
+      /* Don't copy left handle over to a `strip_b` that has `strip_a` directly on its left. */
+      if ((source->flag & SEQ_LEFTSEL) && (seq::time_right_handle_frame_get(scene, strip_a) ==
+                                           seq::time_left_handle_frame_get(scene, strip_b)))
+      {
+        copy_to.remove(strip_b);
+      }
+      /* Don't copy right handle over to a `strip_a` that has `strip_b` directly on its right. */
+      if ((source->flag & SEQ_RIGHTSEL) && (seq::time_right_handle_frame_get(scene, strip_a) ==
+                                            seq::time_left_handle_frame_get(scene, strip_b)))
+      {
+        copy_to.remove(strip_a);
+      }
+    }
+  }
+
+  for (Strip *strip : copy_to) {
+    /* NOTE that this can be `ALLSEL` since `prev_selection` was deselected earlier. */
     strip->flag &= ~STRIP_ALLSEL;
     strip->flag |= source->flag & STRIP_ALLSEL;
   }
 }
 
@@ -1304,11 +1329,11 @@ wmOperatorStatus sequencer_select_exec(bContext *C, wmOperator *op)
   copy_handles_to_sel &= (selection.strip2 == nullptr);
 
   if (copy_handles_to_sel) {
     copy_to = seq::query_selected_strips(seq::active_seqbase_get(scene->ed));
     copy_to.remove(selection.strip1);
-    copy_to.remove_if([](Strip *strip) { return strip->type == STRIP_TYPE_EFFECT; });
+    copy_to.remove_if([](Strip *strip) { return (strip->type & STRIP_TYPE_EFFECT); });
   }
 
   bool changed = false;
   /* Deselect everything for now. NOTE that this condition runs for almost every click with no
    * modifiers. `sequencer_select_strip_impl` expects this and will re-select any strips in
@@ -1337,11 +1362,11 @@ wmOperatorStatus sequencer_select_exec(bContext *C, wmOperator *op)
     sequencer_select_strip_impl(
         ed, selection.strip2, strip2_handle_clicked, extend, deselect, toggle);
   }
 
   if (copy_handles_to_sel) {
-    sequencer_copy_handles_to_selected_strips(selection, copy_to);
+    sequencer_copy_handles_to_selected_strips(scene, selection, copy_to);
   }
 
   if (!ignore_connections) {
     sequencer_select_connected_strips(selection);
   }

```


## base: f5472dc:mesh.cc

commit f5472dcebce37d16890ee10b4f2343896e7586cf (2023-09-04): Cleanup: Simplify Hydra SubMesh creation and removal
file: source/blender/io/usd/hydra/mesh.cc

### The change
```
diff --git a/source/blender/io/usd/hydra/mesh.cc b/source/blender/io/usd/hydra/mesh.cc
index b1207807d02..c735a8a361b 100644
--- a/source/blender/io/usd/hydra/mesh.cc
+++ b/source/blender/io/usd/hydra/mesh.cc
@@ -191,118 +191,105 @@ pxr::SdfPathVector MeshData::submesh_paths() const
   return ret;
 }
 
 void MeshData::write_materials()
 {
   const Object *object = (const Object *)id;
   for (int i = 0; i < submeshes_.size(); ++i) {
     SubMesh &m = submeshes_[i];
     const Material *mat = BKE_object_material_get_eval(const_cast<Object *>(object),
                                                        m.mat_index + 1);
     m.mat_data = get_or_create_material(mat);
   }
 }
 
 pxr::SdfPath MeshData::submesh_prim_id(int index) const
 {
   char name[16];
   SNPRINTF(name, "SM_%04d", index);
   return prim_id.AppendElementString(name);
 }
 
 const MeshData::SubMesh &MeshData::submesh(pxr::SdfPath const &id) const
 {
   int index;
   sscanf(id.GetName().c_str(), "SM_%d", &index);
   return submeshes_[index];
 }
 
 void MeshData::write_submeshes(const Mesh *mesh)
 {
-  submeshes_.clear();
-
-  /* Insert base submeshes */
-  const int mat_count = BKE_object_material_count_eval((const Object *)id);
-  for (int i = 0; i < std::max(mat_count, 1); ++i) {
-    SubMesh sm;
-    sm.mat_index = i;
-    submeshes_.push_back(sm);
+  submeshes_.reinitialize(BKE_object_material_count_eval(reinterpret_cast<const Object *>(id)));
+  for (const int i : submeshes_.index_range()) {
+    submeshes_[i].mat_index = i;
   }
 
   /* Fill submeshes data */
   const int *material_indices = BKE_mesh_material_indices(mesh);
 
   const Span<int> looptri_faces = mesh->looptri_faces();
   const Span<int> corner_verts = mesh->corner_verts();
   const Span<MLoopTri> looptris = mesh->looptris();
 
   Array<float3> corner_normals(mesh->totloop);
   BKE_mesh_calc_normals_split_ex(
       mesh, nullptr, reinterpret_cast<float(*)[3]>(corner_normals.data()));
 
   const float2 *uv_map = static_cast<const float2 *>(
       CustomData_get_layer(&mesh->loop_data, CD_PROP_FLOAT2));
 
   for (const int i : looptris.index_range()) {
     int mat_ind = material_indices ? material_indices[looptri_faces[i]] : 0;
     const MLoopTri &lt = looptris[i];
     SubMesh &sm = submeshes_[mat_ind];
 
     sm.face_vertex_counts.push_back(3);
     sm.face_vertex_indices.push_back(corner_verts[lt.tri[0]]);
     sm.face_vertex_indices.push_back(corner_verts[lt.tri[1]]);
     sm.face_vertex_indices.push_back(corner_verts[lt.tri[2]]);
 
     if (!corner_normals.is_empty()) {
       sm.normals.push_back(pxr::GfVec3f(&corner_normals[lt.tri[0]].x));
       sm.normals.push_back(pxr::GfVec3f(&corner_normals[lt.tri[1]].x));
       sm.normals.push_back(pxr::GfVec3f(&corner_normals[lt.tri[2]].x));
     }
 
     if (uv_map) {
       sm.uvs.push_back(pxr::GfVec2f(&uv_map[lt.tri[0]].x));
       sm.uvs.push_back(pxr::GfVec2f(&uv_map[lt.tri[1]].x));
       sm.uvs.push_back(pxr::GfVec2f(&uv_map[lt.tri[2]].x));
     }
   }
 
   /* Remove submeshes without faces */
-  for (auto it = submeshes_.begin(); it != submeshes_.end();) {
-    if (it->face_vertex_counts.empty()) {
-      it = submeshes_.erase(it);
-    }
-    else {
-      ++it;
-    }
-  }
-
-  if (submeshes_.empty()) {
+  submeshes_.remove_if([](const SubMesh &submesh) { return submesh.face_vertex_counts.empty(); });
+  if (submeshes_.is_empty()) {
     return;
   }
 
   pxr::VtVec3fArray vertices(mesh->totvert);
   const Span<float3> positions = mesh->vert_positions();
   MutableSpan(vertices.data(), vertices.size()).copy_from(positions.cast<pxr::GfVec3f>());
 
   if (submeshes_.size() == 1) {
     submeshes_[0].vertices = std::move(vertices);
   }
   else {
     /* Optimizing submeshes: getting only used vertices, rearranged indices */
     for (SubMesh &sm : submeshes_) {
       Vector<int> index_map(vertices.size(), 0);
       for (int &face_vertex_index : sm.face_vertex_indices) {
         const int v = face_vertex_index;
         if (index_map[v] == 0) {
           sm.vertices.push_back(vertices[v]);
           index_map[v] = sm.vertices.size();
         }
         face_vertex_index = index_map[v] - 1;
       }
     }
   }
 }
 
 void MeshData::update_prims()
 {
   auto &render_index = scene_delegate_->GetRenderIndex();
   int i;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

  else if (interpolation == pxr::HdInterpolationFaceVarying) {
    if (!submeshes_[0].normals.empty()) {
      primvars.emplace_back(
          pxr::HdTokens->normals, interpolation, pxr::HdPrimvarRoleTokens->normal);
    }
    if (!submeshes_[0].uvs.empty()) {
      primvars.emplace_back(
          pxr::tokens_->st, interpolation, pxr::HdPrimvarRoleTokens->textureCoordinate);
    }
  }

  Array<float3> corner_normals(mesh->totloop);
  BKE_mesh_calc_normals_split_ex(
      mesh, nullptr, reinterpret_cast<float(*)[3]>(corner_normals.data()));

  const float2 *uv_map = static_cast<const float2 *>(
      CustomData_get_layer(&mesh->loop_data, CD_PROP_FLOAT2));

  for (const int i : looptris.index_range()) {
    int mat_ind = material_indices ? material_indices[looptri_faces[i]] : 0;
    const MLoopTri &lt = looptris[i];
    SubMesh &sm = submeshes_[mat_ind];

    sm.face_vertex_counts.push_back(3);
    sm.face_vertex_indices.push_back(corner_verts[lt.tri[0]]);
    sm.face_vertex_indices.push_back(corner_verts[lt.tri[1]]);
    sm.face_vertex_indices.push_back(corner_verts[lt.tri[2]]);

    if (!corner_normals.is_empty()) {
      sm.normals.push_back(pxr::GfVec3f(&corner_normals[lt.tri[0]].x));
      sm.normals.push_back(pxr::GfVec3f(&corner_normals[lt.tri[1]].x));
      sm.normals.push_back(pxr::GfVec3f(&corner_normals[lt.tri[2]].x));
    }

    if (uv_map) {
      sm.uvs.push_back(pxr::GfVec2f(&uv_map[lt.tri[0]].x));
      sm.uvs.push_back(pxr::GfVec2f(&uv_map[lt.tri[1]].x));
      sm.uvs.push_back(pxr::GfVec2f(&uv_map[lt.tri[2]].x));
    }
  }

```

### The later fix (cc2198254f9bc0b839f4b657846e5e3d6ca6b2da, 4 days later): Fix #111988: Hydra render crash if object doesn't have material
```
cc2198254f9bc0b839f4b657846e5e3d6ca6b2da
2023-09-08
Fix #111988: Hydra render crash if object doesn't have material

Appeared after f5472dcebce3.

Pull Request: https://projects.blender.org/blender/blender/pulls/112128


diff --git a/source/blender/io/usd/hydra/mesh.cc b/source/blender/io/usd/hydra/mesh.cc
index c735a8a361b..ba566a30ce1 100644
--- a/source/blender/io/usd/hydra/mesh.cc
+++ b/source/blender/io/usd/hydra/mesh.cc
@@ -216,11 +216,12 @@ const MeshData::SubMesh &MeshData::submesh(pxr::SdfPath const &id) const
   return submeshes_[index];
 }
 
 void MeshData::write_submeshes(const Mesh *mesh)
 {
-  submeshes_.reinitialize(BKE_object_material_count_eval(reinterpret_cast<const Object *>(id)));
+  const int mat_count = BKE_object_material_count_eval(reinterpret_cast<const Object *>(id));
+  submeshes_.reinitialize(mat_count > 0 ? mat_count : 1);
   for (const int i : submeshes_.index_range()) {
     submeshes_[i].mat_index = i;
   }
 
   /* Fill submeshes data */

```


## base: 63e80e2:DNA_object_types.h

commit 63e80e271dd3f9f79fe3a85c10253ee6eea2ba4e (2010-01-12): Bugfix: drivers on constraint properties could get set to invalid when transforming, due to the evaluation of the object transform without constraints, and the driver not finding the property.
file: source/blender/makesdna/DNA_object_types.h

### The change
```
diff --git a/source/blender/makesdna/DNA_object_types.h b/source/blender/makesdna/DNA_object_types.h
index 8eb02b28331..2b4b0a7b612 100644
--- a/source/blender/makesdna/DNA_object_types.h
+++ b/source/blender/makesdna/DNA_object_types.h
@@ -307,60 +307,61 @@ extern Object workob;
 #define	OB_ARMATURE		25
 
 /* partype: first 4 bits: type */
 #define PARTYPE			15
 #define PAROBJECT		0
 #define PARCURVE		1
 #define PARKEY			2
 
 #define PARSKEL			4
 #define PARVERT1		5
 #define PARVERT3		6
 #define PARBONE			7
 #define PARSLOW			16
 
 /* (short) transflag */
 #define OB_OFFS_LOCAL		1
 	// XXX OB_QUAT was never used, but is now depreceated in favour of standard rotation handling...
 #define OB_QUAT				2
 #define OB_NEG_SCALE		4
 #define OB_DUPLI			(8+16+256+512+2048)
 #define OB_DUPLIFRAMES		8
 #define OB_DUPLIVERTS		16
 #define OB_DUPLIROT			32
 #define OB_DUPLINOSPEED		64
 #define OB_POWERTRACK		128
 #define OB_DUPLIGROUP		256
 #define OB_DUPLIFACES		512
 #define OB_DUPLIFACES_SCALE	1024
 #define OB_DUPLIPARTS		2048
 #define OB_RENDER_DUPLI		4096
+#define OB_NO_CONSTRAINTS	8096 /* runtime constraints disable */
 
 /* (short) ipoflag */
 	// XXX depreceated - old animation system crap
 #define OB_DRAWKEY			1
 #define OB_DRAWKEYSEL		2
 #define OB_OFFS_OB			4
 #define OB_OFFS_MAT			8
 #define OB_OFFS_VKEY		16
 #define OB_OFFS_PATH		32
 #define OB_OFFS_PARENT		64
 #define OB_OFFS_PARTICLE	128
 	/* get ipo from from action or not? */
 #define OB_ACTION_OB		256
 #define OB_ACTION_KEY		512
 	/* for stride edit */
 #define OB_DISABLE_PATH		1024
 
 #define OB_OFFS_PARENTADD	2048
 
 
 /* (short) trackflag / upflag */
 #define OB_POSX			0
 #define OB_POSY			1
 #define OB_POSZ			2
 #define OB_NEGX			3
 #define OB_NEGY			4
 #define OB_NEGZ			5
 
 /* gameflag in game.h */
 

```

### The later fix (dd59f4df90a39c79c72b3107bcc16eeb1af047a9, 2 days later): Fix mistake in recent commit, typed in wrong number for bitflag causing various issues with constraints and duplis.
```
dd59f4df90a39c79c72b3107bcc16eeb1af047a9
2010-01-14
Fix mistake in recent commit, typed in wrong number for bitflag causing various issues with constraints and duplis.



diff --git a/source/blender/makesdna/DNA_object_types.h b/source/blender/makesdna/DNA_object_types.h
index 2b4b0a7b612..dbb7294f108 100644
--- a/source/blender/makesdna/DNA_object_types.h
+++ b/source/blender/makesdna/DNA_object_types.h
@@ -332,11 +332,11 @@ extern Object workob;
 #define OB_DUPLIGROUP		256
 #define OB_DUPLIFACES		512
 #define OB_DUPLIFACES_SCALE	1024
 #define OB_DUPLIPARTS		2048
 #define OB_RENDER_DUPLI		4096
-#define OB_NO_CONSTRAINTS	8096 /* runtime constraints disable */
+#define OB_NO_CONSTRAINTS	8192 /* runtime constraints disable */
 
 /* (short) ipoflag */
 	// XXX depreceated - old animation system crap
 #define OB_DRAWKEY			1
 #define OB_DRAWKEYSEL		2

```


## base: 08731d7:DerivedMesh.cc

commit 08731d70bf667a7179a3ea4c29aa9d81b019d4ee (2022-04-27): Fix T96327: data transfer crash with GPU subdivision
file: source/blender/blenkernel/intern/DerivedMesh.cc

### The change
```
diff --git a/source/blender/blenkernel/intern/DerivedMesh.cc b/source/blender/blenkernel/intern/DerivedMesh.cc
index 8a0ad4b724b..a0ec99b1593 100644
--- a/source/blender/blenkernel/intern/DerivedMesh.cc
+++ b/source/blender/blenkernel/intern/DerivedMesh.cc
@@ -601,63 +601,69 @@ static void add_orco_mesh(Object *ob, BMEditMesh *em, Mesh *mesh, Mesh *mesh_orc
 
     memcpy(layerorco, orco, sizeof(float[3]) * totvert);
     if (free) {
       MEM_freeN(orco);
     }
   }
 }
 
 static bool mesh_has_modifier_final_normals(const Mesh *mesh_input,
                                             const CustomData_MeshMasks *final_datamask,
                                             Mesh *mesh_final)
 {
   /* Test if mesh has the required loop normals, in case an additional modifier
    * evaluation from another instance or from an operator requests it but the
    * initial normals were not loop normals. */
   const bool do_loop_normals = ((mesh_input->flag & ME_AUTOSMOOTH) != 0 ||
                                 (final_datamask->lmask & CD_MASK_NORMAL) != 0);
 
   return (!do_loop_normals || CustomData_has_layer(&mesh_final->ldata, CD_NORMAL));
 }
 
 static void mesh_calc_modifier_final_normals(const Mesh *mesh_input,
                                              const CustomData_MeshMasks *final_datamask,
                                              const bool sculpt_dyntopo,
                                              Mesh *mesh_final)
 {
   /* Compute normals. */
   const bool do_loop_normals = ((mesh_input->flag & ME_AUTOSMOOTH) != 0 ||
                                 (final_datamask->lmask & CD_MASK_NORMAL) != 0);
 
+  /* Needed as `final_datamask` is not preserved outside modifier stack evaluation. */
+  mesh_final->runtime.subsurf_do_loop_normals = do_loop_normals;
+
   if (do_loop_normals) {
-    /* Compute loop normals (NOTE: will compute poly and vert normals as well, if needed!). */
-    BKE_mesh_calc_normals_split(mesh_final);
+    /* Compute loop normals (NOTE: will compute poly and vert normals as well, if needed!). In case
+     * of deferred CPU subdivision, this will be computed when the wrapper is generated. */
+    if (mesh_final->runtime.subsurf_resolution != 0) {
+      BKE_mesh_calc_normals_split(mesh_final);
+    }
   }
   else {
     if (sculpt_dyntopo == false) {
       /* without this, drawing ngon tri's faces will show ugly tessellated face
        * normals and will also have to calculate normals on the fly, try avoid
        * this where possible since calculating polygon normals isn't fast,
        * note that this isn't a problem for subsurf (only quads) or editmode
        * which deals with drawing differently. */
       BKE_mesh_ensure_normals_for_display(mesh_final);
     }
 
     /* Some modifiers, like data-transfer, may generate those data as temp layer,
      * we do not want to keep them, as they are used by display code when available
      * (i.e. even if autosmooth is disabled). */
     if (CustomData_has_layer(&mesh_final->ldata, CD_NORMAL)) {
       CustomData_free_layers(&mesh_final->ldata, CD_NORMAL, mesh_final->totloop);
     }
   }
 }
 
 /* Does final touches to the final evaluated mesh, making sure it is perfectly usable.
  *
  * This is needed because certain information is not passed along intermediate meshes allocated
  * during stack evaluation.
  */
 static void mesh_calc_finalize(const Mesh *mesh_input, Mesh *mesh_eval)
 {
   /* Make sure the name is the same. This is because mesh allocation from template does not
    * take care of naming. */
   BLI_strncpy(mesh_eval->id.name, mesh_input->id.name, sizeof(mesh_eval->id.name));
@@ -1247,63 +1253,68 @@ bool editbmesh_modifier_is_enabled(const Scene *scene,
                                    ModifierData *md,
                                    bool has_prev_mesh)
 {
   const ModifierTypeInfo *mti = BKE_modifier_get_info((ModifierType)md->type);
   const int required_mode = eModifierMode_Realtime | eModifierMode_Editmode;
 
   if (!BKE_modifier_is_enabled(scene, md, required_mode)) {
     return false;
   }
 
   if ((mti->flags & eModifierTypeFlag_RequiresOriginalData) && has_prev_mesh) {
     BKE_modifier_set_error(ob, md, "Modifier requires original data, bad stack position");
     return false;
   }
 
   return true;
 }
 
 static void editbmesh_calc_modifier_final_normals(Mesh *mesh_final,
                                                   const CustomData_MeshMasks *final_datamask)
 {
   if (mesh_final->runtime.wrapper_type != ME_WRAPPER_TYPE_MDATA) {
     /* Generated at draw time. */
     mesh_final->runtime.wrapper_type_finalize = (1 << mesh_final->runtime.wrapper_type);
     return;
   }
 
   const bool do_loop_normals = ((mesh_final->flag & ME_AUTOSMOOTH) != 0 ||
                                 (final_datamask->lmask & CD_MASK_NORMAL) != 0);
 
+  mesh_final->runtime.subsurf_do_loop_normals = do_loop_normals;
+
   if (do_loop_normals) {
-    /* Compute loop normals */
-    BKE_mesh_calc_normals_split(mesh_final);
+    /* Compute loop normals. In case of deferred CPU subdivision, this will be computed when the
+     * wrapper is generated. */
+    if (mesh_final->runtime.subsurf_resolution != 0) {
+      BKE_mesh_calc_normals_split(mesh_final);
+    }
   }
   else {
     /* Same as mesh_calc_modifiers. If using loop normals, poly nors have already been computed. */
     BKE_mesh_ensure_normals_for_display(mesh_final);
 
     /* Some modifiers, like data-transfer, may generate those data, we do not want to keep them,
      * as they are used by display code when available (i.e. even if autosmooth is disabled). */
     if (CustomData_has_layer(&mesh_final->ldata, CD_NORMAL)) {
       CustomData_free_layers(&mesh_final->ldata, CD_NORMAL, mesh_final->totloop);
     }
   }
 }
 
 static void editbmesh_calc_modifiers(struct Depsgraph *depsgraph,
                                      const Scene *scene,
                                      Object *ob,
                                      BMEditMesh *em_input,
                                      const CustomData_MeshMasks *dataMask,
                                      /* return args */
                                      Mesh **r_cage,
                                      Mesh **r_final,
                                      GeometrySet **r_geometry_set)
 {
   /* Input and final mesh. Final mesh is only created the moment the first
    * constructive modifier is executed, or a deform modifier needs normals
    * or certain data layers. */
   Mesh *mesh_input = (Mesh *)ob->data;
   Mesh *mesh_final = nullptr;
   Mesh *mesh_cage = nullptr;
   /* This geometry set contains the non-mesh data that might be generated by modifiers. */


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return BKE_mesh_orco_verts_get(ob);
  }
  if (layer == CD_CLOTH_ORCO) {
    /* apply shape key for cloth, this should really be solved
     * by a more flexible customdata system, but not simple */
    if (!em) {
      ClothModifierData *clmd = (ClothModifierData *)BKE_modifiers_findby_type(
          ob, eModifierType_Cloth);
      if (clmd) {
        KeyBlock *kb = BKE_keyblock_from_key(BKE_key_from_object(ob),
                                             clmd->sim_parms->shapekey_rest);

        if (kb && kb->data) {
          return (float(*)[3])kb->data;
        }
      }
    }

bool editbmesh_modifier_is_enabled(const Scene *scene,
                                   const Object *ob,
                                   ModifierData *md,
                                   bool has_prev_mesh)
{
  const ModifierTypeInfo *mti = BKE_modifier_get_info((ModifierType)md->type);
  const int required_mode = eModifierMode_Realtime | eModifierMode_Editmode;

  if (!BKE_modifier_is_enabled(scene, md, required_mode)) {
    return false;
  }

  if ((mti->flags & eModifierTypeFlag_RequiresOriginalData) && has_prev_mesh) {
    BKE_modifier_set_error(ob, md, "Modifier requires original data, bad stack position");
    return false;
  }

  return true;
}

```

### The later fix (69a720abb0d7ca3e41eda927f919909576bfa972, 0 days later): Fix broken obj tests from earlier commit
```
69a720abb0d7ca3e41eda927f919909576bfa972
2022-04-27
Fix broken obj tests from earlier commit

rB08731d70bf66 was not properly checking if subdivision needs to be
evaluated on the CPU.

Thanks Ray Molenkamp for noticing.


diff --git a/source/blender/blenkernel/intern/DerivedMesh.cc b/source/blender/blenkernel/intern/DerivedMesh.cc
index a0ec99b1593..7ca76e72839 100644
--- a/source/blender/blenkernel/intern/DerivedMesh.cc
+++ b/source/blender/blenkernel/intern/DerivedMesh.cc
@@ -632,11 +632,11 @@ static void mesh_calc_modifier_final_normals(const Mesh *mesh_input,
   mesh_final->runtime.subsurf_do_loop_normals = do_loop_normals;
 
   if (do_loop_normals) {
     /* Compute loop normals (NOTE: will compute poly and vert normals as well, if needed!). In case
      * of deferred CPU subdivision, this will be computed when the wrapper is generated. */
-    if (mesh_final->runtime.subsurf_resolution != 0) {
+    if (mesh_final->runtime.subsurf_resolution == 0) {
       BKE_mesh_calc_normals_split(mesh_final);
     }
   }
   else {
     if (sculpt_dyntopo == false) {
@@ -1283,11 +1283,11 @@ static void editbmesh_calc_modifier_final_normals(Mesh *mesh_final,
   mesh_final->runtime.subsurf_do_loop_normals = do_loop_normals;
 
   if (do_loop_normals) {
     /* Compute loop normals. In case of deferred CPU subdivision, this will be computed when the
      * wrapper is generated. */
-    if (mesh_final->runtime.subsurf_resolution != 0) {
+    if (mesh_final->runtime.subsurf_resolution == 0) {
       BKE_mesh_calc_normals_split(mesh_final);
     }
   }
   else {
     /* Same as mesh_calc_modifiers. If using loop normals, poly nors have already been computed. */

```


## base: 884ef23:object_dupli.cc

commit 884ef238c0d649e888c75ab4a241a469df51e6d2 (2025-05-04): Fix #136397: Line Art: Skip dupli objects with `include_objects`
file: source/blender/blenkernel/intern/object_dupli.cc

### The change
```
diff --git a/source/blender/blenkernel/intern/object_dupli.cc b/source/blender/blenkernel/intern/object_dupli.cc
index 9174284e24c..0e0e2f6bade 100644
--- a/source/blender/blenkernel/intern/object_dupli.cc
+++ b/source/blender/blenkernel/intern/object_dupli.cc
@@ -1,209 +1,219 @@
 /* SPDX-FileCopyrightText: 2001-2002 NaN Holding BV. All rights reserved.
  *
  * SPDX-License-Identifier: GPL-2.0-or-later */
 
 /** \file
  * \ingroup bke
  */
 
 #include <climits>
 #include <cstddef>
 #include <cstdlib>
 #include <iostream>
 
 #include <fmt/format.h>
 
 #include "MEM_guardedalloc.h"
 
 #include "BLI_listbase.h"
 #include "BLI_math_vector.h"
 #include "BLI_string_utf8.h"
 
 #include "BLI_array.hh"
 #include "BLI_math_geom.h"
 #include "BLI_math_matrix.h"
 #include "BLI_math_rotation.h"
 #include "BLI_math_vector.hh"
 #include "BLI_rand.h"
+#include "BLI_set.hh"
 #include "BLI_span.hh"
 #include "BLI_string_ref.hh"
 #include "BLI_vector.hh"
 
 #include "DNA_collection_types.h"
 #include "DNA_curves_types.h"
 #include "DNA_grease_pencil_types.h"
 #include "DNA_mesh_types.h"
 #include "DNA_modifier_types.h"
 #include "DNA_pointcloud_types.h"
 #include "DNA_scene_types.h"
 #include "DNA_volume_types.h"
 
 #include "BKE_collection.hh"
 #include "BKE_duplilist.hh"
 #include "BKE_editmesh.hh"
 #include "BKE_editmesh_cache.hh"
 #include "BKE_geometry_set.hh"
 #include "BKE_geometry_set_instances.hh"
 #include "BKE_global.hh"
 #include "BKE_idprop.hh"
 #include "BKE_instances.hh"
 #include "BKE_main.hh"
 #include "BKE_mesh.hh"
 #include "BKE_object.hh"
 #include "BKE_object_types.hh"
 #include "BKE_particle.h"
 #include "BKE_vfont.hh"
 
 #include "DEG_depsgraph.hh"
 #include "DEG_depsgraph_query.hh"
 
 #include "BLI_hash.h"
 #include "DNA_world_types.h"
 
 #include "NOD_geometry_nodes_log.hh"
 #include "RNA_access.hh"
 #include "RNA_path.hh"
 #include "RNA_prototypes.hh"
 
 #include "MOD_nodes.hh"
 
 using blender::Array;
 using blender::float2;
 using blender::float3;
 using blender::float4x4;
+using blender::Set;
 using blender::Span;
 using blender::Vector;
 using blender::bke::GeometrySet;
 using blender::bke::InstanceReference;
 using blender::bke::Instances;
 namespace geo_log = blender::nodes::geo_eval_log;
 
 /* -------------------------------------------------------------------- */
 /** \name Internal Duplicate Context
  * \{ */
 
 static constexpr short GEOMETRY_SET_DUPLI_GENERATOR_TYPE = 1;
 
 struct DupliContext {
   Depsgraph *depsgraph;
   /** XXX child objects are selected from this group if set, could be nicer. */
   Collection *collection;
   /** Only to check if the object is in edit-mode. */
   Object *obedit;
 
   Scene *scene;
   /** Root parent object at the scene level. */
   Object *root_object;
   /** Immediate parent object in the context. */
   Object *object;
   float space_mat[4][4];
   /**
    * Index of the top-level instance that contains this context or -1 when unused.
    * This is an index into the instances component of #preview_base_geometry.
    */
   int preview_instance_index;
   /**
    * Top level geometry set that is previewed.
    */
   const GeometrySet *preview_base_geometry;
 
   /**
    * A stack that contains all the "parent" objects of a particular instance when recursive
    * instancing is used. This is used to prevent objects from instancing themselves accidentally.
    * Use a vector instead of a stack because we want to use the #contains method.
    */
   Vector<Object *> *instance_stack;
 
   /**
    * Older code relies on the "dupli generator type" for various visibility or processing
    * decisions. However, new code uses geometry instances in places that weren't using the dupli
    * system previously. To fix this, keep track of the last dupli generator type that wasn't a
    * geometry set instance.
    */
   Vector<short> *dupli_gen_type_stack;
 
+  /**
+   * If not null, then only instance objects that are in this set.
+   */
+  Set<const Object *> *include_objects;
+
   int persistent_id[MAX_DUPLI_RECUR];
   int64_t instance_idx[MAX_DUPLI_RECUR];
   const GeometrySet *instance_data[MAX_DUPLI_RECUR];
   int level;
 
   const struct DupliGenerator *gen;
 
   /** Result containers. */
   ListBase *duplilist; /* Legacy doubly-linked list. */
 };
 
 struct DupliGenerator {
   /** Duplicator Type, see members of #OB_DUPLI. */
   short type;
   void (*make_duplis)(const DupliContext *ctx);
 };
 
 static const DupliGenerator *get_dupli_generator(const DupliContext *ctx);
 
 /**
  * Create initial context for root object.
  */
 static void init_context(DupliContext *r_ctx,
                          Depsgraph *depsgraph,
                          Scene *scene,
                          Object *ob,
                          const float space_mat[4][4],
+                         blender::Set<const Object *> *include_objects,
                          Vector<Object *> &instance_stack,
                          Vector<short> &dupli_gen_type_stack)
 {
   r_ctx->depsgraph = depsgraph;
   r_ctx->scene = scene;
   r_ctx->collection = nullptr;
 
   r_ctx->root_object = ob;
   r_ctx->object = ob;
   r_ctx->obedit = OBEDIT_FROM_OBACT(ob);
   r_ctx->instance_stack = &instance_stack;
   r_ctx->dupli_gen_type_stack = &dupli_gen_type_stack;
   if (space_mat) {
     copy_m4_m4(r_ctx->space_mat, space_mat);
   }
   else {
     unit_m4(r_ctx->space_mat);
   }
   r_ctx->level = 0;
 
   r_ctx->gen = get_dupli_generator(r_ctx);
   if (r_ctx->gen && r_ctx->gen->type != GEOMETRY_SET_DUPLI_GENERATOR_TYPE) {
     r_ctx->dupli_gen_type_stack->append(r_ctx->gen->type);
   }
 
   r_ctx->duplilist = nullptr;
   r_ctx->preview_instance_index = -1;
   r_ctx->preview_base_geometry = nullptr;
+
+  r_ctx->include_objects = include_objects;
 }
 
 /**
  * Create sub-context for recursive duplis.
  */
 static bool copy_dupli_context(DupliContext *r_ctx,
                                const DupliContext *ctx,
                                Object *ob,
                                const float mat[4][4],
                                int index,
                                const GeometrySet *geometry = nullptr,
                                int64_t instance_index = 0)
 {
   *r_ctx = *ctx;
 
   /* XXX annoying, previously was done by passing an ID* argument,
    * this at least is more explicit. */
   if (ctx->gen && ctx->gen->type == OB_DUPLICOLLECTION) {
     r_ctx->collection = ctx->object->instance_collection;
   }
 
   r_ctx->object = ob;
   r_ctx->instance_stack = ctx->instance_stack;
   if (mat) {
     mul_m4_m4m4(r_ctx->space_mat, (float(*)[4])ctx->space_mat, mat);
   }
   r_ctx->persistent_id[r_ctx->level] = index;
   r_ctx->instance_idx[r_ctx->level] = instance_index;
   r_ctx->instance_data[r_ctx->level] = geometry;
   ++r_ctx->level;
@@ -508,71 +518,79 @@ static const Mesh *mesh_data_from_duplicator_object(Object *ob,
     mesh_eval = BKE_object_get_evaluated_mesh(ob);
   }
   return mesh_eval;
 }
 
 /** \} */
 
 /* -------------------------------------------------------------------- */
 /** \name Dupli-Collection Implementation (#OB_DUPLICOLLECTION)
  * \{ */
 
 static void make_duplis_collection(const DupliContext *ctx)
 {
   Object *ob = ctx->object;
   Collection *collection;
   float collection_mat[4][4];
 
   if (ob->instance_collection == nullptr) {
     return;
   }
   collection = ob->instance_collection;
 
   /* Combine collection offset and `obmat`. */
   unit_m4(collection_mat);
   sub_v3_v3(collection_mat[3], collection->instance_offset);
   mul_m4_m4m4(collection_mat, ob->object_to_world().ptr(), collection_mat);
   /* Don't access 'ob->object_to_world().ptr()' from now on. */
 
   eEvaluationMode mode = DEG_get_mode(ctx->depsgraph);
   FOREACH_COLLECTION_VISIBLE_OBJECT_RECURSIVE_BEGIN (collection, cob, mode) {
-    if (cob != ob) {
-      float mat[4][4];
+    if (cob == ob) {
+      continue;
+    }
 
-      /* Collection dupli-offset, should apply after everything else. */
-      mul_m4_m4m4(mat, collection_mat, cob->object_to_world().ptr());
+    if (ctx->include_objects) {
+      if (!ctx->include_objects->contains(cob)) {
+        continue;
+      }
+    }
 
-      make_dupli(ctx, cob, mat, _base_id);
+    float mat[4][4];
 
-      /* Recursion. */
-      make_recursive_duplis(ctx, cob, collection_mat, _base_id);
-    }
+    /* Collection dupli-offset, should apply after everything else. */
+    mul_m4_m4m4(mat, collection_mat, cob->object_to_world().ptr());
+
+    make_dupli(ctx, cob, mat, _base_id);
+
+    /* Recursion. */
+    make_recursive_duplis(ctx, cob, collection_mat, _base_id);
   }
   FOREACH_COLLECTION_VISIBLE_OBJECT_RECURSIVE_END;
 }
 
 static const DupliGenerator gen_dupli_collection = {
     /*type*/ OB_DUPLICOLLECTION,
     /*make_duplis*/ make_duplis_collection};
 
 /** \} */
 
 /* -------------------------------------------------------------------- */
 /** \name Dupli-Vertices Implementation (#OB_DUPLIVERTS for Geometry)
  * \{ */
 
 /** Values shared between different mesh types. */
 struct VertexDupliData_Params {
   /**
    * It's important we use this context instead of the `ctx` passed into #make_child_duplis
    * since these won't match in the case of recursion.
    */
   const DupliContext *ctx;
 
   bool use_rotation;
 };
 
 struct VertexDupliData_Mesh {
   VertexDupliData_Params params;
 
   int totvert;
   Span<float3> vert_positions;
@@ -1757,125 +1775,131 @@ static const DupliGenerator *get_dupli_generator(const DupliContext *ctx)
       return &gen_dupli_geometry_set;
     }
   }
 
   if (transflag & OB_DUPLIPARTS) {
     return &gen_dupli_particles;
   }
   if (transflag & OB_DUPLIVERTS) {
     if (ctx->object->type == OB_MESH) {
       return &gen_dupli_verts;
     }
   }
   else if (transflag & OB_DUPLIFACES) {
     if (ctx->object->type == OB_MESH) {
       return &gen_dupli_faces;
     }
   }
   else if (transflag & OB_DUPLICOLLECTION) {
     return &gen_dupli_collection;
   }
 
   return nullptr;
 }
 
 /** \} */
 
 /* -------------------------------------------------------------------- */
 /** \name Dupli-Container Implementation
  * \{ */
 
-ListBase *object_duplilist(Depsgraph *depsgraph, Scene *sce, Object *ob)
+ListBase *object_duplilist(Depsgraph *depsgraph,
+                           Scene *sce,
+                           Object *ob,
+                           Set<const Object *> *include_objects)
 {
   ListBase *duplilist = MEM_callocN<ListBase>("duplilist");
   DupliContext ctx;
   Vector<Object *> instance_stack;
   Vector<short> dupli_gen_type_stack({0});
   instance_stack.append(ob);
-  init_context(&ctx, depsgraph, sce, ob, nullptr, instance_stack, dupli_gen_type_stack);
+  init_context(
+      &ctx, depsgraph, sce, ob, nullptr, include_objects, instance_stack, dupli_gen_type_stack);
   if (ctx.gen) {
     ctx.duplilist = duplilist;
     ctx.gen->make_duplis(&ctx);
   }
 
   return duplilist;
 }
 
 ListBase *object_duplilist_preview(Depsgraph *depsgraph,
                                    Scene *sce,
                                    Object *ob_eval,
                                    const ViewerPath *viewer_path)
 {
   ListBase *duplilist = MEM_callocN<ListBase>("duplilist");
   DupliContext ctx;
   Vector<Object *> instance_stack;
   Vector<short> dupli_gen_type_stack({0});
   instance_stack.append(ob_eval);
-  init_context(&ctx, depsgraph, sce, ob_eval, nullptr, instance_stack, dupli_gen_type_stack);
+  init_context(
+      &ctx, depsgraph, sce, ob_eval, nullptr, nullptr, instance_stack, dupli_gen_type_stack);
   ctx.duplilist = duplilist;
 
   Object *ob_orig = DEG_get_original(ob_eval);
 
   LISTBASE_FOREACH (ModifierData *, md_orig, &ob_orig->modifiers) {
     if (md_orig->type != eModifierType_Nodes) {
       continue;
     }
     NodesModifierData *nmd_orig = reinterpret_cast<NodesModifierData *>(md_orig);
     if (!nmd_orig->runtime->eval_log) {
       continue;
     }
     if (const geo_log::ViewerNodeLog *viewer_log =
             geo_log::GeoModifierLog::find_viewer_node_log_for_path(*viewer_path))
     {
       ctx.preview_base_geometry = &viewer_log->geometry;
       make_duplis_geometry_set_impl(&ctx,
                                     viewer_log->geometry,
                                     ob_eval->object_to_world().ptr(),
                                     true,
                                     ob_eval->type == OB_CURVES);
     }
   }
   return duplilist;
 }
 
 blender::bke::Instances object_duplilist_legacy_instances(Depsgraph &depsgraph,
                                                           Scene &scene,
                                                           Object &ob)
 {
   using namespace blender;
 
   ListBase *duplilist = MEM_callocN<ListBase>("duplilist");
   DupliContext ctx;
   Vector<Object *> instance_stack({&ob});
   Vector<short> dupli_gen_type_stack({0});
 
-  init_context(&ctx, &depsgraph, &scene, &ob, nullptr, instance_stack, dupli_gen_type_stack);
+  init_context(
+      &ctx, &depsgraph, &scene, &ob, nullptr, nullptr, instance_stack, dupli_gen_type_stack);
   if (ctx.gen == &gen_dupli_geometry_set) {
     /* These are not legacy instances. */
     return {};
   }
   if (ctx.gen) {
     ctx.duplilist = duplilist;
     ctx.gen->make_duplis(&ctx);
   }
   const bool is_particle_duplis = ctx.gen == &gen_dupli_particles;
   /* Particle instances are on the second level, because the first level is the particle system
    * itself. */
   const int level_to_use = is_particle_duplis ? 1 : 0;
 
   Vector<DupliObject *> top_level_duplis;
   LISTBASE_FOREACH (DupliObject *, dob, duplilist) {
     BLI_assert(dob->ob != &ob);
     /* We only need the top level instances in the end, because when #Instances references an
      * object, it implicitly also references all instances of that object. */
     if (dob->level == level_to_use) {
       top_level_duplis.append(dob);
     }
   }
 
   bke::Instances top_level_instances;
   const float4x4 &world_to_object = ob.world_to_object();
 
   VectorSet<Object *> referenced_objects;
   const int instances_num = top_level_duplis.size();
   top_level_instances.resize(instances_num);
   MutableSpan<float4x4> instances_transforms = top_level_instances.transforms_for_write();


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

  else if (transflag & OB_DUPLICOLLECTION) {
    return &gen_dupli_collection;
  }

  Vector<short> dupli_gen_type_stack({0});
  instance_stack.append(ob);
  init_context(
      &ctx, depsgraph, sce, ob, nullptr, include_objects, instance_stack, dupli_gen_type_stack);
  if (ctx.gen) {
    ctx.duplilist = duplilist;
    ctx.gen->make_duplis(&ctx);
  }

  Vector<short> dupli_gen_type_stack({0});
  instance_stack.append(ob_eval);
  init_context(
      &ctx, depsgraph, sce, ob_eval, nullptr, nullptr, instance_stack, dupli_gen_type_stack);
  ctx.duplilist = duplilist;

  Object *ob_orig = DEG_get_original(ob_eval);

  LISTBASE_FOREACH (ModifierData *, md_orig, &ob_orig->modifiers) {
    if (md_orig->type != eModifierType_Nodes) {
      continue;
    }
    NodesModifierData *nmd_orig = reinterpret_cast<NodesModifierData *>(md_orig);
    if (!nmd_orig->runtime->eval_log) {
      continue;
    }
    if (const geo_log::ViewerNodeLog *viewer_log =
            geo_log::GeoModifierLog::find_viewer_node_log_for_path(*viewer_path))
    {
      ctx.preview_base_geometry = &viewer_log->geometry;
      make_duplis_geometry_set_impl(&ctx,
                                    viewer_log->geometry,
                                    ob_eval->object_to_world().ptr(),
                                    true,
                                    ob_eval->type == OB_CURVES);
    }
  }

  Vector<short> dupli_gen_type_stack({0});

  init_context(
      &ctx, &depsgraph, &scene, &ob, nullptr, nullptr, instance_stack, dupli_gen_type_stack);
  if (ctx.gen == &gen_dupli_geometry_set) {
    /* These are not legacy instances. */
    return {};
  }

```

### The later fix (f87c821b9659756bdfa33f0124ce0e95cc441c84, 38 days later): Fix #140082: Line Art: Use original object id to check dupli objects
```
f87c821b9659756bdfa33f0124ce0e95cc441c84
2025-06-11
Fix #140082: Line Art: Use original object id to check dupli objects

In 884ef238c0 line art added a safe guard in depsgraph iterator to
properly handle dupli-objects, but it should check original objects id
for inclusion instead of evaluated objects. Now dupli-objects will show
up correctly.

Pull Request: https://projects.blender.org/blender/blender/pulls/140095


diff --git a/source/blender/blenkernel/intern/object_dupli.cc b/source/blender/blenkernel/intern/object_dupli.cc
index eafab0b8f92..0dfc776049d 100644
--- a/source/blender/blenkernel/intern/object_dupli.cc
+++ b/source/blender/blenkernel/intern/object_dupli.cc
@@ -548,11 +548,13 @@ static void make_duplis_collection(const DupliContext *ctx)
     if (cob == ob) {
       continue;
     }
 
     if (ctx->include_objects) {
-      if (!ctx->include_objects->contains(cob)) {
+      Object *original_object = cob->id.orig_id ? reinterpret_cast<Object *>(cob->id.orig_id) :
+                                                  cob;
+      if (!ctx->include_objects->contains(original_object)) {
         continue;
       }
     }
 
     float mat[4][4];

```


## base: a700c90:asset_shelf.cc

commit a700c90ec395ddf7a2769a8da5640fc19ca37630 (2024-05-03): Asset Shelf: Add callback to get active asset
file: source/blender/editors/asset/intern/asset_shelf.cc

### The change
```
diff --git a/source/blender/editors/asset/intern/asset_shelf.cc b/source/blender/editors/asset/intern/asset_shelf.cc
index 6c992f34075..b7c839542fd 100644
--- a/source/blender/editors/asset/intern/asset_shelf.cc
+++ b/source/blender/editors/asset/intern/asset_shelf.cc
@@ -224,60 +224,63 @@ static bool asset_shelf_space_poll(const bContext *C, const SpaceLink *space_lin
       return true;
     }
   }
 
   return false;
 }
 
 bool regions_poll(const RegionPollParams *params)
 {
   return asset_shelf_space_poll(params->context,
                                 static_cast<SpaceLink *>(params->area->spacedata.first));
 }
 
 static void asset_shelf_region_listen(const wmRegionListenerParams *params)
 {
   ARegion *region = params->region;
   const wmNotifier *wmn = params->notifier;
 
   switch (wmn->category) {
     case NC_SPACE:
       if (wmn->data == ND_REGIONS_ASSET_SHELF) {
         ED_region_tag_redraw(region);
       }
       break;
     case NC_SCENE:
       /* Asset shelf polls typically check the mode. */
       if (ELEM(wmn->data, ND_MODE)) {
         ED_region_tag_redraw(region);
       }
       break;
+    case NC_ASSET:
+      ED_region_tag_redraw(region);
+      break;
   }
 }
 
 void region_listen(const wmRegionListenerParams *params)
 {
   if (list::listen(params->notifier)) {
     ED_region_tag_redraw_no_rebuild(params->region);
   }
   /* If the asset list didn't catch the notifier, let the region itself listen. */
   else {
     asset_shelf_region_listen(params);
   }
 }
 
 void region_init(wmWindowManager *wm, ARegion *region)
 {
   /* Region-data should've been created by a previously called #region_before_redraw(). */
   RegionAssetShelf *shelf_regiondata = RegionAssetShelf::get_from_asset_shelf_region(*region);
   BLI_assert_msg(
       shelf_regiondata,
       "Region-data should've been created by a previously called `region_before_redraw()`.");
 
   AssetShelf *active_shelf = shelf_regiondata->active_shelf;
 
   UI_view2d_region_reinit(&region->v2d, V2D_COMMONVIEW_PANELS_UI, region->winx, region->winy);
 
   wmKeyMap *keymap = WM_keymap_ensure(
       wm->defaultconf, "View2D Buttons List", SPACE_EMPTY, RGN_TYPE_WINDOW);
   WM_event_add_keymap_handler(&region->handlers, keymap);
 
@@ -585,61 +588,61 @@ int context(const bContext *C, const char *member, bContextDataResult *result)
   }
 
   bScreen *screen = CTX_wm_screen(C);
 
   if (CTX_data_equals(member, "asset_shelf")) {
     AssetShelf *active_shelf = active_shelf_from_area(CTX_wm_area(C));
     if (!active_shelf) {
       return CTX_RESULT_NO_DATA;
     }
 
     CTX_data_pointer_set(result, &screen->id, &RNA_AssetShelf, active_shelf);
     return CTX_RESULT_OK;
   }
 
   if (CTX_data_equals(member, "asset_library_reference")) {
     AssetShelf *active_shelf = active_shelf_from_area(CTX_wm_area(C));
     if (!active_shelf) {
       return CTX_RESULT_NO_DATA;
     }
 
     CTX_data_pointer_set(result,
                          &screen->id,
                          &RNA_AssetLibraryReference,
                          &active_shelf->settings.asset_library_reference);
     return CTX_RESULT_OK;
   }
 
   /* XXX hack. Get the asset from the active item, but needs to be the file... */
   if (CTX_data_equals(member, "active_file")) {
     const ARegion *region = CTX_wm_region(C);
-    const uiBut *but = UI_region_views_find_active_item_but(region);
+    const uiBut *but = UI_region_views_find_mouse_over_but(CTX_wm_window(C), region);
     if (!but) {
       return CTX_RESULT_NO_DATA;
     }
 
     const bContextStore *but_context = UI_but_context_get(but);
     if (!but_context) {
       return CTX_RESULT_NO_DATA;
     }
 
     const PointerRNA *file_ptr = CTX_store_ptr_lookup(
         but_context, "active_file", &RNA_FileSelectEntry);
     if (!file_ptr) {
       return CTX_RESULT_NO_DATA;
     }
 
     CTX_data_pointer_set_ptr(result, file_ptr);
     return CTX_RESULT_OK;
   }
 
   return CTX_RESULT_MEMBER_NOT_FOUND;
 }
 
 static PointerRNA active_shelf_ptr_from_context(const bContext *C)
 {
   return CTX_data_pointer_get_type(C, "asset_shelf", &RNA_AssetShelf);
 }
 
 AssetShelf *active_shelf_from_context(const bContext *C)
 {
   PointerRNA shelf_settings_ptr = active_shelf_ptr_from_context(C);


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

  return asset_shelf_space_poll(params->context,
                                static_cast<SpaceLink *>(params->area->spacedata.first));
}

static void asset_shelf_region_listen(const wmRegionListenerParams *params)
{
  ARegion *region = params->region;
  const wmNotifier *wmn = params->notifier;

  switch (wmn->category) {
    case NC_SPACE:
      if (wmn->data == ND_REGIONS_ASSET_SHELF) {
        ED_region_tag_redraw(region);
      }
      break;
    case NC_SCENE:
      /* Asset shelf polls typically check the mode. */
      if (ELEM(wmn->data, ND_MODE)) {
        ED_region_tag_redraw(region);
      }
      break;
    case NC_ASSET:
      ED_region_tag_redraw(region);
      break;
  }

int context(const bContext *C, const char *member, bContextDataResult *result)
{
  static const char *context_dir[] = {
      "asset_shelf",
      "asset_library_reference",
      "active_file", /* XXX yuk... */
      nullptr,
  };

  if (CTX_data_dir(member)) {
    CTX_data_dir_set(result, context_dir);
    return CTX_RESULT_OK;
  }

  bScreen *screen = CTX_wm_screen(C);

  if (CTX_data_equals(member, "asset_shelf")) {
    AssetShelf *active_shelf = active_shelf_from_area(CTX_wm_area(C));
    if (!active_shelf) {
      return CTX_RESULT_NO_DATA;
    }

    CTX_data_pointer_set(result, &screen->id, &RNA_AssetShelf, active_shelf);
    return CTX_RESULT_OK;
  }

  if (CTX_data_equals(member, "asset_library_reference")) {
    AssetShelf *active_shelf = active_shelf_from_area(CTX_wm_area(C));
    if (!active_shelf) {
      return CTX_RESULT_NO_DATA;
    }

    CTX_data_pointer_set(result,
                         &screen->id,
                         &RNA_AssetLibraryReference,
                         &active_shelf->settings.asset_library_reference);
    return CTX_RESULT_OK;
  }

  /* XXX hack. Get the asset from the active item, but needs to be the file... */
  if (CTX_data_equals(member, "active_file")) {
    const ARegion *region = CTX_wm_region(C);
    const uiBut *but = UI_region_views_find_mouse_over_but(CTX_wm_window(C), region);
    if (!but) {
      return CTX_RESULT_NO_DATA;
    }

    const bContextStore *but_context = UI_but_context_get(but);
    if (!but_context) {
      return CTX_RESULT_NO_DATA;
    }

    const PointerRNA *file_ptr = CTX_store_ptr_lookup(
        but_context, "active_file", &RNA_FileSelectEntry);
    if (!file_ptr) {
      return CTX_RESULT_NO_DATA;
    }

    CTX_data_pointer_set_ptr(result, file_ptr);
    return CTX_RESULT_OK;
  }

  return CTX_RESULT_MEMBER_NOT_FOUND;
}

```

### The later fix (952bc075aeaae349c987c33145c09aa583565beb, 4 days later): Fix #121490: Unable to access asset from context in asset shelf
```
952bc075aeaae349c987c33145c09aa583565beb
2024-05-07
Fix #121490: Unable to access asset from context in asset shelf

Displaying an operator in the context menu that would access the asset
via context would fail.

3 issues here in fact:
- 798219225d removed code to attach the asset to the button's context.
  Brought this back.
- If the `AssetShelf.get_active_asset()` method (in Python) isn't set,
  `AssetViewItem::should_be_active()` would always return false, making
  it impossible to lookup the active item. Instead it should return an
  empty value so the view's internal active state is used instead.
  Mistake in a700c90ec3.
- These kind of context queries can't rely on cursor coordinates, it's
  not well defined what state they are in. In fact `wmWindow.eventstate`
  is unset in debug builds to help enforce this. Also an issue from
  a700c90ec3. With the above two corrections this change can be
  undone so the query doesn't depend on cursor coordinates anymore.


diff --git a/source/blender/editors/asset/intern/asset_shelf.cc b/source/blender/editors/asset/intern/asset_shelf.cc
index 3f54f4dac94..685e1b85f84 100644
--- a/source/blender/editors/asset/intern/asset_shelf.cc
+++ b/source/blender/editors/asset/intern/asset_shelf.cc
@@ -654,11 +654,11 @@ int context(const bContext *C, const char *member, bContextDataResult *result)
   }
 
   /* XXX hack. Get the asset from the active item, but needs to be the file... */
   if (CTX_data_equals(member, "active_file")) {
     const ARegion *region = CTX_wm_region(C);
-    const uiBut *but = UI_region_views_find_mouse_over_but(CTX_wm_window(C), region);
+    const uiBut *but = UI_region_views_find_active_item_but(region);
     if (!but) {
       return CTX_RESULT_NO_DATA;
     }
 
     const bContextStore *but_context = UI_but_context_get(but);

```


## base: 4317f50:wm_files.cc

commit 4317f50f5fba8c6fee052d18b7e901c57a90a92c (2024-09-04): UI: Clear Recent Cleanup Option
file: source/blender/windowmanager/intern/wm_files.cc

### The change
```
diff --git a/source/blender/windowmanager/intern/wm_files.cc b/source/blender/windowmanager/intern/wm_files.cc
index 19ca178d5d5..1503510ed2d 100644
--- a/source/blender/windowmanager/intern/wm_files.cc
+++ b/source/blender/windowmanager/intern/wm_files.cc
@@ -3744,87 +3744,121 @@ void WM_OT_save_mainfile(wmOperatorType *ot)
                                  FILE_BLENDER,
                                  FILE_SAVE,
                                  WM_FILESEL_FILEPATH,
                                  FILE_DEFAULTDISPLAY,
                                  FILE_SORT_DEFAULT);
   RNA_def_boolean(ot->srna, "compress", false, "Compress", "Write compressed .blend file");
   RNA_def_boolean(ot->srna,
                   "relative_remap",
                   false,
                   "Remap Relative",
                   "Remap relative paths when saving to a different directory");
 
   prop = RNA_def_boolean(ot->srna, "exit", false, "Exit", "Exit Blender after saving");
   RNA_def_property_flag(prop, PropertyFlag(PROP_HIDDEN | PROP_SKIP_SAVE));
 
   prop = RNA_def_boolean(ot->srna,
                          "incremental",
                          false,
                          "Incremental",
                          "Save the current Blender file with a numerically incremented name that "
                          "does not overwrite any existing files");
   RNA_def_property_flag(prop, PropertyFlag(PROP_HIDDEN | PROP_SKIP_SAVE));
 }
 
 /** \} */
 
 /* -------------------------------------------------------------------- */
 /** \name Clear Recent Files List Operator
  * \{ */
 
-static int wm_clear_recent_files_invoke(bContext *C, wmOperator *op, const wmEvent * /*event*/)
+enum ClearRecentInclude { CLEAR_RECENT_ALL, CLEAR_RECENT_MISSING };
+
+static const EnumPropertyItem prop_clear_recent_types[] = {
+    {CLEAR_RECENT_ALL, "ALL", 0, "All Items", ""},
+    {CLEAR_RECENT_MISSING, "MISSING", 0, "Items Not Found", ""},
+    {0, nullptr, 0, nullptr, nullptr},
+};
+
+static int wm_clear_recent_files_invoke(bContext *C, wmOperator *op, const wmEvent *event)
 {
-  return WM_operator_confirm_ex(C,
-                                op,
-                                nullptr,
-                                IFACE_("Remove all items from the recent files list"),
-                                IFACE_("Remove All"),
-                                ALERT_ICON_WARNING,
-                                false);
+  return WM_operator_props_popup_confirm_ex(
+      C, op, event, IFACE_("Clear Recent Files List"), IFACE_("Remove"));
 }
 
-static int wm_clear_recent_files_exec(bContext * /*C*/, wmOperator * /*op*/)
+static int wm_clear_recent_files_exec(bContext * /*C*/, wmOperator *op)
 {
-  wm_history_files_free();
+  ClearRecentInclude include = static_cast<ClearRecentInclude>(RNA_enum_get(op->ptr, "remove"));
+
+  if (include == CLEAR_RECENT_ALL) {
+    wm_history_files_free();
+  }
+  else if (include == CLEAR_RECENT_MISSING) {
+    LISTBASE_FOREACH_MUTABLE (RecentFile *, recent, &G.recent_files) {
+      if (!BLI_exists(recent->filepath)) {
+        BLI_freelinkN(&G.recent_files, recent);
+      }
+    }
+  }
+
   wm_history_file_write();
 
   return OPERATOR_FINISHED;
 }
 
+static void wm_clear_recent_files_ui(bContext * /*C*/, wmOperator *op)
+{
+  uiLayout *layout = op->layout;
+  uiLayoutSetPropSep(layout, true);
+  uiLayoutSetPropDecorate(layout, false);
+
+  uiItemS(layout);
+  uiItemR(layout, op->ptr, "remove", UI_ITEM_R_TOGGLE, nullptr, ICON_NONE);
+  uiItemS(layout);
+}
+
 void WM_OT_clear_recent_files(wmOperatorType *ot)
 {
   ot->name = "Clear Recent Files List";
   ot->idname = "WM_OT_clear_recent_files";
   ot->description = "Clear the recent files list";
 
   ot->invoke = wm_clear_recent_files_invoke;
   ot->exec = wm_clear_recent_files_exec;
+  ot->ui = wm_clear_recent_files_ui;
+
+  /* flags */
+  ot->flag = OPTYPE_REGISTER;
+
+  /* props */
+  ot->prop = RNA_def_enum(
+      ot->srna, "remove", prop_clear_recent_types, CLEAR_RECENT_ALL, "Remove", "");
 }
 
 /** \} */
 
 /* -------------------------------------------------------------------- */
 /** \name Auto Script Execution Warning Dialog
  * \{ */
 
 static void wm_block_autorun_warning_ignore(bContext *C, void *arg_block, void * /*arg*/)
 {
   wmWindow *win = CTX_wm_window(C);
   UI_popup_block_close(C, win, static_cast<uiBlock *>(arg_block));
 
   /* Free the data as it's no longer needed. */
   wm_test_autorun_revert_action_set(nullptr, nullptr);
 }
 
 static void wm_block_autorun_warning_reload_with_scripts(bContext *C, uiBlock *block)
 {
   wmWindow *win = CTX_wm_window(C);
 
   UI_popup_block_close(C, win, block);
 
   /* Save user preferences for permanent execution. */
   if ((U.flag & USER_SCRIPT_AUTOEXEC_DISABLE) == 0) {
     WM_operator_name_call(C, "WM_OT_save_userpref", WM_OP_EXEC_DEFAULT, nullptr, nullptr);
   }
 
   /* Load file again with scripts enabled.
    * The reload is necessary to allow scripts to run when the files loads. */


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

void WM_OT_save_mainfile(wmOperatorType *ot)
{
  ot->name = "Save Blender File";
  ot->idname = "WM_OT_save_mainfile";
  ot->description = "Save the current Blender file";

  ot->invoke = wm_save_mainfile_invoke;
  ot->exec = wm_save_as_mainfile_exec;
  ot->check = wm_save_mainfile_check;
  ot->get_description = wm_save_mainfile_get_description;
  /* Omit window poll so this can work in background mode. */

  PropertyRNA *prop;
  WM_operator_properties_filesel(ot,
                                 FILE_TYPE_FOLDER | FILE_TYPE_BLENDER,
                                 FILE_BLENDER,
                                 FILE_SAVE,
                                 WM_FILESEL_FILEPATH,
                                 FILE_DEFAULTDISPLAY,
                                 FILE_SORT_DEFAULT);
  RNA_def_boolean(ot->srna, "compress", false, "Compress", "Write compressed .blend file");
  RNA_def_boolean(ot->srna,
                  "relative_remap",
                  false,
                  "Remap Relative",
                  "Remap relative paths when saving to a different directory");

  prop = RNA_def_boolean(ot->srna, "exit", false, "Exit", "Exit Blender after saving");
  RNA_def_property_flag(prop, PropertyFlag(PROP_HIDDEN | PROP_SKIP_SAVE));

  prop = RNA_def_boolean(ot->srna,
                         "incremental",
                         false,
                         "Incremental",
                         "Save the current Blender file with a numerically incremented name that "
                         "does not overwrite any existing files");
  RNA_def_property_flag(prop, PropertyFlag(PROP_HIDDEN | PROP_SKIP_SAVE));
}

  return WM_operator_props_popup_confirm_ex(
      C, op, event, IFACE_("Clear Recent Files List"), IFACE_("Remove"));
}

static int wm_clear_recent_files_exec(bContext * /*C*/, wmOperator *op)
{
  ClearRecentInclude include = static_cast<ClearRecentInclude>(RNA_enum_get(op->ptr, "remove"));

  if (include == CLEAR_RECENT_ALL) {
    wm_history_files_free();
  }

  else if (include == CLEAR_RECENT_MISSING) {
    LISTBASE_FOREACH_MUTABLE (RecentFile *, recent, &G.recent_files) {
      if (!BLI_exists(recent->filepath)) {
        BLI_freelinkN(&G.recent_files, recent);
      }
    }
  }

void WM_OT_clear_recent_files(wmOperatorType *ot)
{
  ot->name = "Clear Recent Files List";
  ot->idname = "WM_OT_clear_recent_files";
  ot->description = "Clear the recent files list";

  ot->invoke = wm_clear_recent_files_invoke;
  ot->exec = wm_clear_recent_files_exec;
  ot->ui = wm_clear_recent_files_ui;

  /* flags */
  ot->flag = OPTYPE_REGISTER;

  /* props */
  ot->prop = RNA_def_enum(
      ot->srna, "remove", prop_clear_recent_types, CLEAR_RECENT_ALL, "Remove", "");
}

```

### The later fix (3b08d8da229521275347cba43bafa4199a041343, 139 days later): Fix: Memory leak while clearing recent missing files
```
3b08d8da229521275347cba43bafa4199a041343
2025-01-21
Fix: Memory leak while clearing recent missing files

While the RecentFile struct itself was removed from the list of recent
files, the `filepath` field was not freed. Use the already existing
`wm_history_file_free` function to perform the cleanup.

Pull Request: https://projects.blender.org/blender/blender/pulls/133354


diff --git a/source/blender/windowmanager/intern/wm_files.cc b/source/blender/windowmanager/intern/wm_files.cc
index 87ad824fdf7..87e96a39b3f 100644
--- a/source/blender/windowmanager/intern/wm_files.cc
+++ b/source/blender/windowmanager/intern/wm_files.cc
@@ -3920,11 +3920,11 @@ static int wm_clear_recent_files_exec(bContext * /*C*/, wmOperator *op)
     wm_history_files_free();
   }
   else if (include == CLEAR_RECENT_MISSING) {
     LISTBASE_FOREACH_MUTABLE (RecentFile *, recent, &G.recent_files) {
       if (!BLI_exists(recent->filepath)) {
-        BLI_freelinkN(&G.recent_files, recent);
+        wm_history_file_free(recent);
       }
     }
   }
 
   wm_history_file_write();

```


## base: 21db0da:usd_writer_curves.cc

commit 21db0daa4e54437bbca3be21662e49111302de9c (2024-05-25): USD: Read and write custom attributes for Curves
file: source/blender/io/usd/intern/usd_writer_curves.cc

### The change
```
diff --git a/source/blender/io/usd/intern/usd_writer_curves.cc b/source/blender/io/usd/intern/usd_writer_curves.cc
index 00a04d9c11b..cecd4717ad7 100644
--- a/source/blender/io/usd/intern/usd_writer_curves.cc
+++ b/source/blender/io/usd/intern/usd_writer_curves.cc
@@ -1,47 +1,54 @@
 /* SPDX-FileCopyrightText: 2023 Blender Authors All rights reserved.
  *
  * SPDX-License-Identifier: GPL-2.0-or-later */
 
 #include <numeric>
+#include <string>
 
 #include <pxr/usd/usdGeom/basisCurves.h>
 #include <pxr/usd/usdGeom/curves.h>
 #include <pxr/usd/usdGeom/nurbsCurves.h>
+#include <pxr/usd/usdGeom/primvar.h>
+#include <pxr/usd/usdGeom/primvarsAPI.h>
 #include <pxr/usd/usdGeom/tokens.h>
 #include <pxr/usd/usdShade/material.h>
 #include <pxr/usd/usdShade/materialBindingAPI.h>
 
+#include "usd_attribute_utils.hh"
 #include "usd_hierarchy_iterator.hh"
 #include "usd_writer_curves.hh"
 
 #include "BLI_array_utils.hh"
+#include "BLI_generic_virtual_array.hh"
+#include "BLI_span.hh"
+#include "BLI_virtual_array.hh"
 
 #include "BKE_attribute.hh"
 #include "BKE_curve_legacy_convert.hh"
 #include "BKE_curves.hh"
 #include "BKE_lib_id.hh"
 #include "BKE_material.h"
 #include "BKE_report.hh"
 
 #include "BLT_translation.hh"
 
 #include "RNA_access.hh"
 #include "RNA_enum_types.hh"
 
 namespace blender::io::usd {
 
 pxr::UsdGeomBasisCurves USDCurvesWriter::DefineUsdGeomBasisCurves(pxr::VtValue curve_basis,
                                                                   const bool is_cyclic,
                                                                   const bool is_cubic) const
 {
   pxr::UsdGeomBasisCurves basis_curves = pxr::UsdGeomBasisCurves::Define(
       usd_export_context_.stage, usd_export_context_.usd_path);
   /* Not required to set the basis attribute for linear curves
    * https://graphics.pixar.com/usd/dev/api/class_usd_geom_basis_curves.html#details */
   if (is_cubic) {
     basis_curves.CreateTypeAttr(pxr::VtValue(pxr::UsdGeomTokens->cubic));
     basis_curves.CreateBasisAttr(curve_basis);
   }
   else {
     basis_curves.CreateTypeAttr(pxr::VtValue(pxr::UsdGeomTokens->linear));
   }
@@ -327,60 +334,173 @@ void USDCurvesWriter::set_writer_attributes_for_nurbs(
     const pxr::UsdTimeCode timecode)
 {
   pxr::UsdAttribute attr_knots = usd_nurbs_curves.CreateKnotsAttr(pxr::VtValue(), true);
   usd_value_writer_.SetAttribute(attr_knots, pxr::VtValue(knots), timecode);
   pxr::UsdAttribute attr_order = usd_nurbs_curves.CreateOrderAttr(pxr::VtValue(), true);
   usd_value_writer_.SetAttribute(attr_order, pxr::VtValue(orders), timecode);
 }
 
 void USDCurvesWriter::set_writer_attributes(pxr::UsdGeomCurves &usd_curves,
                                             const pxr::VtArray<pxr::GfVec3f> &verts,
                                             const pxr::VtIntArray &control_point_counts,
                                             const pxr::VtArray<float> &widths,
                                             const pxr::UsdTimeCode timecode,
                                             const pxr::TfToken interpolation)
 {
   pxr::UsdAttribute attr_points = usd_curves.CreatePointsAttr(pxr::VtValue(), true);
   usd_value_writer_.SetAttribute(attr_points, pxr::VtValue(verts), timecode);
 
   pxr::UsdAttribute attr_vertex_counts = usd_curves.CreateCurveVertexCountsAttr(pxr::VtValue(),
                                                                                 true);
   usd_value_writer_.SetAttribute(attr_vertex_counts, pxr::VtValue(control_point_counts), timecode);
 
   if (!widths.empty()) {
     pxr::UsdAttribute attr_widths = usd_curves.CreateWidthsAttr(pxr::VtValue(), true);
     usd_value_writer_.SetAttribute(attr_widths, pxr::VtValue(widths), timecode);
 
     usd_curves.SetWidthsInterpolation(interpolation);
   }
 }
 
+static std::optional<pxr::TfToken> convert_blender_domain_to_usd(
+    const bke::AttrDomain blender_domain, bool is_bezier)
+{
+  switch (blender_domain) {
+    case bke::AttrDomain::Point:
+      return is_bezier ? pxr::UsdGeomTokens->varying : pxr::UsdGeomTokens->vertex;
+    case bke::AttrDomain::Curve:
+      return pxr::UsdGeomTokens->uniform;
+
+    default:
+      return std::nullopt;
+  }
+}
+
+void USDCurvesWriter::write_generic_data(const bke::CurvesGeometry &curves,
+                                         const bke::AttributeIDRef &attribute_id,
+                                         const bke::AttributeMetaData &meta_data,
+                                         const pxr::UsdGeomCurves &usd_curves)
+{
+  const CurveType curve_type = CurveType(curves.curve_types().first());
+  const bool is_bezier = curve_type == CURVE_TYPE_BEZIER;
+
+  const std::optional<pxr::TfToken> pv_interp = convert_blender_domain_to_usd(meta_data.domain,
+                                                                              is_bezier);
+  const std::optional<pxr::SdfValueTypeName> pv_type = convert_blender_type_to_usd(
+      meta_data.data_type);
+
+  if (!pv_interp || !pv_type) {
+    BKE_reportf(this->reports(),
+                RPT_WARNING,
+                "Attribute '%s' (Blender domain %d, type %d) cannot be converted to USD",
+                std::string(attribute_id.name()).c_str(),
+                meta_data.domain,
+                meta_data.data_type);
+    return;
+  }
+
+  const GVArray attribute = *curves.attributes().lookup(
+      attribute_id, meta_data.domain, meta_data.data_type);
+  if (attribute.is_empty()) {
+    return;
+  }
+
+  const pxr::UsdTimeCode timecode = get_export_time_code();
+  const pxr::TfToken pv_name(pxr::TfMakeValidIdentifier(attribute_id.name()));
+  const pxr::UsdGeomPrimvarsAPI pv_api = pxr::UsdGeomPrimvarsAPI(usd_curves);
+
+  pxr::UsdGeomPrimvar pv_attr = pv_api.CreatePrimvar(pv_name, *pv_type, *pv_interp);
+
+  copy_blender_attribute_to_primvar(
+      attribute, meta_data.data_type, timecode, pv_attr, usd_value_writer_);
+}
+
+void USDCurvesWriter::write_uv_data(const bke::CurvesGeometry &curves,
+                                    const bke::AttributeIDRef &attribute_id,
+                                    const pxr::UsdGeomCurves &usd_curves)
+{
+  const VArray<float2> buffer = *curves.attributes().lookup<float2>(attribute_id,
+                                                                    bke::AttrDomain::Curve);
+  if (buffer.is_empty()) {
+    return;
+  }
+
+  const pxr::UsdTimeCode timecode = get_export_time_code();
+  const pxr::TfToken pv_name(pxr::TfMakeValidIdentifier(attribute_id.name()));
+  const pxr::UsdGeomPrimvarsAPI pv_api = pxr::UsdGeomPrimvarsAPI(usd_curves);
+
+  pxr::UsdGeomPrimvar pv_uv = pv_api.CreatePrimvar(
+      pv_name, pxr::SdfValueTypeNames->TexCoord2fArray, pxr::UsdGeomTokens->uniform);
+
+  copy_blender_buffer_to_primvar<float2, pxr::GfVec2f>(buffer, timecode, pv_uv, usd_value_writer_);
+}
+
+void USDCurvesWriter::write_custom_data(const bke::CurvesGeometry &curves,
+                                        pxr::UsdGeomCurves &usd_curves)
+{
+  const bke::AttributeAccessor attributes = curves.attributes();
+
+  attributes.for_all(
+      [&](const bke::AttributeIDRef &attribute_id, const bke::AttributeMetaData &meta_data) {
+        /* Skip "internal" Blender properties and attributes dealt with elsewhere. */
+        const StringRef attr_name = attribute_id.name();
+        if (attr_name[0] == '.' || attribute_id.is_anonymous() ||
+            ELEM(attr_name,
+                 "position",
+                 "radius",
+                 "resolution",
+                 "id",
+                 "curve_type",
+                 "handle_left",
+                 "handle_right",
+                 "handle_type_left",
+                 "handle_type_right"))
+        {
+          return true;
+        }
+
+        /* Spline UV data */
+        if (meta_data.domain == bke::AttrDomain::Curve && meta_data.data_type == CD_PROP_FLOAT2) {
+          if (usd_export_context_.export_params.export_uvmaps) {
+            this->write_uv_data(curves, attribute_id, usd_curves);
+          }
+        }
+
+        /* Everything else. */
+        else {
+          this->write_generic_data(curves, attribute_id, meta_data, usd_curves);
+        }
+
+        return true;
+      });
+}
+
 void USDCurvesWriter::do_write(HierarchyContext &context)
 {
   Curves *curves_id;
   std::unique_ptr<Curves, std::function<void(Curves *)>> converted_curves;
 
   switch (context.object->type) {
     case OB_CURVES_LEGACY: {
       const Curve *legacy_curve = static_cast<Curve *>(context.object->data);
       converted_curves = std::unique_ptr<Curves, std::function<void(Curves *)>>(
           bke::curve_legacy_to_curves(*legacy_curve), [](Curves *c) { BKE_id_free(nullptr, c); });
       curves_id = converted_curves.get();
       break;
     }
     case OB_CURVES:
       curves_id = static_cast<Curves *>(context.object->data);
       break;
     default:
       BLI_assert_unreachable();
       return;
   }
 
   const bke::CurvesGeometry &curves = curves_id->geometry.wrap();
   if (curves.points_num() == 0) {
     return;
   }
 
   const std::array<int, CURVE_TYPES_NUM> &curve_type_counts = curves.curve_type_counts();
   const int number_of_curve_types = std::count_if(curve_type_counts.begin(),
                                                   curve_type_counts.end(),
                                                   [](const int count) { return count > 0; });
@@ -454,60 +574,62 @@ void USDCurvesWriter::do_write(HierarchyContext &context)
           pxr::VtValue(pxr::UsdGeomTokens->bezier), is_cyclic, true);
       usd_curves = &usd_basis_curves;
 
       populate_curve_props_for_bezier(
           curves, verts, control_point_counts, widths, interpolation, is_cyclic, reports());
       break;
     case CURVE_TYPE_NURBS: {
       pxr::VtArray<double> knots;
       pxr::VtArray<int> orders;
       orders.resize(curves.curves_num());
 
       usd_nurbs_curves = pxr::UsdGeomNurbsCurves::Define(usd_export_context_.stage,
                                                          usd_export_context_.usd_path);
       usd_curves = &usd_nurbs_curves;
 
       populate_curve_props_for_nurbs(
           curves, verts, control_point_counts, widths, knots, orders, interpolation, is_cyclic);
 
       set_writer_attributes_for_nurbs(usd_nurbs_curves, knots, orders, timecode);
 
       break;
     }
     default:
       BLI_assert_unreachable();
   }
 
   set_writer_attributes(*usd_curves, verts, control_point_counts, widths, timecode, interpolation);
 
   assign_materials(context, *usd_curves);
 
+  write_custom_data(curves, *usd_curves);
+
   auto prim = usd_curves->GetPrim();
   write_id_properties(prim, curves_id->id, timecode);
 }
 
 void USDCurvesWriter::assign_materials(const HierarchyContext &context,
                                        const pxr::UsdGeomCurves &usd_curves)
 {
   if (context.object->totcol == 0) {
     return;
   }
 
   bool curve_material_bound = false;
   for (short mat_num = 0; mat_num < context.object->totcol; mat_num++) {
     Material *material = BKE_object_material_get(context.object, mat_num + 1);
     if (material == nullptr) {
       continue;
     }
 
     pxr::UsdPrim curve_prim = usd_curves.GetPrim();
     pxr::UsdShadeMaterialBindingAPI api = pxr::UsdShadeMaterialBindingAPI(curve_prim);
     pxr::UsdShadeMaterial usd_material = ensure_usd_material(context, material);
     api.Bind(usd_material);
     pxr::UsdShadeMaterialBindingAPI::Apply(curve_prim);
 
     /* USD seems to support neither per-material nor per-face-group double-sidedness, so we just
      * use the flag from the first non-empty material slot. */
     usd_curves.CreateDoubleSidedAttr(
         pxr::VtValue((material->blend_flag & MA_BL_CULL_BACKFACE) == 0));
 
     curve_material_bound = true;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    Array<float> temp_knots(knots_num);
    bke::curves::nurbs::calculate_knots(tot_points, mode, order, is_cyclic, temp_knots);

    /* Knots should be the concatenation of all batched curves.
     * https://graphics.pixar.com/usd/dev/api/class_usd_geom_nurbs_curves.html#details */
    for (int i_knot = 0; i_knot < knots_num; i_knot++) {
      knots.push_back(double(temp_knots[i_knot]));
    }

  else if (first_frame_curve_type != curve_type) {
    const char *first_frame_curve_type_name = nullptr;
    RNA_enum_name_from_value(
        rna_enum_curves_type_items, int(first_frame_curve_type), &first_frame_curve_type_name);

    const char *current_curve_type_name = nullptr;
    RNA_enum_name_from_value(
        rna_enum_curves_type_items, int(curve_type), &current_curve_type_name);

    BKE_reportf(reports(),
                RPT_WARNING,
                "USD does not support animating curve types. The curve type changes from %s to "
                "%s on frame %f",
                IFACE_(first_frame_curve_type_name),
                IFACE_(current_curve_type_name),
                timecode.GetValue());
    return;
  }

```

### The later fix (3ccb84fee6390cd40e656ef030981009e76caf94, 2 days later): Fix: USD: warning when printing bke::AttrDomain type
```
3ccb84fee6390cd40e656ef030981009e76caf94
2024-05-27
Fix: USD: warning when printing bke::AttrDomain type



diff --git a/source/blender/io/usd/intern/usd_writer_curves.cc b/source/blender/io/usd/intern/usd_writer_curves.cc
index cecd4717ad7..f9d583ea13f 100644
--- a/source/blender/io/usd/intern/usd_writer_curves.cc
+++ b/source/blender/io/usd/intern/usd_writer_curves.cc
@@ -391,11 +391,11 @@ void USDCurvesWriter::write_generic_data(const bke::CurvesGeometry &curves,
   if (!pv_interp || !pv_type) {
     BKE_reportf(this->reports(),
                 RPT_WARNING,
                 "Attribute '%s' (Blender domain %d, type %d) cannot be converted to USD",
                 std::string(attribute_id.name()).c_str(),
-                meta_data.domain,
+                int(meta_data.domain),
                 meta_data.data_type);
     return;
   }
 
   const GVArray attribute = *curves.attributes().lookup(

```


## base: e071288:node_group.cc

commit e071288ab2901f43a5cde82a49c02101cd579aad (2023-08-30): Nodes: Panels integration with blend files and UI
file: source/blender/editors/space_node/node_group.cc

### The change
```
diff --git a/source/blender/editors/space_node/node_group.cc b/source/blender/editors/space_node/node_group.cc
index c2a5136dd60..1680f5762da 100644
--- a/source/blender/editors/space_node/node_group.cc
+++ b/source/blender/editors/space_node/node_group.cc
@@ -880,75 +880,72 @@ static void get_min_max_of_nodes(const Span<bNode *> nodes,
  * connected socket has a hidden value. It only works in trivial situations-- a single line of
  * connected reroutes with no branching.
  */
 static const bNodeSocket &find_socket_to_use_for_interface(const bNodeTree &node_tree,
                                                            const bNodeSocket &socket)
 {
   if (node_tree.has_available_link_cycle()) {
     return socket;
   }
   const bNode &node = socket.owner_node();
   if (!node.is_reroute()) {
     return socket;
   }
   const bNodeSocket &other_socket = socket.in_out == SOCK_IN ? node.output_socket(0) :
                                                                node.input_socket(0);
   if (!other_socket.is_logically_linked()) {
     return socket;
   }
   return *other_socket.logically_linked_sockets().first();
 }
 
 /**
  * The output sockets of group nodes usually have consciously given names so they have
  * precedence over socket names the link points to.
  */
 static bool prefer_node_for_interface_name(const bNode &node)
 {
   return node.is_group() || node.is_group_input() || node.is_group_output();
 }
 
-static bNodeSocket *add_interface_from_socket(const bNodeTree &original_tree,
-                                              bNodeTree &tree_for_interface,
-                                              const bNodeSocket &socket)
+static bNodeTreeInterfaceSocket *add_interface_from_socket(const bNodeTree &original_tree,
+                                                           bNodeTree &tree_for_interface,
+                                                           const bNodeSocket &socket)
 {
   /* The "example socket" has to have the same `in_out` status as the new interface socket. */
   const bNodeSocket &socket_for_io = find_socket_to_use_for_interface(original_tree, socket);
   const bNode &node_for_io = socket_for_io.owner_node();
   const bNodeSocket &socket_for_name = prefer_node_for_interface_name(socket.owner_node()) ?
                                            socket :
                                            socket_for_io;
-  return bke::ntreeAddSocketInterfaceFromSocketWithName(&tree_for_interface,
-                                                        &node_for_io,
-                                                        &socket_for_io,
-                                                        socket_for_io.idname,
-                                                        socket_for_name.name);
+  return bke::node_interface::add_interface_socket_from_node(
+      tree_for_interface, node_for_io, socket_for_io, socket_for_io.idname, socket_for_name.name);
 }
 
 static void update_nested_node_refs_after_moving_nodes_into_group(
     bNodeTree &ntree,
     bNodeTree &group,
     bNode &gnode,
     const Map<int32_t, int32_t> &node_identifier_map)
 {
   /* Update nested node references in the parent and child node tree. */
   RandomNumberGenerator rng(PIL_check_seconds_timer_i() & UINT_MAX);
   Vector<bNestedNodeRef> new_nested_node_refs;
   /* Keep all nested node references that were in the group before. */
   for (const bNestedNodeRef &ref : group.nested_node_refs_span()) {
     new_nested_node_refs.append(ref);
   }
   Set<int32_t> used_nested_node_ref_ids;
   for (const bNestedNodeRef &ref : group.nested_node_refs_span()) {
     used_nested_node_ref_ids.add(ref.id);
   }
   Map<bNestedNodePath, int32_t> new_id_by_old_path;
   for (bNestedNodeRef &ref : ntree.nested_node_refs_span()) {
     const int32_t new_node_id = node_identifier_map.lookup_default(ref.path.node_id, -1);
     if (new_node_id == -1) {
       /* The node was not moved between node groups. */
       continue;
     }
     bNestedNodeRef new_ref = ref;
     new_ref.path.node_id = new_node_id;
     /* Find new unique identifier for the nested node ref. */
     while (true) {
@@ -984,140 +981,152 @@ static void node_group_make_insert_selected(const bContext &C,
 
   node_deselect_all(group);
 
   float2 min, max;
   get_min_max_of_nodes(nodes_to_move, false, min, max);
   const float2 center = math::midpoint(min, max);
 
   float2 real_min, real_max;
   get_min_max_of_nodes(nodes_to_move, true, real_min, real_max);
 
   /* Reuse an existing output node or create a new one. */
   group.ensure_topology_cache();
   bNode *output_node = [&]() {
     if (bNode *node = group.group_output_node()) {
       return node;
     }
     bNode *output_node = nodeAddStaticNode(&C, &group, NODE_GROUP_OUTPUT);
     output_node->locx = real_max[0] - center[0] + 50.0f;
     return output_node;
   }();
 
   /* Create new group input node for easier organization of the new nodes inside the group. */
   bNode *input_node = nodeAddStaticNode(&C, &group, NODE_GROUP_INPUT);
   input_node->locx = real_min[0] - center[0] - 200.0f;
 
   struct InputSocketInfo {
     /* The unselected node the original link came from. */
     bNode *from_node;
     /* All the links that came from the socket on the unselected node. */
     Vector<bNodeLink *> links;
-    const bNodeSocket *interface_socket;
+    const bNodeTreeInterfaceSocket *interface_socket;
   };
 
   struct OutputLinkInfo {
     bNodeLink *link;
-    const bNodeSocket *interface_socket;
+    const bNodeTreeInterfaceSocket *interface_socket;
   };
 
   /* Map from single non-selected output sockets to potentially many selected input sockets. */
   Map<bNodeSocket *, InputSocketInfo> input_links;
   Vector<OutputLinkInfo> output_links;
   Set<bNodeLink *> internal_links_to_move;
   Set<bNodeLink *> links_to_remove;
   /* Map old to new node identifiers. */
   Map<int32_t, int32_t> node_identifier_map;
 
   ntree.ensure_topology_cache();
   for (bNode *node : nodes_to_move) {
-    for (bNodeSocket *input_socket : node->input_sockets()) {
-      for (bNodeLink *link : input_socket->directly_linked_links()) {
+    for (bNodeSocket *output_socket : node->output_sockets()) {
+      for (bNodeLink *link : output_socket->directly_linked_links()) {
         if (nodeLinkIsHidden(link)) {
           links_to_remove.add(link);
           continue;
         }
-        if (link->fromnode == gnode) {
+        if (link->tonode == gnode) {
           links_to_remove.add(link);
           continue;
         }
-        if (nodes_to_move.contains(link->fromnode)) {
+        if (nodes_to_move.contains(link->tonode)) {
           internal_links_to_move.add(link);
           continue;
         }
-        InputSocketInfo &info = input_links.lookup_or_add_default(link->fromsock);
-        info.from_node = link->fromnode;
-        info.links.append(link);
-        if (!info.interface_socket) {
-          info.interface_socket = add_interface_from_socket(ntree, group, *link->tosock);
+        bNodeTreeInterfaceSocket *io_socket = add_interface_from_socket(
+            ntree, group, *link->fromsock);
+        if (io_socket) {
+          output_links.append({link, io_socket});
+        }
+        else {
+          links_to_remove.add(link);
         }
       }
     }
-    for (bNodeSocket *output_socket : node->output_sockets()) {
-      for (bNodeLink *link : output_socket->directly_linked_links()) {
+    for (bNodeSocket *input_socket : node->input_sockets()) {
+      for (bNodeLink *link : input_socket->directly_linked_links()) {
         if (nodeLinkIsHidden(link)) {
           links_to_remove.add(link);
           continue;
         }
-        if (link->tonode == gnode) {
+        if (link->fromnode == gnode) {
           links_to_remove.add(link);
           continue;
         }
-        if (nodes_to_move.contains(link->tonode)) {
+        if (nodes_to_move.contains(link->fromnode)) {
           internal_links_to_move.add(link);
           continue;
         }
-        output_links.append({link, add_interface_from_socket(ntree, group, *link->fromsock)});
+        InputSocketInfo &info = input_links.lookup_or_add_default(link->fromsock);
+        info.from_node = link->fromnode;
+        info.links.append(link);
+        if (!info.interface_socket) {
+          info.interface_socket = add_interface_from_socket(ntree, group, *link->tosock);
+        }
+        else {
+          links_to_remove.add(link);
+        }
       }
     }
   }
 
   struct NewInternalLinkInfo {
     bNode *node;
     bNodeSocket *socket;
-    const bNodeSocket *interface_socket;
+    const bNodeTreeInterfaceSocket *interface_socket;
   };
 
   const bool expose_visible = nodes_to_move.size() == 1;
   Vector<NewInternalLinkInfo> new_internal_links;
   if (expose_visible) {
     for (bNode *node : nodes_to_move) {
       auto expose_sockets = [&](const Span<bNodeSocket *> sockets) {
         for (bNodeSocket *socket : sockets) {
           if (!socket->is_available() || socket->is_hidden()) {
             continue;
           }
           if (socket->is_directly_linked()) {
             continue;
           }
-          const bNodeSocket *io_socket = bke::ntreeAddSocketInterfaceFromSocket(
-              &group, node, socket);
-          new_internal_links.append({node, socket, io_socket});
+          const bNodeTreeInterfaceSocket *io_socket =
+              bke::node_interface::add_interface_socket_from_node(group, *node, *socket);
+          if (io_socket) {
+            new_internal_links.append({node, socket, io_socket});
+          }
         }
       };
       expose_sockets(node->input_sockets());
       expose_sockets(node->output_sockets());
     }
   }
 
   /* Un-parent nodes when only the parent or child moves into the group. */
   for (bNode *node : ntree.all_nodes()) {
     if (node->parent && nodes_to_move.contains(node->parent) && !nodes_to_move.contains(node)) {
       nodeDetachNode(&ntree, node);
     }
   }
   for (bNode *node : nodes_to_move) {
     if (node->parent && !nodes_to_move.contains(node->parent)) {
       nodeDetachNode(&ntree, node);
     }
   }
 
   /* Move animation data from the parent tree to the group. */
   if (ntree.adt) {
     ListBase anim_basepaths = {nullptr, nullptr};
     for (bNode *node : nodes_to_move) {
       PointerRNA ptr;
       RNA_pointer_create(&ntree.id, &RNA_Node, node, &ptr);
       if (char *path = RNA_path_from_ID_to_struct(&ptr)) {
         BLI_addtail(&anim_basepaths, animation_basepath_change_new(path, path));
       }
     }
     BKE_animdata_transfer_by_basepath(bmain, &ntree.id, &group.id, &anim_basepaths);
@@ -1141,106 +1150,109 @@ static void node_group_make_insert_selected(const bContext &C,
     BKE_ntree_update_tag_node_removed(&ntree);
     BKE_ntree_update_tag_node_new(&group, node);
   }
   bke::nodeRebuildIDVector(&ntree);
 
   /* Update input and output node first, since the group node declaration can depend on them. */
   nodes::update_node_declaration_and_sockets(group, *input_node);
   nodes::update_node_declaration_and_sockets(group, *output_node);
 
   /* move nodes in the group to the center */
   for (bNode *node : nodes_to_move) {
     if (!node->parent) {
       node->locx -= center[0];
       node->locy -= center[1];
     }
   }
 
   for (bNodeLink *link : internal_links_to_move) {
     BLI_remlink(&ntree.links, link);
     BLI_addtail(&group.links, link);
     BKE_ntree_update_tag_link_removed(&ntree);
     BKE_ntree_update_tag_link_added(&group, link);
   }
 
   for (bNodeLink *link : links_to_remove) {
     nodeRemLink(&ntree, link);
   }
 
   /* Handle links to the new group inputs. */
   for (const auto item : input_links.items()) {
-    const char *interface_identifier = item.value.interface_socket->identifier;
-    bNodeSocket *input_socket = node_group_input_find_socket(input_node, interface_identifier);
+    const StringRefNull interface_identifier = item.value.interface_socket->identifier;
+    bNodeSocket *input_socket = node_group_input_find_socket(input_node,
+                                                             interface_identifier.c_str());
 
     for (bNodeLink *link : item.value.links) {
       /* Move the link into the new group, connected from the input node to the original socket. */
       BLI_remlink(&ntree.links, link);
       BLI_addtail(&group.links, link);
       BKE_ntree_update_tag_link_removed(&ntree);
       BKE_ntree_update_tag_link_added(&group, link);
       link->fromnode = input_node;
       link->fromsock = input_socket;
     }
   }
 
   /* Handle links to new group outputs. */
   for (const OutputLinkInfo &info : output_links) {
     /* Create a new link inside of the group. */
-    const char *io_identifier = info.interface_socket->identifier;
-    bNodeSocket *output_sock = node_group_output_find_socket(output_node, io_identifier);
+    const StringRefNull io_identifier = info.interface_socket->identifier;
+    bNodeSocket *output_sock = node_group_output_find_socket(output_node, io_identifier.c_str());
     nodeAddLink(&group, info.link->fromnode, info.link->fromsock, output_node, output_sock);
   }
 
   /* Handle new links inside the group. */
   for (const NewInternalLinkInfo &info : new_internal_links) {
-    const char *io_identifier = info.interface_socket->identifier;
+    const StringRefNull io_identifier = info.interface_socket->identifier;
     if (info.socket->in_out == SOCK_IN) {
-      bNodeSocket *input_socket = node_group_input_find_socket(input_node, io_identifier);
+      bNodeSocket *input_socket = node_group_input_find_socket(input_node, io_identifier.c_str());
       nodeAddLink(&group, input_node, input_socket, info.node, info.socket);
     }
     else {
-      bNodeSocket *output_socket = node_group_output_find_socket(output_node, io_identifier);
+      bNodeSocket *output_socket = node_group_output_find_socket(output_node,
+                                                                 io_identifier.c_str());
       nodeAddLink(&group, info.node, info.socket, output_node, output_socket);
     }
   }
 
   remap_pairing(group, nodes_to_move, node_identifier_map);
 
   if (group.type == NTREE_GEOMETRY) {
     bke::node_field_inferencing::update_field_inferencing(group);
   }
   nodes::update_node_declaration_and_sockets(ntree, *gnode);
 
   /* Add new links to inputs outside of the group. */
   for (const auto item : input_links.items()) {
-    const char *interface_identifier = item.value.interface_socket->identifier;
-    bNodeSocket *group_node_socket = node_group_find_input_socket(gnode, interface_identifier);
+    const StringRefNull interface_identifier = item.value.interface_socket->identifier;
+    bNodeSocket *group_node_socket = node_group_find_input_socket(gnode,
+                                                                  interface_identifier.c_str());
     nodeAddLink(&ntree, item.value.from_node, item.key, gnode, group_node_socket);
   }
 
   /* Add new links to outputs outside the group. */
   for (const OutputLinkInfo &info : output_links) {
     /* Reconnect the link to the group node instead of the node now inside the group. */
     info.link->fromnode = gnode;
     info.link->fromsock = node_group_find_output_socket(gnode, info.interface_socket->identifier);
   }
 
   update_nested_node_refs_after_moving_nodes_into_group(ntree, group, *gnode, node_identifier_map);
 
   ED_node_tree_propagate_change(&C, bmain, nullptr);
 }
 
 static bNode *node_group_make_from_nodes(const bContext &C,
                                          bNodeTree &ntree,
                                          const VectorSet<bNode *> &nodes_to_group,
                                          const char *ntype,
                                          const char *ntreetype)
 {
   Main *bmain = CTX_data_main(&C);
 
   float2 min, max;
   get_min_max_of_nodes(nodes_to_group, false, min, max);
 
   /* New node-tree. */
   bNodeTree *ngroup = ntreeAddTree(bmain, "NodeGroup", ntreetype);
 
   /* make group node */


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

  RandomNumberGenerator rng(PIL_check_seconds_timer_i() & UINT_MAX);
  Vector<bNestedNodeRef> new_nested_node_refs;
  /* Keep all nested node references that were in the group before. */
  for (const bNestedNodeRef &ref : group.nested_node_refs_span()) {
    new_nested_node_refs.append(ref);
  }

```

### The later fix (f9c733dbd68cd5d4b70a4f830b1bf2983f51ad65, 7 days later): Fix #112014: Crash making node group with multiple input links
```
f9c733dbd68cd5d4b70a4f830b1bf2983f51ad65
2023-09-06
Fix #112014: Crash making node group with multiple input links

e071288ab2 changed the "make node group" operator for new interfaces,
and in the process added incorrect lines removing a link when a group
input exists already. This crashes when there are multiple sockets
in selected nodes linked to the same non-selected output.

The link should not be removed, this is just lazy-initialization of the
group sockets.

Pull Request: https://projects.blender.org/blender/blender/pulls/112027


diff --git a/source/blender/editors/space_node/node_group.cc b/source/blender/editors/space_node/node_group.cc
index 0da0d528ddf..c8f5a7da6c8 100644
--- a/source/blender/editors/space_node/node_group.cc
+++ b/source/blender/editors/space_node/node_group.cc
@@ -1065,13 +1065,10 @@ static void node_group_make_insert_selected(const bContext &C,
         info.from_node = link->fromnode;
         info.links.append(link);
         if (!info.interface_socket) {
           info.interface_socket = add_interface_from_socket(ntree, group, *link->tosock);
         }
-        else {
-          links_to_remove.add(link);
-        }
       }
     }
   }
 
   struct NewInternalLinkInfo {

```


## base: 3a2194a:GPG_ghost.cpp

commit 3a2194a534725d9e263b6f2af11ad8b6ef8ecc67 (2004-04-24): Remove ability to open a published executable from Blender.
file: source/gameengine/GamePlayer/ghost/GPG_ghost.cpp

### The change
```
diff --git a/source/gameengine/GamePlayer/ghost/GPG_ghost.cpp b/source/gameengine/GamePlayer/ghost/GPG_ghost.cpp
index acdf3027f19..897fb4f27cd 100644
--- a/source/gameengine/GamePlayer/ghost/GPG_ghost.cpp
+++ b/source/gameengine/GamePlayer/ghost/GPG_ghost.cpp
@@ -36,60 +36,61 @@
 
 #ifdef HAVE_CONFIG_H
 #include <config.h>
 #endif
 
 #ifdef __linux__
 #ifdef __alpha__
 #include <signal.h>
 #endif /* __alpha__ */
 #endif /* __linux__ */
 
 #ifdef __APPLE__
 // Can't use Carbon right now because of double defined type ID (In Carbon.h and DNA_ID.h, sigh)
 //#include <Carbon/Carbon.h>
 //#include <CFBundle.h>
 #endif // __APPLE__
 #include "GEN_messaging.h"
 #include "KX_KetsjiEngine.h"
 
 /**********************************
 * Begin Blender include block
 **********************************/
 #ifdef __cplusplus
 extern "C"
 {
 #endif  // __cplusplus
 	
 #include "BLI_blenlib.h"
 #include "DNA_scene_types.h"
 #include "BLO_readfile.h"
+#include "BLO_readblenfile.h"
 	
 	int GHOST_HACK_getFirstFile(char buf[]);
 	
 #ifdef __cplusplus
 }
 #endif // __cplusplus
 /**********************************
 * End Blender include block
 **********************************/
 
 #include "SYS_System.h"
 #include "GPG_Application.h"
 #include "GPC_PolygonMaterial.h"
 
 #include "GHOST_ISystem.h"
 #include "RAS_IRasterizer.h"
 
 #include "BKE_main.h"
 #include "BKE_utildefines.h"
 
 #ifdef WIN32
 #ifdef NDEBUG
 #include <windows.h>
 #include <wincon.h>
 #endif // NDEBUG
 #endif // WIN32
 
 const int kMinWindowWidth = 100;
 const int kMinWindowHeight = 100;
 
@@ -148,68 +149,73 @@ char *get_filename(int argc, char **argv) {
 			if (GHOST_HACK_getFirstFile(firstfilebuf)) {
 				len = ::strlen(firstfilebuf);
 				filename = new char [len + 1];
 				::strcpy(filename, firstfilebuf);
 				return(filename);
 			}
 		}                        
 	}
 	
 	srclen -= ::strlen("MacOS/blenderplayer");
 	if (srclen > 0) {
 		len = srclen + ::strlen("Resources/game.blend"); 
 		filename = new char [len + 1];
 		::strcpy(filename, argv[0]);
 		::strcpy(filename + srclen, "Resources/game.blend");
 		//::printf("looking for file: %s\n", filename);
 		
 		if (BLI_exists(filename)) {
 			return (filename);
 		}
 	}
 	
 	return(NULL);
 #else
 	return (argc>1)?argv[argc-1]:NULL;
 #endif // !_APPLE
 }
 
 BlendFileData *load_game_data(char *progname, char *filename) {
 	BlendReadError error;
-	BlendFileData *bfd;
+	BlendFileData *bfd = NULL;
 	
 	/* try to load ourself, will only work if we are a runtime */
-	bfd= BLO_read_from_file(progname, &error);
-	
-	if (!bfd) {
+	if (blo_is_a_runtime(progname)) {
+		bfd= blo_read_runtime(progname, &error);
+	}
+	if (bfd) {
+		bfd->type= BLENFILETYPE_RUNTIME;
+		strcpy(bfd->main->name, progname);
+	} else {
 		if (filename) {
-			bfd= BLO_read_from_file(filename, &error);
+			return load_game_data(filename, NULL);
+//			bfd= BLO_read_from_file(filename, &error);
 		}
 	}
 	
 	/*
 	if (bfd && bfd->type == BLENFILETYPE_BLEND) {
 		BLO_blendfiledata_free(bfd);
 		bfd = NULL;
 		error = BRE_NOT_A_PUBFILE;
 	}
 	*/
 	
 	if (!bfd) {
 		if (filename) {
 			printf("Loading %s failed: %s\n", filename, BLO_bre_as_string(error));
 		}
 	}
 	
 	return bfd;
 }
 
 int main(int argc, char** argv)
 {
 	int i;
 	bool error = false;
 	SYS_SystemHandle syshandle = SYS_GetSystem();
 	bool fullScreen = true;
 	bool fullScreenParFound = true;
 	bool windowParFound = false;
 	bool closeConsole = true;
 	int stereomode = RAS_IRasterizer::RAS_STEREO_NOSTEREO;
@@ -539,59 +545,59 @@ int main(int argc, char** argv)
 									title = parts[parts.size()-1];
 									parts = title.Explode('.');
 									if (parts.size() > 1)
 									{
 										title = parts[0];
 									}
 								}
 								else
 								{
 									title = "blenderplayer";
 								}
 								app.startWindow(title, windowLeft, windowTop, windowWidth, windowHeight,
 									stereoWindow, stereomode);
 							}
 						}
 						else
 						{
 							app.StartGameEngine(stereomode);
 							exitcode = KX_EXIT_REQUEST_NO_REQUEST;
 						}
 						
 						// Add the application as event consumer
 						system->addEventConsumer(&app);
 						
 						// Enter main loop
 						bool run = true;
 						while (run)
 						{
 							system->processEvents(false);
 							system->dispatchEvents();
-							if (exitcode = app.getExitRequested())
+							if ((exitcode = app.getExitRequested()))
 							{
 								run = false;
 								exitstring = app.getExitString();
 							}
 						}
 						app.StopGameEngine();
 						BLO_blendfiledata_free(bfd);
 						
 #ifdef __APPLE__
 						if (filename) {
 							delete [] filename;
 						}
 #endif // __APPLE__
 					}
 				} while (exitcode == KX_EXIT_REQUEST_RESTART_GAME || exitcode == KX_EXIT_REQUEST_START_OTHER_GAME);
 			}
 			// Dispose the system
 			GHOST_ISystem::disposeSystem();
 		} else {
 			error = true;
 			printf("error: couldn't create a system.\n");
 		}
 	}
 	
 	return error ? -1 : 0;
 }
 
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 * Contributor(s): none yet.
 *
 * ***** END GPL/BL DUAL LICENSE BLOCK *****
* Start up of the Blender Player on GHOST.
*/

#include <iostream>
#include <math.h>

#ifdef HAVE_CONFIG_H
#include <config.h>
#endif

#ifdef __linux__
#ifdef __alpha__
#include <signal.h>
#endif /* __alpha__ */
#endif /* __linux__ */

#ifdef __APPLE__
// Can't use Carbon right now because of double defined type ID (In Carbon.h and DNA_ID.h, sigh)
//#include <Carbon/Carbon.h>
//#include <CFBundle.h>
#endif // __APPLE__
#include "GEN_messaging.h"
#include "KX_KetsjiEngine.h"

/**********************************
* Begin Blender include block
**********************************/
#ifdef __cplusplus
extern "C"
{
#endif  // __cplusplus
	
#include "BLI_blenlib.h"
#include "DNA_scene_types.h"
#include "BLO_readfile.h"
#include "BLO_readblenfile.h"
	
	int GHOST_HACK_getFirstFile(char buf[]);
	
#ifdef __cplusplus
}

void usage(char* program)
{
	char * consoleoption;
#ifdef _WIN32
	consoleoption = "-c ";
#else
	consoleoption = "";
#endif
	
	printf("usage:   %s [-w [-p l t w h]] %s[-g gamengineoptions] "
		"[-s stereomode] filename.blend\n", program, consoleoption);
	printf("  -w: display in a window\n");
	printf("  -p: specify window position\n");
	printf("       l = window left coordinate\n");
	printf("       t = window top coordinate\n");
	printf("       w = window width\n");
	printf("       h = window height\n");
/*	printf("  -f: start game in full screen mode\n");
	printf("       fw = full screen mode pixel width\n");
	printf("       fh = full screen mode pixel height\n");
	printf("       fb = full screen mode bits per pixel\n");
	printf("       ff = full screen mode frequency\n"); */
	printf("  -s: start player in stereo\n");
	printf("       stereomode = hwpageflip or syncdoubling depending on the type of stereo you want\n");
#ifdef _WIN32
	printf("  -c: keep console window open\n");
#endif
	printf("\n");
	printf("example: %s -p 10 10 320 200 -g noaudio c:\\loadtest.blend\n", program);
}

			return load_game_data(filename, NULL);
//			bfd= BLO_read_from_file(filename, &error);
		}
	}
	
	/*
	if (bfd && bfd->type == BLENFILETYPE_BLEND) {
		BLO_blendfiledata_free(bfd);
		bfd = NULL;
		error = BRE_NOT_A_PUBFILE;
	}
	*/
	
	if (!bfd) {
		if (filename) {
			printf("Loading %s failed: %s\n", filename, BLO_bre_as_string(error));
		}
	}
	
	return bfd;
}

int main(int argc, char** argv)
{
	int i;
	bool error = false;
	SYS_SystemHandle syshandle = SYS_GetSystem();
	bool fullScreen = true;
	bool fullScreenParFound = true;
	bool windowParFound = false;
	bool closeConsole = true;
	int stereomode = RAS_IRasterizer::RAS_STEREO_NOSTEREO;
	bool stereoWindow = false;
	bool stereoParFound = false;
	int windowLeft = 100;
	int windowTop = 100;
	int windowWidth = 640;
	int windowHeight = 480;
	GHOST_TUns32 fullScreenWidth = 0;
	GHOST_TUns32 fullScreenHeight= 0;
	int fullScreenBpp = 16;
	int fullScreenFrequency = 60;
	
#ifdef __linux__
#ifdef __alpha__
	signal (SIGFPE, SIG_IGN);
#endif /* __alpha__ */
#endif /* __linux__ */
	BLI_where_am_i(bprogname, argv[0]);
	
#ifdef __APPLE__
    // Can't use Carbon right now because of double defined type ID (In Carbon.h and DNA_ID.h, sigh)
    /*
    IBNibRef 		nibRef;
    WindowRef 		window;
    OSStatus		err;
	
	  // Create a Nib reference passing the name of the nib file (without the .nib extension)
	  // CreateNibReference only searches into the application bundle.
	  err = ::CreateNibReference(CFSTR("main"), &nibRef);
	  if (err) return -1;
	  
		// Once the nib reference is created, set the menu bar. "MainMenu" is the name of the menu bar
		// object. This name is set in InterfaceBuilder when the nib is created.
		err = ::SetMenuBarFromNib(nibRef, CFSTR("MenuBar"));
		if (err) return -1;
		
		  // We don't need the nib reference anymore.
		  ::DisposeNibReference(nibRef);
    */
#endif // __APPLE__
	
	GEN_init_messaging_system();
	
	// Parse command line options
#ifndef NDEBUG
	printf("argv[0] = '%s'\n", argv[0]);
#endif
	for (i = 1; (i < argc) && !error; i++)
	{
#ifndef NDEBUG
		printf("argv[%d] = '%s'\n", i, argv[i]);
#endif
		
		if (argv[i][0] == '-')
		{
			switch (argv[i][1])
			{
			case 'g':
				// Parse game options
				{
					i++;
					if (i < argc)
					{
						char* paramname = argv[i];
						// Check for single value versus assignment
						if (i+1 < argc && (*(argv[i+1]) == '='))
						{
							i++;
							if (i + 1 < argc)
							{
								i++;
								// Assignment
								SYS_WriteCommandLineString(syshandle, paramname, argv[i]);
							}
							else
							{
								error = true;
								printf("error: argument assignment %s without value.\n", paramname);
							}
						}
						else
						{
							SYS_WriteCommandLineInt(syshandle, argv[i], 1);
						}
					}
				}
				break;
				
			case 'p':
				// Parse window position and size options
				if (argv[i][2] == 0) {
					i++;
					if ((i + 4) < argc)
					{
						windowLeft = atoi(argv[i++]);
						windowTop = atoi(argv[i++]);
						windowWidth = atoi(argv[i++]);
						windowHeight = atoi(argv[i]);
						windowParFound = true;
					}
					else
					{
						error = true;
						printf("error: too few options for window argument.\n");
					}
				}
				break;
				
			case 'w':
				// Parse window position and size options
				{
					fullScreen = false;
						fullScreenParFound = true;
					i++;
				}
				break;
			case 'c':
				i++;
				closeConsole = false;
				break;
			case 's':  // stereo
				i++;
				if ((i + 1) < argc)
				{
					if(!strcmp(argv[i], "nostereo"))  // ok, redundant but clear
						stereomode = RAS_IRasterizer::RAS_STEREO_NOSTEREO;
					
					// only the hardware pageflip method needs a stereo window
					if(!strcmp(argv[i], "hwpageflip")) {
						stereomode = RAS_IRasterizer::RAS_STEREO_QUADBUFFERED;
						stereoWindow = true;
					}
					if(!strcmp(argv[i], "syncdoubling"))
						stereomode = RAS_IRasterizer::RAS_STEREO_ABOVEBELOW;
#if 0
					// future stuff
					if(strcmp(argv[i], "stencil")
						stereomode = RAS_STEREO_STENCIL;
#endif
					
					i++;
					stereoParFound = true;
				}
				else
				{
					error = true;
					printf("error: too few options for stereo argument.\n");
				}
				break;
			}

```

### The later fix (d7e6a3dd47952fdd821b21f67d33c2ae5059f432, 5 days later): Fix blenderplayer unable to load .blend files (only runtimes!)
```
d7e6a3dd47952fdd821b21f67d33c2ae5059f432
2004-04-29
Fix blenderplayer unable to load .blend files (only runtimes!)



diff --git a/source/gameengine/GamePlayer/ghost/GPG_ghost.cpp b/source/gameengine/GamePlayer/ghost/GPG_ghost.cpp
index 897fb4f27cd..c55e572ccbd 100644
--- a/source/gameengine/GamePlayer/ghost/GPG_ghost.cpp
+++ b/source/gameengine/GamePlayer/ghost/GPG_ghost.cpp
@@ -172,38 +172,36 @@ char *get_filename(int argc, char **argv) {
 #else
 	return (argc>1)?argv[argc-1]:NULL;
 #endif // !_APPLE
 }
 
-BlendFileData *load_game_data(char *progname, char *filename) {
+static BlendFileData *load_game_data(char *progname, char *filename = NULL) {
 	BlendReadError error;
 	BlendFileData *bfd = NULL;
 	
 	/* try to load ourself, will only work if we are a runtime */
 	if (blo_is_a_runtime(progname)) {
 		bfd= blo_read_runtime(progname, &error);
-	}
-	if (bfd) {
-		bfd->type= BLENFILETYPE_RUNTIME;
-		strcpy(bfd->main->name, progname);
-	} else {
-		if (filename) {
-			return load_game_data(filename, NULL);
-//			bfd= BLO_read_from_file(filename, &error);
+		if (bfd) {
+			bfd->type= BLENFILETYPE_RUNTIME;
+			strcpy(bfd->main->name, progname);
 		}
+	} else {
+		bfd= BLO_read_from_file(progname, &error);
 	}
-	
+ 	
 	/*
 	if (bfd && bfd->type == BLENFILETYPE_BLEND) {
 		BLO_blendfiledata_free(bfd);
 		bfd = NULL;
 		error = BRE_NOT_A_PUBFILE;
 	}
 	*/
 	
-	if (!bfd) {
-		if (filename) {
+	if (!bfd && filename) {
+		bfd = load_game_data(filename);
+		if (!bfd) {
 			printf("Loading %s failed: %s\n", filename, BLO_bre_as_string(error));
 		}
 	}
 	
 	return bfd;
@@ -433,11 +431,11 @@ int main(int argc, char** argv)
 						// base the actuator filename with respect
 						// to the original file working directory
 						strcpy(basedpath, exitstring.Ptr());
 						BLI_convertstringcode(basedpath, pathname, 0);
 						
-						bfd = load_game_data(NULL, basedpath);
+						bfd = load_game_data(basedpath);
 					}
 					else
 					{
 						bfd = load_game_data(argv[0], filename);
 					}

```


## base: 2bdb872:COM_NodeOperationBuilder.cpp

commit 2bdb872cfb90feae214088954d243820e4992c3b (2014-07-15): Fix T41067: Muted nodes still do data type conversions.
file: source/blender/compositor/intern/COM_NodeOperationBuilder.cpp

### The change
```
diff --git a/source/blender/compositor/intern/COM_NodeOperationBuilder.cpp b/source/blender/compositor/intern/COM_NodeOperationBuilder.cpp
index 6554926991c..0c8c3ed53a7 100644
--- a/source/blender/compositor/intern/COM_NodeOperationBuilder.cpp
+++ b/source/blender/compositor/intern/COM_NodeOperationBuilder.cpp
@@ -242,60 +242,67 @@ void NodeOperationBuilder::addNodeInputPreview(NodeInput *input)
 }
 
 void NodeOperationBuilder::registerViewer(ViewerOperation *viewer)
 {
 	if (m_active_viewer) {
 		if (m_current_node->isInActiveGroup()) {
 			/* deactivate previous viewer */
 			m_active_viewer->setActive(false);
 			
 			m_active_viewer = viewer;
 			viewer->setActive(true);
 		}
 	}
 	else {
 		if (m_current_node->getbNodeTree() == m_context->getbNodeTree()) {
 			m_active_viewer = viewer;
 			viewer->setActive(true);
 		}
 	}
 }
 
 /****************************
  **** Optimization Steps ****
  ****************************/
 
 void NodeOperationBuilder::add_datatype_conversions()
 {
 	Links convert_links;
 	for (Links::const_iterator it = m_links.begin(); it != m_links.end(); ++it) {
 		const Link &link = *it;
+		
+		/* proxy operations can skip data type conversion */
+		NodeOperation *from_op = &link.from()->getOperation();
+		NodeOperation *to_op = &link.to()->getOperation();
+		if (!from_op->useDatatypeConversion() || !to_op->useDatatypeConversion())
+			continue;
+		
 		if (link.from()->getDataType() != link.to()->getDataType())
 			convert_links.push_back(link);
 	}
 	for (Links::const_iterator it = convert_links.begin(); it != convert_links.end(); ++it) {
 		const Link &link = *it;
 		NodeOperation *converter = Converter::convertDataType(link.from(), link.to());
 		if (converter) {
 			addOperation(converter);
 			
 			removeInputLink(link.to());
 			addLink(link.from(), converter->getInputSocket(0));
 			addLink(converter->getOutputSocket(0), link.to());
 		}
 	}
 }
 
 void NodeOperationBuilder::add_operation_input_constants()
 {
 	/* Note: unconnected inputs cached first to avoid modifying
 	 *       m_operations while iterating over it
 	 */
 	typedef std::vector<NodeOperationInput*> Inputs;
 	Inputs pending_inputs;
 	for (Operations::const_iterator it = m_operations.begin(); it != m_operations.end(); ++it) {
 		NodeOperation *op = *it;
 		for (int k = 0; k < op->getNumberOfInputSockets(); ++k) {
 			NodeOperationInput *input = op->getInputSocket(k);
 			if (!input->isConnected())
 				pending_inputs.push_back(input);
 		}

```

### The later fix (876ccc8373f81c1f6f5dee1d44fc745c50861cbe, 55 days later): Fix T41573: Compositing reroute converts floats to red color
```
876ccc8373f81c1f6f5dee1d44fc745c50861cbe
2014-09-08
Fix T41573: Compositing reroute converts floats to red color

At compo level, only skip data type conversion if both ends of a link do not require it.

Thanks to Lukas for advices and review.


diff --git a/source/blender/compositor/intern/COM_NodeOperationBuilder.cpp b/source/blender/compositor/intern/COM_NodeOperationBuilder.cpp
index 0c8c3ed53a7..fb5bc8fcd9b 100644
--- a/source/blender/compositor/intern/COM_NodeOperationBuilder.cpp
+++ b/source/blender/compositor/intern/COM_NodeOperationBuilder.cpp
@@ -271,11 +271,11 @@ void NodeOperationBuilder::add_datatype_conversions()
 		const Link &link = *it;
 		
 		/* proxy operations can skip data type conversion */
 		NodeOperation *from_op = &link.from()->getOperation();
 		NodeOperation *to_op = &link.to()->getOperation();
-		if (!from_op->useDatatypeConversion() || !to_op->useDatatypeConversion())
+		if (!(from_op->useDatatypeConversion() || to_op->useDatatypeConversion()))
 			continue;
 		
 		if (link.from()->getDataType() != link.to()->getDataType())
 			convert_links.push_back(link);
 	}

```


## base: 7c8c83f:FLUID_3D_SOLVERS.cpp

commit 7c8c83f30dd0442a666d1f68c8bfd0cf1b68bd89 (2009-08-07): Smoke: test commit of PCG
file: intern/smoke/intern/FLUID_3D_SOLVERS.cpp

### The change
```
diff --git a/intern/smoke/intern/FLUID_3D_SOLVERS.cpp b/intern/smoke/intern/FLUID_3D_SOLVERS.cpp
index 5fd8f72d79d..c6142bbb4bc 100644
--- a/intern/smoke/intern/FLUID_3D_SOLVERS.cpp
+++ b/intern/smoke/intern/FLUID_3D_SOLVERS.cpp
@@ -1,93 +1,257 @@
 //////////////////////////////////////////////////////////////////////
 // This file is part of Wavelet Turbulence.
 // 
 // Wavelet Turbulence is free software: you can redistribute it and/or modify
 // it under the terms of the GNU General Public License as published by
 // the Free Software Foundation, either version 3 of the License, or
 // (at your option) any later version.
 // 
 // Wavelet Turbulence is distributed in the hope that it will be useful,
 // but WITHOUT ANY WARRANTY; without even the implied warranty of
 // MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 // GNU General Public License for more details.
 // 
 // You should have received a copy of the GNU General Public License
 // along with Wavelet Turbulence.  If not, see <http://www.gnu.org/licenses/>.
 // 
 // Copyright 2008 Theodore Kim and Nils Thuerey
 // 
 // FLUID_3D.cpp: implementation of the FLUID_3D class.
 //
 //////////////////////////////////////////////////////////////////////
 
 #include "FLUID_3D.h"
+
 #define SOLVER_ACCURACY 1e-06
 
+void FLUID_3D::solvePressurePre(float* field, float* b, unsigned char* skip)
+{
+	int x, y, z, index;
+
+	// i = 0
+	int i = 0;
+
+	// r = b - Ax
+	index = _slabSize + _xRes + 1;
+	for (z = 1; z < _zRes - 1; z++, index += 2 * _xRes)
+		for (y = 1; y < _yRes - 1; y++, index += 2)
+		  for (x = 1; x < _xRes - 1; x++, index++)
+		  {
+			// if the cell is a variable
+			float Acenter = 0.0f;
+			if (!skip[index])
+			{
+			  // set the matrix to the Poisson stencil in order
+			  if (!skip[index + 1]) Acenter += 1.;
+			  if (!skip[index - 1]) Acenter += 1.;
+			  if (!skip[index + _xRes]) Acenter += 1.;
+			  if (!skip[index - _xRes]) Acenter += 1.;
+			  if (!skip[index + _slabSize]) Acenter += 1.;
+			  if (!skip[index - _slabSize]) Acenter += 1.;
+			}
+		    
+			_residual[index] = b[index] - (Acenter * field[index] +  
+			  field[index - 1] * (skip[index - 1] ? 0.0 : -1.0f)+ 
+			  field[index + 1] * (skip[index + 1] ? 0.0 : -1.0f)+
+			  field[index - _xRes] * (skip[index - _xRes] ? 0.0 : -1.0f)+ 
+			  field[index + _xRes] * (skip[index + _xRes] ? 0.0 : -1.0f)+
+			  field[index - _slabSize] * (skip[index - _slabSize] ? 0.0 : -1.0f)+ 
+			  field[index + _slabSize] * (skip[index + _slabSize] ? 0.0 : -1.0f) );
+			_residual[index] = (skip[index]) ? 0.0f : _residual[index];
+
+			// P^-1
+			if(Acenter < 1.0)
+				_Precond[index] = 0.0;
+			else
+				_Precond[index] = 1.0 / Acenter;
+
+			// p = P^-1 * r
+			_direction[index] = _residual[index] * _Precond[index];
+		  }
+
+	// deltaNew = transpose(r) * p
+	float deltaNew = 0.0f;
+	index = _slabSize + _xRes + 1;
+	for (z = 1; z < _zRes - 1; z++, index += 2 * _xRes)
+		for (y = 1; y < _yRes - 1; y++, index += 2)
+		  for (x = 1; x < _xRes - 1; x++, index++)
+			deltaNew += _residual[index] * _direction[index];
+
+	// delta0 = deltaNew
+	float delta0 = deltaNew;
+
+  // While deltaNew > (eps^2) * delta0
+  const float eps  = SOLVER_ACCURACY;
+  //while ((i < _iterations) && (deltaNew > eps*delta0))
+  float maxR = 2.0f * eps;
+  // while (i < _iterations)
+  while ((i < _iterations) && (maxR > eps))
+  {
+    // (s) q = Ad (p)
+    index = _slabSize + _xRes + 1;
+    for (z = 1; z < _zRes - 1; z++, index += 2 * _xRes)
+      for (y = 1; y < _yRes - 1; y++, index += 2)
+        for (x = 1; x < _xRes - 1; x++, index++)
+        {
+          // if the cell is a variable
+          float Acenter = 0.0f;
+          if (!skip[index])
+          {
+            // set the matrix to the Poisson stencil in order
+            if (!skip[index + 1]) Acenter += 1.;
+            if (!skip[index - 1]) Acenter += 1.;
+            if (!skip[index + _xRes]) Acenter += 1.;
+            if (!skip[index - _xRes]) Acenter += 1.;
+            if (!skip[index + _slabSize]) Acenter += 1.;
+            if (!skip[index - _slabSize]) Acenter += 1.;
+          }
+          
+          _q[index] = Acenter * _direction[index] +  
+            _direction[index - 1] * (skip[index - 1] ? 0.0 : -1.0f) + 
+            _direction[index + 1] * (skip[index + 1] ? 0.0 : -1.0f) +
+            _direction[index - _xRes] * (skip[index - _xRes] ? 0.0 : -1.0f) + 
+            _direction[index + _xRes] * (skip[index + _xRes] ? 0.0 : -1.0f)+
+            _direction[index - _slabSize] * (skip[index - _slabSize] ? 0.0 : -1.0f) + 
+            _direction[index + _slabSize] * (skip[index + _slabSize] ? 0.0 : -1.0f);
+          _q[index] = (skip[index]) ? 0.0f : _q[index];
+        }
+
+    // alpha = deltaNew / (transpose(d) * q)
+    float alpha = 0.0f;
+    index = _slabSize + _xRes + 1;
+    for (z = 1; z < _zRes - 1; z++, index += 2 * _xRes)
+      for (y = 1; y < _yRes - 1; y++, index += 2)
+        for (x = 1; x < _xRes - 1; x++, index++)
+          alpha += _direction[index] * _q[index];
+    if (fabs(alpha) > 0.0f)
+      alpha = deltaNew / alpha;
+
+    // x = x + alpha * d
+    index = _slabSize + _xRes + 1;
+    for (z = 1; z < _zRes - 1; z++, index += 2 * _xRes)
+      for (y = 1; y < _yRes - 1; y++, index += 2)
+        for (x = 1; x < _xRes - 1; x++, index++)
+          field[index] += alpha * _direction[index];
+
+    // r = r - alpha * q
+	maxR = 0.0;
+    index = _slabSize + _xRes + 1;
+    for (z = 1; z < _zRes - 1; z++, index += 2 * _xRes)
+      for (y = 1; y < _yRes - 1; y++, index += 2)
+        for (x = 1; x < _xRes - 1; x++, index++)
+        {
+          _residual[index] -= alpha * _q[index];
+		  // maxR = (_residual[index] > maxR) ? _residual[index] : maxR;
+        }
+
+	// if(maxR <= eps)
+	// 	break;
+
+	// h = P^-1 * r
+	 index = _slabSize + _xRes + 1;
+    for (z = 1; z < _zRes - 1; z++, index += 2 * _xRes)
+      for (y = 1; y < _yRes - 1; y++, index += 2)
+        for (x = 1; x < _xRes - 1; x++, index++)
+		{
+			_h[index] = _Precond[index] * _residual[index];
+		}
+
+    // deltaOld = deltaNew
+    float deltaOld = deltaNew;
+
+    // deltaNew = transpose(r) * h
+    deltaNew = 0.0f;
+    index = _slabSize + _xRes + 1;
+    for (z = 1; z < _zRes - 1; z++, index += 2 * _xRes)
+      for (y = 1; y < _yRes - 1; y++, index += 2)
+        for (x = 1; x < _xRes - 1; x++, index++)
+		{
+          deltaNew += _residual[index] * _h[index];
+		  maxR = (_residual[index]* _h[index] > maxR) ? _residual[index]* _h[index] : maxR;
+		}
+
+    // beta = deltaNew / deltaOld
+    float beta = deltaNew / deltaOld;
+
+    // d = h + beta * d
+    index = _slabSize + _xRes + 1;
+    for (z = 1; z < _zRes - 1; z++, index += 2 * _xRes)
+      for (y = 1; y < _yRes - 1; y++, index += 2)
+        for (x = 1; x < _xRes - 1; x++, index++)
+          _direction[index] = _h[index] + beta * _direction[index];
+
+    // i = i + 1
+    i++;
+  }
+  cout << i << " iterations converged to " << maxR << endl;
+}
+
 //////////////////////////////////////////////////////////////////////
 // solve the poisson equation with CG
 //////////////////////////////////////////////////////////////////////
 void FLUID_3D::solvePressure(float* field, float* b, unsigned char* skip)
 {
   int x, y, z, index;
 
   // i = 0
   int i = 0;
 
   // r = b - Ax
   index = _slabSize + _xRes + 1;
   for (z = 1; z < _zRes - 1; z++, index += 2 * _xRes)
     for (y = 1; y < _yRes - 1; y++, index += 2)
       for (x = 1; x < _xRes - 1; x++, index++)
       {
         // if the cell is a variable
         float Acenter = 0.0f;
         if (!skip[index])
         {
           // set the matrix to the Poisson stencil in order
           if (!skip[index + 1]) Acenter += 1.;
           if (!skip[index - 1]) Acenter += 1.;
           if (!skip[index + _xRes]) Acenter += 1.;
           if (!skip[index - _xRes]) Acenter += 1.;
           if (!skip[index + _slabSize]) Acenter += 1.;
           if (!skip[index - _slabSize]) Acenter += 1.;
         }
         
         _residual[index] = b[index] - (Acenter * field[index] +  
           field[index - 1] * (skip[index - 1] ? 0.0 : -1.0f)+ 
           field[index + 1] * (skip[index + 1] ? 0.0 : -1.0f)+
           field[index - _xRes] * (skip[index - _xRes] ? 0.0 : -1.0f)+ 
           field[index + _xRes] * (skip[index + _xRes] ? 0.0 : -1.0f)+
           field[index - _slabSize] * (skip[index - _slabSize] ? 0.0 : -1.0f)+ 
           field[index + _slabSize] * (skip[index + _slabSize] ? 0.0 : -1.0f) );
         _residual[index] = (skip[index]) ? 0.0f : _residual[index];
       }
+	
 
   // d = r
   index = _slabSize + _xRes + 1;
   for (z = 1; z < _zRes - 1; z++, index += 2 * _xRes)
     for (y = 1; y < _yRes - 1; y++, index += 2)
       for (x = 1; x < _xRes - 1; x++, index++)
         _direction[index] = _residual[index];
 
   // deltaNew = transpose(r) * r
   float deltaNew = 0.0f;
   index = _slabSize + _xRes + 1;
   for (z = 1; z < _zRes - 1; z++, index += 2 * _xRes)
     for (y = 1; y < _yRes - 1; y++, index += 2)
       for (x = 1; x < _xRes - 1; x++, index++)
         deltaNew += _residual[index] * _residual[index];
 
   // delta0 = deltaNew
   // float delta0 = deltaNew;
 
   // While deltaNew > (eps^2) * delta0
   const float eps  = SOLVER_ACCURACY;
   float maxR = 2.0f * eps;
   while ((i < _iterations) && (maxR > eps))
   {
     // q = Ad
     index = _slabSize + _xRes + 1;
     for (z = 1; z < _zRes - 1; z++, index += 2 * _xRes)
       for (y = 1; y < _yRes - 1; y++, index += 2)
         for (x = 1; x < _xRes - 1; x++, index++)
         {
@@ -287,33 +451,33 @@ void FLUID_3D::solveHeat(float* field, float* b, unsigned char* skip)
         for (x = 1; x < _xRes - 1; x++, index++)
         {
           _residual[index] -= alpha * _q[index];
           maxR = (_residual[index] > maxR) ? _residual[index] : maxR;
         }
 
     // deltaOld = deltaNew
     float deltaOld = deltaNew;
 
     // deltaNew = transpose(r) * r
     deltaNew = 0.0f;
     index = _slabSize + _xRes + 1;
     for (z = 1; z < _zRes - 1; z++, index += 2 * _xRes)
       for (y = 1; y < _yRes - 1; y++, index += 2)
         for (x = 1; x < _xRes - 1; x++, index++)
           deltaNew += _residual[index] * _residual[index];
 
     // beta = deltaNew / deltaOld
     float beta = deltaNew / deltaOld;
 
     // d = r + beta * d
     index = _slabSize + _xRes + 1;
     for (z = 1; z < _zRes - 1; z++, index += 2 * _xRes)
       for (y = 1; y < _yRes - 1; y++, index += 2)
         for (x = 1; x < _xRes - 1; x++, index++)
           _direction[index] = _residual[index] + beta * _direction[index];
 
     // i = i + 1
     i++;
   }
-  cout << i << " iterations converged to " << maxR << endl;
+  // cout << i << " iterations converged to " << maxR << endl;
 }
 

```

### The later fix (ce273aee084fd367245d20a15b307d4ad99584d8, 0 days later): smoke: - Bugfix: a bit too fast ;-) Better do it right too (problem with res > 150) - fixing high res view button which disappeared sometimes - fixing tooltip
```
ce273aee084fd367245d20a15b307d4ad99584d8
2009-08-07
smoke: - Bugfix: a bit too fast ;-) Better do it right too (problem with res > 150) - fixing high res view button which disappeared sometimes - fixing tooltip



diff --git a/intern/smoke/intern/FLUID_3D_SOLVERS.cpp b/intern/smoke/intern/FLUID_3D_SOLVERS.cpp
index c6142bbb4bc..51929e1194b 100644
--- a/intern/smoke/intern/FLUID_3D_SOLVERS.cpp
+++ b/intern/smoke/intern/FLUID_3D_SOLVERS.cpp
@@ -83,11 +83,11 @@ void FLUID_3D::solvePressurePre(float* field, float* b, unsigned char* skip)
   // While deltaNew > (eps^2) * delta0
   const float eps  = SOLVER_ACCURACY;
   //while ((i < _iterations) && (deltaNew > eps*delta0))
   float maxR = 2.0f * eps;
   // while (i < _iterations)
-  while ((i < _iterations) && (maxR > eps))
+  while ((i < _iterations) && (maxR > 0.001*eps))
   {
     // (s) q = Ad (p)
     index = _slabSize + _xRes + 1;
     for (z = 1; z < _zRes - 1; z++, index += 2 * _xRes)
       for (y = 1; y < _yRes - 1; y++, index += 2)
@@ -181,11 +181,11 @@ void FLUID_3D::solvePressurePre(float* field, float* b, unsigned char* skip)
           _direction[index] = _h[index] + beta * _direction[index];
 
     // i = i + 1
     i++;
   }
-  cout << i << " iterations converged to " << maxR << endl;
+  // cout << i << " iterations converged to " << sqrt(maxR) << endl;
 }
 
 //////////////////////////////////////////////////////////////////////
 // solve the poisson equation with CG
 //////////////////////////////////////////////////////////////////////
@@ -328,11 +328,11 @@ void FLUID_3D::solvePressure(float* field, float* b, unsigned char* skip)
           _direction[index] = _residual[index] + beta * _direction[index];
 
     // i = i + 1
     i++;
   }
-  cout << i << " iterations converged to " << maxR << endl;
+  // cout << i << " iterations converged to " << maxR << endl;
 }
 
 //////////////////////////////////////////////////////////////////////
 // solve the heat equation with CG
 //////////////////////////////////////////////////////////////////////

```


## base: 440c6c8:space_image.cc

commit 440c6c8b6f522995072d4890c31dbe2efc87d257 (2025-06-02): Fix #138662: Image Editor View and Mask modes show UVs
file: source/blender/editors/space_image/space_image.cc

### The change
```
diff --git a/source/blender/editors/space_image/space_image.cc b/source/blender/editors/space_image/space_image.cc
index e27481456b7..908421d5997 100644
--- a/source/blender/editors/space_image/space_image.cc
+++ b/source/blender/editors/space_image/space_image.cc
@@ -384,61 +384,61 @@ static void image_listener(const wmSpaceTypeListenerParams *params)
     }
     case NC_GEOM: {
       switch (wmn->data) {
         case ND_DATA:
         case ND_SELECT:
           image_scopes_tag_refresh(area);
           ED_area_tag_refresh(area);
           ED_area_tag_redraw(area);
           break;
       }
       break;
     }
     case NC_OBJECT: {
       switch (wmn->data) {
         case ND_TRANSFORM:
         case ND_MODIFIER: {
           const Scene *scene = WM_window_get_active_scene(win);
           ViewLayer *view_layer = WM_window_get_active_view_layer(win);
           BKE_view_layer_synced_ensure(scene, view_layer);
           Object *ob = BKE_view_layer_active_object_get(view_layer);
           /* \note With a geometry nodes modifier, the UVs on `ob` can change in response to
            * any change on `wmn->reference`. If we could track the upstream dependencies,
            * unnecessary redraws could be reduced. Until then, just redraw. See #98594. */
           if (ob && (ob->mode & OB_MODE_EDIT) && sima->mode == SI_MODE_UV) {
             if (sima->lock && (sima->flag & SI_DRAWSHADOW)) {
               ED_area_tag_refresh(area);
               ED_area_tag_redraw(area);
             }
           }
           else if (ob) {
-            if (sima->lock && !(sima->flag & SI_NO_DRAW_UV_GUIDE)) {
+            if (sima->lock && !(sima->flag & SI_NO_DRAW_UV_GUIDE) && sima->mode == SI_MODE_PAINT) {
               ED_area_tag_refresh(area);
               ED_area_tag_redraw(area);
             }
           }
           break;
         }
       }
 
       break;
     }
     case NC_ID: {
       if (wmn->action == NA_RENAME) {
         ED_area_tag_redraw(area);
       }
       break;
     }
     case NC_WM:
       if (wmn->data == ND_UNDO) {
         ED_area_tag_redraw(area);
         ED_area_tag_refresh(area);
       }
       break;
   }
 }
 
 const char *image_context_dir[] = {"edit_image", "edit_mask", nullptr};
 
 static int /*eContextResult*/ image_context(const bContext *C,
                                             const char *member,
                                             bContextDataResult *result)


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

          else if (ob) {
            if (sima->lock && !(sima->flag & SI_NO_DRAW_UV_GUIDE) && sima->mode == SI_MODE_PAINT) {
              ED_area_tag_refresh(area);
              ED_area_tag_redraw(area);
            }
          }

```

### The later fix (e906fe2738789a63e64cfb5f03a32a48c56c9838, 3 days later): Fix: UV Editor doesn't show UVs in non-edit modes
```
e906fe2738789a63e64cfb5f03a32a48c56c9838
2025-06-05
Fix: UV Editor doesn't show UVs in non-edit modes

Introduced in 440c6c8b6f522995072d4890c31dbe2efc87d257

Pull Request: https://projects.blender.org/blender/blender/pulls/139857


diff --git a/source/blender/editors/space_image/space_image.cc b/source/blender/editors/space_image/space_image.cc
index 908421d5997..c100c87bcb5 100644
--- a/source/blender/editors/space_image/space_image.cc
+++ b/source/blender/editors/space_image/space_image.cc
@@ -409,11 +409,13 @@ static void image_listener(const wmSpaceTypeListenerParams *params)
               ED_area_tag_refresh(area);
               ED_area_tag_redraw(area);
             }
           }
           else if (ob) {
-            if (sima->lock && !(sima->flag & SI_NO_DRAW_UV_GUIDE) && sima->mode == SI_MODE_PAINT) {
+            if (sima->lock && !(sima->flag & SI_NO_DRAW_UV_GUIDE) &&
+                ELEM(sima->mode, SI_MODE_PAINT, SI_MODE_UV))
+            {
               ED_area_tag_refresh(area);
               ED_area_tag_redraw(area);
             }
           }
           break;

```


## base: 070f12d:GPG_ghost.cpp

commit 070f12d0ddd186769b0c0760e5ccd2de08d1e493 (2009-09-03): sound init/exit so at least the player opens
file: source/gameengine/GamePlayer/ghost/GPG_ghost.cpp

### The change
```
diff --git a/source/gameengine/GamePlayer/ghost/GPG_ghost.cpp b/source/gameengine/GamePlayer/ghost/GPG_ghost.cpp
index 2433c587179..d399d6b3443 100644
--- a/source/gameengine/GamePlayer/ghost/GPG_ghost.cpp
+++ b/source/gameengine/GamePlayer/ghost/GPG_ghost.cpp
@@ -32,60 +32,61 @@
 #include <math.h>
 
 #ifdef __linux__
 #ifdef __alpha__
 #include <signal.h>
 #endif /* __alpha__ */
 #endif /* __linux__ */
 
 #ifdef __APPLE__
 // Can't use Carbon right now because of double defined type ID (In Carbon.h and DNA_ID.h, sigh)
 //#include <Carbon/Carbon.h>
 //#include <CFBundle.h>
 #endif // __APPLE__
 #include "GEN_messaging.h"
 #include "KX_KetsjiEngine.h"
 #include "KX_PythonInit.h"
 
 /**********************************
 * Begin Blender include block
 **********************************/
 #ifdef __cplusplus
 extern "C"
 {
 #endif  // __cplusplus
 #include "MEM_guardedalloc.h"
 #include "BKE_blender.h"	
 #include "BKE_global.h"	
 #include "BKE_icons.h"	
 #include "BKE_node.h"	
 #include "BKE_report.h"	
+#include "BKE_sound.h"	
 #include "BLI_blenlib.h"
 #include "DNA_scene_types.h"
 #include "BLO_readfile.h"
 #include "BLO_readblenfile.h"
 #include "IMB_imbuf.h"
 	
 	int GHOST_HACK_getFirstFile(char buf[]);
 	
 #ifdef __cplusplus
 }
 #endif // __cplusplus
 
 #include "GPU_draw.h"
 
 /**********************************
 * End Blender include block
 **********************************/
 
 #include "SYS_System.h"
 #include "GPG_Application.h"
 
 #include "GHOST_ISystem.h"
 #include "RAS_IRasterizer.h"
 
 #include "BKE_main.h"
 #include "BKE_utildefines.h"
 
 #include "RNA_define.h"
 
 #ifdef WIN32
@@ -331,60 +332,62 @@ int main(int argc, char** argv)
     WindowRef 		window;
     OSStatus		err;
 	
 	  // Create a Nib reference passing the name of the nib file (without the .nib extension)
 	  // CreateNibReference only searches into the application bundle.
 	  err = ::CreateNibReference(CFSTR("main"), &nibRef);
 	  if (err) return -1;
 	  
 		// Once the nib reference is created, set the menu bar. "MainMenu" is the name of the menu bar
 		// object. This name is set in InterfaceBuilder when the nib is created.
 		err = ::SetMenuBarFromNib(nibRef, CFSTR("MenuBar"));
 		if (err) return -1;
 		
 		  // We don't need the nib reference anymore.
 		  ::DisposeNibReference(nibRef);
     */
 #endif // __APPLE__
 
 	RNA_init();
 
 	init_nodesystem();
 	
 	initglobals();
 
 	GEN_init_messaging_system();
 
 #ifdef WITH_QUICKTIME
 	quicktime_init();
 #endif
 
+	sound_init();
+
 	libtiff_init();
  
 	// Parse command line options
 #ifndef NDEBUG
 	printf("argv[0] = '%s'\n", argv[0]);
 #endif
 
 #ifdef WIN32
 	if (scr_saver_init(argc, argv))
 	{
 		switch (scr_saver_mode)
 		{
 		case SCREEN_SAVER_MODE_CONFIGURATION:
 			MessageBox(scr_saver_hwnd, "This screen saver has no options that you can set", "Screen Saver", MB_OK);
 			break;
 		case SCREEN_SAVER_MODE_PASSWORD:
 			/* This is W95 only, which we currently do not support.
 			   Fall-back to normal screen saver behaviour in that case... */
 		case SCREEN_SAVER_MODE_SAVER:
 			fullScreen = true;
 			fullScreenParFound = true;
 			break;
 
 		case SCREEN_SAVER_MODE_PREVIEW:
 			/* This will actually be handled somewhere below... */
 			break;
 		}
 	}
 #endif
 	for (i = 1; (i < argc) && !error 
@@ -791,35 +794,37 @@ int main(int argc, char** argv)
 						bool run = true;
 						while (run)
 						{
 							system->processEvents(false);
 							system->dispatchEvents();
 							if ((exitcode = app.getExitRequested()))
 							{
 								run = false;
 								exitstring = app.getExitString();
 							}
 						}
 						app.StopGameEngine();
 
 						BLO_blendfiledata_free(bfd);
 					}
 				} while (exitcode == KX_EXIT_REQUEST_RESTART_GAME || exitcode == KX_EXIT_REQUEST_START_OTHER_GAME);
 			}
 
 			// Seg Fault; icon.c gIcons == 0
 			BKE_icons_free();
 
 			// Dispose the system
 			GHOST_ISystem::disposeSystem();
 		} else {
 			error = true;
 			printf("error: couldn't create a system.\n");
 		}
 	}
 
 	free_nodesystem();
+	
+	sound_exit();
 
 	return error ? -1 : 0;
 }
 
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 * Contributor(s): none yet.
 *
 * ***** END GPL LICENSE BLOCK *****
* Start up of the Blender Player on GHOST.
*/

#include <iostream>
#include <math.h>

#ifdef __linux__
#ifdef __alpha__
#include <signal.h>
#endif /* __alpha__ */
#endif /* __linux__ */

#ifdef __APPLE__
// Can't use Carbon right now because of double defined type ID (In Carbon.h and DNA_ID.h, sigh)
//#include <Carbon/Carbon.h>
//#include <CFBundle.h>
#endif // __APPLE__
#include "GEN_messaging.h"
#include "KX_KetsjiEngine.h"
#include "KX_PythonInit.h"

/**********************************
* Begin Blender include block
**********************************/
#ifdef __cplusplus
extern "C"
{
#endif  // __cplusplus
#include "MEM_guardedalloc.h"
#include "BKE_blender.h"	
#include "BKE_global.h"	
#include "BKE_icons.h"	
#include "BKE_node.h"	
#include "BKE_report.h"	
#include "BKE_sound.h"	
#include "BLI_blenlib.h"
#include "DNA_scene_types.h"
#include "BLO_readfile.h"
#include "BLO_readblenfile.h"
#include "IMB_imbuf.h"
	
	int GHOST_HACK_getFirstFile(char buf[]);
	
#ifdef __cplusplus
}

int main(int argc, char** argv)
{
	int i;
	int argc_py_clamped= argc; /* use this so python args can be added after ' - ' */
	bool error = false;
	SYS_SystemHandle syshandle = SYS_GetSystem();
	bool fullScreen = false;
	bool fullScreenParFound = false;
	bool windowParFound = false;
	bool closeConsole = true;
	RAS_IRasterizer::StereoMode stereomode = RAS_IRasterizer::RAS_STEREO_NOSTEREO;
	bool stereoWindow = false;
	bool stereoParFound = false;
	int windowLeft = 100;
	int windowTop = 100;
	int windowWidth = 640;
	int windowHeight = 480;
	GHOST_TUns32 fullScreenWidth = 0;
	GHOST_TUns32 fullScreenHeight= 0;
	int fullScreenBpp = 32;
	int fullScreenFrequency = 60;
	GHOST_TEmbedderWindowID parentWindow = 0;


	
#ifdef __linux__
#ifdef __alpha__
	signal (SIGFPE, SIG_IGN);
#endif /* __alpha__ */
#endif /* __linux__ */
	BLI_where_am_i(bprogname, argv[0]);
#ifdef __APPLE__
    // Can't use Carbon right now because of double defined type ID (In Carbon.h and DNA_ID.h, sigh)
    /*
    IBNibRef 		nibRef;
    WindowRef 		window;
    OSStatus		err;
	
	  // Create a Nib reference passing the name of the nib file (without the .nib extension)
	  // CreateNibReference only searches into the application bundle.
	  err = ::CreateNibReference(CFSTR("main"), &nibRef);
	  if (err) return -1;
	  
		// Once the nib reference is created, set the menu bar. "MainMenu" is the name of the menu bar
		// object. This name is set in InterfaceBuilder when the nib is created.
		err = ::SetMenuBarFromNib(nibRef, CFSTR("MenuBar"));
		if (err) return -1;
		
		  // We don't need the nib reference anymore.
		  ::DisposeNibReference(nibRef);
    */
#endif // __APPLE__

	RNA_init();

	init_nodesystem();
	
	initglobals();

	GEN_init_messaging_system();

#ifdef WITH_QUICKTIME
	quicktime_init();
#endif

	sound_init();

	libtiff_init();
 
	// Parse command line options
#ifndef NDEBUG
	printf("argv[0] = '%s'\n", argv[0]);
#endif

#ifdef WIN32
	if (scr_saver_init(argc, argv))
	{
		switch (scr_saver_mode)
		{
		case SCREEN_SAVER_MODE_CONFIGURATION:
			MessageBox(scr_saver_hwnd, "This screen saver has no options that you can set", "Screen Saver", MB_OK);
			break;
		case SCREEN_SAVER_MODE_PASSWORD:
			/* This is W95 only, which we currently do not support.
			   Fall-back to normal screen saver behaviour in that case... */
		case SCREEN_SAVER_MODE_SAVER:
			fullScreen = true;
			fullScreenParFound = true;
			break;

		case SCREEN_SAVER_MODE_PREVIEW:
			/* This will actually be handled somewhere below... */
			break;
		}
	}
#endif
	for (i = 1; (i < argc) && !error 
#ifdef WIN32
		&& scr_saver_mode == SCREEN_SAVER_MODE_NONE
#endif
		;)

	{
#ifndef NDEBUG
		printf("argv[%d] = '%s'   , %i\n", i, argv[i],argc);
#endif
		if (argv[i][0] == '-')
		{
			/* ignore all args after " - ", allow python to have own args */
			if (argv[i][1]=='\0') {
				argc_py_clamped= i;
				break;
			}
			
			switch (argv[i][1])
			{
			case 'g':
				// Parse game options
				{
					i++;
					if (i < argc)
					{
						char* paramname = argv[i];
						// Check for single value versus assignment
						if (i+1 < argc && (*(argv[i+1]) == '='))
						{
							i++;
							if (i + 1 < argc)
							{
								i++;
								// Assignment
								SYS_WriteCommandLineInt(syshandle, paramname, atoi(argv[i]));
								SYS_WriteCommandLineFloat(syshandle, paramname, atof(argv[i]));
								SYS_WriteCommandLineString(syshandle, paramname, argv[i]);
#ifndef NDEBUG
								printf("%s = '%s'\n", paramname, argv[i]);
#endif
								i++;
							}
							else
							{
								error = true;
								printf("error: argument assignment %s without value.\n", paramname);
							}
						}
						else
						{
//							SYS_WriteCommandLineInt(syshandle, argv[i++], 1);
						}
					}
				}
				break;

			case 'd':
				i++;
				G.f |= G_DEBUG;     /* std output printf's */
				MEM_set_memory_debug();
				break;

			case 'f':
				i++;
				fullScreen = true;
				fullScreenParFound = true;
				if ((i + 2) <= argc && argv[i][0] != '-' && argv[i+1][0] != '-')
				{
					fullScreenWidth = atoi(argv[i++]);
					fullScreenHeight = atoi(argv[i++]);
					if ((i + 1) <= argc && argv[i][0] != '-')
					{
						fullScreenBpp = atoi(argv[i++]);
						if ((i + 1) <= argc && argv[i][0] != '-')
							fullScreenFrequency = atoi(argv[i++]);
					}
				}
				break;
			case 'w':
				// Parse window position and size options
				i++;
				fullScreen = false;
				windowParFound = true;

				if ((i + 2) <= argc && argv[i][0] != '-' && argv[i+1][0] != '-')
				{
					windowWidth = atoi(argv[i++]);
					windowHeight = atoi(argv[i++]);
					if ((i +2) <= argc && argv[i][0] != '-' && argv[i+1][0] != '-')
					{
						windowLeft = atoi(argv[i++]);
						windowTop = atoi(argv[i++]);
					}
				}
				break;
					
			case 'h':
				usage(argv[0]);
				return 0;
				break;
#ifndef _WIN32
			case 'i':
				i++;
				if ( (i + 1) < argc )
					parentWindow = atoi(argv[i++]); 					
#ifndef NDEBUG
				printf("XWindows ID = %d\n", parentWindow);
#endif //NDEBUG

#endif  // _WIN32			
			case 'c':
				i++;
				closeConsole = false;
				break;
			case 's':  // stereo
				i++;
				if ((i + 1) < argc)
				{
					stereomode = (RAS_IRasterizer::StereoMode) atoi(argv[i]);
					if (stereomode < RAS_IRasterizer::RAS_STEREO_NOSTEREO || stereomode >= RAS_IRasterizer::RAS_STEREO_MAXSTEREO)
						stereomode = RAS_IRasterizer::RAS_STEREO_NOSTEREO;
					
					if(!strcmp(argv[i], "nostereo"))  // ok, redundant but clear
						stereomode = RAS_IRasterizer::RAS_STEREO_NOSTEREO;
					
					// only the hardware pageflip method needs a stereo window
					if(!strcmp(argv[i], "hwpageflip")) {
						stereomode = RAS_IRasterizer::RAS_STEREO_QUADBUFFERED;
						stereoWindow = true;
					}
					if(!strcmp(argv[i], "syncdoubling"))
						stereomode = RAS_IRasterizer::RAS_STEREO_ABOVEBELOW;
					
					if(!strcmp(argv[i], "anaglyph"))
						stereomode = RAS_IRasterizer::RAS_STEREO_ANAGLYPH;
					
					if(!strcmp(argv[i], "sidebyside"))
						stereomode = RAS_IRasterizer::RAS_STEREO_SIDEBYSIDE;
					
					if(!strcmp(argv[i], "vinterlace"))
						stereomode = RAS_IRasterizer::RAS_STEREO_VINTERLACE;
					
#if 0
					// future stuff
					if(strcmp(argv[i], "stencil")
						stereomode = RAS_STEREO_STENCIL;
#endif
					
					i++;
					stereoParFound = true;
				}
				else
				{
					error = true;
					printf("error: too few options for stereo argument.\n");
				}
				break;
			default:
				printf("Unkown argument: %s\n", argv[i++]);
				break;
			}
		}
		else
		{
			i++;
		}
	}
	
	if ((windowWidth < kMinWindowWidth) || (windowHeight < kMinWindowHeight))
	{
		error = true;
		printf("error: window size too small.\n");
	}
	
	if (error )
	{
		usage(argv[0]);
		return 0;
	}

#ifdef WIN32
	if (scr_saver_mode != SCREEN_SAVER_MODE_CONFIGURATION)
#endif
	{
#ifdef __APPLE__
		//SYS_WriteCommandLineInt(syshandle, "show_framerate", 1);
		//SYS_WriteCommandLineInt(syshandle, "nomipmap", 1);
		//fullScreen = false;		// Can't use full screen
#endif

		if (SYS_GetCommandLineInt(syshandle, "nomipmap", 0))
		{
			GPU_set_mipmap(0);
		}
		
		// Create the system
		if (GHOST_ISystem::createSystem() == GHOST_kSuccess)
		{
			GHOST_ISystem* system = GHOST_ISystem::getSystem();
			assertd(system);
			
			if (!fullScreenWidth || !fullScreenHeight)
				system->getMainDisplayDimensions(fullScreenWidth, fullScreenHeight);

```

### The later fix (944d0e908728d07a5a8da809baf448592ba9e701, 1 days later): Fixed sound stuff for gameplayer, no sound though as U.audiodevice is set to 0 (="No Audio").
```
944d0e908728d07a5a8da809baf448592ba9e701
2009-09-04
Fixed sound stuff for gameplayer, no sound though as U.audiodevice is set to 0 (="No Audio").



diff --git a/source/gameengine/GamePlayer/ghost/GPG_ghost.cpp b/source/gameengine/GamePlayer/ghost/GPG_ghost.cpp
index b7677d29507..edc32093eab 100644
--- a/source/gameengine/GamePlayer/ghost/GPG_ghost.cpp
+++ b/source/gameengine/GamePlayer/ghost/GPG_ghost.cpp
@@ -57,11 +57,10 @@ extern "C"
 #include "BKE_blender.h"	
 #include "BKE_global.h"	
 #include "BKE_icons.h"	
 #include "BKE_node.h"	
 #include "BKE_report.h"	
-#include "BKE_sound.h"	
 #include "BLI_blenlib.h"
 #include "DNA_scene_types.h"
 #include "BLO_readfile.h"
 #include "BLO_readblenfile.h"
 #include "IMB_imbuf.h"
@@ -360,12 +359,10 @@ int main(int argc, char** argv)
 
 #ifdef WITH_QUICKTIME
 	quicktime_init();
 #endif
 
-	sound_init();
-
 	libtiff_init();
  
 	// Parse command line options
 #ifndef NDEBUG
 	printf("argv[0] = '%s'\n", argv[0]);
@@ -822,12 +819,10 @@ int main(int argc, char** argv)
 			printf("error: couldn't create a system.\n");
 		}
 	}
 
 	free_nodesystem();
-	
-	sound_exit();
 
 	return error ? -1 : 0;
 }
 
 

```


## base: 8a52016:SND_OpenALDevice.cpp

commit 8a520165016f399002b03ec096be878a18aa3302 (2004-07-26): Let the game engine manage it's own sound scene.  This is to fix bug 1415 (Patch from Peter den Bak) http://projects.blender.org/tracker/index.php?func=detail&aid=1415&group_id=9&atid=125 Also release the OpenAL device & context.  These were leaked before, and would cause an assertion.
file: intern/SoundSystem/openal/SND_OpenALDevice.cpp

### The change
```
diff --git a/intern/SoundSystem/openal/SND_OpenALDevice.cpp b/intern/SoundSystem/openal/SND_OpenALDevice.cpp
index 9bdfeb73844..dfac8333a33 100644
--- a/intern/SoundSystem/openal/SND_OpenALDevice.cpp
+++ b/intern/SoundSystem/openal/SND_OpenALDevice.cpp
@@ -178,84 +178,87 @@ ALvoid alutLoadWAVMemory(ALbyte *memory,ALenum *format,ALvoid **data,ALsizei *si
 					else if (FmtHdr.Format==0x0055)
 					{
 						//MP3 WAVE
 					}
 				}
 				else if (!memcmp(ChunkHdr.Id,"smpl",4))
 				{
 					memcpy(&SmplHdr,Stream,sizeof(WAVSmplHdr_Struct));
 					*loop = (SmplHdr.Loops ? AL_TRUE : AL_FALSE);
 					Stream+=ChunkHdr.Size;
 				}
 				else Stream+=ChunkHdr.Size;
 				Stream+=ChunkHdr.Size&1;
 				FileHdr.Size-=(((ChunkHdr.Size+1)&~1)+8);
 			}
 		}
 	}
 }
 
 ALvoid alutUnloadWAV(ALenum format,ALvoid *data,ALsizei size,ALsizei freq)
 {
 	if (data)
 		free(data);
 }
 
 #endif /* WIN32 */
 
 
 
 SND_OpenALDevice::SND_OpenALDevice()
+	: m_context(NULL),
+	  m_device(NULL)
 {
     /* Removed the functionality for checking if noaudio was provided on */
     /* the commandline. */
 	m_audio = true;
 	m_context = NULL;
 	m_buffersinitialized = false;
 	m_sourcesinitialized = false;
 
 	// let's check if we can get openal to initialize...
 	if (m_audio)
 	{
 #ifdef OUDE_OPENAL
 		m_audio = true;			// openal_2.12
 		alutInit(NULL, NULL);	// openal_2.12
 #else
 		m_audio = false;
 
 		ALCdevice *dev = alcOpenDevice(NULL);
 		if (dev) {
 			m_context = alcCreateContext(dev, NULL);
 
 			if (m_context) {
 				alcMakeContextCurrent(m_context);
 				m_audio = true;
+				m_device = dev;
 			}
 		}
 
 #endif
 	}
 
 	// then try to generate some buffers
 	if (m_audio)
 	{
 		// let openal generate its buffers
 		alGenBuffers(NUM_BUFFERS, m_buffers);
 		m_buffersinitialized = true;
 		
 		for (int i = 0; i < NUM_BUFFERS; i++)
 		{
 			if (!alIsBuffer(m_buffers[i]))
 			{
 				//printf("\n\n  WARNING: OpenAL returned with an error. Continuing without audio.\n\n");
 				m_audio = false;
 				break;
 			}
 		}
 	}
 
 	// next: the sources
 	if (m_audio)
 	{
 #ifdef OUDE_OPENAL
 		ALenum alc_error = ALC_NO_ERROR;	// openal_2.12
 #elif defined(_WIN32)
@@ -275,81 +278,91 @@ SND_OpenALDevice::SND_OpenALDevice()
 
 	// let's get us a wavecache
 	if (m_audio)
 	{
 		m_wavecache = new SND_WaveCache();
 	}
 #ifndef __APPLE__	
 	m_cdrom = new SND_SDLCDDevice();
 #endif
 }
 
 void SND_OpenALDevice::UseCD(void) const
 {
 	// only fmod has CD support, so only create it here
 	SND_CDObject::CreateSystem();
 
 }
 
 void SND_OpenALDevice::MakeCurrent() const
 {
 #ifdef WIN32
 	alcMakeContextCurrent(m_context);
 #endif
 }
 
 
 
 SND_OpenALDevice::~SND_OpenALDevice()
 {
 	if (m_context) {
-		alcMakeContextCurrent(m_context);
-
+		MakeCurrent();
+		
 		if (m_buffersinitialized)
 			alDeleteBuffers(NUM_BUFFERS, m_buffers);
 
 		if (m_sourcesinitialized)
 			alDeleteSources(NUM_SOURCES, m_sources);
+		
+		alcDestroyContext(m_context);
+		m_context = NULL;
 	}
 	
 	// let's see if we used the cd. if not, just leave it alone
 	SND_CDObject* pCD = SND_CDObject::Instance();
 	
 	if (pCD)
 	{
 		this->StopCD();
 		SND_CDObject::DisposeSystem();
 	}
 #ifndef __APPLE__
 	if (m_cdrom)
 		delete m_cdrom;
 #endif
+#ifdef OUDE_OPENAL
+	if (m_audio)
+		alutExit();
+#else
+	if (m_device)
+		alcCloseDevice((ALCdevice*) m_device);
+#endif
 }
 
 
 
 SND_WaveSlot* SND_OpenALDevice::LoadSample(const STR_String& name,
 										  void* memlocation,
 										  int size)
 {
 	SND_WaveSlot* waveslot = NULL;
 	STR_String samplename = name;
 	
 	if (m_audio)
 	{
 		/* create the waveslot */
 		waveslot = m_wavecache->GetWaveSlot(samplename);
 
 		/* do we support this sample? */
 		if (SND_IsSampleValid(name, memlocation))
 		{
 			if (waveslot)
 			{
 				int buffer = waveslot->GetBuffer();
 				void* data = NULL;
 				char loop = 'a';
 				int sampleformat, bitrate, numberofchannels;
 				ALenum al_error = alGetError();
 				
 #ifdef OUDE_OPENAL
 				unsigned int samplerate, numberofsamples;		// openal_2.12
 #else
@@ -543,61 +556,61 @@ int SND_OpenALDevice::GetPlayState(int id)
 	case AL_STOPPED:
 		{
 			result = SND_STOPPED;
 			break;
 		}
 	default:
 		result = SND_UNKNOWN;
 	}
 
     return result;
 }
 
 
 
 // make the source play
 void SND_OpenALDevice::PlayObject(int id)
 {
 	alSourcePlay(m_sources[id]);
 }
 
 
 
 // make the source stop
 void SND_OpenALDevice::StopObject(int id) const
 {
 	float obpos[3] = {0,0,0};
 	float obvel[3] = {0,0,0};
 
 	alSourcefv(m_sources[id], AL_POSITION, obpos);
 	alSourcefv(m_sources[id], AL_VELOCITY, obvel);
-	
+
 	alSourcef(m_sources[id], AL_GAIN, 1.0);
 	alSourcef(m_sources[id], AL_PITCH, 1.0);
 	alSourcei(m_sources[id], AL_LOOPING, AL_FALSE);
 	alSourceStop(m_sources[id]);
 }
 
 
 
 // stop all sources
 void SND_OpenALDevice::StopAllObjects()
 {
 	alSourceStopv(NUM_SOURCES, m_sources);
 }
 
 
 
 // pause the source
 void SND_OpenALDevice::PauseObject(int id) const
 {
 	alSourcePause(m_sources[id]);
 }
 
 
 
 // source properties stuff ////////////////////////////////////////////////////////////
 
 
 
 // give openal the object's pitch
 void SND_OpenALDevice::SetObjectPitch(int id, MT_Scalar pitch) const


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

	: m_context(NULL),
	  m_device(NULL)
{
    /* Removed the functionality for checking if noaudio was provided on */
    /* the commandline. */
	m_audio = true;
	m_context = NULL;
	m_buffersinitialized = false;
	m_sourcesinitialized = false;

	// let's check if we can get openal to initialize...
	if (m_audio)
	{
#ifdef OUDE_OPENAL
		m_audio = true;			// openal_2.12
		alutInit(NULL, NULL);	// openal_2.12
#else
		m_audio = false;

		ALCdevice *dev = alcOpenDevice(NULL);
		if (dev) {
			m_context = alcCreateContext(dev, NULL);

			if (m_context) {
				alcMakeContextCurrent(m_context);
				m_audio = true;
				m_device = dev;
			}
		}

#endif
	}

	// then try to generate some buffers
	if (m_audio)
	{
		// let openal generate its buffers
		alGenBuffers(NUM_BUFFERS, m_buffers);
		m_buffersinitialized = true;
		
		for (int i = 0; i < NUM_BUFFERS; i++)
		{
			if (!alIsBuffer(m_buffers[i]))
			{
				//printf("\n\n  WARNING: OpenAL returned with an error. Continuing without audio.\n\n");
				m_audio = false;
				break;
			}
		}
	}

	// next: the sources
	if (m_audio)
	{
#ifdef OUDE_OPENAL
		ALenum alc_error = ALC_NO_ERROR;	// openal_2.12
#elif defined(_WIN32)
		// alcGetError has no arguments on windows
		ALenum alc_error = alcGetError();       // openal_2.14+
#else
		ALenum alc_error = alcGetError(NULL);	// openal_2.14+
#endif

		// let openal generate its sources
		if (alc_error == ALC_NO_ERROR)
		{
			alGenSources(NUM_SOURCES, m_sources);
			m_sourcesinitialized = true;
		}
	}

	// let's get us a wavecache
	if (m_audio)
	{
		m_wavecache = new SND_WaveCache();
	}
#ifndef __APPLE__	
	m_cdrom = new SND_SDLCDDevice();
#endif
}

```

### The later fix (5d04d876f724626c36e5feba2dd6c16a3049243b, 132 days later): Fix for bug #1875:
```
5d04d876f724626c36e5feba2dd6c16a3049243b
2004-12-05
Fix for bug #1875:

OpenAL (pthreads) was generating a SIGHUP at alcDestroyContext().

Fix by setting SIGHUP to ignore.


diff --git a/intern/SoundSystem/openal/SND_OpenALDevice.cpp b/intern/SoundSystem/openal/SND_OpenALDevice.cpp
index 6eea000559d..a7f7b075efa 100644
--- a/intern/SoundSystem/openal/SND_OpenALDevice.cpp
+++ b/intern/SoundSystem/openal/SND_OpenALDevice.cpp
@@ -58,10 +58,12 @@
 #else
 #include <unistd.h>
 #endif
 #include <fcntl.h>
 
+#include <signal.h>
+
 /* untill openal gets unified we need this hack for non-windows systems */
 #if !defined(WIN32) && !defined(ALC_MAJOR_VERSION)
 
 #include <malloc.h>
 
@@ -206,11 +208,12 @@ ALvoid alutUnloadWAV(ALenum format,ALvoid *data,ALsizei size,ALsizei freq)
 #define OUDE_OPENAL 1
 #endif
 
 
 SND_OpenALDevice::SND_OpenALDevice()
-	: m_context(NULL),
+	: SND_AudioDevice(),
+	  m_context(NULL),
 	  m_device(NULL)
 {
     /* Removed the functionality for checking if noaudio was provided on */
     /* the commandline. */
 	m_audio = true;
@@ -233,10 +236,24 @@ SND_OpenALDevice::SND_OpenALDevice()
 
 			if (m_context) {
 				alcMakeContextCurrent(m_context);
 				m_audio = true;
 				m_device = dev;
+#ifdef __linux__
+				/*
+				*   SIGHUP Hack:
+				*
+				*   On Linux, alcDestroyContext generates a SIGHUP (Hangup) when killing the OpenAL
+				*   mixer thread, which kills Blender.
+				*  
+				*   So we set the signal to ignore....
+				*
+				*   TODO: check if this applies to other platforms.
+				*
+				*/
+				signal(SIGHUP, SIG_IGN);
+#endif
 			}
 		}
 
 #endif
 	}
@@ -305,23 +322,37 @@ void SND_OpenALDevice::MakeCurrent() const
 
 
 
 SND_OpenALDevice::~SND_OpenALDevice()
 {
+	MakeCurrent();
+	
+	if (m_buffersinitialized)
+	{
+		alDeleteBuffers(NUM_BUFFERS, m_buffers);
+		m_buffersinitialized = false;
+	}
+	
+	if (m_sourcesinitialized)
+	{
+		for (int i = 0; i < NUM_SOURCES; i++)
+			alSourceStop(m_sources[i]);
+		
+		alDeleteSources(NUM_SOURCES, m_sources);
+		m_sourcesinitialized = false;
+	}
+	
 	if (m_context) {
 		MakeCurrent();
-		
-		if (m_buffersinitialized)
-			alDeleteBuffers(NUM_BUFFERS, m_buffers);
-
-		if (m_sourcesinitialized)
-			alDeleteSources(NUM_SOURCES, m_sources);
-		
 		alcDestroyContext(m_context);
 		m_context = NULL;
 	}
 	
+#ifdef __linux__
+	// restore the signal state above.
+	signal(SIGHUP, SIG_DFL);
+#endif	
 	// let's see if we used the cd. if not, just leave it alone
 	SND_CDObject* pCD = SND_CDObject::Instance();
 	
 	if (pCD)
 	{

```


## base: 3dc4839:grease_pencil_convert_legacy.cc

commit 3dc483982ce4491e18a75f443a7e032617ec14a0 (2024-02-29): GPv2: LineArt: Conversion code
file: source/blender/blenkernel/intern/grease_pencil_convert_legacy.cc

### The change
```
diff --git a/source/blender/blenkernel/intern/grease_pencil_convert_legacy.cc b/source/blender/blenkernel/intern/grease_pencil_convert_legacy.cc
index e83523623b5..d2618ad0cef 100644
--- a/source/blender/blenkernel/intern/grease_pencil_convert_legacy.cc
+++ b/source/blender/blenkernel/intern/grease_pencil_convert_legacy.cc
@@ -1571,60 +1571,70 @@ static void legacy_object_modifier_weight_proximity(Object &object, GpencilModif
 
   md_weight_prox.flag = 0;
   if (legacy_md_weight_prox.flag & GP_WEIGHT_MULTIPLY_DATA) {
     md_weight_prox.flag |= MOD_GREASE_PENCIL_WEIGHT_PROXIMITY_MULTIPLY_DATA;
   }
   if (legacy_md_weight_prox.flag & GP_WEIGHT_INVERT_OUTPUT) {
     md_weight_prox.flag |= MOD_GREASE_PENCIL_WEIGHT_PROXIMITY_INVERT_OUTPUT;
   }
   STRNCPY(md_weight_prox.target_vgname, legacy_md_weight_prox.target_vgname);
   md_weight_prox.min_weight = legacy_md_weight_prox.min_weight;
   md_weight_prox.dist_start = legacy_md_weight_prox.dist_start;
   md_weight_prox.dist_end = legacy_md_weight_prox.dist_end;
   md_weight_prox.object = legacy_md_weight_prox.object;
   legacy_md_weight_prox.object = nullptr;
 
   legacy_object_modifier_influence(md_weight_prox.influence,
                                    legacy_md_weight_prox.layername,
                                    legacy_md_weight_prox.layer_pass,
                                    legacy_md_weight_prox.flag & GP_WEIGHT_INVERT_LAYER,
                                    legacy_md_weight_prox.flag & GP_WEIGHT_INVERT_LAYERPASS,
                                    &legacy_md_weight_prox.material,
                                    legacy_md_weight_prox.pass_index,
                                    legacy_md_weight_prox.flag & GP_WEIGHT_INVERT_MATERIAL,
                                    legacy_md_weight_prox.flag & GP_WEIGHT_INVERT_PASS,
                                    legacy_md_weight_prox.vgname,
                                    legacy_md_weight_prox.flag & GP_WEIGHT_INVERT_VGROUP,
                                    nullptr,
                                    false);
 }
 
+static void legacy_object_modifier_weight_lineart(Object &object, GpencilModifierData &legacy_md)
+{
+  ModifierData &md = legacy_object_modifier_common(
+      object, eModifierType_GreasePencilWeightAngle, legacy_md);
+  auto &md_lineart = reinterpret_cast<GreasePencilLineartModifierData &>(md);
+  auto &legacy_md_lineart = reinterpret_cast<LineartGpencilModifierData &>(legacy_md);
+
+  greasepencil::convert::lineart_wrap_v3(&legacy_md_lineart, &md_lineart);
+}
+
 static void legacy_object_modifiers(Main & /*bmain*/, Object &object)
 {
   BLI_assert(BLI_listbase_is_empty(&object.modifiers));
 
   while (GpencilModifierData *gpd_md = static_cast<GpencilModifierData *>(
              BLI_pophead(&object.greasepencil_modifiers)))
   {
     switch (gpd_md->type) {
       case eGpencilModifierType_None:
         /* Unknown type, just ignore. */
         break;
       case eGpencilModifierType_Armature:
         legacy_object_modifier_armature(object, *gpd_md);
         break;
       case eGpencilModifierType_Array:
         legacy_object_modifier_array(object, *gpd_md);
         break;
       case eGpencilModifierType_Color:
         legacy_object_modifier_color(object, *gpd_md);
         break;
       case eGpencilModifierType_Dash:
         legacy_object_modifier_dash(object, *gpd_md);
         break;
       case eGpencilModifierType_Hook:
         legacy_object_modifier_hook(object, *gpd_md);
         break;
       case eGpencilModifierType_Lattice:
         legacy_object_modifier_lattice(object, *gpd_md);
         break;
       case eGpencilModifierType_Length:
@@ -1644,67 +1654,163 @@ static void legacy_object_modifiers(Main & /*bmain*/, Object &object)
         break;
       case eGpencilModifierType_Opacity:
         legacy_object_modifier_opacity(object, *gpd_md);
         break;
       case eGpencilModifierType_Smooth:
         legacy_object_modifier_smooth(object, *gpd_md);
         break;
       case eGpencilModifierType_Subdiv:
         legacy_object_modifier_subdiv(object, *gpd_md);
         break;
       case eGpencilModifierType_Thick:
         legacy_object_modifier_thickness(object, *gpd_md);
         break;
       case eGpencilModifierType_Time:
         legacy_object_modifier_time(object, *gpd_md);
         break;
       case eGpencilModifierType_Tint:
         legacy_object_modifier_tint(object, *gpd_md);
         break;
       case eGpencilModifierType_WeightAngle:
         legacy_object_modifier_weight_angle(object, *gpd_md);
         break;
       case eGpencilModifierType_WeightProximity:
         legacy_object_modifier_weight_proximity(object, *gpd_md);
         break;
 
       case eGpencilModifierType_Build:
       case eGpencilModifierType_Simplify:
       case eGpencilModifierType_Texture:
       case eGpencilModifierType_Lineart:
+        legacy_object_modifier_weight_lineart(object, *gpd_md);
+        break;
       case eGpencilModifierType_Shrinkwrap:
       case eGpencilModifierType_Envelope:
       case eGpencilModifierType_Outline:
         break;
     }
 
     BKE_gpencil_modifier_free_ex(gpd_md, 0);
   }
 }
 
 void legacy_gpencil_object(Main &bmain, Object &object)
 {
   bGPdata *gpd = static_cast<bGPdata *>(object.data);
 
   GreasePencil *new_grease_pencil = static_cast<GreasePencil *>(
       BKE_id_new(&bmain, ID_GP, gpd->id.name + 2));
   object.data = new_grease_pencil;
   object.type = OB_GREASE_PENCIL;
 
   /* NOTE: Could also use #BKE_id_free_us, to also free the legacy GP if not used anymore? */
   id_us_min(&gpd->id);
   /* No need to increase user-count of `new_grease_pencil`,
    * since ID creation already set it to 1. */
 
   legacy_gpencil_to_grease_pencil(bmain, *new_grease_pencil, *gpd);
 
   legacy_object_modifiers(bmain, object);
 
   /* Layer adjustments should be added after all other modifiers. */
   layer_adjustments_to_modifiers(bmain, *gpd, object);
   /* Thickness factor is applied after all other changes to the radii. */
   thickness_factor_to_modifier(*gpd, object);
 
   BKE_object_free_derived_caches(&object);
 }
 
+void lineart_wrap_v3(const LineartGpencilModifierData *lmd_legacy,
+                     GreasePencilLineartModifierData *lmd)
+{
+#define LMD_WRAP(var) lmd->var = lmd_legacy->var
+
+  LMD_WRAP(edge_types);
+  LMD_WRAP(source_type);
+  LMD_WRAP(use_multiple_levels);
+  LMD_WRAP(level_start);
+  LMD_WRAP(level_end);
+  LMD_WRAP(source_camera);
+  LMD_WRAP(light_contour_object);
+  LMD_WRAP(source_object);
+  LMD_WRAP(source_collection);
+  LMD_WRAP(target_material);
+  STRNCPY(lmd->source_vertex_group, lmd_legacy->source_vertex_group);
+  STRNCPY(lmd->vgname, lmd_legacy->vgname);
+  LMD_WRAP(overscan);
+  LMD_WRAP(shadow_camera_fov);
+  LMD_WRAP(shadow_camera_size);
+  LMD_WRAP(shadow_camera_near);
+  LMD_WRAP(shadow_camera_far);
+  LMD_WRAP(opacity);
+  lmd->thickness = lmd_legacy->thickness / 2;
+  LMD_WRAP(mask_switches);
+  LMD_WRAP(material_mask_bits);
+  LMD_WRAP(intersection_mask);
+  LMD_WRAP(shadow_selection);
+  LMD_WRAP(silhouette_selection);
+  LMD_WRAP(crease_threshold);
+  LMD_WRAP(angle_splitting_threshold);
+  LMD_WRAP(chain_smooth_tolerance);
+  LMD_WRAP(chaining_image_threshold);
+  LMD_WRAP(calculation_flags);
+  LMD_WRAP(flags);
+  LMD_WRAP(stroke_depth_offset);
+  LMD_WRAP(level_start_override);
+  LMD_WRAP(level_end_override);
+  LMD_WRAP(edge_types_override);
+  LMD_WRAP(shadow_selection_override);
+  LMD_WRAP(shadow_use_silhouette_override);
+  LMD_WRAP(cache);
+  LMD_WRAP(la_data_ptr);
+
+#undef LMD_WRAP
+}
+
+void lineart_unwrap_v3(LineartGpencilModifierData *lmd_legacy,
+                       const GreasePencilLineartModifierData *lmd)
+{
+#define LMD_UNWRAP(var) lmd_legacy->var = lmd->var
+
+  LMD_UNWRAP(edge_types);
+  LMD_UNWRAP(source_type);
+  LMD_UNWRAP(use_multiple_levels);
+  LMD_UNWRAP(level_start);
+  LMD_UNWRAP(level_end);
+  LMD_UNWRAP(source_camera);
+  LMD_UNWRAP(light_contour_object);
+  LMD_UNWRAP(source_object);
+  LMD_UNWRAP(source_collection);
+  LMD_UNWRAP(target_material);
+  STRNCPY(lmd_legacy->source_vertex_group, lmd->source_vertex_group);
+  STRNCPY(lmd_legacy->vgname, lmd->vgname);
+  LMD_UNWRAP(overscan);
+  LMD_UNWRAP(shadow_camera_fov);
+  LMD_UNWRAP(shadow_camera_size);
+  LMD_UNWRAP(shadow_camera_near);
+  LMD_UNWRAP(shadow_camera_far);
+  LMD_UNWRAP(opacity);
+  lmd_legacy->thickness = lmd->thickness * 2;
+  LMD_UNWRAP(mask_switches);
+  LMD_UNWRAP(material_mask_bits);
+  LMD_UNWRAP(intersection_mask);
+  LMD_UNWRAP(shadow_selection);
+  LMD_UNWRAP(silhouette_selection);
+  LMD_UNWRAP(crease_threshold);
+  LMD_UNWRAP(angle_splitting_threshold);
+  LMD_UNWRAP(chain_smooth_tolerance);
+  LMD_UNWRAP(chaining_image_threshold);
+  LMD_UNWRAP(calculation_flags);
+  LMD_UNWRAP(flags);
+  LMD_UNWRAP(stroke_depth_offset);
+  LMD_UNWRAP(level_start_override);
+  LMD_UNWRAP(level_end_override);
+  LMD_UNWRAP(edge_types_override);
+  LMD_UNWRAP(shadow_selection_override);
+  LMD_UNWRAP(shadow_use_silhouette_override);
+  LMD_UNWRAP(cache);
+  LMD_UNWRAP(la_data_ptr);
+
+#undef LMD_UNWRAP
+}
+
 }  // namespace blender::bke::greasepencil::convert


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

void lineart_wrap_v3(const LineartGpencilModifierData *lmd_legacy,
                     GreasePencilLineartModifierData *lmd)
{
#define LMD_WRAP(var) lmd->var = lmd_legacy->var

  LMD_WRAP(edge_types);
  LMD_WRAP(source_type);
  LMD_WRAP(use_multiple_levels);
  LMD_WRAP(level_start);
  LMD_WRAP(level_end);
  LMD_WRAP(source_camera);
  LMD_WRAP(light_contour_object);
  LMD_WRAP(source_object);
  LMD_WRAP(source_collection);
  LMD_WRAP(target_material);
  STRNCPY(lmd->source_vertex_group, lmd_legacy->source_vertex_group);
  STRNCPY(lmd->vgname, lmd_legacy->vgname);
  LMD_WRAP(overscan);
  LMD_WRAP(shadow_camera_fov);
  LMD_WRAP(shadow_camera_size);
  LMD_WRAP(shadow_camera_near);
  LMD_WRAP(shadow_camera_far);
  LMD_WRAP(opacity);
  lmd->thickness = lmd_legacy->thickness / 2;
  LMD_WRAP(mask_switches);
  LMD_WRAP(material_mask_bits);
  LMD_WRAP(intersection_mask);
  LMD_WRAP(shadow_selection);
  LMD_WRAP(silhouette_selection);
  LMD_WRAP(crease_threshold);
  LMD_WRAP(angle_splitting_threshold);
  LMD_WRAP(chain_smooth_tolerance);
  LMD_WRAP(chaining_image_threshold);
  LMD_WRAP(calculation_flags);
  LMD_WRAP(flags);
  LMD_WRAP(stroke_depth_offset);
  LMD_WRAP(level_start_override);
  LMD_WRAP(level_end_override);
  LMD_WRAP(edge_types_override);
  LMD_WRAP(shadow_selection_override);
  LMD_WRAP(shadow_use_silhouette_override);
  LMD_WRAP(cache);
  LMD_WRAP(la_data_ptr);

#undef LMD_WRAP
}

void lineart_unwrap_v3(LineartGpencilModifierData *lmd_legacy,
                       const GreasePencilLineartModifierData *lmd)
{
#define LMD_UNWRAP(var) lmd_legacy->var = lmd->var

  LMD_UNWRAP(edge_types);
  LMD_UNWRAP(source_type);
  LMD_UNWRAP(use_multiple_levels);
  LMD_UNWRAP(level_start);
  LMD_UNWRAP(level_end);
  LMD_UNWRAP(source_camera);
  LMD_UNWRAP(light_contour_object);
  LMD_UNWRAP(source_object);
  LMD_UNWRAP(source_collection);
  LMD_UNWRAP(target_material);
  STRNCPY(lmd_legacy->source_vertex_group, lmd->source_vertex_group);
  STRNCPY(lmd_legacy->vgname, lmd->vgname);
  LMD_UNWRAP(overscan);
  LMD_UNWRAP(shadow_camera_fov);
  LMD_UNWRAP(shadow_camera_size);
  LMD_UNWRAP(shadow_camera_near);
  LMD_UNWRAP(shadow_camera_far);
  LMD_UNWRAP(opacity);
  lmd_legacy->thickness = lmd->thickness * 2;
  LMD_UNWRAP(mask_switches);
  LMD_UNWRAP(material_mask_bits);
  LMD_UNWRAP(intersection_mask);
  LMD_UNWRAP(shadow_selection);
  LMD_UNWRAP(silhouette_selection);
  LMD_UNWRAP(crease_threshold);
  LMD_UNWRAP(angle_splitting_threshold);
  LMD_UNWRAP(chain_smooth_tolerance);
  LMD_UNWRAP(chaining_image_threshold);
  LMD_UNWRAP(calculation_flags);
  LMD_UNWRAP(flags);
  LMD_UNWRAP(stroke_depth_offset);
  LMD_UNWRAP(level_start_override);
  LMD_UNWRAP(level_end_override);
  LMD_UNWRAP(edge_types_override);
  LMD_UNWRAP(shadow_selection_override);
  LMD_UNWRAP(shadow_use_silhouette_override);
  LMD_UNWRAP(cache);
  LMD_UNWRAP(la_data_ptr);

#undef LMD_UNWRAP
}

```

### The later fix (f34a4229e0828f795a546a497265c0351b856159, 147 days later): Fix: GPv3: Lineart: Conversion from 4.2 not working correctly
```
f34a4229e0828f795a546a497265c0351b856159
2024-07-25
Fix: GPv3: Lineart: Conversion from 4.2 not working correctly

There were two issues:
* The target layer name was not copied over
* The thickness setting was being divided by two when it
resulted in thinner strokes.


diff --git a/source/blender/blenkernel/intern/grease_pencil_convert_legacy.cc b/source/blender/blenkernel/intern/grease_pencil_convert_legacy.cc
index 8eda6573030..ed2b5cca8d9 100644
--- a/source/blender/blenkernel/intern/grease_pencil_convert_legacy.cc
+++ b/source/blender/blenkernel/intern/grease_pencil_convert_legacy.cc
@@ -2997,19 +2997,20 @@ void lineart_wrap_v3(const LineartGpencilModifierData *lmd_legacy,
   lmd->source_camera = lmd_legacy->source_camera;
   lmd->light_contour_object = lmd_legacy->light_contour_object;
   lmd->source_object = lmd_legacy->source_object;
   lmd->source_collection = lmd_legacy->source_collection;
   lmd->target_material = lmd_legacy->target_material;
+  STRNCPY(lmd->target_layer, lmd_legacy->target_layer);
   STRNCPY(lmd->source_vertex_group, lmd_legacy->source_vertex_group);
   STRNCPY(lmd->vgname, lmd_legacy->vgname);
   lmd->overscan = lmd_legacy->overscan;
   lmd->shadow_camera_fov = lmd_legacy->shadow_camera_fov;
   lmd->shadow_camera_size = lmd_legacy->shadow_camera_size;
   lmd->shadow_camera_near = lmd_legacy->shadow_camera_near;
   lmd->shadow_camera_far = lmd_legacy->shadow_camera_far;
   lmd->opacity = lmd_legacy->opacity;
-  lmd->thickness = lmd_legacy->thickness / 2;
+  lmd->thickness = lmd_legacy->thickness;
   lmd->mask_switches = lmd_legacy->mask_switches;
   lmd->material_mask_bits = lmd_legacy->material_mask_bits;
   lmd->intersection_mask = lmd_legacy->intersection_mask;
   lmd->shadow_selection = lmd_legacy->shadow_selection;
   lmd->silhouette_selection = lmd_legacy->silhouette_selection;
@@ -3048,11 +3049,11 @@ void lineart_unwrap_v3(LineartGpencilModifierData *lmd_legacy,
   lmd_legacy->shadow_camera_fov = lmd->shadow_camera_fov;
   lmd_legacy->shadow_camera_size = lmd->shadow_camera_size;
   lmd_legacy->shadow_camera_near = lmd->shadow_camera_near;
   lmd_legacy->shadow_camera_far = lmd->shadow_camera_far;
   lmd_legacy->opacity = lmd->opacity;
-  lmd_legacy->thickness = lmd->thickness * 2;
+  lmd_legacy->thickness = lmd->thickness;
   lmd_legacy->mask_switches = lmd->mask_switches;
   lmd_legacy->material_mask_bits = lmd->material_mask_bits;
   lmd_legacy->intersection_mask = lmd->intersection_mask;
   lmd_legacy->shadow_selection = lmd->shadow_selection;
   lmd_legacy->silhouette_selection = lmd->silhouette_selection;

```


## base: 5d9e127:ply_export.cc

commit 5d9e127234ed98d9f74b001bf53ffe27453ea86b (2024-02-26): Fix: Proper error handling for STL, PLY, and OBJ IO
file: source/blender/io/ply/exporter/ply_export.cc

### The change
```
diff --git a/source/blender/io/ply/exporter/ply_export.cc b/source/blender/io/ply/exporter/ply_export.cc
index 92787c4d13b..2a085cb26f1 100644
--- a/source/blender/io/ply/exporter/ply_export.cc
+++ b/source/blender/io/ply/exporter/ply_export.cc
@@ -1,52 +1,65 @@
 /* SPDX-FileCopyrightText: 2023 Blender Authors
  *
  * SPDX-License-Identifier: GPL-2.0-or-later */
 
 /** \file
  * \ingroup ply
  */
 
+#include <cstdio>
+
 #include "BKE_layer.hh"
+#include "BKE_report.h"
 
 #include "DNA_collection_types.h"
 #include "DNA_scene_types.h"
 
 #include "BKE_context.hh"
 #include "BLI_memory_utils.hh"
 #include "IO_ply.hh"
 
 #include "ply_data.hh"
 #include "ply_export.hh"
 #include "ply_export_data.hh"
 #include "ply_export_header.hh"
 #include "ply_export_load_plydata.hh"
 #include "ply_file_buffer_ascii.hh"
 #include "ply_file_buffer_binary.hh"
 
 namespace blender::io::ply {
 
 void exporter_main(bContext *C, const PLYExportParams &export_params)
 {
   std::unique_ptr<blender::io::ply::PlyData> plyData = std::make_unique<PlyData>();
   load_plydata(*plyData, CTX_data_ensure_evaluated_depsgraph(C), export_params);
 
   std::unique_ptr<FileBuffer> buffer;
 
-  if (export_params.ascii_format) {
-    buffer = std::make_unique<FileBufferAscii>(export_params.filepath);
+  try {
+    if (export_params.ascii_format) {
+      buffer = std::make_unique<FileBufferAscii>(export_params.filepath);
+    }
+    else {
+      buffer = std::make_unique<FileBufferBinary>(export_params.filepath);
+    }
   }
-  else {
-    buffer = std::make_unique<FileBufferBinary>(export_params.filepath);
+  catch (const std::system_error &ex) {
+    fprintf(stderr, "%s\n", ex.what());
+    BKE_reportf(export_params.reports,
+                RPT_ERROR,
+                "PLY Export: Cannot open file '%s'",
+                export_params.filepath);
+    return;
   }
 
   write_header(*buffer.get(), *plyData.get(), export_params);
 
   write_vertices(*buffer.get(), *plyData.get());
 
   write_faces(*buffer.get(), *plyData.get());
 
   write_edges(*buffer.get(), *plyData.get());
 
   buffer->close_file();
 }
 }  // namespace blender::io::ply


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

void exporter_main(bContext *C, const PLYExportParams &export_params)
{
  std::unique_ptr<blender::io::ply::PlyData> plyData = std::make_unique<PlyData>();
  load_plydata(*plyData, CTX_data_ensure_evaluated_depsgraph(C), export_params);

  std::unique_ptr<FileBuffer> buffer;

  try {
    if (export_params.ascii_format) {
      buffer = std::make_unique<FileBufferAscii>(export_params.filepath);
    }
    else {
      buffer = std::make_unique<FileBufferBinary>(export_params.filepath);
    }
  }
  catch (const std::system_error &ex) {
    fprintf(stderr, "%s\n", ex.what());
    BKE_reportf(export_params.reports,
                RPT_ERROR,
                "PLY Export: Cannot open file '%s'",
                export_params.filepath);
    return;
  }

  write_header(*buffer.get(), *plyData.get(), export_params);

  write_vertices(*buffer.get(), *plyData.get());

  write_faces(*buffer.get(), *plyData.get());

  write_edges(*buffer.get(), *plyData.get());

  buffer->close_file();
}

```

### The later fix (19c6f7bfacd11fc2448e5a9b580400d6e3b724e7, 0 days later): Fix: Build error after recent commit with incorrect header names
```
19c6f7bfacd11fc2448e5a9b580400d6e3b724e7
2024-02-26
Fix: Build error after recent commit with incorrect header names

5d9e127234ed98d9f74b001bf53ffe27453ea86b


diff --git a/source/blender/io/ply/exporter/ply_export.cc b/source/blender/io/ply/exporter/ply_export.cc
index 2a085cb26f1..e103b17ea8b 100644
--- a/source/blender/io/ply/exporter/ply_export.cc
+++ b/source/blender/io/ply/exporter/ply_export.cc
@@ -7,11 +7,11 @@
  */
 
 #include <cstdio>
 
 #include "BKE_layer.hh"
-#include "BKE_report.h"
+#include "BKE_report.hh"
 
 #include "DNA_collection_types.h"
 #include "DNA_scene_types.h"
 
 #include "BKE_context.hh"

```


## base: 7ae173d:transform_snap.cc

commit 7ae173de3989f6219a3c4abcd380015cfdd5e695 (2025-06-25): Fix #140718: Incremental snap sometimes has wrong aspect
file: source/blender/editors/transform/transform_snap.cc

### The change
```
diff --git a/source/blender/editors/transform/transform_snap.cc b/source/blender/editors/transform/transform_snap.cc
index 6a742097658..67717f3a2db 100644
--- a/source/blender/editors/transform/transform_snap.cc
+++ b/source/blender/editors/transform/transform_snap.cc
@@ -994,85 +994,94 @@ void initSnapping(TransInfo *t, wmOperator *op)
                            RNA_property_boolean_get(op->ptr, prop),
                            SCE_SNAP_TARGET_ONLY_SELECTABLE);
       }
     }
   }
   /* Use scene defaults only when transform is modal. */
   else if (t->flag & T_MODAL) {
     if (t->tsnap.flag & SCE_SNAP) {
       t->modifiers |= MOD_SNAP;
     }
 
     SET_FLAG_FROM_TEST(t->tsnap.target_operation,
                        (ts->snap_flag & SCE_SNAP_NOT_TO_ACTIVE),
                        SCE_SNAP_TARGET_NOT_ACTIVE);
     SET_FLAG_FROM_TEST(t->tsnap.target_operation,
                        !(ts->snap_flag & SCE_SNAP_TO_INCLUDE_EDITED),
                        SCE_SNAP_TARGET_NOT_EDITED);
     SET_FLAG_FROM_TEST(t->tsnap.target_operation,
                        !(ts->snap_flag & SCE_SNAP_TO_INCLUDE_NONEDITED),
                        SCE_SNAP_TARGET_NOT_NONEDITED);
     SET_FLAG_FROM_TEST(t->tsnap.target_operation,
                        (ts->snap_flag & SCE_SNAP_TO_ONLY_SELECTABLE),
                        SCE_SNAP_TARGET_ONLY_SELECTABLE);
   }
 
   t->tsnap.source_operation = snap_source;
 
   initSnappingMode(t);
   transform_snap_grid_init(t, t->snap_spatial, &t->snap_spatial_precision);
   transform_snap_flag_from_modifiers_set(t);
+
+  /* Default increment values. */
+  t->increment = float3(1.0f);
+  t->increment_precision = 0.1f;
 }
 
 void freeSnapping(TransInfo *t)
 {
   if ((t->spacetype == SPACE_SEQ) && t->tsnap.seq_context) {
     snap_sequencer_data_free(t->tsnap.seq_context);
     t->tsnap.seq_context = nullptr;
   }
   else if (t->tsnap.object_context) {
     blender::ed::transform::snap_object_context_destroy(t->tsnap.object_context);
     t->tsnap.object_context = nullptr;
 
     ED_transform_snap_object_time_average_print();
   }
 }
 
 void initSnapAngleIncrements(TransInfo *t)
 {
+  /* The final value of increment with precision is `t->increment[0] * t->increment_precision`.
+   * Therefore, we divide `snap_angle_increment_*_precision` by `snap_angle_increment_*`
+   * to compute `increment_precision`. */
   if (t->spacetype == SPACE_VIEW3D) {
-    t->snap[0] = t->settings->snap_angle_increment_3d;
-    t->snap[1] = t->settings->snap_angle_increment_3d_precision;
+    t->increment[0] = t->settings->snap_angle_increment_3d;
+    t->increment_precision = t->settings->snap_angle_increment_3d_precision /
+                             t->settings->snap_angle_increment_3d;
   }
   else {
-    t->snap[0] = t->settings->snap_angle_increment_2d;
-    t->snap[1] = t->settings->snap_angle_increment_2d_precision;
+    t->increment[0] = t->settings->snap_angle_increment_2d;
+    t->increment_precision = t->settings->snap_angle_increment_2d_precision /
+                             t->settings->snap_angle_increment_2d;
   }
 }
 
 static void setSnappingCallback(TransInfo *t)
 {
   if (t->spacetype == SPACE_VIEW3D) {
     if (t->options & CTX_CAMERA) {
       /* Not with camera selected in camera view. */
       return;
     }
     t->tsnap.snap_target_fn = snap_target_view3d_fn;
   }
   else if (t->spacetype == SPACE_IMAGE) {
     SpaceImage *sima = static_cast<SpaceImage *>(t->area->spacedata.first);
     BKE_view_layer_synced_ensure(t->scene, t->view_layer);
     Object *obact = BKE_view_layer_active_object_get(t->view_layer);
 
     const bool is_uv_editor = sima->mode == SI_MODE_UV;
     const bool has_edit_object = obact && BKE_object_is_in_editmode(obact);
     if (is_uv_editor && has_edit_object) {
       t->tsnap.snap_target_fn = snap_target_uv_fn;
     }
   }
   else if (t->spacetype == SPACE_NODE) {
     /* Pass. */
   }
   else if (t->spacetype == SPACE_SEQ) {
     t->tsnap.snap_target_fn = snap_target_sequencer_fn;
     /* The target is calculated along with the snap point. */
     return;
@@ -1652,151 +1661,116 @@ bool peelObjectsTransform(TransInfo *t,
       if (hit_max == nullptr) {
         hit_max = hit_min;
       }
     }
 
     mid_v3_v3v3(r_loc, hit_min->co, hit_max->co);
 
     if (r_thickness) {
       *r_thickness = hit_max->depth - hit_min->depth;
     }
 
     /* XXX, is there a correct normal in this case ???, for now just z up. */
     r_no[0] = 0.0;
     r_no[1] = 0.0;
     r_no[2] = 1.0;
 
     LISTBASE_FOREACH_MUTABLE (SnapObjectHitDepth *, link, &depths_peel) {
       MEM_delete(link);
     }
     return true;
   }
   return false;
 }
 
 /** \} */
 
 /* -------------------------------------------------------------------- */
 /** \name snap Grid
  * \{ */
 
-static void snap_increment_apply_ex(const TransInfo * /*t*/,
-                                    const int max_index,
-                                    const float increment_val,
-                                    const float aspect[3],
-                                    const float loc[3],
-                                    float r_out[3])
+static void snap_increment_apply(const TransInfo *t, const float loc[3], float r_out[3])
 {
+  bool use_precision = (t->modifiers & MOD_PRECISION) != 0;
+
   /* Relative snapping in fixed increments. */
-  for (int i = 0; i <= max_index; i++) {
-    const float iter_fac = increment_val * aspect[i];
+  for (int i = 0; i <= t->idx_max; i++) {
+    const float iter_fac = use_precision ? t->increment[i] * t->increment_precision :
+                                           t->increment[i];
     r_out[i] = iter_fac * roundf(loc[i] / iter_fac);
   }
 }
 
-static void snap_increment_apply(const TransInfo *t,
-                                 const int max_index,
-                                 const float increment_dist,
-                                 float *r_val)
-{
-  BLI_assert(t->tsnap.mode & SCE_SNAP_TO_INCREMENT);
-  BLI_assert(max_index <= 2);
-
-  /* Early bailing out if no need to snap. */
-  if (increment_dist == 0.0f) {
-    return;
-  }
-
-  float asp_local[3] = {1, 1, 1};
-  const bool use_aspect = ELEM(t->mode, TFM_TRANSLATION);
-  const float *asp = use_aspect ? t->aspect : asp_local;
-
-  if (use_aspect) {
-    /* Custom aspect for fcurve. */
-    if (t->spacetype == SPACE_GRAPH) {
-      View2D *v2d = &t->region->v2d;
-      Scene *scene = t->scene;
-      SpaceGraph *sipo = static_cast<SpaceGraph *>(t->area->spacedata.first);
-      asp_local[0] = UI_view2d_grid_resolution_x__frames_or_seconds(
-          v2d, scene, sipo->flag & SIPO_DRAWTIME);
-      asp_local[1] = UI_view2d_grid_resolution_y__values(v2d);
-      asp = asp_local;
-    }
-  }
-
-  snap_increment_apply_ex(t, max_index, increment_dist, asp, r_val, r_val);
-}
-
 bool transform_snap_increment_ex(const TransInfo *t, bool use_local_space, float *r_val)
 {
   if (!transform_snap_is_active(t)) {
     return false;
   }
 
   if (t->spacetype == SPACE_SEQ) {
     /* Sequencer has its own dedicated enum for snap_mode with increment snap bit overridden. */
     return false;
   }
 
   if (!(t->tsnap.mode & SCE_SNAP_TO_INCREMENT)) {
     return false;
   }
 
   if (t->spacetype != SPACE_VIEW3D && validSnap(t)) {
     /* Only do something if using absolute or incremental grid snapping
      * and there is no valid snap point. */
     return false;
   }
 
   if (use_local_space) {
     mul_m3_v3(t->spacemtx_inv, r_val);
   }
 
-  float increment_dist = (t->modifiers & MOD_PRECISION) ? t->snap[1] : t->snap[0];
-  snap_increment_apply(t, t->idx_max, increment_dist, r_val);
+  snap_increment_apply(t, r_val, r_val);
 
   if (use_local_space) {
     mul_m3_v3(t->spacemtx, r_val);
   }
 
   return true;
 }
 
 bool transform_snap_increment(const TransInfo *t, float *r_val)
 {
   return transform_snap_increment_ex(t, false, r_val);
 }
 
 float transform_snap_increment_get(const TransInfo *t)
 {
   if (transform_snap_is_active(t) && (t->tsnap.mode & (SCE_SNAP_TO_INCREMENT | SCE_SNAP_TO_GRID)))
   {
-    return (t->modifiers & MOD_PRECISION) ? t->snap[1] : t->snap[0];
+    return (t->modifiers & MOD_PRECISION) ? t->increment[0] * t->increment_precision :
+                                            t->increment[0];
   }
 
   return 0.0f;
 }
 
 void tranform_snap_source_restore_context(TransInfo *t)
 {
   if (t->spacetype == SPACE_VIEW3D) {
     snap_object_context_init(t);
   }
   snap_multipoints_free(t);
 }
 
 /** \} */
 
 /* -------------------------------------------------------------------- */
 /** \name Generic callbacks
  * \{ */
 
 float transform_snap_distance_len_squared_fn(TransInfo * /*t*/,
                                              const float p1[3],
                                              const float p2[3])
 {
   return len_squared_v3v3(p1, p2);
 }
 
 /** \} */
 
 }  // namespace blender::ed::transform


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

  else if (t->flag & T_MODAL) {
    if (t->tsnap.flag & SCE_SNAP) {
      t->modifiers |= MOD_SNAP;
    }

    SET_FLAG_FROM_TEST(t->tsnap.target_operation,
                       (ts->snap_flag & SCE_SNAP_NOT_TO_ACTIVE),
                       SCE_SNAP_TARGET_NOT_ACTIVE);
    SET_FLAG_FROM_TEST(t->tsnap.target_operation,
                       !(ts->snap_flag & SCE_SNAP_TO_INCLUDE_EDITED),
                       SCE_SNAP_TARGET_NOT_EDITED);
    SET_FLAG_FROM_TEST(t->tsnap.target_operation,
                       !(ts->snap_flag & SCE_SNAP_TO_INCLUDE_NONEDITED),
                       SCE_SNAP_TARGET_NOT_NONEDITED);
    SET_FLAG_FROM_TEST(t->tsnap.target_operation,
                       (ts->snap_flag & SCE_SNAP_TO_ONLY_SELECTABLE),
                       SCE_SNAP_TARGET_ONLY_SELECTABLE);
  }

void initSnapAngleIncrements(TransInfo *t)
{
  /* The final value of increment with precision is `t->increment[0] * t->increment_precision`.
   * Therefore, we divide `snap_angle_increment_*_precision` by `snap_angle_increment_*`
   * to compute `increment_precision`. */
  if (t->spacetype == SPACE_VIEW3D) {
    t->increment[0] = t->settings->snap_angle_increment_3d;
    t->increment_precision = t->settings->snap_angle_increment_3d_precision /
                             t->settings->snap_angle_increment_3d;
  }
  else {
    t->increment[0] = t->settings->snap_angle_increment_2d;
    t->increment_precision = t->settings->snap_angle_increment_2d_precision /
                             t->settings->snap_angle_increment_2d;
  }
}

          else if (iter->depth < hit_max->depth) {
            hit_max = iter;
          }

bool transform_snap_increment_ex(const TransInfo *t, bool use_local_space, float *r_val)
{
  if (!transform_snap_is_active(t)) {
    return false;
  }

  if (t->spacetype == SPACE_SEQ) {
    /* Sequencer has its own dedicated enum for snap_mode with increment snap bit overridden. */
    return false;
  }

  if (!(t->tsnap.mode & SCE_SNAP_TO_INCREMENT)) {
    return false;
  }

  if (t->spacetype != SPACE_VIEW3D && validSnap(t)) {
    /* Only do something if using absolute or incremental grid snapping
     * and there is no valid snap point. */
    return false;
  }

  if (use_local_space) {
    mul_m3_v3(t->spacemtx_inv, r_val);
  }

  snap_increment_apply(t, r_val, r_val);

  if (use_local_space) {
    mul_m3_v3(t->spacemtx, r_val);
  }

  return true;
}

float transform_snap_increment_get(const TransInfo *t)
{
  if (transform_snap_is_active(t) && (t->tsnap.mode & (SCE_SNAP_TO_INCREMENT | SCE_SNAP_TO_GRID)))
  {
    return (t->modifiers & MOD_PRECISION) ? t->increment[0] * t->increment_precision :
                                            t->increment[0];
  }

  return 0.0f;
}

```

### The later fix (9879132c7c3a21deca16b5857481dad6abb6eaee, 1 days later): Fix #141017: Rotation snapping increment is wrong after changing mode
```
9879132c7c3a21deca16b5857481dad6abb6eaee
2025-06-26
Fix #141017: Rotation snapping increment is wrong after changing mode

After changing the transform mode, `initSnapping` was called, resetting
the increment values.

The solution is to create the `transform_snap_reset_from_mode` function
with only the changes needed when changing modes.

This commit also makes the properties set in the operator take priority
over the scene properties.


diff --git a/source/blender/editors/transform/transform_snap.cc b/source/blender/editors/transform/transform_snap.cc
index 65f515b841f..782cce43029 100644
--- a/source/blender/editors/transform/transform_snap.cc
+++ b/source/blender/editors/transform/transform_snap.cc
@@ -748,64 +748,76 @@ static eSnapMode snap_mode_from_spacetype(TransInfo *t)
   }
 
   return SCE_SNAP_TO_INCREMENT;
 }
 
-static eSnapTargetOP snap_target_select_from_spacetype(TransInfo *t)
+static eSnapTargetOP snap_target_select_from_spacetype_and_tool_settings(TransInfo *t)
 {
-  BKE_view_layer_synced_ensure(t->scene, t->view_layer);
-  Base *base_act = BKE_view_layer_active_base_get(t->view_layer);
-
-  eSnapTargetOP ret = SCE_SNAP_TARGET_ALL;
-
   /* `t->tsnap.target_operation` not initialized yet. */
   BLI_assert(t->tsnap.target_operation == SCE_SNAP_TARGET_ALL);
 
+  eSnapTargetOP r_target_operation = SCE_SNAP_TARGET_ALL;
+
   if (ELEM(t->spacetype, SPACE_VIEW3D, SPACE_IMAGE) && !(t->options & CTX_CAMERA)) {
+    BKE_view_layer_synced_ensure(t->scene, t->view_layer);
+    Base *base_act = BKE_view_layer_active_base_get(t->view_layer);
+    const int obedit_type = t->obedit_type;
     if (base_act && (base_act->object->mode & OB_MODE_PARTICLE_EDIT)) {
       /* Particles edit mode. */
-      return ret;
     }
-
-    if (t->options & (CTX_GPENCIL_STROKES | CTX_CURSOR | CTX_OBMODE_XFORM_OBDATA)) {
+    else if (t->options & (CTX_GPENCIL_STROKES | CTX_CURSOR | CTX_OBMODE_XFORM_OBDATA)) {
       /* In "Edit Strokes" mode,
        * snap tool can perform snap to selected or active objects (see #49632)
        * TODO: perform self snap in gpencil_strokes.
        *
        * When we're moving the origins, allow snapping onto our own geometry (see #69132). */
-      return ret;
     }
-
-    const int obedit_type = t->obedit_type;
-    if (obedit_type != -1) {
+    else if (obedit_type != -1) {
       /* Edit mode. */
       if (obedit_type == OB_MESH) {
         /* Editing a mesh. */
         if ((t->flag & T_PROP_EDIT) != 0) {
           /* Exclude editmesh when using proportional edit. */
-          ret |= SCE_SNAP_TARGET_NOT_EDITED;
+          r_target_operation |= SCE_SNAP_TARGET_NOT_EDITED;
         }
         /* UV editing must never snap to the selection as this is what is transformed. */
         if (t->spacetype == SPACE_IMAGE) {
-          ret |= SCE_SNAP_TARGET_NOT_SELECTED;
+          r_target_operation |= SCE_SNAP_TARGET_NOT_SELECTED;
         }
       }
       else if (ELEM(obedit_type, OB_ARMATURE, OB_CURVES_LEGACY, OB_SURF, OB_LATTICE, OB_MBALL)) {
-        /* Temporary limited to edit mode armature, curves, surfaces, lattices, and meta-balls. */
-        ret |= SCE_SNAP_TARGET_NOT_SELECTED;
+        /* Temporary limited to edit mode armature, curves, surfaces, lattices, and meta-balls.
+         */
+        r_target_operation |= SCE_SNAP_TARGET_NOT_SELECTED;
       }
     }
     else {
       /* Object or pose mode. */
-      ret |= SCE_SNAP_TARGET_NOT_SELECTED | SCE_SNAP_TARGET_NOT_ACTIVE;
+      r_target_operation |= SCE_SNAP_TARGET_NOT_SELECTED | SCE_SNAP_TARGET_NOT_ACTIVE;
     }
   }
   else if (ELEM(t->spacetype, SPACE_NODE, SPACE_SEQ)) {
-    ret |= SCE_SNAP_TARGET_NOT_SELECTED;
+    r_target_operation |= SCE_SNAP_TARGET_NOT_SELECTED;
+  }
+
+  /* Use scene defaults only when transform is modal. */
+  if (t->flag & T_MODAL) {
+    ToolSettings *ts = t->settings;
+    SET_FLAG_FROM_TEST(
+        r_target_operation, (ts->snap_flag & SCE_SNAP_NOT_TO_ACTIVE), SCE_SNAP_TARGET_NOT_ACTIVE);
+    SET_FLAG_FROM_TEST(r_target_operation,
+                       !(ts->snap_flag & SCE_SNAP_TO_INCLUDE_EDITED),
+                       SCE_SNAP_TARGET_NOT_EDITED);
+    SET_FLAG_FROM_TEST(r_target_operation,
+                       !(ts->snap_flag & SCE_SNAP_TO_INCLUDE_NONEDITED),
+                       SCE_SNAP_TARGET_NOT_NONEDITED);
+    SET_FLAG_FROM_TEST(r_target_operation,
+                       (ts->snap_flag & SCE_SNAP_TO_ONLY_SELECTABLE),
+                       SCE_SNAP_TARGET_ONLY_SELECTABLE);
   }
 
-  return ret;
+  return r_target_operation;
 }
 
 static void snap_object_context_init(TransInfo *t)
 {
   if (t->data_type == &TransConvertType_Mesh) {
@@ -832,10 +844,16 @@ static void initSnappingMode(TransInfo *t)
 {
   if (!transformModeUseSnap(t)) {
     /* In this case, snapping is always disabled by default. */
     t->modifiers &= ~MOD_SNAP;
   }
+  else if (t->flag & T_MODAL) {
+    /* Use scene defaults only when transform is modal. */
+    if (t->tsnap.flag & SCE_SNAP) {
+      t->modifiers |= MOD_SNAP;
+    }
+  }
 
   if (doForceIncrementSnap(t)) {
     t->tsnap.mode = SCE_SNAP_TO_INCREMENT;
   }
 
@@ -845,25 +863,10 @@ static void initSnappingMode(TransInfo *t)
   }
 
   if (t->tsnap.mode & SCE_SNAP_TO_EDGE_PERPENDICULAR) {
     t->flag |= T_DRAW_SNAP_SOURCE;
   }
-
-  setSnappingCallback(t);
-
-  if (t->spacetype == SPACE_VIEW3D) {
-    if (t->tsnap.object_context == nullptr) {
-      SET_FLAG_FROM_TEST(t->tsnap.flag, snap_use_backface_culling(t), SCE_SNAP_BACKFACE_CULLING);
-      t->tsnap.object_context = snap_object_context_create(t->scene, 0);
-      snap_object_context_init(t);
-    }
-  }
-  else if (t->spacetype == SPACE_SEQ) {
-    if (t->tsnap.seq_context == nullptr) {
-      t->tsnap.seq_context = snap_sequencer_data_alloc(t);
-    }
-  }
 }
 
 void transform_snap_grid_init(const TransInfo *t, float r_snap[3], float *r_snap_precision)
 {
   /* Default values. */
@@ -900,129 +903,127 @@ void transform_snap_grid_init(const TransInfo *t, float r_snap[3], float *r_snap
   else if (t->spacetype == SPACE_NODE) {
     r_snap[0] = r_snap[1] = space_node::grid_size_get();
   }
 }
 
-void initSnapping(TransInfo *t, wmOperator *op)
+void transform_snap_reset_from_mode(TransInfo *t, wmOperator *op)
 {
   ToolSettings *ts = t->settings;
   eSnapSourceOP snap_source = eSnapSourceOP(ts->snap_target);
 
   resetSnapping(t);
+
   t->tsnap.mode = snap_mode_from_spacetype(t);
   t->tsnap.flag = snap_flag_from_spacetype(t);
-  t->tsnap.target_operation = snap_target_select_from_spacetype(t);
+  t->tsnap.target_operation = snap_target_select_from_spacetype_and_tool_settings(t);
   t->tsnap.face_nearest_steps = max_ii(ts->snap_face_nearest_steps, 1);
 
-  /* If snap property exists. */
-  PropertyRNA *prop;
-  if (op && (prop = RNA_struct_find_property(op->ptr, "snap")) &&
-      RNA_property_is_set(op->ptr, prop))
-  {
-    if (RNA_property_boolean_get(op->ptr, prop)) {
-      t->modifiers |= MOD_SNAP;
-
-      if ((prop = RNA_struct_find_property(op->ptr, "snap_elements")) &&
-          RNA_property_is_set(op->ptr, prop))
-      {
-        t->tsnap.mode = eSnapMode(RNA_property_enum_get(op->ptr, prop));
-      }
+  initSnappingMode(t);
 
-      /* TODO(@gfxcoder): Rename `snap_target` to `snap_source` to avoid previous ambiguity of
-       * "target" (now, "source" is geometry to be moved and "target" is geometry to which moved
-       * geometry is snapped). */
-      if ((prop = RNA_struct_find_property(op->ptr, "snap_target")) &&
-          RNA_property_is_set(op->ptr, prop))
-      {
-        snap_source = eSnapSourceOP(RNA_property_enum_get(op->ptr, prop));
-      }
+  /* Overwrite defaults with values ​​in properties. */
+  PropertyRNA *prop;
+  if (op && (prop = RNA_struct_find_property(op->ptr, "snap"))) {
+    if (RNA_property_is_set(op->ptr, prop)) {
+      SET_FLAG_FROM_TEST(t->modifiers, RNA_property_boolean_get(op->ptr, prop), MOD_SNAP);
+    }
 
-      if ((prop = RNA_struct_find_property(op->ptr, "snap_point"
[... fix diff cut ...]
```


## base: 76c0374:space_image.cc

commit 76c03744a809365af98f4d8356ebaeb0a5e2e831 (2025-10-07): VSE: Add render options for sequencer scene and active scene
file: source/blender/editors/space_image/space_image.cc

### The change
```
diff --git a/source/blender/editors/space_image/space_image.cc b/source/blender/editors/space_image/space_image.cc
index d2a9e18f2ff..6603796b1fb 100644
--- a/source/blender/editors/space_image/space_image.cc
+++ b/source/blender/editors/space_image/space_image.cc
@@ -49,67 +49,70 @@
 #include "WM_types.hh"
 
 #include "UI_interface.hh"
 #include "UI_view2d.hh"
 
 #include "BLO_read_write.hh"
 
 #include "DRW_engine.hh"
 
 #include "image_intern.hh"
 
 /**************************** common state *****************************/
 
 static void image_scopes_tag_refresh(ScrArea *area)
 {
   SpaceImage *sima = (SpaceImage *)area->spacedata.first;
 
   /* only while histogram is visible */
   LISTBASE_FOREACH (ARegion *, region, &area->regionbase) {
     if (region->regiontype == RGN_TYPE_TOOL_PROPS && region->flag & RGN_FLAG_HIDDEN) {
       return;
     }
   }
 
   sima->scopes.ok = 0;
 }
 
 static void image_user_refresh_scene(const bContext *C, SpaceImage *sima)
 {
   /* Update scene image user for acquiring render results. */
-  sima->iuser.scene = CTX_data_scene(C);
+  sima->iuser.scene = (sima->iuser.flag & IMA_SHOW_SEQUENCER_SCENE) ? CTX_data_sequencer_scene(C) :
+                                                                      CTX_data_scene(C);
 
   if (sima->image && sima->image->type == IMA_TYPE_R_RESULT) {
     /* While rendering, prefer scene that is being rendered. */
     Scene *render_scene = ED_render_job_get_current_scene(C);
     if (render_scene) {
       sima->iuser.scene = render_scene;
+      SET_FLAG_FROM_TEST(
+          sima->iuser.flag, render_scene == CTX_data_sequencer_scene(C), IMA_SHOW_SEQUENCER_SCENE);
     }
   }
 
   /* Auto switch image to show in UV editor when selection changes. */
   ED_space_image_auto_set(C, sima);
 }
 
 /* ******************** default callbacks for image space ***************** */
 
 static SpaceLink *image_create(const ScrArea * /*area*/, const Scene * /*scene*/)
 {
   ARegion *region;
   SpaceImage *simage;
 
   simage = MEM_callocN<SpaceImage>("initimage");
   simage->spacetype = SPACE_IMAGE;
   simage->zoom = 1.0f;
   simage->lock = true;
   simage->flag = SI_SHOW_GPENCIL | SI_USE_ALPHA | SI_COORDFLOATS;
   simage->uv_opacity = 1.0f;
   simage->uv_face_opacity = 1.0f;
   simage->stretch_opacity = 1.0f;
   simage->overlay.flag = SI_OVERLAY_SHOW_OVERLAYS | SI_OVERLAY_SHOW_GRID_BACKGROUND;
   simage->overlay.passepartout_alpha = 0.5f;
 
   BKE_imageuser_default(&simage->iuser);
   simage->iuser.flag = IMA_SHOW_STEREO | IMA_ANIM_ALWAYS;
 
   BKE_scopes_new(&simage->scopes);
   simage->sample_line_hist.height = 100;

```

### The later fix (2998b97d5e14b114637daba976e159a9275783d9, 1 days later): Fix #147626: Crash when clicking on the "Rendering" workspace
```
2998b97d5e14b114637daba976e159a9275783d9
2025-10-08
Fix #147626: Crash when clicking on the "Rendering" workspace

Make the logic in the image editor drawing robust against configuration
when the image editor has flag "show render result from sequencer scene"
and the sequencer scene being nullptr.

It could happen when user configures image editor is such way and then
removes the sequencer scene.

Or, it could also happen when the image editor has the flag set, which
was exactly the cause of the originally reported issue. So this change
also clears the flag which was expected to be cleared. It could affect
some current files saved in the past day, but since the render operator
sets it based on the way the scene is rendered it is not too bad.

Caused by 76c03744a809365af98f4d8356ebaeb0a5e2e831

Pull Request: https://projects.blender.org/blender/blender/pulls/147630


diff --git a/source/blender/editors/space_image/space_image.cc b/source/blender/editors/space_image/space_image.cc
index 6603796b1fb..c6cfca0830e 100644
--- a/source/blender/editors/space_image/space_image.cc
+++ b/source/blender/editors/space_image/space_image.cc
@@ -74,12 +74,14 @@ static void image_scopes_tag_refresh(ScrArea *area)
 }
 
 static void image_user_refresh_scene(const bContext *C, SpaceImage *sima)
 {
   /* Update scene image user for acquiring render results. */
-  sima->iuser.scene = (sima->iuser.flag & IMA_SHOW_SEQUENCER_SCENE) ? CTX_data_sequencer_scene(C) :
-                                                                      CTX_data_scene(C);
+  Scene *sequencer_scene = CTX_data_sequencer_scene(C);
+  sima->iuser.scene = (sima->iuser.flag & IMA_SHOW_SEQUENCER_SCENE) && sequencer_scene ?
+                          sequencer_scene :
+                          CTX_data_scene(C);
 
   if (sima->image && sima->image->type == IMA_TYPE_R_RESULT) {
     /* While rendering, prefer scene that is being rendered. */
     Scene *render_scene = ED_render_job_get_current_scene(C);
     if (render_scene) {

```


## base: fdd8d85:node_shader_bsdf_metallic.cc

commit fdd8d85f8915dd4f6d6ccf13bea6e5d9bbb0d3fa (2025-09-22): EEVEE: Detect simple GBuffer packing cases
file: source/blender/nodes/shader/nodes/node_shader_bsdf_metallic.cc

### The change
```
diff --git a/source/blender/nodes/shader/nodes/node_shader_bsdf_metallic.cc b/source/blender/nodes/shader/nodes/node_shader_bsdf_metallic.cc
index d9078c86d4d..bc5bfa6dae1 100644
--- a/source/blender/nodes/shader/nodes/node_shader_bsdf_metallic.cc
+++ b/source/blender/nodes/shader/nodes/node_shader_bsdf_metallic.cc
@@ -53,60 +53,63 @@ static void node_declare(NodeDeclarationBuilder &b)
       .description("Rotates the direction of anisotropy, with 1.0 going full circle");
   b.add_input<decl::Vector>("Normal").hide_value();
   b.add_input<decl::Vector>("Tangent").hide_value();
   b.add_input<decl::Float>("Weight").available(false);
   b.add_output<decl::Shader>("BSDF");
 }
 
 static void node_shader_buts_metallic(uiLayout *layout, bContext * /*C*/, PointerRNA *ptr)
 {
   layout->prop(ptr, "distribution", UI_ITEM_R_SPLIT_EMPTY_NAME, "", ICON_NONE);
   layout->prop(ptr, "fresnel_type", UI_ITEM_R_SPLIT_EMPTY_NAME, "", ICON_NONE);
 }
 
 static void node_shader_init_metallic(bNodeTree * /*ntree*/, bNode *node)
 {
   node->custom1 = SHD_GLOSSY_MULTI_GGX;
   node->custom2 = SHD_CONDUCTOR_F82;
 }
 
 static int node_shader_gpu_bsdf_metallic(GPUMaterial *mat,
                                          bNode *node,
                                          bNodeExecData * /*execdata*/,
                                          GPUNodeStack *in,
                                          GPUNodeStack *out)
 {
   if (!in[7].link) {
     GPU_link(mat, "world_normals_get", &in[7].link);
   }
 
   GPU_material_flag_set(mat, GPU_MATFLAG_GLOSSY);
+  if (in[0].might_be_tinted()) {
+    GPU_material_flag_set(mat, GPU_MATFLAG_REFLECTION_MAYBE_COLORED);
+  }
 
   float use_multi_scatter = (node->custom1 == SHD_GLOSSY_MULTI_GGX) ? 1.0f : 0.0f;
   float use_complex_ior = (node->custom2 == SHD_PHYSICAL_CONDUCTOR) ? 1.0f : 0.0f;
 
   return GPU_stack_link(mat,
                         node,
                         "node_bsdf_metallic",
                         in,
                         out,
                         GPU_constant(&use_multi_scatter),
                         GPU_constant(&use_complex_ior));
 }
 
 static void node_shader_update_metallic(bNodeTree *ntree, bNode *node)
 {
   const bool is_physical = (node->custom2 == SHD_PHYSICAL_CONDUCTOR);
 
   bke::node_set_socket_availability(
       *ntree, *bke::node_find_socket(*node, SOCK_IN, "Base Color"), !is_physical);
   bke::node_set_socket_availability(
       *ntree, *bke::node_find_socket(*node, SOCK_IN, "Edge Tint"), !is_physical);
   bke::node_set_socket_availability(
       *ntree, *bke::node_find_socket(*node, SOCK_IN, "IOR"), is_physical);
   bke::node_set_socket_availability(
       *ntree, *bke::node_find_socket(*node, SOCK_IN, "Extinction"), is_physical);
 }
 
 NODE_SHADER_MATERIALX_BEGIN
 #ifdef WITH_MATERIALX
 {

```

### The later fix (0517e90233e35ee90401ec453793aaed2dc38fe3, 7 days later): Fix: EEVEE: Metallic BSDF roughness broken in certain condition
```
0517e90233e35ee90401ec453793aaed2dc38fe3
2025-09-29
Fix: EEVEE: Metallic BSDF roughness broken in certain condition

This was caused by the `GPU_MATFLAG_REFLECTION_MAYBE_COLORED`
flag not being properly set for every parameters of this
BSDF.



diff --git a/source/blender/nodes/shader/nodes/node_shader_bsdf_metallic.cc b/source/blender/nodes/shader/nodes/node_shader_bsdf_metallic.cc
index 11176705ab6..88dad83ed0f 100644
--- a/source/blender/nodes/shader/nodes/node_shader_bsdf_metallic.cc
+++ b/source/blender/nodes/shader/nodes/node_shader_bsdf_metallic.cc
@@ -89,21 +89,28 @@ static int node_shader_gpu_bsdf_metallic(GPUMaterial *mat,
                                          bNode *node,
                                          bNodeExecData * /*execdata*/,
                                          GPUNodeStack *in,
                                          GPUNodeStack *out)
 {
+  float use_multi_scatter = (node->custom1 == SHD_GLOSSY_MULTI_GGX) ? 1.0f : 0.0f;
+  float use_complex_ior = (node->custom2 == SHD_PHYSICAL_CONDUCTOR) ? 1.0f : 0.0f;
+
   if (!in[7].link) {
     GPU_link(mat, "world_normals_get", &in[7].link);
   }
 
   GPU_material_flag_set(mat, GPU_MATFLAG_GLOSSY);
-  if (in[0].might_be_tinted()) {
-    GPU_material_flag_set(mat, GPU_MATFLAG_REFLECTION_MAYBE_COLORED);
+  if (use_complex_ior) {
+    if (in[0].might_be_tinted() || in[1].might_be_tinted()) {
+      GPU_material_flag_set(mat, GPU_MATFLAG_REFLECTION_MAYBE_COLORED);
+    }
+  }
+  else {
+    if (in[2].might_be_tinted() || in[3].might_be_tinted()) {
+      GPU_material_flag_set(mat, GPU_MATFLAG_REFLECTION_MAYBE_COLORED);
+    }
   }
-
-  float use_multi_scatter = (node->custom1 == SHD_GLOSSY_MULTI_GGX) ? 1.0f : 0.0f;
-  float use_complex_ior = (node->custom2 == SHD_PHYSICAL_CONDUCTOR) ? 1.0f : 0.0f;
 
   return GPU_stack_link(mat,
                         node,
                         "node_bsdf_metallic",
                         in,

```

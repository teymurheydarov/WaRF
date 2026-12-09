# Batch blender_change: 34 changes

## base: 4a34dcb:studiolight.cc

commit 4a34dcbb6970c381f5cd9469e9697ab1d45fec0d (2023-12-14): Studiolight: Free Resources for Unused Lights.
file: source/blender/blenkernel/intern/studiolight.cc

### The change
```
diff --git a/source/blender/blenkernel/intern/studiolight.cc b/source/blender/blenkernel/intern/studiolight.cc
index f406df2a783..68f4b698dc7 100644
--- a/source/blender/blenkernel/intern/studiolight.cc
+++ b/source/blender/blenkernel/intern/studiolight.cc
@@ -70,116 +70,131 @@ static const char *STUDIOLIGHT_MATCAP_DEFAULT = "basic_1.exr";
     texel_size[0] = 1.0f / width; \
     texel_size[1] = 1.0f / height; \
     type(*pixel_)[channels] = (type(*)[channels])src; \
     for (float y = 0.5 * texel_size[1]; y < 1.0; y += texel_size[1]) { \
       for (float x = 0.5 * texel_size[0]; x < 1.0; x += texel_size[0], pixel_++) { \
         type *pixel = *pixel_;
 
 #define ITER_PIXELS_END \
   } \
   } \
   } \
   ((void)0)
 
 /* FUNCTIONS */
 #define IMB_SAFE_FREE(p) \
   do { \
     if (p) { \
       IMB_freeImBuf(p); \
       p = nullptr; \
     } \
   } while (0)
 
 #define GPU_TEXTURE_SAFE_FREE(p) \
   do { \
     if (p) { \
       GPU_texture_free(p); \
       p = nullptr; \
     } \
   } while (0)
 
+static void studiolight_free_image_buffers(StudioLight *sl)
+{
+  sl->flag &= ~STUDIOLIGHT_EXTERNAL_IMAGE_LOADED;
+  IMB_SAFE_FREE(sl->matcap_diffuse.ibuf);
+  IMB_SAFE_FREE(sl->matcap_specular.ibuf);
+  IMB_SAFE_FREE(sl->equirect_radiance_buffer);
+}
+
 static void studiolight_free(StudioLight *sl)
 {
 #define STUDIOLIGHT_DELETE_ICON(s) \
   do { \
     if (s != 0) { \
       BKE_icon_delete(s); \
       s = 0; \
     } \
   } while (0)
 
   if (sl->free_function) {
     sl->free_function(sl, sl->free_function_data);
   }
   STUDIOLIGHT_DELETE_ICON(sl->icon_id_radiance);
   STUDIOLIGHT_DELETE_ICON(sl->icon_id_irradiance);
   STUDIOLIGHT_DELETE_ICON(sl->icon_id_matcap);
   STUDIOLIGHT_DELETE_ICON(sl->icon_id_matcap_flipped);
 #undef STUDIOLIGHT_DELETE_ICON
 
-  for (int index = 0; index < 6; index++) {
-    IMB_SAFE_FREE(sl->radiance_cubemap_buffers[index]);
-  }
+  studiolight_free_image_buffers(sl);
+
   GPU_TEXTURE_SAFE_FREE(sl->equirect_radiance_gputexture);
-  GPU_TEXTURE_SAFE_FREE(sl->equirect_irradiance_gputexture);
-  IMB_SAFE_FREE(sl->equirect_radiance_buffer);
   GPU_TEXTURE_SAFE_FREE(sl->matcap_diffuse.gputexture);
   GPU_TEXTURE_SAFE_FREE(sl->matcap_specular.gputexture);
-  IMB_SAFE_FREE(sl->matcap_diffuse.ibuf);
-  IMB_SAFE_FREE(sl->matcap_specular.ibuf);
   MEM_SAFE_FREE(sl);
 }
 
+/**
+ * Free temp resources when the studio light is only requested for icons.
+ *
+ * Only keeps around resources for studio lights that have been used in any viewport.
+ */
+static void studiolight_free_temp_resources(StudioLight *sl)
+{
+  const bool is_used_in_viewport = bool(sl->flag & (STUDIOLIGHT_EQUIRECT_RADIANCE_GPUTEXTURE |
+                                                    STUDIOLIGHT_MATCAP_SPECULAR_GPUTEXTURE |
+                                                    STUDIOLIGHT_MATCAP_DIFFUSE_GPUTEXTURE));
+  if (is_used_in_viewport) {
+    return;
+  }
+  studiolight_free_image_buffers(sl);
+}
+
 static StudioLight *studiolight_create(int flag)
 {
   StudioLight *sl = static_cast<StudioLight *>(MEM_callocN(sizeof(*sl), __func__));
   sl->filepath[0] = 0x00;
   sl->name[0] = 0x00;
   sl->free_function = nullptr;
   sl->flag = flag;
   sl->index = ++last_studiolight_id;
   if (flag & STUDIOLIGHT_TYPE_STUDIO) {
     sl->icon_id_irradiance = BKE_icon_ensure_studio_light(sl, STUDIOLIGHT_ICON_ID_TYPE_IRRADIANCE);
   }
   else if (flag & STUDIOLIGHT_TYPE_MATCAP) {
     sl->icon_id_matcap = BKE_icon_ensure_studio_light(sl, STUDIOLIGHT_ICON_ID_TYPE_MATCAP);
     sl->icon_id_matcap_flipped = BKE_icon_ensure_studio_light(
         sl, STUDIOLIGHT_ICON_ID_TYPE_MATCAP_FLIPPED);
   }
   else {
     sl->icon_id_radiance = BKE_icon_ensure_studio_light(sl, STUDIOLIGHT_ICON_ID_TYPE_RADIANCE);
   }
 
-  for (int index = 0; index < 6; index++) {
-    sl->radiance_cubemap_buffers[index] = nullptr;
-  }
-
   return sl;
 }
 
 #define STUDIOLIGHT_FILE_VERSION 1
 
 #define READ_VAL(type, parser, id, val, lines) \
   do { \
     for (LinkNode *line = lines; line; line = line->next) { \
       char *val_str, *str = static_cast<char *>(line->link); \
       if ((val_str = strstr(str, id " "))) { \
         val_str += sizeof(id); /* Skip id + spacer. */ \
         val = parser(val_str); \
       } \
     } \
   } while (0)
 
 #define READ_FVAL(id, val, lines) READ_VAL(float, atof, id, val, lines)
 #define READ_IVAL(id, val, lines) READ_VAL(int, atoi, id, val, lines)
 
 #define READ_VEC3(id, val, lines) \
   do { \
     READ_FVAL(id ".x", val[0], lines); \
     READ_FVAL(id ".y", val[1], lines); \
     READ_FVAL(id ".z", val[2], lines); \
   } while (0)
 
 #define READ_SOLIDLIGHT(sl, i, lines) \
   do { \
     READ_IVAL("light[" STRINGIFY(i) "].flag", sl[i].flag, lines); \
     READ_FVAL("light[" STRINGIFY(i) "].smooth", sl[i].smooth, lines); \
@@ -914,60 +929,61 @@ StudioLight *BKE_studiolight_findindex(int index, int flag)
   /* When not found, use the default studio light */
   return BKE_studiolight_find_default(flag);
 }
 
 ListBase *BKE_studiolight_listbase()
 {
   return &studiolights;
 }
 
 void BKE_studiolight_preview(uint *icon_buffer, StudioLight *sl, int icon_id_type)
 {
   switch (icon_id_type) {
     case STUDIOLIGHT_ICON_ID_TYPE_RADIANCE:
     default: {
       studiolight_radiance_preview(icon_buffer, sl);
       break;
     }
     case STUDIOLIGHT_ICON_ID_TYPE_IRRADIANCE: {
       studiolight_irradiance_preview(icon_buffer, sl);
       break;
     }
     case STUDIOLIGHT_ICON_ID_TYPE_MATCAP: {
       studiolight_matcap_preview(icon_buffer, sl, false);
       break;
     }
     case STUDIOLIGHT_ICON_ID_TYPE_MATCAP_FLIPPED: {
       studiolight_matcap_preview(icon_buffer, sl, true);
       break;
     }
   }
+  studiolight_free_temp_resources(sl);
 }
 
 void BKE_studiolight_ensure_flag(StudioLight *sl, int flag)
 {
   if ((sl->flag & flag) == flag) {
     return;
   }
 
   if (flag & STUDIOLIGHT_EXTERNAL_IMAGE_LOADED) {
     studiolight_load_equirect_image(sl);
   }
   if (flag & STUDIOLIGHT_EQUIRECT_RADIANCE_GPUTEXTURE) {
     studiolight_create_equirect_radiance_gputexture(sl);
   }
   if (flag & STUDIOLIGHT_MATCAP_DIFFUSE_GPUTEXTURE) {
     studiolight_create_matcap_diffuse_gputexture(sl);
   }
   if (flag & STUDIOLIGHT_MATCAP_SPECULAR_GPUTEXTURE) {
     studiolight_create_matcap_specular_gputexture(sl);
   }
 }
 
 /*
  * Python API Functions.
  */
 
 void BKE_studiolight_remove(StudioLight *sl)
 {
   if (sl->flag & STUDIOLIGHT_USER_DEFINED) {
     BLI_remlink(&studiolights, sl);


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

void BKE_studiolight_preview(uint *icon_buffer, StudioLight *sl, int icon_id_type)
{
  switch (icon_id_type) {
    case STUDIOLIGHT_ICON_ID_TYPE_RADIANCE:
    default: {
      studiolight_radiance_preview(icon_buffer, sl);
      break;
    }
    case STUDIOLIGHT_ICON_ID_TYPE_IRRADIANCE: {
      studiolight_irradiance_preview(icon_buffer, sl);
      break;
    }
    case STUDIOLIGHT_ICON_ID_TYPE_MATCAP: {
      studiolight_matcap_preview(icon_buffer, sl, false);
      break;
    }
    case STUDIOLIGHT_ICON_ID_TYPE_MATCAP_FLIPPED: {
      studiolight_matcap_preview(icon_buffer, sl, true);
      break;
    }
  }
  studiolight_free_temp_resources(sl);
}

```


## base: 1ebefb8:movie_write_audio.cc

commit 1ebefb82523208ec0818a8fd08b947cb19fa40b6 (2025-08-08): Refactor: Logging: Use CLOG for video and ffmpeg
file: source/blender/imbuf/movie/intern/movie_write_audio.cc

### The change
```
diff --git a/source/blender/imbuf/movie/intern/movie_write_audio.cc b/source/blender/imbuf/movie/intern/movie_write_audio.cc
index 9b1030bec83..16d01359a60 100644
--- a/source/blender/imbuf/movie/intern/movie_write_audio.cc
+++ b/source/blender/imbuf/movie/intern/movie_write_audio.cc
@@ -8,60 +8,64 @@
 
 #ifdef _MSC_VER
 /* This needs to be included first to prevent ffmpegs headers adding defines for various math
  * constants leading to duplicate definitions. */
 #  define _USE_MATH_DEFINES
 #  include <cmath>
 #endif
 
 #include "movie_util.hh"
 #include "movie_write.hh"
 
 #ifdef WITH_FFMPEG
 
 #  include <cstdio>
 #  include <cstring>
 
 #  ifdef WITH_AUDASPACE
 #    include <AUD_Device.h>
 #    include <AUD_Special.h>
 #  endif
 
 #  include "DNA_scene_types.h"
 
 #  include "BLI_string.h"
 #  include "BLI_threads.h"
 #  include "BLI_utildefines.h"
 
 #  include "BKE_report.hh"
 #  include "BKE_sound.h"
 
+#  include "CLG_log.h"
+
+static CLG_LogRef LOG = {"video.write"};
+
 /* If any of these codecs, we prefer the float sample format (if supported) */
 static bool request_float_audio_buffer(int codec_id)
 {
   return ELEM(codec_id, AV_CODEC_ID_AAC, AV_CODEC_ID_AC3, AV_CODEC_ID_VORBIS);
 }
 
 #  ifdef WITH_AUDASPACE
 
 static int write_audio_frame(MovieWriter *context)
 {
   AVFrame *frame = nullptr;
   AVCodecContext *c = context->audio_codec;
 
   AUD_Device_read(
       context->audio_mixdown_device, context->audio_input_buffer, context->audio_input_samples);
 
   frame = av_frame_alloc();
   frame->pts = context->audio_time / av_q2d(c->time_base);
   frame->nb_samples = context->audio_input_samples;
   frame->format = c->sample_fmt;
 #    ifdef FFMPEG_USE_OLD_CHANNEL_VARS
   frame->channels = c->channels;
   frame->channel_layout = c->channel_layout;
   const int num_channels = c->channels;
 #    else
   av_channel_layout_copy(&frame->ch_layout, &c->ch_layout);
   const int num_channels = c->ch_layout.nb_channels;
 #    endif
 
   if (context->audio_deinterleave) {
@@ -71,90 +75,90 @@ static int write_audio_frame(MovieWriter *context)
     for (channel = 0; channel < num_channels; channel++) {
       for (i = 0; i < frame->nb_samples; i++) {
         memcpy(context->audio_deinterleave_buffer +
                    (i + channel * frame->nb_samples) * context->audio_sample_size,
                context->audio_input_buffer +
                    (num_channels * i + channel) * context->audio_sample_size,
                context->audio_sample_size);
       }
     }
 
     temp = context->audio_deinterleave_buffer;
     context->audio_deinterleave_buffer = context->audio_input_buffer;
     context->audio_input_buffer = temp;
   }
 
   avcodec_fill_audio_frame(frame,
                            num_channels,
                            c->sample_fmt,
                            context->audio_input_buffer,
                            context->audio_input_samples * num_channels *
                                context->audio_sample_size,
                            1);
 
   int success = 1;
 
   char error_str[AV_ERROR_MAX_STRING_SIZE];
   int ret = avcodec_send_frame(c, frame);
   if (ret < 0) {
     /* Can't send frame to encoder. This shouldn't happen. */
     av_make_error_string(error_str, AV_ERROR_MAX_STRING_SIZE, ret);
-    fprintf(stderr, "Can't send audio frame: %s\n", error_str);
+    CLOG_ERROR(&LOG, "Can't send audio frame: %s", error_str);
     success = -1;
   }
 
   AVPacket *pkt = av_packet_alloc();
 
   while (ret >= 0) {
 
     ret = avcodec_receive_packet(c, pkt);
     if (ret == AVERROR(EAGAIN) || ret == AVERROR_EOF) {
       break;
     }
     if (ret < 0) {
       av_make_error_string(error_str, AV_ERROR_MAX_STRING_SIZE, ret);
-      fprintf(stderr, "Error encoding audio frame: %s\n", error_str);
+      CLOG_ERROR(&LOG, "Error encoding audio frame: %s", error_str);
       success = -1;
     }
 
     pkt->stream_index = context->audio_stream->index;
     av_packet_rescale_ts(pkt, c->time_base, context->audio_stream->time_base);
 #    ifdef FFMPEG_USE_DURATION_WORKAROUND
     my_guess_pkt_duration(context->outfile, context->audio_stream, pkt);
 #    endif
 
     pkt->flags |= AV_PKT_FLAG_KEY;
 
     int write_ret = av_interleaved_write_frame(context->outfile, pkt);
     if (write_ret != 0) {
       av_make_error_string(error_str, AV_ERROR_MAX_STRING_SIZE, ret);
-      fprintf(stderr, "Error writing audio packet: %s\n", error_str);
+      CLOG_ERROR(&LOG, "Error writing audio packet: %s", error_str);
       success = -1;
       break;
     }
   }
 
   av_packet_free(&pkt);
   av_frame_free(&frame);
 
   return success;
 }
 #  endif /* #ifdef WITH_AUDASPACE */
 
 bool movie_audio_open(MovieWriter *context,
                       const Scene *scene,
                       int start_frame,
                       int mixrate,
                       float volume,
                       ReportList *reports)
 {
   bool success = true;
 #  ifdef WITH_AUDASPACE
   if (context->audio_stream) {
     AVCodecContext *c = context->audio_codec;
 
     AUD_DeviceSpecs specs;
 #    ifdef FFMPEG_USE_OLD_CHANNEL_VARS
     specs.channels = AUD_Channels(c->channels);
 #    else
     specs.channels = AUD_Channels(c->ch_layout.nb_channels);
 #    endif
@@ -200,61 +204,61 @@ void movie_audio_close(MovieWriter *context, bool is_autosplit)
       AUD_Device_free(context->audio_mixdown_device);
       context->audio_mixdown_device = nullptr;
     }
   }
 #  else
   UNUSED_VARS(context, is_autosplit);
 #  endif
 }
 
 AVStream *alloc_audio_stream(MovieWriter *context,
                              int audio_mixrate,
                              int audio_channels,
                              AVCodecID codec_id,
                              AVFormatContext *of,
                              char *error,
                              int error_size)
 {
   AVStream *st;
   const AVCodec *codec;
 
   error[0] = '\0';
 
   st = avformat_new_stream(of, nullptr);
   if (!st) {
     return nullptr;
   }
   st->id = 1;
 
   codec = avcodec_find_encoder(codec_id);
   if (!codec) {
-    fprintf(stderr, "Couldn't find valid audio codec\n");
+    CLOG_ERROR(&LOG, "Couldn't find valid audio codec");
     context->audio_codec = nullptr;
     return nullptr;
   }
 
   context->audio_codec = avcodec_alloc_context3(codec);
   AVCodecContext *c = context->audio_codec;
   c->thread_count = BLI_system_thread_count();
   c->thread_type = FF_THREAD_SLICE;
 
   c->sample_rate = audio_mixrate;
   c->bit_rate = context->ffmpeg_audio_bitrate * 1000;
   c->sample_fmt = AV_SAMPLE_FMT_S16;
 
   int channel_layout_mask = 0;
   switch (audio_channels) {
     case FFM_CHANNELS_MONO:
       channel_layout_mask = AV_CH_LAYOUT_MONO;
       break;
     case FFM_CHANNELS_STEREO:
       channel_layout_mask = AV_CH_LAYOUT_STEREO;
       break;
     case FFM_CHANNELS_SURROUND4:
       channel_layout_mask = AV_CH_LAYOUT_QUAD;
       break;
     case FFM_CHANNELS_SURROUND51:
       channel_layout_mask = AV_CH_LAYOUT_5POINT1_BACK;
       break;
     case FFM_CHANNELS_SURROUND71:
       channel_layout_mask = AV_CH_LAYOUT_7POINT1;
       break;
@@ -291,61 +295,61 @@ AVStream *alloc_audio_stream(MovieWriter *context,
       /* sample format incompatible with codec. Defaulting to a format known to work */
       c->sample_fmt = sample_fmts[0];
     }
   }
 
   const int *supported_samplerates = ffmpeg_get_sample_rates(c, codec);
   if (supported_samplerates) {
     const int *p = supported_samplerates;
     int best = 0;
     int best_dist = INT_MAX;
     for (; *p; p++) {
       int dist = abs(c->sample_rate - *p);
       if (dist < best_dist) {
         best_dist = dist;
         best = *p;
       }
     }
     /* best is the closest supported sample rate (same as selected if best_dist == 0) */
     c->sample_rate = best;
   }
 
   if (of->oformat->flags & AVFMT_GLOBALHEADER) {
     c->flags |= AV_CODEC_FLAG_GLOBAL_HEADER;
   }
 
   int ret = avcodec_open2(c, codec, nullptr);
 
   if (ret < 0) {
     char error_str[AV_ERROR_MAX_STRING_SIZE];
     av_make_error_string(error_str, AV_ERROR_MAX_STRING_SIZE, ret);
-    fprintf(stderr, "Couldn't initialize audio codec: %s\n", error_str);
+    CLOG_ERROR(&LOG, "Couldn't initialize audio codec: %s", error_str);
     BLI_strncpy(error, ffmpeg_last_error(), error_size);
     avcodec_free_context(&c);
     context->audio_codec = nullptr;
     return nullptr;
   }
 
   /* Need to prevent floating point exception when using VORBIS audio codec,
    * initialize this value in the same way as it's done in FFMPEG itself (sergey) */
   c->time_base.num = 1;
   c->time_base.den = c->sample_rate;
 
   if (c->frame_size == 0) {
     /* Used to be if ((c->codec_id >= CODEC_ID_PCM_S16LE) && (c->codec_id <= CODEC_ID_PCM_DVD))
      * not sure if that is needed anymore, so let's try out if there are any
      * complaints regarding some FFMPEG versions users might have. */
     context->audio_input_samples = AV_INPUT_BUFFER_MIN_SIZE * 8 / c->bits_per_coded_sample /
                                    audio_channels;
   }
   else {
     context->audio_input_samples = c->frame_size;
   }
 
   context->audio_deinterleave = av_sample_fmt_is_planar(c->sample_fmt);
 
   context->audio_sample_size = av_get_bytes_per_sample(c->sample_fmt);
 
   context->audio_input_buffer = (uint8_t *)av_malloc(context->audio_input_samples *
                                                      audio_channels * context->audio_sample_size);
   if (context->audio_deinterleave) {
     context->audio_deinterleave_buffer = (uint8_t *)av_malloc(


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

  return ELEM(codec_id, AV_CODEC_ID_AAC, AV_CODEC_ID_AC3, AV_CODEC_ID_VORBIS);
}

#  ifdef WITH_AUDASPACE

static int write_audio_frame(MovieWriter *context)
{
  AVFrame *frame = nullptr;
  AVCodecContext *c = context->audio_codec;

  AUD_Device_read(
      context->audio_mixdown_device, context->audio_input_buffer, context->audio_input_samples);

  frame = av_frame_alloc();
  frame->pts = context->audio_time / av_q2d(c->time_base);
  frame->nb_samples = context->audio_input_samples;
  frame->format = c->sample_fmt;
#    ifdef FFMPEG_USE_OLD_CHANNEL_VARS
  frame->channels = c->channels;
  frame->channel_layout = c->channel_layout;
  const int num_channels = c->channels;
#    else
  av_channel_layout_copy(&frame->ch_layout, &c->ch_layout);
  const int num_channels = c->ch_layout.nb_channels;
#    endif

  if (context->audio_deinterleave) {
    int channel, i;
    uint8_t *temp;

    for (channel = 0; channel < num_channels; channel++) {
      for (i = 0; i < frame->nb_samples; i++) {
        memcpy(context->audio_deinterleave_buffer +
                   (i + channel * frame->nb_samples) * context->audio_sample_size,
               context->audio_input_buffer +
                   (num_channels * i + channel) * context->audio_sample_size,
               context->audio_sample_size);
      }
    }

    temp = context->audio_deinterleave_buffer;
    context->audio_deinterleave_buffer = context->audio_input_buffer;
    context->audio_input_buffer = temp;
  }

void movie_audio_close(MovieWriter *context, bool is_autosplit)
{
#  ifdef WITH_AUDASPACE
  if (!is_autosplit) {
    if (context->audio_mixdown_device) {
      AUD_Device_free(context->audio_mixdown_device);
      context->audio_mixdown_device = nullptr;
    }
  }
#  else
  UNUSED_VARS(context, is_autosplit);
#  endif
}

```


## base: cd2cfde:MEM_guardedalloc.h

commit cd2cfdeab07216c93e434a8f1f020be8f85d512c (2025-09-23): Allocator: Properly free polymorphic objects
file: intern/guardedalloc/MEM_guardedalloc.h

### The change
```
diff --git a/intern/guardedalloc/MEM_guardedalloc.h b/intern/guardedalloc/MEM_guardedalloc.h
index 5dbd01bac46..af72aeef044 100644
--- a/intern/guardedalloc/MEM_guardedalloc.h
+++ b/intern/guardedalloc/MEM_guardedalloc.h
@@ -399,63 +399,77 @@ template<typename T> inline T *MEM_new_for_free(const char *allocation_name)
   /* There is no lower level #calloc with an alignment parameter, so unless the alignment is less
    * than or equal to what we'd get by default, we have to fall back to #memset unfortunately. */
   if (alignof(T) <= MEM_MIN_CPP_ALIGNMENT) {
     buffer = MEM_callocN(sizeof(T), allocation_name);
   }
   else {
     buffer = mem_guarded::internal::mem_mallocN_aligned_ex(
         sizeof(T), alignof(T), allocation_name, mem_guarded::internal::AllocationType::ALLOC_FREE);
     memset(buffer, 0, sizeof(T));
   }
   return new (buffer) T;
 }
 
 /**
  * Destruct and deallocate an object previously allocated and constructed with #MEM_new, or some
  * type-overloaded `new` operators using MEM_guardedalloc as backend.
  *
  * As with the `delete` C++ operator, passing in `nullptr` is allowed and does nothing.
  *
  * It is illegal to call this function with data allocated by the C-style allocation functions of
  * this module.
  */
 template<typename T> inline void MEM_delete(const T *ptr)
 {
   static_assert(
       !std::is_void_v<T>,
       "MEM_delete on a void pointer is not possible, `static_cast` it to the correct type");
   if (ptr == nullptr) {
     return;
   }
+  const void *complete_ptr = [ptr]() {
+    if constexpr (std::is_polymorphic_v<T>) {
+      /* Polymorphic objects lifetime can be managed with pointers to their most derived type or
+       * with pointers to any of their ancestor types in their hierarchy tree that define a virtual
+       * destructor, however ancestor pointers may differ in a offset from the same derived object.
+       * For freeing the correct memory allocated with #MEM_new, we need to ensure that the given
+       * pointer is equal to the pointer to the most derived object, which can be obtained with
+       * `dynamic_cast<void *>(ptr)`. */
+      return dynamic_cast<const void *>(ptr);
+    }
+    else {
+      return static_cast<const void *>(ptr);
+    }
+  }();
   /* C++ allows destruction of `const` objects, so the pointer is allowed to be `const`. */
   ptr->~T();
-  mem_guarded::internal::mem_freeN_ex(const_cast<T *>(ptr),
+  mem_guarded::internal::mem_freeN_ex(const_cast<void *>(complete_ptr),
                                       mem_guarded::internal::AllocationType::NEW_DELETE);
 }
 
 /**
  * Helper shortcut to #MEM_delete, that also ensures that the target pointer is set to nullptr
  * after deleting it.
  */
 #  define MEM_SAFE_DELETE(v) \
     do { \
       if (v) { \
         MEM_delete(v); \
         (v) = nullptr; \
       } \
     } while (0)
 
 /** Define overloaded new/delete operators for C++ types. */
 #  define MEM_CXX_CLASS_ALLOC_FUNCS(_id) \
    public: \
     void *operator new(size_t num_bytes) \
     { \
       return mem_guarded::internal::mem_mallocN_aligned_ex( \
           num_bytes, \
           __STDCPP_DEFAULT_NEW_ALIGNMENT__, \
           _id, \
           mem_guarded::internal::AllocationType::NEW_DELETE); \
     } \
     void *operator new(size_t num_bytes, std::align_val_t alignment) \
     { \
       return mem_guarded::internal::mem_mallocN_aligned_ex( \
           num_bytes, size_t(alignment), _id, mem_guarded::internal::AllocationType::NEW_DELETE); \


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

  return new (buffer) T;
}

/**
 * Destruct and deallocate an object previously allocated and constructed with #MEM_new, or some
 * type-overloaded `new` operators using MEM_guardedalloc as backend.
 *
 * As with the `delete` C++ operator, passing in `nullptr` is allowed and does nothing.
 *
 * It is illegal to call this function with data allocated by the C-style allocation functions of
 * this module.
 */
template<typename T> inline void MEM_delete(const T *ptr)
{
  static_assert(
      !std::is_void_v<T>,
      "MEM_delete on a void pointer is not possible, `static_cast` it to the correct type");
  if (ptr == nullptr) {
    return;
  }

    if constexpr (std::is_polymorphic_v<T>) {
      /* Polymorphic objects lifetime can be managed with pointers to their most derived type or
       * with pointers to any of their ancestor types in their hierarchy tree that define a virtual
       * destructor, however ancestor pointers may differ in a offset from the same derived object.
       * For freeing the correct memory allocated with #MEM_new, we need to ensure that the given
       * pointer is equal to the pointer to the most derived object, which can be obtained with
       * `dynamic_cast<void *>(ptr)`. */
      return dynamic_cast<const void *>(ptr);
    }

```


## base: 15b9ae5:eevee_lightcache.cc

commit 15b9ae54365e01ce17780ad0cae20e37cfcb2b34 (2024-04-24): Refactor: Use typed functions for blend file data reading
file: source/blender/draw/engines/eevee/eevee_lightcache.cc

### The change
```
diff --git a/source/blender/draw/engines/eevee/eevee_lightcache.cc b/source/blender/draw/engines/eevee/eevee_lightcache.cc
index e14725a47f7..3bb1b739717 100644
--- a/source/blender/draw/engines/eevee/eevee_lightcache.cc
+++ b/source/blender/draw/engines/eevee/eevee_lightcache.cc
@@ -535,94 +535,95 @@ static void write_lightcache_texture(BlendWriter *writer, LightCacheTexture *tex
 
     /* FIXME: We can't save more than what 32bit systems can handle.
      * The solution would be to split the texture but it is too late for 2.90. (see #78529) */
     if (data_size < INT_MAX) {
       BLO_write_raw(writer, data_size, tex->data);
     }
   }
 }
 
 void EEVEE_lightcache_blend_write(BlendWriter *writer, LightCache *cache)
 {
   write_lightcache_texture(writer, &cache->grid_tx);
   write_lightcache_texture(writer, &cache->cube_tx);
 
   if (cache->cube_mips) {
     BLO_write_struct_array(writer, LightCacheTexture, cache->mips_len, cache->cube_mips);
     for (int i = 0; i < cache->mips_len; i++) {
       write_lightcache_texture(writer, &cache->cube_mips[i]);
     }
   }
 
   BLO_write_struct_array(writer, LightGridCache, cache->grid_len, cache->grid_data);
   BLO_write_struct_array(writer, LightProbeCache, cache->cube_len, cache->cube_data);
 }
 
 static void direct_link_lightcache_texture(BlendDataReader *reader, LightCacheTexture *lctex)
 {
   lctex->tex = nullptr;
 
   if (lctex->data) {
-    BLO_read_data_address(reader, &lctex->data);
-    if (lctex->data && BLO_read_requires_endian_switch(reader)) {
-      int data_size = lctex->components * lctex->tex_size[0] * lctex->tex_size[1] *
-                      lctex->tex_size[2];
+    int data_size = lctex->components * lctex->tex_size[0] * lctex->tex_size[1] *
+                    lctex->tex_size[2];
 
-      if (lctex->data_type == LIGHTCACHETEX_FLOAT) {
-        BLI_endian_switch_float_array((float *)lctex->data, data_size * sizeof(float));
-      }
-      else if (lctex->data_type == LIGHTCACHETEX_UINT) {
-        BLI_endian_switch_uint32_array((uint *)lctex->data, data_size * sizeof(uint));
-      }
+    if (lctex->data_type == LIGHTCACHETEX_FLOAT) {
+      BLO_read_float_array(reader, data_size * sizeof(float), (float **)&lctex->data);
+    }
+    else if (lctex->data_type == LIGHTCACHETEX_UINT) {
+      BLO_read_uint32_array(reader, data_size * sizeof(uint), (uint **)&lctex->data);
+    }
+    else {
+      BLI_assert_unreachable();
+      lctex->data = nullptr;
     }
   }
 
   if (lctex->data == nullptr) {
     zero_v3_int(lctex->tex_size);
   }
 }
 
 void EEVEE_lightcache_blend_read_data(BlendDataReader *reader, LightCache *cache)
 {
   cache->flag &= ~LIGHTCACHE_NOT_USABLE;
   direct_link_lightcache_texture(reader, &cache->cube_tx);
   direct_link_lightcache_texture(reader, &cache->grid_tx);
 
   if (cache->cube_mips) {
-    BLO_read_data_address(reader, &cache->cube_mips);
+    BLO_read_struct_array(reader, LightCacheTexture, cache->mips_len, &cache->cube_mips);
     for (int i = 0; i < cache->mips_len; i++) {
       direct_link_lightcache_texture(reader, &cache->cube_mips[i]);
     }
   }
 
-  BLO_read_data_address(reader, &cache->cube_data);
-  BLO_read_data_address(reader, &cache->grid_data);
+  BLO_read_struct_array(reader, LightGridCache, cache->grid_len, &cache->cube_data);
+  BLO_read_struct_array(reader, LightProbeCache, cache->cube_len, &cache->grid_data);
 }
 
 /** \} */
 
 /* -------------------------------------------------------------------- */
 /** \name Light Bake Context
  * \{ */
 
 static void eevee_lightbake_context_enable(EEVEE_LightBake *lbake)
 {
   if (GPU_use_main_context_workaround() && !BLI_thread_is_main()) {
     GPU_context_main_lock();
     DRW_gpu_context_enable();
     GPU_render_begin();
     return;
   }
 
   if (lbake->system_gpu_context) {
     DRW_system_gpu_render_context_enable(lbake->system_gpu_context);
     if (lbake->blender_gpu_context == nullptr) {
       lbake->blender_gpu_context = GPU_context_create(nullptr, lbake->system_gpu_context);
     }
     DRW_blender_gpu_render_context_enable(lbake->blender_gpu_context);
   }
   else {
     DRW_gpu_context_enable();
   }
   GPU_render_begin();
 }
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

void EEVEE_lightcache_blend_write(BlendWriter *writer, LightCache *cache)
{
  write_lightcache_texture(writer, &cache->grid_tx);
  write_lightcache_texture(writer, &cache->cube_tx);

  if (cache->cube_mips) {
    BLO_write_struct_array(writer, LightCacheTexture, cache->mips_len, cache->cube_mips);
    for (int i = 0; i < cache->mips_len; i++) {
      write_lightcache_texture(writer, &cache->cube_mips[i]);
    }
  }

  BLO_write_struct_array(writer, LightGridCache, cache->grid_len, cache->grid_data);
  BLO_write_struct_array(writer, LightProbeCache, cache->cube_len, cache->cube_data);
}

    else if (lctex->data_type == LIGHTCACHETEX_UINT) {
      BLO_read_uint32_array(reader, data_size * sizeof(uint), (uint **)&lctex->data);
    }

void EEVEE_lightcache_blend_read_data(BlendDataReader *reader, LightCache *cache)
{
  cache->flag &= ~LIGHTCACHE_NOT_USABLE;
  direct_link_lightcache_texture(reader, &cache->cube_tx);
  direct_link_lightcache_texture(reader, &cache->grid_tx);

  if (cache->cube_mips) {
    BLO_read_struct_array(reader, LightCacheTexture, cache->mips_len, &cache->cube_mips);
    for (int i = 0; i < cache->mips_len; i++) {
      direct_link_lightcache_texture(reader, &cache->cube_mips[i]);
    }
  }

  BLO_read_struct_array(reader, LightGridCache, cache->grid_len, &cache->cube_data);
  BLO_read_struct_array(reader, LightProbeCache, cache->cube_len, &cache->grid_data);
}

```


## base: 1bdceb8:list_sort_impl.h

commit 1bdceb813ccb9690e5746731038e7f0ce92ed134 (2021-04-01): Cleanup: spelling
file: source/blender/blenlib/intern/list_sort_impl.h

### The change
```
diff --git a/source/blender/blenlib/intern/list_sort_impl.h b/source/blender/blenlib/intern/list_sort_impl.h
index 8f979ba5b0b..680044f9ccb 100644
--- a/source/blender/blenlib/intern/list_sort_impl.h
+++ b/source/blender/blenlib/intern/list_sort_impl.h
@@ -1,56 +1,56 @@
 /*
  * This program is free software; you can redistribute it and/or
  * modify it under the terms of the GNU General Public License
  * as published by the Free Software Foundation; either version 2
  * of the License, or (at your option) any later version.
  *
  * This program is distributed in the hope that it will be useful,
  * but WITHOUT ANY WARRANTY; without even the implied warranty of
  * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
  * GNU General Public License for more details.
  *
  * You should have received a copy of the GNU General Public License
  * along with this program; if not, write to the Free Software Foundation,
  * Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
  */
 
 /** \file
  * \ingroup bli
  *
- * Common implementation of linked-list a non-recursive mergesort.
+ * Common implementation of linked-list a non-recursive merge-sort.
  *
- * Originally from Mono's eglib, adapted for portable inclusion.
+ * Originally from Mono's `eglib`, adapted for portable inclusion.
  * This file is to be directly included in C-source,
  * with defines to control its use.
  *
- * This code requires a typedef named `SORT_IMPL_LINKTYPE` for the list node.
+ * This code requires a `typedef` named `SORT_IMPL_LINKTYPE` for the list node.
  * It is assumed that the list type is the type of a pointer to a list
  * node, and that the node has a field named 'next' that implements to
  * the linked list.  No additional invariant is maintained
  * (e.g. the `prev` pointer of a doubly-linked list node is _not_ updated).
  * Any invariant would require a post-processing pass to update `prev`.
  *
  * Source file including this must define:
  * - `SORT_IMPL_LINKTYPE`:
  *   Struct type for sorting.
  * - `SORT_IMPL_LINKTYPE_DATA`:
  *   Data pointer or leave undefined to pass the link its self.
  * - `SORT_IMPL_FUNC`:
  *   Function name of the sort function.
  *
  * Optionally:
  * - `SORT_IMPL_USE_THUNK`:
  *   Takes an argument for the sort function (like `qsort_r`).
  */
 
 /* -------------------------------------------------------------------- */
 /* Handle External Defines */
 
 /* check we're not building directly */
 #if !defined(SORT_IMPL_LINKTYPE) || !defined(SORT_IMPL_FUNC)
 #  error "This file can't be compiled directly, include in another source file"
 #endif
 
 #define list_node SORT_IMPL_LINKTYPE
 #define list_sort_do SORT_IMPL_FUNC
 

```


## base: c6995d0:node_add.cc

commit c6995d03dd30d409a9cef77706b1007d74de4a54 (2025-05-20): Nodes: Show error when image node cannot be added
file: source/blender/editors/space_node/node_add.cc

### The change
```
diff --git a/source/blender/editors/space_node/node_add.cc b/source/blender/editors/space_node/node_add.cc
index 901cbcbf512..3629e36dc3e 100644
--- a/source/blender/editors/space_node/node_add.cc
+++ b/source/blender/editors/space_node/node_add.cc
@@ -672,65 +672,67 @@ static bool node_add_collection_poll(bContext *C)
   return ED_operator_node_editable(C) && ELEM(snode->nodetree->type, NTREE_GEOMETRY);
 }
 
 void NODE_OT_add_collection(wmOperatorType *ot)
 {
   /* identifiers */
   ot->name = "Add Node Collection";
   ot->description = "Add a collection info node to the current node editor";
   ot->idname = "NODE_OT_add_collection";
 
   /* callbacks */
   ot->exec = node_add_collection_exec;
   ot->invoke = node_add_collection_invoke;
   ot->poll = node_add_collection_poll;
 
   /* flags */
   ot->flag = OPTYPE_REGISTER | OPTYPE_UNDO | OPTYPE_INTERNAL;
 
   WM_operator_properties_id_lookup(ot, true);
 }
 
 /** \} */
 
 /* -------------------------------------------------------------------- */
 /** \name Add Image Node Operator
  * \{ */
 
 static bool node_add_image_poll(bContext *C)
 {
   const SpaceNode *snode = CTX_wm_space_node(C);
-  return ED_operator_node_editable(C) && STR_ELEM(snode->tree_idname,
-                                                  "ShaderNodeTree",
-                                                  "CompositorNodeTree",
-                                                  "TextureNodeTree",
-                                                  "GeometryNodeTree");
+
+  /* Note: Validity of snode->nodetree is checked later for better error reporting. */
+  return STR_ELEM(snode->tree_idname,
+                  "ShaderNodeTree",
+                  "CompositorNodeTree",
+                  "TextureNodeTree",
+                  "GeometryNodeTree");
 }
 
 /** Node stack animation data, sorts nodes so each node is placed on top of each other. */
 struct NodeStackAnimationData {
   Vector<bNode *> nodes;
   wmTimer *anim_timer;
 };
 
 static wmOperatorStatus node_add_nodes_modal(bContext *C, wmOperator *op, const wmEvent *event)
 {
   NodeStackAnimationData *data = static_cast<NodeStackAnimationData *>(op->customdata);
 
   if (event->type != TIMER || data == nullptr || data->anim_timer != event->customdata) {
     return OPERATOR_PASS_THROUGH;
   }
 
   const float node_stack_anim_duration = 0.25f;
   const float duration = float(data->anim_timer->time_duration);
   const float prev_duration = duration - float(data->anim_timer->time_delta);
   const float clamped_duration = math::min(duration, node_stack_anim_duration);
   const float delta_factor =
       BLI_easing_cubic_ease_in_out(clamped_duration, 0.0f, 1.0f, node_stack_anim_duration) -
       BLI_easing_cubic_ease_in_out(prev_duration, 0.0f, 1.0f, node_stack_anim_duration);
 
   bool redraw = false;
   /* Each node is pushed by all previous nodes in the stack. */
   float stack_offset = 0.0f;
 
   for (bNode *node : data->nodes) {
     node->location[1] -= stack_offset;
@@ -834,60 +836,67 @@ static wmOperatorStatus node_add_image_exec(bContext *C, wmOperator *op)
   node_deselect_all(node_tree);
   for (bNode *node : nodes) {
     bke::node_set_selected(*node, true);
   }
   ED_node_set_active(bmain, &snode, &node_tree, nodes[0], nullptr);
 
   ED_preview_kill_jobs(CTX_wm_manager(C), CTX_data_main(C));
 
   BKE_main_ensure_invariants(*bmain, snode.edittree->id);
   DEG_relations_tag_update(bmain);
 
   if (nodes.size() == 1) {
     return OPERATOR_FINISHED;
   }
 
   /* Start the stack animation, so each node is placed on top of each other. */
   NodeStackAnimationData *data = MEM_new<NodeStackAnimationData>(__func__);
   data->nodes = std::move(nodes);
   data->anim_timer = WM_event_timer_add(CTX_wm_manager(C), CTX_wm_window(C), TIMER, 0.02);
   op->customdata = data;
   WM_event_add_modal_handler(C, op);
 
   return OPERATOR_RUNNING_MODAL;
 }
 
 static wmOperatorStatus node_add_image_invoke(bContext *C, wmOperator *op, const wmEvent *event)
 {
   ARegion *region = CTX_wm_region(C);
   SpaceNode *snode = CTX_wm_space_node(C);
 
+  if (!ED_operator_node_editable(C)) {
+    BKE_report(op->reports,
+               RPT_ERROR,
+               "Could not add image. A node tree has not been created or assigned");
+    return OPERATOR_CANCELLED;
+  }
+
   /* Convert mouse coordinates to `v2d` space. */
   UI_view2d_region_to_view(&region->v2d,
                            event->mval[0],
                            event->mval[1],
                            &snode->runtime->cursor[0],
                            &snode->runtime->cursor[1]);
 
   snode->runtime->cursor[0] /= UI_SCALE_FAC;
   snode->runtime->cursor[1] /= UI_SCALE_FAC;
 
   if (WM_operator_properties_id_lookup_is_set(op->ptr) ||
       RNA_struct_property_is_set(op->ptr, "filepath"))
   {
     return node_add_image_exec(C, op);
   }
   return WM_operator_filesel(C, op, event);
 }
 
 void NODE_OT_add_image(wmOperatorType *ot)
 {
   /* identifiers */
   ot->name = "Add Image as Node";
   ot->description = "Add a image/movie file as node to the current node editor";
   ot->idname = "NODE_OT_add_image";
 
   /* callbacks */
   ot->exec = node_add_image_exec;
   ot->modal = node_add_nodes_modal;
   ot->invoke = node_add_image_invoke;
   ot->poll = node_add_image_poll;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

void NODE_OT_add_collection(wmOperatorType *ot)
{
  /* identifiers */
  ot->name = "Add Node Collection";
  ot->description = "Add a collection info node to the current node editor";
  ot->idname = "NODE_OT_add_collection";

  /* callbacks */
  ot->exec = node_add_collection_exec;
  ot->invoke = node_add_collection_invoke;
  ot->poll = node_add_collection_poll;

  /* flags */
  ot->flag = OPTYPE_REGISTER | OPTYPE_UNDO | OPTYPE_INTERNAL;

  WM_operator_properties_id_lookup(ot, true);
}

  return STR_ELEM(snode->tree_idname,
                  "ShaderNodeTree",
                  "CompositorNodeTree",
                  "TextureNodeTree",
                  "GeometryNodeTree");
}

/** Node stack animation data, sorts nodes so each node is placed on top of each other. */
struct NodeStackAnimationData {
  Vector<bNode *> nodes;
  wmTimer *anim_timer;
};

static wmOperatorStatus node_add_nodes_modal(bContext *C, wmOperator *op, const wmEvent *event)
{
  NodeStackAnimationData *data = static_cast<NodeStackAnimationData *>(op->customdata);

  if (event->type != TIMER || data == nullptr || data->anim_timer != event->customdata) {
    return OPERATOR_PASS_THROUGH;
  }

```


## base: f608b3c:itasc_plugin.cpp

commit f608b3c44402ef5c58217481d93e7fa83c9cd7cf (2012-07-29): code cleanup: - building without python works again - rename maxi/mini to i_max/i_min (so thay are available for function names) - some minor edits to IK stretch setting (no functional changes).
file: source/blender/ikplugin/intern/itasc_plugin.cpp

### The change
```
diff --git a/source/blender/ikplugin/intern/itasc_plugin.cpp b/source/blender/ikplugin/intern/itasc_plugin.cpp
index 1154605c673..516a4c7fdda 100644
--- a/source/blender/ikplugin/intern/itasc_plugin.cpp
+++ b/source/blender/ikplugin/intern/itasc_plugin.cpp
@@ -1227,62 +1227,63 @@ static IK_Scene *convert_tree(Scene *blscene, Object *ob, bPoseChannel *pchan)
 					weights.push_back(weight[1]);
 				}
 				break;
 			case IK_SWING | IK_YDOF:
 				// decompose in a Swing+RotY joint
 				joint += ":SW";
 				ret = arm->addSegment(joint, parent, KDL::Joint::Swing, rot[0]);
 				weights.push_back(weight[0]);
 				weights.push_back(weight[2]);
 				if (ret) {
 					parent = joint;
 					joint = bone->name;
 					joint += ":RY";
 					ret = arm->addSegment(joint, parent, KDL::Joint::RotY, rot[2], tip);
 					weights.push_back(weight[1]);
 				}
 				break;
 			case IK_REVOLUTE:
 				joint += ":SJ";
 				ret = arm->addSegment(joint, parent, KDL::Joint::Sphere, rot[0], tip);
 				weights.push_back(weight[0]);
 				weights.push_back(weight[1]);
 				weights.push_back(weight[2]);
 				break;
 		}
 		if (ret && (ikchan->jointType & IK_TRANSY)) {
 			parent = joint;
 			joint = bone->name;
 			joint += ":TY";
 			ret = arm->addSegment(joint, parent, KDL::Joint::TransY, rot[ikchan->ndof - 1]);
-			float ikstretch = pchan->ikstretch * pchan->ikstretch;
-			weight[1] = (1.0 - minf(1.0 - ikstretch, 0.99));
+			const float ikstretch = pchan->ikstretch * pchan->ikstretch;
+			/* why invert twice here? */
+			weight[1] = (1.0 - minf(1.0 - ikstretch, 1.0f - IK_STRETCH_STIFF_EPS));
 			weights.push_back(weight[1]);
 		}
 		if (!ret)
 			// error making the armature??
 			break;
 		// joint points to the segment that correspond to the bone per say
 		ikchan->tail = joint;
 		ikchan->head = parent;
 		// in case of error
 		ret = false;
 		if ((ikchan->jointType & IK_XDOF) && (pchan->ikflag & (BONE_IK_XLIMIT | BONE_IK_ROTCTL))) {
 			joint = bone->name;
 			joint += ":RX";
 			if (pchan->ikflag & BONE_IK_XLIMIT) {
 				if (arm->addLimitConstraint(joint, 0, pchan->limitmin[0], pchan->limitmax[0]) < 0)
 					break;
 			}
 			if (pchan->ikflag & BONE_IK_ROTCTL) {
 				if (arm->addConstraint(joint, joint_callback, ikchan, false, false) < 0)
 					break;
 			}
 		}
 		if ((ikchan->jointType & IK_YDOF) && (pchan->ikflag & (BONE_IK_YLIMIT | BONE_IK_ROTCTL))) {
 			joint = bone->name;
 			joint += ":RY";
 			if (pchan->ikflag & BONE_IK_YLIMIT) {
 				if (arm->addLimitConstraint(joint, 0, pchan->limitmin[1], pchan->limitmax[1]) < 0)
 					break;
 			}
 			if (pchan->ikflag & BONE_IK_ROTCTL) {


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

		KDL::Frame head(brot, bpos);

		// rest pose length of the bone taking scaling into account
		length = bone->length * ikscene->blScale;
		parent = (a > 0) ? ikscene->channels[tree->parent[a]].tail : root;
		// first the fixed segment to the bone head
		if (head.p.Norm() > KDL::epsilon || head.M.GetRot().Norm() > KDL::epsilon) {
			joint = bone->name;
			joint += ":H";
			ret = arm->addSegment(joint, parent, KDL::Joint::None, 0.0, head);
			parent = joint;
		}

```


## base: 3889baa:abc_reader_object.h

commit 3889baab4fc685d8ddeb4c1bf679dbbec7f6ca60 (2023-07-15): Cleanup: spelling in comments
file: source/blender/io/alembic/intern/abc_reader_object.h

### The change
```
diff --git a/source/blender/io/alembic/intern/abc_reader_object.h b/source/blender/io/alembic/intern/abc_reader_object.h
index b379bb53bd9..bab266fae95 100644
--- a/source/blender/io/alembic/intern/abc_reader_object.h
+++ b/source/blender/io/alembic/intern/abc_reader_object.h
@@ -55,61 +55,61 @@ struct ImportSettings {
         is_sequence(false),
         set_frame_range(false),
         sequence_len(1),
         sequence_offset(0),
         read_flag(0),
         velocity_name(""),
         velocity_scale(1.0f),
         validate_meshes(false),
         always_add_cache_reader(false),
         cache_file(NULL)
   {
   }
 };
 
 template<typename Schema> static bool has_animations(Schema &schema, ImportSettings *settings)
 {
   return settings->is_sequence || !schema.isConstant();
 }
 
 class AbcObjectReader {
  protected:
   std::string m_name;
   std::string m_object_name;
   std::string m_data_name;
   Object *m_object;
   Alembic::Abc::IObject m_iobject;
 
   /* XXX - TODO(kevindietrich) : this references stack memory... */
   ImportSettings *m_settings;
   /* This is initialized from the ImportSettings above on construction. It will need to be removed
-   * once we fix the stack memory reference situation.  */
+   * once we fix the stack memory reference situation. */
   bool m_is_reading_a_file_sequence = false;
 
   chrono_t m_min_time;
   chrono_t m_max_time;
 
   /* Use reference counting since the same reader may be used by multiple
    * modifiers and/or constraints. */
   int m_refcount;
 
   bool m_inherits_xform;
 
  public:
   AbcObjectReader *parent_reader;
 
  public:
   explicit AbcObjectReader(const Alembic::Abc::IObject &object, ImportSettings &settings);
 
   virtual ~AbcObjectReader() = default;
 
   const Alembic::Abc::IObject &iobject() const;
 
   typedef std::vector<AbcObjectReader *> ptr_vector;
 
   /**
    * Returns the transform of this object. This can be the Alembic object
    * itself (in case of an Empty) or it can be the parent Alembic object.
    */
   virtual Alembic::AbcGeom::IXform xform();
 
   Object *object() const;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

      : do_convert_mat(false),
        from_up(0),
        from_forward(0),
        scale(1.0f),
        is_sequence(false),
        set_frame_range(false),
        sequence_len(1),
        sequence_offset(0),
        read_flag(0),
        velocity_name(""),
        velocity_scale(1.0f),
        validate_meshes(false),
        always_add_cache_reader(false),
        cache_file(NULL)
  {
  }

```


## base: c9fbbea:node_fractal_voronoi.h

commit c9fbbea261ab235601aa5020d63e80dfc5c51e10 (2023-07-06): Cleanup: Assign corresponding expressions to variable params.max_distance
file: intern/cycles/kernel/osl/shaders/node_fractal_voronoi.h

### The change
```
diff --git a/intern/cycles/kernel/osl/shaders/node_fractal_voronoi.h b/intern/cycles/kernel/osl/shaders/node_fractal_voronoi.h
index 09cc620b4eb..3e539f9deb9 100644
--- a/intern/cycles/kernel/osl/shaders/node_fractal_voronoi.h
+++ b/intern/cycles/kernel/osl/shaders/node_fractal_voronoi.h
@@ -48,84 +48,83 @@
         amplitude *= params.roughness; \
       } \
       else { \
         float remainder = params.detail - floor(params.detail); \
         if (remainder != 0.0) { \
           max_amplitude = mix(max_amplitude, max_amplitude + amplitude, remainder); \
           Output.Distance = mix( \
               Output.Distance, Output.Distance + octave.Distance * amplitude, remainder); \
           Output.Color = mix(Output.Color, Output.Color + octave.Color * amplitude, remainder); \
           Output.Position = mix(Output.Position, \
                                 mix(Output.Position, octave.Position / scale, amplitude), \
                                 remainder); \
         } \
       } \
     } \
 \
     if (params.normalize) { \
       Output.Distance /= max_amplitude * params.max_distance; \
       Output.Color /= max_amplitude; \
     } \
 \
     Output.Position = safe_divide(Output.Position, params.scale); \
 \
     return Output; \
   }
 
 #define FRACTAL_VORONOI_DISTANCE_TO_EDGE_FUNCTION(T) \
   float fractal_voronoi_distance_to_edge(VoronoiParams params, T coord) \
   { \
     float amplitude = 1.0; \
-    float max_amplitude = 0.5 + 0.5 * params.randomness; \
+    float max_amplitude = params.max_distance; \
     float scale = 1.0; \
     float distance = 8.0; \
 \
     int zero_input = params.detail == 0.0 || params.roughness == 0.0 || params.lacunarity == 0.0; \
 \
     for (int i = 0; i <= ceil(params.detail); ++i) { \
       float octave_distance = voronoi_distance_to_edge(params, coord * scale); \
 \
       if (zero_input) { \
         distance = octave_distance; \
         break; \
       } \
       else if (i <= params.detail) { \
-        max_amplitude = mix(max_amplitude, (0.5 + 0.5 * params.randomness) / scale, amplitude); \
+        max_amplitude = mix(max_amplitude, params.max_distance / scale, amplitude); \
         distance = mix(distance, min(distance, octave_distance / scale), amplitude); \
         scale *= params.lacunarity; \
         amplitude *= params.roughness; \
       } \
       else { \
         float remainder = params.detail - floor(params.detail); \
         if (remainder != 0.0) { \
-          float lerp_amplitude = mix( \
-              max_amplitude, (0.5 + 0.5 * params.randomness) / scale, amplitude); \
+          float lerp_amplitude = mix(max_amplitude, params.max_distance / scale, amplitude); \
           max_amplitude = mix(max_amplitude, lerp_amplitude, remainder); \
           float lerp_distance = mix(distance, min(distance, octave_distance / scale), amplitude); \
           distance = mix(distance, min(distance, lerp_distance), remainder); \
         } \
       } \
     } \
 \
     if (params.normalize) { \
       distance /= max_amplitude; \
     } \
 \
     return distance; \
   }
 
 /* **** 1D Fractal Voronoi **** */
 
 FRACTAL_VORONOI_X_FX(float)
 
 FRACTAL_VORONOI_DISTANCE_TO_EDGE_FUNCTION(float)
 
 /* **** 2D Fractal Voronoi **** */
 
 FRACTAL_VORONOI_X_FX(vector2)
 
 FRACTAL_VORONOI_DISTANCE_TO_EDGE_FUNCTION(vector2)
 
 /* **** 3D Fractal Voronoi **** */
 
 FRACTAL_VORONOI_X_FX(vector3)
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

  float fractal_voronoi_distance_to_edge(VoronoiParams params, T coord) \
  { \
    float amplitude = 1.0; \
    float max_amplitude = params.max_distance; \
    float scale = 1.0; \
    float distance = 8.0; \
\
    int zero_input = params.detail == 0.0 || params.roughness == 0.0 || params.lacunarity == 0.0; \
\
    for (int i = 0; i <= ceil(params.detail); ++i) { \
      float octave_distance = voronoi_distance_to_edge(params, coord * scale); \
\
      if (zero_input) { \
        distance = octave_distance; \
        break; \
      } \
      else if (i <= params.detail) { \
        max_amplitude = mix(max_amplitude, params.max_distance / scale, amplitude); \
        distance = mix(distance, min(distance, octave_distance / scale), amplitude); \
        scale *= params.lacunarity; \
        amplitude *= params.roughness; \
      } \
      else { \
        float remainder = params.detail - floor(params.detail); \
        if (remainder != 0.0) { \
          float lerp_amplitude = mix(max_amplitude, params.max_distance / scale, amplitude); \
          max_amplitude = mix(max_amplitude, lerp_amplitude, remainder); \
          float lerp_distance = mix(distance, min(distance, octave_distance / scale), amplitude); \
          distance = mix(distance, min(distance, lerp_distance), remainder); \
        } \
      } \
    } \
\
    if (params.normalize) { \
      distance /= max_amplitude; \
    } \
\
    return distance; \
  }

      else if (i <= params.detail) { \
        max_amplitude = mix(max_amplitude, params.max_distance / scale, amplitude); \
        distance = mix(distance, min(distance, octave_distance / scale), amplitude); \
        scale *= params.lacunarity; \
        amplitude *= params.roughness; \
      } \

```


## base: b0cc8e8:types.h

commit b0cc8e8ddec3f1771b69234860b40511be975039 (2022-12-13): Cycles: switch from pretabulated 2D PMJ02 to pretabulated 4D Sobol
file: intern/cycles/kernel/types.h

### The change
```
diff --git a/intern/cycles/kernel/types.h b/intern/cycles/kernel/types.h
index ff28f27a655..69b73d78417 100644
--- a/intern/cycles/kernel/types.h
+++ b/intern/cycles/kernel/types.h
@@ -121,100 +121,99 @@ CCL_NAMESPACE_BEGIN
 #  if !(__KERNEL_FEATURES & KERNEL_FEATURE_PATCH_EVALUATION)
 #    undef __PATCH_EVAL__
 #  endif
 #  if !(__KERNEL_FEATURES & KERNEL_FEATURE_TRANSPARENT)
 #    undef __TRANSPARENT_SHADOWS__
 #  endif
 #  if !(__KERNEL_FEATURES & KERNEL_FEATURE_SHADOW_CATCHER)
 #    undef __SHADOW_CATCHER__
 #  endif
 #  if !(__KERNEL_FEATURES & KERNEL_FEATURE_DENOISING)
 #    undef __DENOISING_FEATURES__
 #  endif
 #endif
 
 #ifdef WITH_CYCLES_DEBUG_NAN
 #  define __KERNEL_DEBUG_NAN__
 #endif
 
 /* Features that enable others */
 
 #if defined(__SUBSURFACE__) || defined(__SHADER_RAYTRACE__)
 #  define __BVH_LOCAL__
 #endif
 
 /* Sampling Patterns */
 
 /* Unique numbers for sampling patterns in each bounce. */
 enum PathTraceDimension {
   /* Init bounce */
   PRNG_FILTER = 0,
-  PRNG_LENS = 1,
-  PRNG_TIME = 2,
+  PRNG_LENS_TIME = 1,
 
   /* Shade bounce */
   PRNG_TERMINATE = 0,
   PRNG_LIGHT = 1,
   PRNG_LIGHT_TERMINATE = 2,
   /* Surface */
   PRNG_SURFACE_BSDF = 3,
   PRNG_SURFACE_AO = 4,
   PRNG_SURFACE_BEVEL = 5,
   PRNG_SURFACE_BSDF_GUIDING = 6,
   /* Volume */
   PRNG_VOLUME_PHASE = 3,
   PRNG_VOLUME_PHASE_CHANNEL = 4,
   PRNG_VOLUME_SCATTER_DISTANCE = 5,
   PRNG_VOLUME_OFFSET = 6,
   PRNG_VOLUME_SHADE_OFFSET = 7,
   PRNG_VOLUME_PHASE_GUIDING_DISTANCE = 8,
   PRNG_VOLUME_PHASE_GUIDING_EQUIANGULAR = 9,
 
   /* Subsurface random walk bounces */
   PRNG_SUBSURFACE_BSDF = 0,
   PRNG_SUBSURFACE_PHASE_CHANNEL = 1,
   PRNG_SUBSURFACE_SCATTER_DISTANCE = 2,
   PRNG_SUBSURFACE_GUIDE_STRATEGY = 3,
   PRNG_SUBSURFACE_GUIDE_DIRECTION = 4,
 
   /* Subsurface disk bounce */
   PRNG_SUBSURFACE_DISK = 0,
   PRNG_SUBSURFACE_DISK_RESAMPLE = 1,
 
   /* High enough number so we don't need to change it when adding new dimensions,
    * low enough so there is no uint16_t overflow with many bounces. */
   PRNG_BOUNCE_NUM = 16,
 };
 
 enum SamplingPattern {
   SAMPLING_PATTERN_SOBOL_BURLEY = 0,
-  SAMPLING_PATTERN_PMJ = 1,
+  SAMPLING_PATTERN_TABULATED_SOBOL = 1,
 
   SAMPLING_NUM_PATTERNS,
 };
 
 /* These flags values correspond to `raytypes` in `osl.cpp`, so keep them in sync! */
 
 enum PathRayFlag : uint32_t {
   /* --------------------------------------------------------------------
    * Ray visibility.
    *
    * NOTE: Recalculated after a surface bounce.
    */
 
   PATH_RAY_CAMERA = (1U << 0U),
   PATH_RAY_REFLECT = (1U << 1U),
   PATH_RAY_TRANSMIT = (1U << 2U),
   PATH_RAY_DIFFUSE = (1U << 3U),
   PATH_RAY_GLOSSY = (1U << 4U),
   PATH_RAY_SINGULAR = (1U << 5U),
   PATH_RAY_TRANSPARENT = (1U << 6U),
   PATH_RAY_VOLUME_SCATTER = (1U << 7U),
 
   /* Shadow ray visibility. */
   PATH_RAY_SHADOW_OPAQUE = (1U << 8U),
   PATH_RAY_SHADOW_TRANSPARENT = (1U << 9U),
   PATH_RAY_SHADOW = (PATH_RAY_SHADOW_OPAQUE | PATH_RAY_SHADOW_TRANSPARENT),
 
   /* Subset of flags used for ray visibility for intersection.
    *
    * NOTE: SHADOW_CATCHER macros below assume there are no more than
@@ -1005,104 +1004,108 @@ typedef struct ShaderVolumeClosure {
 typedef struct ShaderVolumePhases {
   ShaderVolumeClosure closure[MAX_VOLUME_CLOSURE];
   int num_closure;
 } ShaderVolumePhases;
 
 /* Volume Stack */
 
 #ifdef __VOLUME__
 typedef struct VolumeStack {
   int object;
   int shader;
 } VolumeStack;
 #endif
 
 /* Struct to gather multiple nearby intersections. */
 typedef struct LocalIntersection {
   int num_hits;
   struct Intersection hits[LOCAL_MAX_HITS];
   float3 Ng[LOCAL_MAX_HITS];
 } LocalIntersection;
 
 /* Constant Kernel Data
  *
  * These structs are passed from CPU to various devices, and the struct layout
  * must match exactly. Structs are padded to ensure 16 byte alignment, and we
  * do not use float3 because its size may not be the same on all devices. */
 
 typedef struct KernelCamera {
   /* type */
   int type;
+  int use_dof_or_motion_blur;
+
+  /* depth of field */
+  float aperturesize;
+  float blades;
+  float bladesrotation;
+  float focaldistance;
+
+  /* motion blur */
+  float shuttertime;
+  int num_motion_steps, have_perspective_motion;
+
+  int pad1;
+  int pad2;
+  int pad3;
 
   /* panorama */
   int panorama_type;
   float fisheye_fov;
   float fisheye_lens;
-  float4 equirectangular_range;
   float fisheye_lens_polynomial_bias;
+  float4 equirectangular_range;
   float4 fisheye_lens_polynomial_coefficients;
 
   /* stereo */
   float interocular_offset;
   float convergence_distance;
   float pole_merge_angle_from;
   float pole_merge_angle_to;
 
   /* matrices */
   Transform cameratoworld;
   ProjectionTransform rastertocamera;
 
   /* differentials */
   float4 dx;
   float4 dy;
 
-  /* depth of field */
-  float aperturesize;
-  float blades;
-  float bladesrotation;
-  float focaldistance;
-
-  /* motion blur */
-  float shuttertime;
-  int num_motion_steps, have_perspective_motion;
-
   /* clipping */
   float nearclip;
   float cliplength;
 
   /* sensor size */
   float sensorwidth;
   float sensorheight;
 
   /* render size */
   float width, height;
-  int pad1;
 
   /* anamorphic lens bokeh */
   float inv_aperture_ratio;
 
   int is_inside_volume;
 
   /* more matrices */
   ProjectionTransform screentoworld;
   ProjectionTransform rastertoworld;
   ProjectionTransform ndctoworld;
   ProjectionTransform worldtoscreen;
   ProjectionTransform worldtoraster;
   ProjectionTransform worldtondc;
   Transform worldtocamera;
 
   /* Stores changes in the projection matrix. Use for camera zoom motion
    * blur and motion pass output for perspective camera. */
   ProjectionTransform perspective_pre;
   ProjectionTransform perspective_post;
 
   /* Transforms for motion pass. */
   Transform motion_pass_pre;
   Transform motion_pass_post;
 
   int shutter_table_offset;
 
   /* Rolling shutter */
   int rolling_shutter_type;
   float rolling_shutter_duration;
 
@@ -1439,69 +1442,69 @@ static_assert_align(KernelShader, 16);
 
 /* Work Tiles */
 
 typedef struct KernelWorkTile {
   uint x, y, w, h;
 
   uint start_sample;
   uint num_samples;
   uint sample_offset;
 
   int offset;
   uint stride;
 
   /* Precalculated parameters used by init_from_camera kernel on GPU. */
   int path_index_offset;
   int work_size;
 } KernelWorkTile;
 
 /* Shader Evaluation.
  *
  * Position on a primitive on an object at which we want to evaluate the
  * shader for e.g. mesh displacement or light importance map. */
 
 typedef struct KernelShaderEvalInput {
   int object;
   int prim;
   float u, v;
 } KernelShaderEvalInput;
 static_assert_align(KernelShaderEvalInput, 16);
 
-/* Pre-computed sample table sizes for PMJ02 sampler.
+/* Pre-computed sample table sizes for the tabulated Sobol sampler.
  *
  * NOTE: min and max samples *must* be a power of two, and patterns
  * ideally should be as well.
  */
-#define MIN_PMJ_SAMPLES 256
-#define MAX_PMJ_SAMPLES 8192
-#define NUM_PMJ_DIMENSIONS 2
-#define NUM_PMJ_PATTERNS 256
+#define MIN_TAB_SOBOL_SAMPLES 256
+#define MAX_TAB_SOBOL_SAMPLES 8192
+#define NUM_TAB_SOBOL_DIMENSIONS 4
+#define NUM_TAB_SOBOL_PATTERNS 256
 
 /* Device kernels.
  *
  * Identifier for kernels that can be executed in device queues.
  *
  * Some implementation details.
  *
  * If the kernel uses shared CUDA memory, `CUDADeviceQueue::enqueue` is to be modified.
  * The path iteration kernels are handled in `PathTraceWorkGPU::enqueue_path_iteration`. */
 
 typedef enum DeviceKernel : int {
   DEVICE_KERNEL_INTEGRATOR_INIT_FROM_CAMERA = 0,
   DEVICE_KERNEL_INTEGRATOR_INIT_FROM_BAKE,
   DEVICE_KERNEL_INTEGRATOR_INTERSECT_CLOSEST,
   DEVICE_KERNEL_INTEGRATOR_INTERSECT_SHADOW,
   DEVICE_KERNEL_INTEGRATOR_INTERSECT_SUBSURFACE,
   DEVICE_KERNEL_INTEGRATOR_INTERSECT_VOLUME_STACK,
   DEVICE_KERNEL_INTEGRATOR_SHADE_BACKGROUND,
   DEVICE_KERNEL_INTEGRATOR_SHADE_LIGHT,
   DEVICE_KERNEL_INTEGRATOR_SHADE_SURFACE,
   DEVICE_KERNEL_INTEGRATOR_SHADE_SURFACE_RAYTRACE,
   DEVICE_KERNEL_INTEGRATOR_SHADE_SURFACE_MNEE,
   DEVICE_KERNEL_INTEGRATOR_SHADE_VOLUME,
   DEVICE_KERNEL_INTEGRATOR_SHADE_SHADOW,
   DEVICE_KERNEL_INTEGRATOR_MEGAKERNEL,
 
   DEVICE_KERNEL_INTEGRATOR_QUEUED_PATHS_ARRAY,
   DEVICE_KERNEL_INTEGRATOR_QUEUED_SHADOW_PATHS_ARRAY,
   DEVICE_KERNEL_INTEGRATOR_ACTIVE_PATHS_ARRAY,
   DEVICE_KERNEL_INTEGRATOR_TERMINATED_PATHS_ARRAY,

```


## base: c5ad937:view3d_edit.cc

commit c5ad937f539da940b3056c05ecef4f7f65b7b8e1 (2024-05-06): Cleanup: match argument names in function & declaration
file: source/blender/editors/space_view3d/view3d_edit.cc

### The change
```
diff --git a/source/blender/editors/space_view3d/view3d_edit.cc b/source/blender/editors/space_view3d/view3d_edit.cc
index bbba3a9cfb2..55de3624e47 100644
--- a/source/blender/editors/space_view3d/view3d_edit.cc
+++ b/source/blender/editors/space_view3d/view3d_edit.cc
@@ -791,217 +791,217 @@ void VIEW3D_OT_clip_border(wmOperatorType *ot)
 
   /* identifiers */
   ot->name = "Clipping Region";
   ot->description = "Set the view clipping region";
   ot->idname = "VIEW3D_OT_clip_border";
 
   /* api callbacks */
   ot->invoke = view3d_clipping_invoke;
   ot->exec = view3d_clipping_exec;
   ot->modal = WM_gesture_box_modal;
   ot->cancel = WM_gesture_box_cancel;
 
   ot->poll = ED_operator_region_view3d_active;
 
   /* flags */
   ot->flag = 0;
 
   /* properties */
   WM_operator_properties_border(ot);
 }
 
 /** \} */
 
 /* -------------------------------------------------------------------- */
 /** \name Set Cursor Operator
  * \{ */
 
 void ED_view3d_cursor3d_position(bContext *C,
                                  const int mval[2],
                                  const bool use_depth,
-                                 float cursor_co[3])
+                                 float r_cursor_co[3])
 {
   ARegion *region = CTX_wm_region(C);
   View3D *v3d = CTX_wm_view3d(C);
   RegionView3D *rv3d = static_cast<RegionView3D *>(region->regiondata);
   bool flip;
   bool depth_used = false;
 
   /* normally the caller should ensure this,
    * but this is called from areas that aren't already dealing with the viewport */
   if (rv3d == nullptr) {
     return;
   }
 
-  ED_view3d_calc_zfac_ex(rv3d, cursor_co, &flip);
+  ED_view3d_calc_zfac_ex(rv3d, r_cursor_co, &flip);
 
   /* Reset the depth based on the view offset (we _know_ the offset is in front of us). */
   if (flip) {
-    negate_v3_v3(cursor_co, rv3d->ofs);
+    negate_v3_v3(r_cursor_co, rv3d->ofs);
     /* re initialize, no need to check flip again */
-    ED_view3d_calc_zfac(rv3d, cursor_co);
+    ED_view3d_calc_zfac(rv3d, r_cursor_co);
   }
 
   if (use_depth) { /* maybe this should be accessed some other way */
     Depsgraph *depsgraph = CTX_data_ensure_evaluated_depsgraph(C);
 
     view3d_operator_needs_opengl(C);
 
     /* Ensure the depth buffer is updated for #ED_view3d_autodist. */
     ED_view3d_depth_override(depsgraph, region, v3d, nullptr, V3D_DEPTH_NO_GPENCIL, nullptr);
 
-    if (ED_view3d_autodist(region, v3d, mval, cursor_co, nullptr)) {
+    if (ED_view3d_autodist(region, v3d, mval, r_cursor_co, nullptr)) {
       depth_used = true;
     }
   }
 
   if (depth_used == false) {
     float depth_pt[3];
-    copy_v3_v3(depth_pt, cursor_co);
-    ED_view3d_win_to_3d_int(v3d, region, depth_pt, mval, cursor_co);
+    copy_v3_v3(depth_pt, r_cursor_co);
+    ED_view3d_win_to_3d_int(v3d, region, depth_pt, mval, r_cursor_co);
   }
 }
 
 void ED_view3d_cursor3d_position_rotation(bContext *C,
                                           const int mval[2],
                                           const bool use_depth,
                                           enum eV3DCursorOrient orientation,
-                                          float cursor_co[3],
-                                          float cursor_quat[4])
+                                          float r_cursor_co[3],
+                                          float r_cursor_quat[4])
 {
   Scene *scene = CTX_data_scene(C);
   View3D *v3d = CTX_wm_view3d(C);
   ARegion *region = CTX_wm_region(C);
   RegionView3D *rv3d = static_cast<RegionView3D *>(region->regiondata);
 
   /* XXX, caller should check. */
   if (rv3d == nullptr) {
     return;
   }
 
-  ED_view3d_cursor3d_position(C, mval, use_depth, cursor_co);
+  ED_view3d_cursor3d_position(C, mval, use_depth, r_cursor_co);
 
   if (orientation == V3D_CURSOR_ORIENT_NONE) {
     /* pass */
   }
   else if (orientation == V3D_CURSOR_ORIENT_VIEW) {
-    copy_qt_qt(cursor_quat, rv3d->viewquat);
-    cursor_quat[0] *= -1.0f;
+    copy_qt_qt(r_cursor_quat, rv3d->viewquat);
+    r_cursor_quat[0] *= -1.0f;
   }
   else if (orientation == V3D_CURSOR_ORIENT_XFORM) {
     float mat[3][3];
     ED_transform_calc_orientation_from_type(C, mat);
-    mat3_to_quat(cursor_quat, mat);
+    mat3_to_quat(r_cursor_quat, mat);
   }
   else if (orientation == V3D_CURSOR_ORIENT_GEOM) {
-    copy_qt_qt(cursor_quat, rv3d->viewquat);
-    cursor_quat[0] *= -1.0f;
+    copy_qt_qt(r_cursor_quat, rv3d->viewquat);
+    r_cursor_quat[0] *= -1.0f;
 
     const float mval_fl[2] = {float(mval[0]), float(mval[1])};
     float ray_no[3];
     float ray_co[3];
 
     SnapObjectContext *snap_context = ED_transform_snap_object_context_create(scene, 0);
 
     float obmat[4][4];
     const Object *ob_dummy = nullptr;
     float dist_px = 0;
     SnapObjectParams params{};
     params.snap_target_select = SCE_SNAP_TARGET_ALL;
     params.edit_mode_type = SNAP_GEOM_FINAL;
     params.use_occlusion_test = true;
     if (ED_transform_snap_object_project_view3d_ex(snap_context,
                                                    CTX_data_ensure_evaluated_depsgraph(C),
                                                    region,
                                                    v3d,
                                                    SCE_SNAP_TO_FACE,
                                                    &params,
                                                    nullptr,
                                                    mval_fl,
                                                    nullptr,
                                                    &dist_px,
                                                    ray_co,
                                                    ray_no,
                                                    nullptr,
                                                    &ob_dummy,
                                                    obmat,
                                                    nullptr) != 0)
     {
       if (use_depth) {
-        copy_v3_v3(cursor_co, ray_co);
+        copy_v3_v3(r_cursor_co, ray_co);
       }
 
       /* Math normal (Z). */
       {
         float tquat[4];
         float z_src[3] = {0, 0, 1};
-        mul_qt_v3(cursor_quat, z_src);
+        mul_qt_v3(r_cursor_quat, z_src);
         rotation_between_vecs_to_quat(tquat, z_src, ray_no);
-        mul_qt_qtqt(cursor_quat, tquat, cursor_quat);
+        mul_qt_qtqt(r_cursor_quat, tquat, r_cursor_quat);
       }
 
       /* Match object matrix (X). */
       {
         const float ortho_axis_dot[3] = {
             dot_v3v3(ray_no, obmat[0]),
             dot_v3v3(ray_no, obmat[1]),
             dot_v3v3(ray_no, obmat[2]),
         };
         const int ortho_axis = axis_dominant_v3_ortho_single(ortho_axis_dot);
 
         float tquat_best[4];
         float angle_best = -1.0f;
 
         float tan_dst[3];
         project_plane_v3_v3v3(tan_dst, obmat[ortho_axis], ray_no);
         normalize_v3(tan_dst);
 
         /* As the tangent is arbitrary from the users point of view,
          * make the cursor 'roll' on the shortest angle.
          * otherwise this can cause noticeable 'flipping', see #72419. */
         for (int axis = 0; axis < 2; axis++) {
           float tan_src[3] = {0, 0, 0};
           tan_src[axis] = 1.0f;
-          mul_qt_v3(cursor_quat, tan_src);
+          mul_qt_v3(r_cursor_quat, tan_src);
 
           for (int axis_sign = 0; axis_sign < 2; axis_sign++) {
             float tquat_test[4];
             rotation_between_vecs_to_quat(tquat_test, tan_src, tan_dst);
             const float angle_test = angle_normalized_qt(tquat_test);
             if (angle_test < angle_best || angle_best == -1.0f) {
               angle_best = angle_test;
               copy_qt_qt(tquat_best, tquat_test);
             }
             negate_v3(tan_src);
           }
         }
-        mul_qt_qtqt(cursor_quat, tquat_best, cursor_quat);
+        mul_qt_qtqt(r_cursor_quat, tquat_best, r_cursor_quat);
       }
     }
     ED_transform_snap_object_context_destroy(snap_context);
   }
 }
 
 void ED_view3d_cursor3d_update(bContext *C,
                                const int mval[2],
                                const bool use_depth,
                                enum eV3DCursorOrient orientation)
 {
   Scene *scene = CTX_data_scene(C);
   View3D *v3d = CTX_wm_view3d(C);
   ARegion *region = CTX_wm_region(C);
   RegionView3D *rv3d = static_cast<RegionView3D *>(region->regiondata);
 
   View3DCursor *cursor_curr = &scene->cursor;
   View3DCursor cursor_prev = *cursor_curr;
 
   {
     float quat[4], quat_prev[4];
     BKE_scene_cursor_rot_to_quat(cursor_curr, quat);
     copy_qt_qt(quat_prev, quat);
     ED_view3d_cursor3d_position_rotation(
         C, mval, use_depth, orientation, cursor_curr->location, quat);
 
     if (!equals_v4v4(quat_prev, quat)) {
       if ((cursor_curr->rotation_mode == ROT_MODE_AXISANGLE) && RV3D_VIEW_IS_AXIS(rv3d->view)) {
         float tmat[3][3], cmat[3][3];
         quat_to_mat3(tmat, quat);


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

void ED_view3d_cursor3d_position(bContext *C,
                                 const int mval[2],
                                 const bool use_depth,
                                 float r_cursor_co[3])
{
  ARegion *region = CTX_wm_region(C);
  View3D *v3d = CTX_wm_view3d(C);
  RegionView3D *rv3d = static_cast<RegionView3D *>(region->regiondata);
  bool flip;
  bool depth_used = false;

  /* normally the caller should ensure this,
   * but this is called from areas that aren't already dealing with the viewport */
  if (rv3d == nullptr) {
    return;
  }

  ED_view3d_calc_zfac_ex(rv3d, r_cursor_co, &flip);

  /* Reset the depth based on the view offset (we _know_ the offset is in front of us). */
  if (flip) {
    negate_v3_v3(r_cursor_co, rv3d->ofs);
    /* re initialize, no need to check flip again */
    ED_view3d_calc_zfac(rv3d, r_cursor_co);
  }

  if (use_depth) { /* maybe this should be accessed some other way */
    Depsgraph *depsgraph = CTX_data_ensure_evaluated_depsgraph(C);

    view3d_operator_needs_opengl(C);

    /* Ensure the depth buffer is updated for #ED_view3d_autodist. */
    ED_view3d_depth_override(depsgraph, region, v3d, nullptr, V3D_DEPTH_NO_GPENCIL, nullptr);

    if (ED_view3d_autodist(region, v3d, mval, r_cursor_co, nullptr)) {
      depth_used = true;
    }
  }

  if (depth_used == false) {
    float depth_pt[3];
    copy_v3_v3(depth_pt, r_cursor_co);
    ED_view3d_win_to_3d_int(v3d, region, depth_pt, mval, r_cursor_co);
  }
}

void ED_view3d_cursor3d_position_rotation(bContext *C,
                                          const int mval[2],
                                          const bool use_depth,
                                          enum eV3DCursorOrient orientation,
                                          float r_cursor_co[3],
                                          float r_cursor_quat[4])
{
  Scene *scene = CTX_data_scene(C);
  View3D *v3d = CTX_wm_view3d(C);
  ARegion *region = CTX_wm_region(C);
  RegionView3D *rv3d = static_cast<RegionView3D *>(region->regiondata);

  /* XXX, caller should check. */
  if (rv3d == nullptr) {
    return;
  }

  ED_view3d_cursor3d_position(C, mval, use_depth, r_cursor_co);

  if (orientation == V3D_CURSOR_ORIENT_NONE) {
    /* pass */
  }
  else if (orientation == V3D_CURSOR_ORIENT_VIEW) {
    copy_qt_qt(r_cursor_quat, rv3d->viewquat);
    r_cursor_quat[0] *= -1.0f;
  }
  else if (orientation == V3D_CURSOR_ORIENT_XFORM) {
    float mat[3][3];
    ED_transform_calc_orientation_from_type(C, mat);
    mat3_to_quat(r_cursor_quat, mat);
  }
  else if (orientation == V3D_CURSOR_ORIENT_GEOM) {
    copy_qt_qt(r_cursor_quat, rv3d->viewquat);
    r_cursor_quat[0] *= -1.0f;

    const float mval_fl[2] = {float(mval[0]), float(mval[1])};
    float ray_no[3];
    float ray_co[3];

    SnapObjectContext *snap_context = ED_transform_snap_object_context_create(scene, 0);

    float obmat[4][4];
    const Object *ob_dummy = nullptr;
    float dist_px = 0;
    SnapObjectParams params{};
    params.snap_target_select = SCE_SNAP_TARGET_ALL;
    params.edit_mode_type = SNAP_GEOM_FINAL;
    params.use_occlusion_test = true;
    if (ED_transform_snap_object_project_view3d_ex(snap_context,
                                                   CTX_data_ensure_evaluated_depsgraph(C),
                                                   region,
                                                   v3d,
                                                   SCE_SNAP_TO_FACE,
                                                   &params,
                                                   nullptr,
                                                   mval_fl,
                                                   nullptr,
                                                   &dist_px,
                                                   ray_co,
                                                   ray_no,
                                                   nullptr,
                                                   &ob_dummy,
                                                   obmat,
                                                   nullptr) != 0)
    {
      if (use_depth) {
        copy_v3_v3(r_cursor_co, ray_co);
      }

      /* Math normal (Z). */
      {
        float tquat[4];
        float z_src[3] = {0, 0, 1};
        mul_qt_v3(r_cursor_quat, z_src);
        rotation_between_vecs_to_quat(tquat, z_src, ray_no);
        mul_qt_qtqt(r_cursor_quat, tquat, r_cursor_quat);
      }

      /* Match object matrix (X). */
      {
        const float ortho_axis_dot[3] = {
            dot_v3v3(ray_no, obmat[0]),
            dot_v3v3(ray_no, obmat[1]),
            dot_v3v3(ray_no, obmat[2]),
        };
        const int ortho_axis = axis_dominant_v3_ortho_single(ortho_axis_dot);

        float tquat_best[4];
        float angle_best = -1.0f;

        float tan_dst[3];
        project_plane_v3_v3v3(tan_dst, obmat[ortho_axis], ray_no);
        normalize_v3(tan_dst);

        /* As the tangent is arbitrary from the users point of view,
         * make the cursor 'roll' on the shortest angle.
         * otherwise this can cause noticeable 'flipping', see #72419. */
        for (int axis = 0; axis < 2; axis++) {
          float tan_src[3] = {0, 0, 0};
          tan_src[axis] = 1.0f;
          mul_qt_v3(r_cursor_quat, tan_src);

          for (int axis_sign = 0; axis_sign < 2; axis_sign++) {
            float tquat_test[4];
            rotation_between_vecs_to_quat(tquat_test, tan_src, tan_dst);
            const float angle_test = angle_normalized_qt(tquat_test);
            if (angle_test < angle_best || angle_best == -1.0f) {
              angle_best = angle_test;
              copy_qt_qt(tquat_best, tquat_test);
            }
            negate_v3(tan_src);
          }
        }
        mul_qt_qtqt(r_cursor_quat, tquat_best, r_cursor_quat);
      }
    }
    ED_transform_snap_object_context_destroy(snap_context);
  }
}

  else if (orientation == V3D_CURSOR_ORIENT_VIEW) {
    copy_qt_qt(r_cursor_quat, rv3d->viewquat);
    r_cursor_quat[0] *= -1.0f;
  }

  else if (orientation == V3D_CURSOR_ORIENT_XFORM) {
    float mat[3][3];
    ED_transform_calc_orientation_from_type(C, mat);
    mat3_to_quat(r_cursor_quat, mat);
  }

  else if (orientation == V3D_CURSOR_ORIENT_GEOM) {
    copy_qt_qt(r_cursor_quat, rv3d->viewquat);
    r_cursor_quat[0] *= -1.0f;

    const float mval_fl[2] = {float(mval[0]), float(mval[1])};
    float ray_no[3];
    float ray_co[3];

    SnapObjectContext *snap_context = ED_transform_snap_object_context_create(scene, 0);

    float obmat[4][4];
    const Object *ob_dummy = nullptr;
    float dist_px = 0;
    SnapObjectParams params{};
    params.snap_target_select = SCE_SNAP_TARGET_ALL;
    params.edit_mode_type = SNAP_GEOM_FINAL;
    params.use_occlusion_test = true;
    if (ED_transform_snap_object_project_view3d_ex(snap_context,
                                                   CTX_data_ensure_evaluated_depsgraph(C),
                                                   region,
                                                   v3d,
                                                   SCE_SNAP_TO_FACE,
                                                   &params,
                                                   nullptr,
                                                   mval_fl,
                                                   nullptr,
                                                   &dist_px,
                                                   ray_co,
                                                   ray_no,
                                                   nullptr,
                                                   &ob_dummy,
                                                   obmat,
                                                   nullptr) != 0)
    {
      if (use_depth) {
        copy_v3_v3(r_cursor_co, ray_co);
      }

      /* Math normal (Z). */
      {
        float tquat[4];
        float z_src[3] = {0, 0, 1};
        mul_qt_v3(r_cursor_quat, z_src);
        rotation_between_vecs_to_quat(tquat, z_src, ray_no);
        mul_qt_qtqt(r_cursor_quat, tquat, r_cursor_quat);
      }

      /* Match object matrix (X). */
      {
        const float ortho_axis_dot[3] = {
            dot_v3v3(ray_no, obmat[0]),
            dot_v3v3(ray_no, obmat[1]),
            dot_v3v3(ray_no, obmat[2]),
        };
        const int ortho_axis = axis_dominant_v3_ortho_single(ortho_axis_dot);

        float tquat_best[4];
        float angle_best = -1.0f;

        float tan_dst[3];
        project_plane_v3_v3v3(tan_dst, obmat[ortho_axis], ray_no);
        normalize_v3(tan_dst);

        /* As the tangent is arbitrary from the users point of view,
         * make the cursor 'roll' on the shortest angle.
         * otherwise this can cause noticeable 'flipping', see #72419. */
        for (int axis = 0; axis < 2; axis++) {
          float tan_src[3] = {0, 0, 0};
          tan_src[axis] = 1.0f;
          mul_qt_v3(r_cursor_quat, tan_src);

          for (int axis_sign = 0; axis_sign < 2; axis_sign++) {
            float tquat_test[4];
            rotation_between_vecs_to_quat(tquat_test, tan_src, tan_dst);
            const float angle_test = angle_normalized_qt(tquat_test);
            if (angle_test < angle_best || angle_best == -1.0f) {
              angle_best = angle_test;
              copy_qt_qt(tquat_best, tquat_test);
            }
            negate_v3(tan_src);
          }
        }
        mul_qt_qtqt(r_cursor_quat, tquat_best, r_cursor_quat);
      }
    }
    ED_transform_snap_object_context_destroy(snap_context);
  }

```


## base: 77c3e67:session.cpp

commit 77c3e67d3d7d8055619491bf09f0e7626afe33f9 (2023-01-04): Cycles: Improved render start/stop responsiveness on Metal
file: intern/cycles/session/session.cpp

### The change
```
diff --git a/intern/cycles/session/session.cpp b/intern/cycles/session/session.cpp
index e5ece8dc0cb..9fa7f5da296 100644
--- a/intern/cycles/session/session.cpp
+++ b/intern/cycles/session/session.cpp
@@ -86,60 +86,63 @@ Session::~Session()
    * access device for device memory free.
    * TODO(sergey): Convert device to be unique_ptr, and rely on C++ to destruct objects in the
    * pre-defined order. */
   path_trace_.reset();
 
   /* Destroy scene and device. */
   delete scene;
   delete device;
 
   /* Stop task scheduler. */
   TaskScheduler::exit();
 }
 
 void Session::start()
 {
   {
     /* Signal session thread to start rendering. */
     thread_scoped_lock session_thread_lock(session_thread_mutex_);
     if (session_thread_state_ == SESSION_THREAD_RENDER) {
       /* Already rendering, nothing to do. */
       return;
     }
     session_thread_state_ = SESSION_THREAD_RENDER;
   }
 
   session_thread_cond_.notify_all();
 }
 
 void Session::cancel(bool quick)
 {
+  /* Cancel any long running device operations (e.g. shader compilations). */
+  device->cancel();
+
   /* Check if session thread is rendering. */
   const bool rendering = is_session_thread_rendering();
 
   if (rendering) {
     /* Cancel path trace operations. */
     if (quick && path_trace_) {
       path_trace_->cancel();
     }
 
     /* Cancel other operations. */
     progress.set_cancel("Exiting");
 
     /* Signal unpause in case the render was paused. */
     {
       thread_scoped_lock pause_lock(pause_mutex_);
       pause_ = false;
     }
     pause_cond_.notify_all();
 
     /* Wait for render thread to be cancelled or finished. */
     wait();
   }
 }
 
 bool Session::ready_to_reset()
 {
   return path_trace_->ready_to_reset();
 }
 
 void Session::run_main_render_loop()
@@ -374,60 +377,70 @@ RenderWork Session::run_update_for_next_iteration()
       path_trace_->reset(buffer_params_, tile_params, did_reset);
     }
 
     const int resolution = render_work.resolution_divider;
     const int width = max(1, buffer_params_.full_width / resolution);
     const int height = max(1, buffer_params_.full_height / resolution);
 
     {
       /* Load render kernels, before device update where we upload data to the GPU.
        * Do it outside of the scene mutex since the heavy part of the loading (i.e. kernel
        * compilation) does not depend on the scene and some other functionality (like display
        * driver) might be waiting on the scene mutex to synchronize display pass.
        *
        * The scene will lock itself for the short period if it needs to update kernel features. */
       scene_lock.unlock();
       scene->load_kernels(progress);
       scene_lock.lock();
     }
 
     if (update_scene(width, height)) {
       profiler.reset(scene->shaders.size(), scene->objects.size());
     }
 
     /* Unlock scene mutex before loading denoiser kernels, since that may attempt to activate
      * graphics interop, which can deadlock when the scene mutex is still being held. */
     scene_lock.unlock();
 
     path_trace_->load_kernels();
     path_trace_->alloc_work_memory();
 
+    /* Wait for device to be ready (e.g. finish any background compilations). */
+    string device_status;
+    while (!device->is_ready(device_status)) {
+      progress.set_status(device_status);
+      if (progress.get_cancel()) {
+        break;
+      }
+      std::this_thread::sleep_for(std::chrono::milliseconds(200));
+    }
+
     progress.add_skip_time(update_timer, params.background);
   }
 
   return render_work;
 }
 
 bool Session::run_wait_for_work(const RenderWork &render_work)
 {
   /* In an offline rendering there is no pause, and no tiles will mean the job is fully done. */
   if (params.background) {
     return false;
   }
 
   thread_scoped_lock pause_lock(pause_mutex_);
 
   if (!pause_ && render_work) {
     /* Rendering is not paused and there is work to be done. No need to wait for anything. */
     return false;
   }
 
   const bool no_work = !render_work;
   update_status_time(pause_, no_work);
 
   /* Only leave the loop when rendering is not paused. But even if the current render is
    * un-paused but there is nothing to render keep waiting until new work is added. */
   while (!progress.get_cancel()) {
     scoped_timer pause_timer;
 
     if (!pause_ && (render_work || new_work_added_ || delayed_reset_.do_reset)) {
       break;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    thread_scoped_lock session_thread_lock(session_thread_mutex_);
    if (session_thread_state_ == SESSION_THREAD_RENDER) {
      /* Already rendering, nothing to do. */
      return;
    }

    thread_scoped_lock buffers_lock(buffers_mutex_);
    do_delayed_reset();

    /* After reset make sure the tile manager is at the first big tile. */
    have_tiles = tile_manager_.next();
    switched_to_new_tile = true;
  }

  /* Update number of samples in the integrator.
   * Ideally this would need to happen once in `Session::set_samples()`, but the issue there is
   * the initial configuration when Session is created where the `set_samples()` is not used.
   *
   * NOTE: Unless reset was requested only allow increasing number of samples. */
  if (did_reset || scene->integrator->get_aa_samples() < params.samples) {
    scene->integrator->set_aa_samples(params.samples);
  }

  /* Update denoiser settings. */
  {
    const DenoiseParams denoise_params = scene->integrator->get_denoise_params();
    path_trace_->set_denoiser_params(denoise_params);
  }

  /* Update adaptive sampling. */
  {
    const AdaptiveSampling adaptive_sampling = scene->integrator->get_adaptive_sampling();
    path_trace_->set_adaptive_sampling(adaptive_sampling);
  }

  /* Update path guiding. */
  {
    const GuidingParams guiding_params = scene->integrator->get_guiding_params(device);
    const bool guiding_reset = (guiding_params.use) ? scene->need_reset(false) : false;
    path_trace_->set_guiding_params(guiding_params, guiding_reset);
  }

  render_scheduler_.set_num_samples(params.samples);
  render_scheduler_.set_start_sample(params.sample_offset);
  render_scheduler_.set_time_limit(params.time_limit);

  while (have_tiles) {
    render_work = render_scheduler_.get_render_work();
    if (render_work) {
      break;
    }

```


## base: 3af7ed0:idprop_py_api.cc

commit 3af7ed0e8e7317344ff711e68c3b7f44eadf1ee3 (2023-08-11): Cleanup: reduce number of calls to PyUnicode_FromString
file: source/blender/python/generic/idprop_py_api.cc

### The change
```
diff --git a/source/blender/python/generic/idprop_py_api.cc b/source/blender/python/generic/idprop_py_api.cc
index 151c39f06b8..23a8c120bf4 100644
--- a/source/blender/python/generic/idprop_py_api.cc
+++ b/source/blender/python/generic/idprop_py_api.cc
@@ -1712,75 +1712,84 @@ PyTypeObject BPy_IDGroup_Type = {
 static PyTypeObject *idp_array_py_type(BPy_IDArray *self, size_t *elem_size)
 {
   switch (self->prop->subtype) {
     case IDP_FLOAT:
       *elem_size = sizeof(float);
       return &PyFloat_Type;
     case IDP_DOUBLE:
       *elem_size = sizeof(double);
       return &PyFloat_Type;
     case IDP_BOOLEAN:
       *elem_size = sizeof(int8_t);
       return &PyBool_Type;
     case IDP_INT:
       *elem_size = sizeof(int);
       return &PyLong_Type;
     default:
       *elem_size = 0;
       return nullptr;
   }
 }
 
 static PyObject *BPy_IDArray_repr(BPy_IDArray *self)
 {
   return PyUnicode_FromFormat("<bpy id property array [%d]>", self->prop->len);
 }
 
 PyDoc_STRVAR(BPy_IDArray_get_typecode_doc,
              "The type of the data in the array {'f': float, 'd': double, 'i': int, 'b': bool}.");
 static PyObject *BPy_IDArray_get_typecode(BPy_IDArray *self, void * /*closure*/)
 {
+  const char *typecode;
   switch (self->prop->subtype) {
     case IDP_FLOAT:
-      return PyUnicode_FromString("f");
+      typecode = "f";
+      break;
     case IDP_DOUBLE:
-      return PyUnicode_FromString("d");
+      typecode = "d";
+      break;
     case IDP_INT:
-      return PyUnicode_FromString("i");
+      typecode = "i";
+      break;
     case IDP_BOOLEAN:
-      return PyUnicode_FromString("b");
-  }
-
-  PyErr_Format(
-      PyExc_RuntimeError, "%s: invalid/corrupt array type '%d'!", __func__, self->prop->subtype);
+      typecode = "b";
+      break;
+    default: {
+      PyErr_Format(PyExc_RuntimeError,
+                   "%s: invalid/corrupt array type '%d'!",
+                   __func__,
+                   self->prop->subtype);
 
-  return nullptr;
+      return nullptr;
+    }
+  }
+  return PyUnicode_FromString(typecode);
 }
 
 static PyGetSetDef BPy_IDArray_getseters[] = {
     /* matches pythons array.typecode */
     {"typecode",
      (getter)BPy_IDArray_get_typecode,
      (setter) nullptr,
      BPy_IDArray_get_typecode_doc,
      nullptr},
     {nullptr, nullptr, nullptr, nullptr, nullptr},
 };
 
 PyDoc_STRVAR(BPy_IDArray_to_list_doc,
              ".. method:: to_list()\n"
              "\n"
              "   Return the array as a list.\n");
 static PyObject *BPy_IDArray_to_list(BPy_IDArray *self)
 {
   return BPy_IDGroup_MapDataToPy(self->prop);
 }
 
 #if (defined(__GNUC__) && !defined(__clang__))
 #  pragma GCC diagnostic push
 #  pragma GCC diagnostic ignored "-Wcast-function-type"
 #endif
 
 static PyMethodDef BPy_IDArray_methods[] = {
     {"to_list", (PyCFunction)BPy_IDArray_to_list, METH_NOARGS, BPy_IDArray_to_list_doc},
     {nullptr, nullptr, 0, nullptr},
 };


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

  return PyUnicode_FromFormat("<bpy id property array [%d]>", self->prop->len);
}

PyDoc_STRVAR(BPy_IDArray_get_typecode_doc,
             "The type of the data in the array {'f': float, 'd': double, 'i': int, 'b': bool}.");
static PyObject *BPy_IDArray_get_typecode(BPy_IDArray *self, void * /*closure*/)
{
  const char *typecode;
  switch (self->prop->subtype) {
    case IDP_FLOAT:
      typecode = "f";
      break;
    case IDP_DOUBLE:
      typecode = "d";
      break;
    case IDP_INT:
      typecode = "i";
      break;
    case IDP_BOOLEAN:
      typecode = "b";
      break;
    default: {
      PyErr_Format(PyExc_RuntimeError,
                   "%s: invalid/corrupt array type '%d'!",
                   __func__,
                   self->prop->subtype);

      return nullptr;
    }
  }

  return PyUnicode_FromString(typecode);
}

static PyGetSetDef BPy_IDArray_getseters[] = {
    /* matches pythons array.typecode */
    {"typecode",
     (getter)BPy_IDArray_get_typecode,
     (setter) nullptr,
     BPy_IDArray_get_typecode_doc,
     nullptr},

```


## base: 17563e9:anim_sys.cc

commit 17563e9a91662ecc9741bd81211dce1f0b7381d2 (2023-07-18): Cleanup: use C++ function style casts, NULL -> nullptr
file: source/blender/blenkernel/intern/anim_sys.cc

### The change
```
diff --git a/source/blender/blenkernel/intern/anim_sys.cc b/source/blender/blenkernel/intern/anim_sys.cc
index c164155da8c..55716a8f788 100644
--- a/source/blender/blenkernel/intern/anim_sys.cc
+++ b/source/blender/blenkernel/intern/anim_sys.cc
@@ -397,160 +397,160 @@ bool BKE_animsys_rna_path_resolve(
                 "Animato: Invalid array index. ID = '%s',  '%s[%d]', array length is %d",
                 (ptr->owner_id) ? (ptr->owner_id->name + 2) : "<No ID>",
                 path,
                 array_index,
                 array_len - 1);
     }
     return false;
   }
 
   r_result->prop_index = array_len ? array_index : -1;
   return true;
 }
 
 /* less than 1.0 evaluates to false, use epsilon to avoid float error */
 #define ANIMSYS_FLOAT_AS_BOOL(value) ((value) > (1.0f - FLT_EPSILON))
 
 bool BKE_animsys_read_from_rna_path(PathResolvedRNA *anim_rna, float *r_value)
 {
   PropertyRNA *prop = anim_rna->prop;
   PointerRNA *ptr = &anim_rna->ptr;
   int array_index = anim_rna->prop_index;
   float orig_value;
 
   /* caller must ensure this is animatable */
   BLI_assert(RNA_property_animateable(ptr, prop) || ptr->owner_id == nullptr);
 
   switch (RNA_property_type(prop)) {
     case PROP_BOOLEAN: {
       if (array_index != -1) {
         const int orig_value_coerce = RNA_property_boolean_get_index(ptr, prop, array_index);
-        orig_value = (float)orig_value_coerce;
+        orig_value = float(orig_value_coerce);
       }
       else {
         const int orig_value_coerce = RNA_property_boolean_get(ptr, prop);
-        orig_value = (float)orig_value_coerce;
+        orig_value = float(orig_value_coerce);
       }
       break;
     }
     case PROP_INT: {
       if (array_index != -1) {
         const int orig_value_coerce = RNA_property_int_get_index(ptr, prop, array_index);
-        orig_value = (float)orig_value_coerce;
+        orig_value = float(orig_value_coerce);
       }
       else {
         const int orig_value_coerce = RNA_property_int_get(ptr, prop);
-        orig_value = (float)orig_value_coerce;
+        orig_value = float(orig_value_coerce);
       }
       break;
     }
     case PROP_FLOAT: {
       if (array_index != -1) {
         const float orig_value_coerce = RNA_property_float_get_index(ptr, prop, array_index);
-        orig_value = (float)orig_value_coerce;
+        orig_value = float(orig_value_coerce);
       }
       else {
         const float orig_value_coerce = RNA_property_float_get(ptr, prop);
-        orig_value = (float)orig_value_coerce;
+        orig_value = float(orig_value_coerce);
       }
       break;
     }
     case PROP_ENUM: {
       const int orig_value_coerce = RNA_property_enum_get(ptr, prop);
-      orig_value = (float)orig_value_coerce;
+      orig_value = float(orig_value_coerce);
       break;
     }
     default: /* nothing can be done here... so it is unsuccessful? */
       return false;
   }
 
   if (r_value != nullptr) {
     *r_value = orig_value;
   }
 
   /* successful */
   return true;
 }
 
 bool BKE_animsys_write_to_rna_path(PathResolvedRNA *anim_rna, const float value)
 {
   PropertyRNA *prop = anim_rna->prop;
   PointerRNA *ptr = &anim_rna->ptr;
   int array_index = anim_rna->prop_index;
 
   /* caller must ensure this is animatable */
   BLI_assert(RNA_property_animateable(ptr, prop) || ptr->owner_id == nullptr);
 
   /* Check whether value is new. Otherwise we skip all the updates. */
   float old_value;
   if (!BKE_animsys_read_from_rna_path(anim_rna, &old_value)) {
     return false;
   }
   if (old_value == value) {
     return true;
   }
 
   switch (RNA_property_type(prop)) {
     case PROP_BOOLEAN: {
       const int value_coerce = ANIMSYS_FLOAT_AS_BOOL(value);
       if (array_index != -1) {
         RNA_property_boolean_set_index(ptr, prop, array_index, value_coerce);
       }
       else {
         RNA_property_boolean_set(ptr, prop, value_coerce);
       }
       break;
     }
     case PROP_INT: {
-      int value_coerce = (int)value;
+      int value_coerce = int(value);
       RNA_property_int_clamp(ptr, prop, &value_coerce);
       if (array_index != -1) {
         RNA_property_int_set_index(ptr, prop, array_index, value_coerce);
       }
       else {
         RNA_property_int_set(ptr, prop, value_coerce);
       }
       break;
     }
     case PROP_FLOAT: {
       float value_coerce = value;
       RNA_property_float_clamp(ptr, prop, &value_coerce);
       if (array_index != -1) {
         RNA_property_float_set_index(ptr, prop, array_index, value_coerce);
       }
       else {
         RNA_property_float_set(ptr, prop, value_coerce);
       }
       break;
     }
     case PROP_ENUM: {
-      const int value_coerce = (int)value;
+      const int value_coerce = int(value);
       RNA_property_enum_set(ptr, prop, value_coerce);
       break;
     }
     default: /* nothing can be done here... so it is unsuccessful? */
       return false;
   }
 
   /* successful */
   return true;
 }
 
 static bool animsys_construct_orig_pointer_rna(const PointerRNA *ptr, PointerRNA *ptr_orig)
 {
   *ptr_orig = *ptr;
   /* NOTE: nlastrip_evaluate_controls() creates PointerRNA with ID of nullptr. Technically, this is
    * not a valid pointer, but there are exceptions in various places of this file which handles
    * such pointers.
    * We do special trickery here as well, to quickly go from evaluated to original NlaStrip. */
   if (ptr->owner_id == nullptr) {
     if (ptr->type != &RNA_NlaStrip) {
       return false;
     }
     NlaStrip *strip = ((NlaStrip *)ptr_orig->data);
     if (strip->orig_strip == nullptr) {
       return false;
     }
     ptr_orig->data = strip->orig_strip;
   }
   else {
     ptr_orig->owner_id = ptr_orig->owner_id->orig_id;
@@ -1373,94 +1373,94 @@ static void nlaevalchan_get_default_values(NlaEvalChannel *nec, float *r_values)
 {
   PointerRNA *ptr = &nec->key.ptr;
   PropertyRNA *prop = nec->key.prop;
   int length = nec->base_snapshot.length;
 
   /* Use unit quaternion for quaternion properties. */
   if (nec->mix_mode == NEC_MIX_QUATERNION) {
     unit_qt(r_values);
     return;
   }
   /* Use all zero for Axis-Angle properties. */
   if (nec->mix_mode == NEC_MIX_AXIS_ANGLE) {
     zero_v4(r_values);
     return;
   }
 
   /* NOTE: while this doesn't work for all RNA properties as default values aren't in fact
    * set properly for most of them, at least the common ones (which also happen to get used
    * in NLA strips a lot, e.g. scale) are set correctly.
    */
   if (RNA_property_array_check(prop)) {
     BLI_assert(length == RNA_property_array_length(ptr, prop));
     bool *tmp_bool;
     int *tmp_int;
 
     switch (RNA_property_type(prop)) {
       case PROP_BOOLEAN:
         tmp_bool = static_cast<bool *>(MEM_malloc_arrayN(length, sizeof(*tmp_bool), __func__));
         RNA_property_boolean_get_default_array(ptr, prop, tmp_bool);
         for (int i = 0; i < length; i++) {
-          r_values[i] = (float)tmp_bool[i];
+          r_values[i] = float(tmp_bool[i]);
         }
         MEM_freeN(tmp_bool);
         break;
       case PROP_INT:
         tmp_int = static_cast<int *>(MEM_malloc_arrayN(length, sizeof(*tmp_int), __func__));
         RNA_property_int_get_default_array(ptr, prop, tmp_int);
         for (int i = 0; i < length; i++) {
-          r_values[i] = (float)tmp_int[i];
+          r_values[i] = float(tmp_int[i]);
         }
         MEM_freeN(tmp_int);
         break;
       case PROP_FLOAT:
         RNA_property_float_get_default_array(ptr, prop, r_values);
         break;
       default:
         memset(r_values, 0, sizeof(float) * length);
     }
   }
   else {
     BLI_assert(length == 1);
 
     switch (RNA_property_type(prop)) {
       case PROP_BOOLEAN:
-        *r_values = (float)RNA_property_boolean_get_default(ptr, prop);
+        *r_values = float(RNA_property_boolean_get_default(ptr, prop));
         break;
       case PROP_INT:
-        *r_values = (float)RNA_property_int_get_default(ptr, prop);
+        *r_values = float(RNA_property_int_get_default(ptr, prop));
         break;
       case PROP_FLOAT:
         *r_values = RNA_property_float_get_default(ptr, prop);
         break;
       case PROP_ENUM:
-        *r_values = (float)RNA_property_enum_get_default(ptr, prop);
+        *r_values = float(RNA_property_enum_get_default(ptr, prop));
         break;
       default:
         *r_values = 0.0f;
     }
   }
 
   /* Ensure multiplicative properties aren't reset to 0. */
   if (nec->mix_mode == NEC_MIX_MULTIPLY) {
     for (int i = 0; i < length; i++) {
       if (r_values[i] == 0.0f) {
         r_values[i] = 1.0f;
       }
     }
   }
 }
 
 static char nlaevalchan_detect_mix_mode(NlaEvalChannelKey *key, int length)
 {
   PropertySubType subtype = RNA_property_subtype(key->prop);
 
   if (subtype == PROP_QUATERNION && length == 4) {
     return NEC_MIX_QUATERNION;
   }
   if (subtype == PROP_AXISANGLE && length == 4) {
     return NEC_MIX_AXIS_ANGLE;
   }
   if (RNA_property_flag(key->prop) & PROP_PROPORTIONAL) {
     return NEC_MIX_MULTIPLY;
   }
   return NEC_MIX_ADD;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

bool BKE_animsys_read_from_rna_path(PathResolvedRNA *anim_rna, float *r_value)
{
  PropertyRNA *prop = anim_rna->prop;
  PointerRNA *ptr = &anim_rna->ptr;
  int array_index = anim_rna->prop_index;
  float orig_value;

  /* caller must ensure this is animatable */
  BLI_assert(RNA_property_animateable(ptr, prop) || ptr->owner_id == nullptr);

  switch (RNA_property_type(prop)) {
    case PROP_BOOLEAN: {
      if (array_index != -1) {
        const int orig_value_coerce = RNA_property_boolean_get_index(ptr, prop, array_index);
        orig_value = float(orig_value_coerce);
      }
      else {
        const int orig_value_coerce = RNA_property_boolean_get(ptr, prop);
        orig_value = float(orig_value_coerce);
      }
      break;
    }
    case PROP_INT: {
      if (array_index != -1) {
        const int orig_value_coerce = RNA_property_int_get_index(ptr, prop, array_index);
        orig_value = float(orig_value_coerce);
      }
      else {
        const int orig_value_coerce = RNA_property_int_get(ptr, prop);
        orig_value = float(orig_value_coerce);
      }
      break;
    }
    case PROP_FLOAT: {
      if (array_index != -1) {
        const float orig_value_coerce = RNA_property_float_get_index(ptr, prop, array_index);
        orig_value = float(orig_value_coerce);
      }
      else {
        const float orig_value_coerce = RNA_property_float_get(ptr, prop);
        orig_value = float(orig_value_coerce);
      }
      break;
    }
    case PROP_ENUM: {
      const int orig_value_coerce = RNA_property_enum_get(ptr, prop);
      orig_value = float(orig_value_coerce);
      break;
    }
    default: /* nothing can be done here... so it is unsuccessful? */
      return false;
  }

  if (r_value != nullptr) {
    *r_value = orig_value;
  }

  /* successful */
  return true;
}

bool BKE_animsys_write_to_rna_path(PathResolvedRNA *anim_rna, const float value)
{
  PropertyRNA *prop = anim_rna->prop;
  PointerRNA *ptr = &anim_rna->ptr;
  int array_index = anim_rna->prop_index;

  /* caller must ensure this is animatable */
  BLI_assert(RNA_property_animateable(ptr, prop) || ptr->owner_id == nullptr);

  /* Check whether value is new. Otherwise we skip all the updates. */
  float old_value;
  if (!BKE_animsys_read_from_rna_path(anim_rna, &old_value)) {
    return false;
  }
  if (old_value == value) {
    return true;
  }

  switch (RNA_property_type(prop)) {
    case PROP_BOOLEAN: {
      const int value_coerce = ANIMSYS_FLOAT_AS_BOOL(value);
      if (array_index != -1) {
        RNA_property_boolean_set_index(ptr, prop, array_index, value_coerce);
      }
      else {
        RNA_property_boolean_set(ptr, prop, value_coerce);
      }
      break;
    }
    case PROP_INT: {
      int value_coerce = int(value);
      RNA_property_int_clamp(ptr, prop, &value_coerce);
      if (array_index != -1) {
        RNA_property_int_set_index(ptr, prop, array_index, value_coerce);
      }
      else {
        RNA_property_int_set(ptr, prop, value_coerce);
      }
      break;
    }
    case PROP_FLOAT: {
      float value_coerce = value;
      RNA_property_float_clamp(ptr, prop, &value_coerce);
      if (array_index != -1) {
        RNA_property_float_set_index(ptr, prop, array_index, value_coerce);
      }
      else {
        RNA_property_float_set(ptr, prop, value_coerce);
      }
      break;
    }
    case PROP_ENUM: {
      const int value_coerce = int(value);
      RNA_property_enum_set(ptr, prop, value_coerce);
      break;
    }
    default: /* nothing can be done here... so it is unsuccessful? */
      return false;
  }

  /* successful */
  return true;
}

```


## base: 7a97105:evaluator_impl.cc

commit 7a97105b280e2b774be2d18fde188e10c5cab69f (2025-08-11): GPU: Remove wrapper type for `gpu::StorageBuf`
file: intern/opensubdiv/internal/evaluator/evaluator_impl.cc

### The change
```
diff --git a/intern/opensubdiv/internal/evaluator/evaluator_impl.cc b/intern/opensubdiv/internal/evaluator/evaluator_impl.cc
index 30709bfdb41..599ecbeccdc 100644
--- a/intern/opensubdiv/internal/evaluator/evaluator_impl.cc
+++ b/intern/opensubdiv/internal/evaluator/evaluator_impl.cc
@@ -325,96 +325,96 @@ void EvalOutputAPI::evaluatePatchesLimit(const OpenSubdiv_PatchCoord *patch_coor
   else {
     implementation_->evalPatches(patch_coords_array.data(), num_patch_coords, P);
   }
 }
 
 void EvalOutputAPI::getPatchMap(blender::gpu::VertBuf *patch_map_handles,
                                 blender::gpu::VertBuf *patch_map_quadtree,
                                 int *min_patch_face,
                                 int *max_patch_face,
                                 int *max_depth,
                                 int *patches_are_triangular)
 {
   *min_patch_face = patch_map_->getMinPatchFace();
   *max_patch_face = patch_map_->getMaxPatchFace();
   *max_depth = patch_map_->getMaxDepth();
   *patches_are_triangular = patch_map_->getPatchesAreTriangular();
 
   const std::vector<PatchTable::PatchHandle> &handles = patch_map_->getHandles();
   // TODO(jbakker): should these be SSBO's they are never bound as vertex buffers.
   GPU_vertbuf_data_alloc(*patch_map_handles, handles.size());
   MutableSpan<PatchTable::PatchHandle> buffer_handles =
       patch_map_handles->data<PatchTable::PatchHandle>();
   memcpy(buffer_handles.data(), handles.data(), sizeof(PatchTable::PatchHandle) * handles.size());
 
   const std::vector<PatchMap::QuadNode> &quadtree = patch_map_->nodes();
   GPU_vertbuf_data_alloc(*patch_map_quadtree, quadtree.size());
   MutableSpan<PatchMap::QuadNode> buffer_nodes = patch_map_quadtree->data<PatchMap::QuadNode>();
   memcpy(buffer_nodes.data(), quadtree.data(), sizeof(PatchMap::QuadNode) * quadtree.size());
 }
 
-GPUStorageBuf *EvalOutputAPI::create_patch_arrays_buf()
+gpu::StorageBuf *EvalOutputAPI::create_patch_arrays_buf()
 {
   return implementation_->create_patch_arrays_buf();
 }
 
-GPUStorageBuf *EvalOutputAPI::get_patch_index_buf()
+gpu::StorageBuf *EvalOutputAPI::get_patch_index_buf()
 {
   return implementation_->get_patch_index_buf();
 }
 
-GPUStorageBuf *EvalOutputAPI::get_patch_param_buf()
+gpu::StorageBuf *EvalOutputAPI::get_patch_param_buf()
 {
   return implementation_->get_patch_param_buf();
 }
 
 gpu::VertBuf *EvalOutputAPI::get_source_buf()
 {
   return implementation_->get_source_buf();
 }
 
 gpu::VertBuf *EvalOutputAPI::get_source_data_buf()
 {
   return implementation_->get_source_data_buf();
 }
 
-GPUStorageBuf *EvalOutputAPI::create_face_varying_patch_array_buf(const int face_varying_channel)
+gpu::StorageBuf *EvalOutputAPI::create_face_varying_patch_array_buf(const int face_varying_channel)
 {
   return implementation_->create_face_varying_patch_array_buf(face_varying_channel);
 }
 
-GPUStorageBuf *EvalOutputAPI::get_face_varying_patch_index_buf(const int face_varying_channel)
+gpu::StorageBuf *EvalOutputAPI::get_face_varying_patch_index_buf(const int face_varying_channel)
 {
   return implementation_->get_face_varying_patch_index_buf(face_varying_channel);
 }
 
-GPUStorageBuf *EvalOutputAPI::get_face_varying_patch_param_buf(const int face_varying_channel)
+gpu::StorageBuf *EvalOutputAPI::get_face_varying_patch_param_buf(const int face_varying_channel)
 {
   return implementation_->get_face_varying_patch_param_buf(face_varying_channel);
 }
 
 gpu::VertBuf *EvalOutputAPI::get_face_varying_source_buf(const int face_varying_channel)
 {
   return implementation_->get_face_varying_source_buf(face_varying_channel);
 }
 
 int EvalOutputAPI::get_face_varying_source_offset(const int face_varying_channel) const
 {
   return implementation_->get_face_varying_source_offset(face_varying_channel);
 }
 
 bool EvalOutputAPI::hasVertexData() const
 {
   return implementation_->hasVertexData();
 }
 
 }  // namespace blender::opensubdiv
 
 OpenSubdiv_Evaluator::OpenSubdiv_Evaluator()
     : eval_output(nullptr), patch_map(nullptr), patch_table(nullptr)
 {
 }
 
 OpenSubdiv_Evaluator::~OpenSubdiv_Evaluator()
 {
   delete eval_output;
   delete patch_map;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

  PatchCoord patch_coord(*handle, face_u, face_v);
  implementation_->evalPatchesFaceVarying(face_varying_channel, &patch_coord, 1, face_varying);
}

void EvalOutputAPI::evaluatePatchesLimit(const OpenSubdiv_PatchCoord *patch_coords,
                                         const int num_patch_coords,
                                         float *P,
                                         float *dPdu,
                                         float *dPdv)
{
  StackOrHeapPatchCoordArray patch_coords_array;
  convertPatchCoordsToArray(patch_coords, num_patch_coords, patch_map_, &patch_coords_array);
  if (dPdu != nullptr || dPdv != nullptr) {
    implementation_->evalPatchesWithDerivatives(
        patch_coords_array.data(), num_patch_coords, P, dPdu, dPdv);
  }

```


## base: 1dfbc1e:rna_scene.cc

commit 1dfbc1ef83c3938aca185941ed6ba96162b22b6e (2023-09-27): UI: fix and improve a few messages
file: source/blender/makesrna/intern/rna_scene.cc

### The change
```
diff --git a/source/blender/makesrna/intern/rna_scene.cc b/source/blender/makesrna/intern/rna_scene.cc
index 13874fcf698..3e8462190c7 100644
--- a/source/blender/makesrna/intern/rna_scene.cc
+++ b/source/blender/makesrna/intern/rna_scene.cc
@@ -3438,61 +3438,61 @@ static void rna_def_tool_settings(BlenderRNA *brna)
   RNA_def_property_int_sdna(prop, nullptr, "snap_face_nearest_steps");
   RNA_def_property_range(prop, 1, 100);
   RNA_def_property_ui_text(
       prop,
       "Face Nearest Steps",
       "Number of steps to break transformation into for face nearest snapping");
 
   prop = RNA_def_property(srna, "use_snap_to_same_target", PROP_BOOLEAN, PROP_NONE);
   RNA_def_property_boolean_sdna(prop, nullptr, "snap_flag", SCE_SNAP_KEEP_ON_SAME_OBJECT);
   RNA_def_property_ui_text(
       prop,
       "Snap to Same Target",
       "Snap only to target that source was initially near (Face Nearest Only)");
 
   /* node editor uses own set of snap modes */
   prop = RNA_def_property(srna, "snap_node_element", PROP_ENUM, PROP_NONE);
   RNA_def_property_enum_bitflag_sdna(prop, nullptr, "snap_node_mode");
   RNA_def_property_enum_items(prop, rna_enum_snap_node_element_items);
   RNA_def_property_ui_text(prop, "Snap Node Element", "Type of element to snap to");
   RNA_def_property_update(prop, NC_SCENE | ND_TOOLSETTINGS, nullptr); /* header redraw */
 
   prop = RNA_def_property(srna, "use_snap_anim", PROP_BOOLEAN, PROP_NONE);
   RNA_def_property_boolean_sdna(prop, nullptr, "snap_flag_anim", SCE_SNAP);
   RNA_def_property_ui_text(prop, "Snap", "Enable snapping when transforming keyframes");
   RNA_def_property_ui_icon(prop, ICON_SNAP_OFF, 1);
   RNA_def_property_update(prop, NC_SCENE | ND_TOOLSETTINGS, nullptr); /* header redraw */
 
   prop = RNA_def_property(srna, "use_snap_time_absolute", PROP_BOOLEAN, PROP_NONE);
   RNA_def_property_boolean_sdna(prop, nullptr, "snap_flag_anim", SCE_SNAP_ABS_TIME_STEP);
   RNA_def_property_ui_text(
-      prop, "Absolute Time Snap", "Absolute time alignment while translating");
+      prop, "Absolute Time Snap", "Absolute time alignment when transforming keyframes");
   RNA_def_property_update(prop, NC_SCENE | ND_TOOLSETTINGS, nullptr); /* header redraw */
 
   prop = RNA_def_property(srna, "snap_anim_element", PROP_ENUM, PROP_NONE);
   RNA_def_property_enum_bitflag_sdna(prop, nullptr, "snap_anim_mode");
   RNA_def_property_enum_items(prop, rna_enum_snap_animation_element_items);
   RNA_def_property_ui_text(prop, "Snap Anim Element", "Type of element to snap to");
   RNA_def_property_update(prop, NC_SCENE | ND_TOOLSETTINGS, nullptr); /* header redraw */
 
   /* image editor uses own set of snap modes */
   prop = RNA_def_property(srna, "snap_uv_element", PROP_ENUM, PROP_NONE);
   RNA_def_property_enum_bitflag_sdna(prop, nullptr, "snap_uv_mode");
   RNA_def_property_enum_items(prop, snap_uv_element_items);
   RNA_def_property_ui_text(prop, "Snap UV Element", "Type of element to snap to");
   RNA_def_property_update(prop, NC_SCENE | ND_TOOLSETTINGS, nullptr); /* header redraw */
 
   prop = RNA_def_property(srna, "use_snap_uv_grid_absolute", PROP_BOOLEAN, PROP_NONE);
   RNA_def_property_boolean_sdna(prop, nullptr, "snap_uv_flag", SCE_SNAP_ABS_GRID);
   RNA_def_property_ui_text(
       prop,
       "Absolute Grid Snap",
       "Absolute grid alignment while translating (based on the pivot center)");
   RNA_def_property_update(prop, NC_SCENE | ND_TOOLSETTINGS, nullptr); /* header redraw */
 
   /* TODO(@gfxcoder): Rename `snap_target` to `snap_source` to avoid previous ambiguity of "target"
    * (now, "source" is geometry to be moved and "target" is geometry to which moved geometry is
    * snapped). */
   prop = RNA_def_property(srna, "snap_target", PROP_ENUM, PROP_NONE);
   RNA_def_property_enum_sdna(prop, nullptr, "snap_target");
   RNA_def_property_enum_items(prop, rna_enum_snap_source_items);
   RNA_def_property_ui_text(prop, "Snap Target", "Which part to snap onto the target");
@@ -6694,62 +6694,62 @@ static void rna_def_scene_render_data(BlenderRNA *brna)
   RNA_def_property_enum_funcs(prop, nullptr, "rna_RenderSettings_file_format_set", nullptr);
   RNA_def_property_ui_text(prop, "File Format", "File format to save the rendered images as");
   RNA_def_property_update(prop, NC_SCENE | ND_RENDER_OPTIONS, nullptr);
 #  endif
 
   prop = RNA_def_property(srna, "file_extension", PROP_STRING, PROP_NONE);
   RNA_def_property_string_funcs(
       prop, "rna_SceneRender_file_ext_get", "rna_SceneRender_file_ext_length", nullptr);
   RNA_def_property_ui_text(prop, "Extension", "The file extension used for saving renders");
   RNA_def_property_clear_flag(prop, PROP_EDITABLE);
 
   prop = RNA_def_property(srna, "is_movie_format", PROP_BOOLEAN, PROP_NONE);
   RNA_def_property_boolean_funcs(prop, "rna_RenderSettings_is_movie_format_get", nullptr);
   RNA_def_property_clear_flag(prop, PROP_EDITABLE);
   RNA_def_property_ui_text(prop, "Movie Format", "When true the format is a movie");
 
   prop = RNA_def_property(srna, "use_lock_interface", PROP_BOOLEAN, PROP_NONE);
   RNA_def_property_boolean_sdna(prop, nullptr, "use_lock_interface", 1);
   RNA_def_property_clear_flag(prop, PROP_ANIMATABLE);
   RNA_def_property_ui_icon(prop, ICON_UNLOCKED, true);
   RNA_def_property_ui_text(
       prop,
       "Lock Interface",
       "Lock interface during rendering in favor of giving more memory to the renderer");
   RNA_def_property_update(prop, NC_SCENE | ND_RENDER_OPTIONS, nullptr);
 
   prop = RNA_def_property(srna, "filepath", PROP_STRING, PROP_FILEPATH);
   RNA_def_property_string_sdna(prop, nullptr, "pic");
   RNA_def_property_ui_text(prop,
                            "Output Path",
-                           "Directory/name to save animations, # characters defines the position "
-                           "and length of frame numbers");
+                           "Directory/name to save animations, # characters define the position "
+                           "and padding of frame numbers");
   RNA_def_property_flag(prop, PROP_PATH_OUTPUT);
   RNA_def_property_update(prop, NC_SCENE | ND_RENDER_OPTIONS, nullptr);
 
   /* Render result EXR cache. */
   prop = RNA_def_property(srna, "use_render_cache", PROP_BOOLEAN, PROP_NONE);
   RNA_def_property_boolean_sdna(prop, nullptr, "scemode", R_EXR_CACHE_FILE);
   RNA_def_property_clear_flag(prop, PROP_ANIMATABLE);
   RNA_def_property_ui_text(prop,
                            "Cache Result",
                            "Save render cache to EXR files (useful for heavy compositing, "
                            "Note: affects indirectly rendered scenes)");
   RNA_def_property_update(prop, NC_SCENE | ND_RENDER_OPTIONS, nullptr);
 
   /* Bake */
 
   prop = RNA_def_property(srna, "bake_type", PROP_ENUM, PROP_NONE);
   RNA_def_property_enum_bitflag_sdna(prop, nullptr, "bake_mode");
   RNA_def_property_enum_items(prop, bake_mode_items);
   RNA_def_property_ui_text(prop, "Bake Type", "Choose shading information to bake into the image");
   RNA_def_property_update(prop, NC_SCENE | ND_RENDER_OPTIONS, nullptr);
 
   prop = RNA_def_property(srna, "use_bake_selected_to_active", PROP_BOOLEAN, PROP_NONE);
   RNA_def_property_boolean_sdna(prop, nullptr, "bake_flag", R_BAKE_TO_ACTIVE);
   RNA_def_property_ui_text(prop,
                            "Selected to Active",
                            "Bake shading on the surface of selected objects to the active object");
   RNA_def_property_update(prop, NC_SCENE | ND_RENDER_OPTIONS, nullptr);
 
   prop = RNA_def_property(srna, "use_bake_clear", PROP_BOOLEAN, PROP_NONE);
   RNA_def_property_boolean_sdna(prop, nullptr, "bake_flag", R_BAKE_CLEAR);

```


## base: 5b73f79:node.cc

commit 5b73f798d0a413a65a0a169c3a16ed07772c1723 (2025-08-02): Refactor: Nodes: allow passing already unique name/identifier to node copy function
file: source/blender/blenkernel/intern/node.cc

### The change
```
diff --git a/source/blender/blenkernel/intern/node.cc b/source/blender/blenkernel/intern/node.cc
index 2edf5aaca90..4b021529b21 100644
--- a/source/blender/blenkernel/intern/node.cc
+++ b/source/blender/blenkernel/intern/node.cc
@@ -135,61 +135,61 @@ static void ntree_init_data(ID *id)
   bNodeTree *ntree = reinterpret_cast<bNodeTree *>(id);
   ntree->tree_interface.init_data();
   ntree->runtime = MEM_new<bNodeTreeRuntime>(__func__);
   ntree->default_group_node_width = GROUP_NODE_DEFAULT_WIDTH;
   ntree_set_typeinfo(ntree, nullptr);
 }
 
 static void ntree_copy_data(Main * /*bmain*/,
                             std::optional<Library *> /*owner_library*/,
                             ID *id_dst,
                             const ID *id_src,
                             const int flag)
 {
   bNodeTree *ntree_dst = reinterpret_cast<bNodeTree *>(id_dst);
   const bNodeTree *ntree_src = reinterpret_cast<const bNodeTree *>(id_src);
 
   /* We never handle user-count here for owned data. */
   const int flag_subdata = flag | LIB_ID_CREATE_NO_USER_REFCOUNT;
 
   ntree_dst->runtime = MEM_new<bNodeTreeRuntime>(__func__);
   bNodeTreeRuntime &dst_runtime = *ntree_dst->runtime;
 
   Map<const bNodeSocket *, bNodeSocket *> socket_map;
 
   dst_runtime.nodes_by_id.reserve(ntree_src->all_nodes().size());
   BLI_listbase_clear(&ntree_dst->nodes);
   int i;
   LISTBASE_FOREACH_INDEX (const bNode *, src_node, &ntree_src->nodes, i) {
     /* Don't find a unique name for every node, since they should have valid names already. */
     bNode *new_node = node_copy_with_mapping(
-        ntree_dst, *src_node, flag_subdata, false, socket_map);
+        ntree_dst, *src_node, flag_subdata, src_node->name, src_node->identifier, socket_map);
     dst_runtime.nodes_by_id.add_new(new_node);
     new_node->runtime->index_in_tree = i;
   }
 
   /* copy links */
   BLI_listbase_clear(&ntree_dst->links);
   LISTBASE_FOREACH (const bNodeLink *, src_link, &ntree_src->links) {
     bNodeLink *dst_link = static_cast<bNodeLink *>(MEM_dupallocN(src_link));
     dst_link->fromnode = dst_runtime.nodes_by_id.lookup_key_as(src_link->fromnode->identifier);
     dst_link->fromsock = socket_map.lookup(src_link->fromsock);
     dst_link->tonode = dst_runtime.nodes_by_id.lookup_key_as(src_link->tonode->identifier);
     dst_link->tosock = socket_map.lookup(src_link->tosock);
     BLI_assert(dst_link->tosock);
     dst_link->tosock->link = dst_link;
     BLI_addtail(&ntree_dst->links, dst_link);
   }
 
   /* update node->parent pointers */
   for (bNode *node : ntree_dst->all_nodes()) {
     if (node->parent) {
       node->parent = dst_runtime.nodes_by_id.lookup_key_as(node->parent->identifier);
     }
   }
 
   for (bNode *node : ntree_dst->all_nodes()) {
     node_declaration_ensure(*ntree_dst, *node);
   }
 
   ntree_dst->tree_interface.copy_data(ntree_src->tree_interface, flag);
   /* copy preview hash */
@@ -3326,74 +3326,82 @@ static void node_socket_copy(bNodeSocket *sock_dst, const bNodeSocket *sock_src,
   sock_dst->runtime = MEM_new<bNodeSocketRuntime>(__func__);
   if (sock_src->prop) {
     sock_dst->prop = IDP_CopyProperty_ex(sock_src->prop, flag);
   }
 
   if (sock_src->default_value) {
     sock_dst->default_value = MEM_dupallocN(sock_src->default_value);
 
     if ((flag & LIB_ID_CREATE_NO_USER_REFCOUNT) == 0) {
       socket_id_user_increment(sock_dst);
     }
 
     if (sock_src->type == SOCK_MENU) {
       auto &default_value_menu = *sock_dst->default_value_typed<bNodeSocketValueMenu>();
       if (default_value_menu.enum_items) {
         /* Copy of shared data pointer. */
         default_value_menu.enum_items->add_user();
       }
     }
   }
 
   sock_dst->default_attribute_name = static_cast<char *>(
       MEM_dupallocN(sock_src->default_attribute_name));
 
   sock_dst->stack_index = 0;
 }
 
 bNode *node_copy_with_mapping(bNodeTree *dst_tree,
                               const bNode &node_src,
                               const int flag,
-                              const bool use_unique,
+                              const std::optional<StringRefNull> dst_unique_name,
+                              const std::optional<int> dst_unique_identifier,
                               Map<const bNodeSocket *, bNodeSocket *> &socket_map)
 {
   bNode *node_dst = MEM_mallocN<bNode>(__func__);
   *node_dst = node_src;
-
   node_dst->runtime = MEM_new<bNodeRuntime>(__func__);
+  if (dst_unique_name) {
+    STRNCPY_UTF8(node_dst->name, dst_unique_name->c_str());
+  }
+  else if (dst_tree) {
+    node_unique_name(*dst_tree, *node_dst);
+  }
+  if (dst_unique_identifier) {
+    node_dst->identifier = *dst_unique_identifier;
+  }
+  else if (dst_tree) {
+    node_unique_id(*dst_tree, *node_dst);
+  }
 
   /* Can be called for nodes outside a node tree (e.g. clipboard). */
   if (dst_tree) {
-    if (use_unique) {
-      node_unique_name(*dst_tree, *node_dst);
-      node_unique_id(*dst_tree, *node_dst);
-    }
     BLI_addtail(&dst_tree->nodes, node_dst);
   }
 
   BLI_listbase_clear(&node_dst->inputs);
   LISTBASE_FOREACH (const bNodeSocket *, src_socket, &node_src.inputs) {
     bNodeSocket *dst_socket = static_cast<bNodeSocket *>(MEM_dupallocN(src_socket));
     node_socket_copy(dst_socket, src_socket, flag);
     BLI_addtail(&node_dst->inputs, dst_socket);
     socket_map.add_new(src_socket, dst_socket);
   }
 
   BLI_listbase_clear(&node_dst->outputs);
   LISTBASE_FOREACH (const bNodeSocket *, src_socket, &node_src.outputs) {
     bNodeSocket *dst_socket = static_cast<bNodeSocket *>(MEM_dupallocN(src_socket));
     node_socket_copy(dst_socket, src_socket, flag);
     BLI_addtail(&node_dst->outputs, dst_socket);
     socket_map.add_new(src_socket, dst_socket);
   }
 
   if (node_src.prop) {
     node_dst->prop = IDP_CopyProperty_ex(node_src.prop, flag);
   }
 
   node_dst->panel_states_array = static_cast<bNodePanelState *>(
       MEM_dupallocN(node_src.panel_states_array));
 
   node_dst->runtime->internal_links = node_src.runtime->internal_links;
   for (bNodeLink &dst_link : node_dst->runtime->internal_links) {
     dst_link.fromnode = node_dst;
     dst_link.tonode = node_dst;
@@ -3539,61 +3547,67 @@ void node_socket_move_default_value(Main & /*bmain*/,
     auto *src_value = static_cast<bNodeSocketValueString *>(src.default_value);
     auto *dst_storage = static_cast<NodeInputString *>(dst_node.storage);
     MEM_SAFE_FREE(dst_storage->string);
     dst_storage->string = BLI_strdup_null(src_value->value);
     return;
   }
 
   void *src_value = socket_value_storage(src);
   void *dst_value = node_static_value_storage_for(dst_node, dst);
   if (!dst_value || !src_value) {
     return;
   }
 
   convert.convert_to_uninitialized(src_type, dst_type, src_value, dst_value);
 
   src_type.destruct(src_value);
   if (ELEM(eNodeSocketDatatype(src.type),
            SOCK_COLLECTION,
            SOCK_IMAGE,
            SOCK_MATERIAL,
            SOCK_TEXTURE,
            SOCK_OBJECT))
   {
     src_type.value_initialize(src_value);
   }
 }
 
 bNode *node_copy(bNodeTree *dst_tree, const bNode &src_node, const int flag, const bool use_unique)
 {
   Map<const bNodeSocket *, bNodeSocket *> socket_map;
-  return node_copy_with_mapping(dst_tree, src_node, flag, use_unique, socket_map);
+  return node_copy_with_mapping(
+      dst_tree,
+      src_node,
+      flag,
+      use_unique ? std::nullopt : std::make_optional<StringRefNull>(src_node.name),
+      use_unique ? std::nullopt : std::make_optional(src_node.identifier),
+      socket_map);
 }
 
 static int node_count_links(const bNodeTree *ntree, const bNodeSocket *socket)
 {
   int count = 0;
   LISTBASE_FOREACH (bNodeLink *, link, &ntree->links) {
     if (ELEM(socket, link->fromsock, link->tosock)) {
       count++;
     }
   }
   return count;
 }
 
 bNodeLink &node_add_link(
     bNodeTree &ntree, bNode &fromnode, bNodeSocket &fromsock, bNode &tonode, bNodeSocket &tosock)
 {
   BLI_assert(ntree.all_nodes().contains(&fromnode));
   BLI_assert(ntree.all_nodes().contains(&tonode));
 
   bNodeLink *link = nullptr;
   if (eNodeSocketInOut(fromsock.in_out) == SOCK_OUT && eNodeSocketInOut(tosock.in_out) == SOCK_IN)
   {
     link = MEM_callocN<bNodeLink>(__func__);
     BLI_addtail(&ntree.links, link);
     link->fromnode = &fromnode;
     link->fromsock = &fromsock;
     link->tonode = &tonode;
     link->tosock = &tosock;
   }
   else if (eNodeSocketInOut(fromsock.in_out) == SOCK_IN &&


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

  return node_add_node(C, ntree, *idname);
}

static void node_socket_copy(bNodeSocket *sock_dst, const bNodeSocket *sock_src, const int flag)
{
  sock_dst->runtime = MEM_new<bNodeSocketRuntime>(__func__);
  if (sock_src->prop) {
    sock_dst->prop = IDP_CopyProperty_ex(sock_src->prop, flag);
  }

  else if (dst_tree) {
    node_unique_name(*dst_tree, *node_dst);
  }

  else if (dst_tree) {
    node_unique_id(*dst_tree, *node_dst);
  }

  return node_copy_with_mapping(
      dst_tree,
      src_node,
      flag,
      use_unique ? std::nullopt : std::make_optional<StringRefNull>(src_node.name),
      use_unique ? std::nullopt : std::make_optional(src_node.identifier),
      socket_map);
}

static int node_count_links(const bNodeTree *ntree, const bNodeSocket *socket)
{
  int count = 0;
  LISTBASE_FOREACH (bNodeLink *, link, &ntree->links) {
    if (ELEM(socket, link->fromsock, link->tosock)) {
      count++;
    }
  }

```


## base: 69e63d1:interface.cc

commit 69e63d190d1e8f0ff7f422da4caad67546610509 (2025-02-16): Cleanup: use "at_most" RNA array access functions for simplicity
file: source/blender/editors/interface/interface.cc

### The change
```
diff --git a/source/blender/editors/interface/interface.cc b/source/blender/editors/interface/interface.cc
index 07a73e5de6e..f7e273e1df6 100644
--- a/source/blender/editors/interface/interface.cc
+++ b/source/blender/editors/interface/interface.cc
@@ -2448,197 +2448,159 @@ static void ui_but_update_select_flag(uiBut *but, double *value)
 void UI_block_lock_set(uiBlock *block, bool val, const char *lockstr)
 {
   if (val) {
     block->lock = val;
     block->lockstr = lockstr;
   }
 }
 
 void UI_block_lock_clear(uiBlock *block)
 {
   block->lock = false;
   block->lockstr = nullptr;
 }
 
 /* *********************** data get/set ***********************
  * this either works with the pointed to data, or can work with
  * an edit override pointer while dragging for example */
 
 void ui_but_v3_get(uiBut *but, float vec[3])
 {
   if (but->editvec) {
     copy_v3_v3(vec, but->editvec);
   }
 
   if (but->rnaprop) {
     PropertyRNA *prop = but->rnaprop;
 
     zero_v3(vec);
 
     if (RNA_property_type(prop) == PROP_FLOAT) {
-      int tot = RNA_property_array_length(&but->rnapoin, prop);
-      BLI_assert(tot > 0);
-      if (tot == 3) {
-        RNA_property_float_get_array(&but->rnapoin, prop, vec);
-      }
-      else {
-        tot = min_ii(tot, 3);
-        for (int a = 0; a < tot; a++) {
-          vec[a] = RNA_property_float_get_index(&but->rnapoin, prop, a);
-        }
-      }
+      BLI_assert(RNA_property_array_length(&but->rnapoin, prop) > 0);
+      RNA_property_float_get_array_at_most(&but->rnapoin, prop, vec, 3);
     }
   }
   else if (but->pointype == UI_BUT_POIN_CHAR) {
     const char *cp = but->poin;
     vec[0] = float(cp[0]) / 255.0f;
     vec[1] = float(cp[1]) / 255.0f;
     vec[2] = float(cp[2]) / 255.0f;
   }
   else if (but->pointype == UI_BUT_POIN_FLOAT) {
     const float *fp = reinterpret_cast<float *>(but->poin);
     copy_v3_v3(vec, fp);
   }
   else {
     if (but->editvec == nullptr) {
       fprintf(stderr, "%s: can't get color, should never happen\n", __func__);
       zero_v3(vec);
     }
   }
 
   if (but->type == UI_BTYPE_UNITVEC) {
     normalize_v3(vec);
   }
 }
 
 void ui_but_v3_set(uiBut *but, const float vec[3])
 {
   if (but->editvec) {
     copy_v3_v3(but->editvec, vec);
   }
 
   if (but->rnaprop) {
     PropertyRNA *prop = but->rnaprop;
 
     if (RNA_property_type(prop) == PROP_FLOAT) {
-      int tot = RNA_property_array_length(&but->rnapoin, prop);
-
-      BLI_assert(tot > 0);
-      if (tot == 3) {
-        RNA_property_float_set_array(&but->rnapoin, prop, vec);
-      }
-      else {
-        tot = min_ii(tot, 3);
-        for (int a = 0; a < tot; a++) {
-          RNA_property_float_set_index(&but->rnapoin, prop, a, vec[a]);
-        }
-      }
+      BLI_assert(RNA_property_array_length(&but->rnapoin, prop) > 0);
+      RNA_property_float_set_array_at_most(&but->rnapoin, prop, vec, 3);
     }
   }
   else if (but->pointype == UI_BUT_POIN_CHAR) {
     char *cp = but->poin;
     cp[0] = char(lround(vec[0] * 255.0f));
     cp[1] = char(lround(vec[1] * 255.0f));
     cp[2] = char(lround(vec[2] * 255.0f));
   }
   else if (but->pointype == UI_BUT_POIN_FLOAT) {
     float *fp = reinterpret_cast<float *>(but->poin);
     copy_v3_v3(fp, vec);
   }
 }
 
 void ui_but_v4_get(uiBut *but, float vec[4])
 {
   if (but->editvec) {
     copy_v4_v4(vec, but->editvec);
   }
 
   if (but->rnaprop) {
     PropertyRNA *prop = but->rnaprop;
 
     zero_v4(vec);
 
     if (RNA_property_type(prop) == PROP_FLOAT) {
-      int tot = RNA_property_array_length(&but->rnapoin, prop);
-      BLI_assert(tot > 0);
-      if (tot == 4) {
-        RNA_property_float_get_array(&but->rnapoin, prop, vec);
-      }
-      else {
-        tot = min_ii(tot, 4);
-        for (int a = 0; a < tot; a++) {
-          vec[a] = RNA_property_float_get_index(&but->rnapoin, prop, a);
-        }
-      }
+      BLI_assert(RNA_property_array_length(&but->rnapoin, prop) > 0);
+      RNA_property_float_get_array_at_most(&but->rnapoin, prop, vec, 4);
     }
   }
   else if (but->pointype == UI_BUT_POIN_CHAR) {
     const char *cp = but->poin;
     vec[0] = float(cp[0]) / 255.0f;
     vec[1] = float(cp[1]) / 255.0f;
     vec[2] = float(cp[2]) / 255.0f;
     vec[3] = float(cp[3]) / 255.0f;
   }
   else if (but->pointype == UI_BUT_POIN_FLOAT) {
     const float *fp = reinterpret_cast<float *>(but->poin);
     copy_v4_v4(vec, fp);
   }
   else {
     if (but->editvec == nullptr) {
       fprintf(stderr, "%s: can't get color, should never happen\n", __func__);
       zero_v4(vec);
     }
   }
 }
 
 void ui_but_v4_set(uiBut *but, const float vec[4])
 {
   if (but->editvec) {
     copy_v4_v4(but->editvec, vec);
   }
 
   if (but->rnaprop) {
     PropertyRNA *prop = but->rnaprop;
 
     if (RNA_property_type(prop) == PROP_FLOAT) {
-      int tot = RNA_property_array_length(&but->rnapoin, prop);
-
-      BLI_assert(tot > 0);
-      if (tot == 4) {
-        RNA_property_float_set_array(&but->rnapoin, prop, vec);
-      }
-      else {
-        tot = min_ii(tot, 4);
-        for (int a = 0; a < tot; a++) {
-          RNA_property_float_set_index(&but->rnapoin, prop, a, vec[a]);
-        }
-      }
+      BLI_assert(RNA_property_array_length(&but->rnapoin, prop) > 0);
+      RNA_property_float_set_array_at_most(&but->rnapoin, prop, vec, 4);
     }
   }
   else if (but->pointype == UI_BUT_POIN_CHAR) {
     char *cp = but->poin;
     cp[0] = char(lround(vec[0] * 255.0f));
     cp[1] = char(lround(vec[1] * 255.0f));
     cp[2] = char(lround(vec[2] * 255.0f));
     cp[3] = char(lround(vec[3] * 255.0f));
   }
   else if (but->pointype == UI_BUT_POIN_FLOAT) {
     float *fp = reinterpret_cast<float *>(but->poin);
     copy_v4_v4(fp, vec);
   }
 }
 
 bool ui_but_is_float(const uiBut *but)
 {
   if (but->pointype == UI_BUT_POIN_FLOAT && but->poin) {
     return true;
   }
 
   if (but->rnaprop && RNA_property_type(but->rnaprop) == PROP_FLOAT) {
     return true;
   }
 
   return false;
 }
 
 PropertyScaleType ui_but_scale_type(const uiBut *but)
 {


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

void ui_but_v3_get(uiBut *but, float vec[3])
{
  if (but->editvec) {
    copy_v3_v3(vec, but->editvec);
  }

  if (but->rnaprop) {
    PropertyRNA *prop = but->rnaprop;

    zero_v3(vec);

    if (RNA_property_type(prop) == PROP_FLOAT) {
      BLI_assert(RNA_property_array_length(&but->rnapoin, prop) > 0);
      RNA_property_float_get_array_at_most(&but->rnapoin, prop, vec, 3);
    }
  }
  else if (but->pointype == UI_BUT_POIN_CHAR) {
    const char *cp = but->poin;
    vec[0] = float(cp[0]) / 255.0f;
    vec[1] = float(cp[1]) / 255.0f;
    vec[2] = float(cp[2]) / 255.0f;
  }
  else if (but->pointype == UI_BUT_POIN_FLOAT) {
    const float *fp = reinterpret_cast<float *>(but->poin);
    copy_v3_v3(vec, fp);
  }
  else {
    if (but->editvec == nullptr) {
      fprintf(stderr, "%s: can't get color, should never happen\n", __func__);
      zero_v3(vec);
    }
  }

  if (but->type == UI_BTYPE_UNITVEC) {
    normalize_v3(vec);
  }
}

void ui_but_v3_set(uiBut *but, const float vec[3])
{
  if (but->editvec) {
    copy_v3_v3(but->editvec, vec);
  }

  if (but->rnaprop) {
    PropertyRNA *prop = but->rnaprop;

    if (RNA_property_type(prop) == PROP_FLOAT) {
      BLI_assert(RNA_property_array_length(&but->rnapoin, prop) > 0);
      RNA_property_float_set_array_at_most(&but->rnapoin, prop, vec, 3);
    }
  }
  else if (but->pointype == UI_BUT_POIN_CHAR) {
    char *cp = but->poin;
    cp[0] = char(lround(vec[0] * 255.0f));
    cp[1] = char(lround(vec[1] * 255.0f));
    cp[2] = char(lround(vec[2] * 255.0f));
  }
  else if (but->pointype == UI_BUT_POIN_FLOAT) {
    float *fp = reinterpret_cast<float *>(but->poin);
    copy_v3_v3(fp, vec);
  }
}

void ui_but_v4_get(uiBut *but, float vec[4])
{
  if (but->editvec) {
    copy_v4_v4(vec, but->editvec);
  }

  if (but->rnaprop) {
    PropertyRNA *prop = but->rnaprop;

    zero_v4(vec);

    if (RNA_property_type(prop) == PROP_FLOAT) {
      BLI_assert(RNA_property_array_length(&but->rnapoin, prop) > 0);
      RNA_property_float_get_array_at_most(&but->rnapoin, prop, vec, 4);
    }
  }
  else if (but->pointype == UI_BUT_POIN_CHAR) {
    const char *cp = but->poin;
    vec[0] = float(cp[0]) / 255.0f;
    vec[1] = float(cp[1]) / 255.0f;
    vec[2] = float(cp[2]) / 255.0f;
    vec[3] = float(cp[3]) / 255.0f;
  }
  else if (but->pointype == UI_BUT_POIN_FLOAT) {
    const float *fp = reinterpret_cast<float *>(but->poin);
    copy_v4_v4(vec, fp);
  }
  else {
    if (but->editvec == nullptr) {
      fprintf(stderr, "%s: can't get color, should never happen\n", __func__);
      zero_v4(vec);
    }
  }
}

void ui_but_v4_set(uiBut *but, const float vec[4])
{
  if (but->editvec) {
    copy_v4_v4(but->editvec, vec);
  }

  if (but->rnaprop) {
    PropertyRNA *prop = but->rnaprop;

    if (RNA_property_type(prop) == PROP_FLOAT) {
      BLI_assert(RNA_property_array_length(&but->rnapoin, prop) > 0);
      RNA_property_float_set_array_at_most(&but->rnapoin, prop, vec, 4);
    }
  }
  else if (but->pointype == UI_BUT_POIN_CHAR) {
    char *cp = but->poin;
    cp[0] = char(lround(vec[0] * 255.0f));
    cp[1] = char(lround(vec[1] * 255.0f));
    cp[2] = char(lround(vec[2] * 255.0f));
    cp[3] = char(lround(vec[3] * 255.0f));
  }
  else if (but->pointype == UI_BUT_POIN_FLOAT) {
    float *fp = reinterpret_cast<float *>(but->poin);
    copy_v4_v4(fp, vec);
  }
}

```


## base: 484ad31:local.h

commit 484ad3165307391aa5c55656b876b3ff7d615e80 (2022-07-21): Cycles: simplify handling of ray distance in GPU rendering
file: intern/cycles/kernel/bvh/local.h

### The change
```
diff --git a/intern/cycles/kernel/bvh/local.h b/intern/cycles/kernel/bvh/local.h
index 017a241ef4a..add61adc126 100644
--- a/intern/cycles/kernel/bvh/local.h
+++ b/intern/cycles/kernel/bvh/local.h
@@ -32,68 +32,64 @@ ccl_device_inline
    * - test if pushing distance on the stack helps (for non shadow rays)
    * - separate version for shadow rays
    * - likely and unlikely for if() statements
    * - test restrict attribute for pointers
    */
 
   /* traversal stack in CUDA thread-local memory */
   int traversal_stack[BVH_STACK_SIZE];
   traversal_stack[0] = ENTRYPOINT_SENTINEL;
 
   /* traversal variables in registers */
   int stack_ptr = 0;
   int node_addr = kernel_data_fetch(object_node, local_object);
 
   /* ray parameters in registers */
   float3 P = ray->P;
   float3 dir = bvh_clamp_direction(ray->D);
   float3 idir = bvh_inverse_direction(dir);
   float tmin = ray->tmin;
   int object = OBJECT_NONE;
   float isect_t = ray->tmax;
 
   if (local_isect != NULL) {
     local_isect->num_hits = 0;
   }
   kernel_assert((local_isect == NULL) == (max_hits == 0));
 
   const int object_flag = kernel_data_fetch(object_flag, local_object);
   if (!(object_flag & SD_OBJECT_TRANSFORM_APPLIED)) {
 #if BVH_FEATURE(BVH_MOTION)
-    Transform ob_itfm;
-    const float t_world_to_instance = bvh_instance_motion_push(
-        kg, local_object, ray, &P, &dir, &idir, &ob_itfm);
+    bvh_instance_motion_push(kg, local_object, ray, &P, &dir, &idir);
 #else
-    const float t_world_to_instance = bvh_instance_push(kg, local_object, ray, &P, &dir, &idir);
+    bvh_instance_push(kg, local_object, ray, &P, &dir, &idir);
 #endif
-    isect_t *= t_world_to_instance;
-    tmin *= t_world_to_instance;
     object = local_object;
   }
 
   /* traversal loop */
   do {
     do {
       /* traverse internal nodes */
       while (node_addr >= 0 && node_addr != ENTRYPOINT_SENTINEL) {
         int node_addr_child1, traverse_mask;
         float dist[2];
         float4 cnodes = kernel_data_fetch(bvh_nodes, node_addr + 0);
 
         traverse_mask = NODE_INTERSECT(kg,
                                        P,
 #if BVH_FEATURE(BVH_HAIR)
                                        dir,
 #endif
                                        idir,
                                        tmin,
                                        isect_t,
                                        node_addr,
                                        PATH_RAY_ALL_VISIBILITY,
                                        dist);
 
         node_addr = __float_as_int(cnodes.z);
         node_addr_child1 = __float_as_int(cnodes.w);
 
         if (traverse_mask == 3) {
           /* Both children were intersected, push the farther one. */
           bool is_closest_child1 = (dist[1] < dist[0]);


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    bool BVH_FUNCTION_FULL_NAME(BVH)(KernelGlobals kg,
                                     ccl_private const Ray *ray,
                                     ccl_private LocalIntersection *local_isect,
                                     int local_object,
                                     ccl_private uint *lcg_state,
                                     int max_hits)
{
  /* todo:
   * - test if pushing distance on the stack helps (for non shadow rays)
   * - separate version for shadow rays
   * - likely and unlikely for if() statements
   * - test restrict attribute for pointers
   */

  /* traversal stack in CUDA thread-local memory */
  int traversal_stack[BVH_STACK_SIZE];
  traversal_stack[0] = ENTRYPOINT_SENTINEL;

  /* traversal variables in registers */
  int stack_ptr = 0;
  int node_addr = kernel_data_fetch(object_node, local_object);

  /* ray parameters in registers */
  float3 P = ray->P;
  float3 dir = bvh_clamp_direction(ray->D);
  float3 idir = bvh_inverse_direction(dir);
  float tmin = ray->tmin;
  int object = OBJECT_NONE;
  float isect_t = ray->tmax;

  if (local_isect != NULL) {
    local_isect->num_hits = 0;
  }
  kernel_assert((local_isect == NULL) == (max_hits == 0));

  const int object_flag = kernel_data_fetch(object_flag, local_object);
  if (!(object_flag & SD_OBJECT_TRANSFORM_APPLIED)) {
#if BVH_FEATURE(BVH_MOTION)
    bvh_instance_motion_push(kg, local_object, ray, &P, &dir, &idir);
#else
    bvh_instance_push(kg, local_object, ray, &P, &dir, &idir);
#endif
    object = local_object;
  }

  /* traversal loop */
  do {
    do {
      /* traverse internal nodes */
      while (node_addr >= 0 && node_addr != ENTRYPOINT_SENTINEL) {
        int node_addr_child1, traverse_mask;
        float dist[2];
        float4 cnodes = kernel_data_fetch(bvh_nodes, node_addr + 0);

        traverse_mask = NODE_INTERSECT(kg,
                                       P,
#if BVH_FEATURE(BVH_HAIR)
                                       dir,
#endif
                                       idir,
                                       tmin,
                                       isect_t,
                                       node_addr,
                                       PATH_RAY_ALL_VISIBILITY,
                                       dist);

        node_addr = __float_as_int(cnodes.z);
        node_addr_child1 = __float_as_int(cnodes.w);

        if (traverse_mask == 3) {
          /* Both children were intersected, push the farther one. */
          bool is_closest_child1 = (dist[1] < dist[0]);
          if (is_closest_child1) {
            int tmp = node_addr;
            node_addr = node_addr_child1;
            node_addr_child1 = tmp;
          }

          ++stack_ptr;
          kernel_assert(stack_ptr < BVH_STACK_SIZE);
          traversal_stack[stack_ptr] = node_addr_child1;
        }
        else {
          /* One child was intersected. */
          if (traverse_mask == 2) {
            node_addr = node_addr_child1;
          }
          else if (traverse_mask == 0) {
            /* Neither child was intersected. */
            node_addr = traversal_stack[stack_ptr];
            --stack_ptr;
          }
        }
      }

      /* if node is leaf, fetch triangle list */
      if (node_addr < 0) {
        float4 leaf = kernel_data_fetch(bvh_leaf_nodes, (-node_addr - 1));
        int prim_addr = __float_as_int(leaf.x);

        const int prim_addr2 = __float_as_int(leaf.y);
        const uint type = __float_as_int(leaf.w);

        /* pop */
        node_addr = traversal_stack[stack_ptr];
        --stack_ptr;

        /* primitive intersection */
        switch (type & PRIMITIVE_ALL) {
          case PRIMITIVE_TRIANGLE: {
            /* intersect ray against primitive */
            for (; prim_addr < prim_addr2; prim_addr++) {
              kernel_assert(kernel_data_fetch(prim_type, prim_addr) == type);

              /* Only intersect with matching object, for instanced objects we
               * already know we are only intersecting the right object. */
              if (object == OBJECT_NONE) {
                if (kernel_data_fetch(prim_object, prim_addr) != local_object) {
                  continue;
                }
              }

              /* Skip self intersection. */
              const int prim = kernel_data_fetch(prim_index, prim_addr);
              if (intersection_skip_self_local(ray->self, prim)) {
                continue;
              }

              if (triangle_intersect_local(kg,
                                           local_isect,
                                           P,
                                           dir,
                                           local_object,
                                           prim,
                                           prim_addr,
                                           tmin,
                                           isect_t,
                                           lcg_state,
                                           max_hits)) {
                return true;
              }
            }
            break;
          }
#if BVH_FEATURE(BVH_MOTION)
          case PRIMITIVE_MOTION_TRIANGLE: {
            /* intersect ray against primitive */
            for (; prim_addr < prim_addr2; prim_addr++) {
              kernel_assert(kernel_data_fetch(prim_type, prim_addr) == type);

              /* Only intersect with matching object, for instanced objects we
               * already know we are only intersecting the right object. */
              if (object == OBJECT_NONE) {
                if (kernel_data_fetch(prim_object, prim_addr) != local_object) {
                  continue;
                }
              }

              /* Skip self intersection. */
              const int prim = kernel_data_fetch(prim_index, prim_addr);
              if (intersection_skip_self_local(ray->self, prim)) {
                continue;
              }

              if (motion_triangle_intersect_local(kg,
                                                  local_isect,
                                                  P,
                                                  dir,
                                                  ray->time,
                                                  local_object,
                                                  prim,
                                                  prim_addr,
                                                  tmin,
                                                  isect_t,
                                                  lcg_state,
                                                  max_hits)) {
                return true;
              }
            }
            break;
          }
#endif
          default: {
            break;
          }
        }
      }
    } while (node_addr != ENTRYPOINT_SENTINEL);
  } while (node_addr != ENTRYPOINT_SENTINEL);

  return false;
}

```


## base: 4ab6feb:compile_state.cc

commit 4ab6feb5bd0cda888caf1cc2d1c7ef98dc400354 (2024-03-04): Fix: GPU Compositor results are sometimes clipped
file: source/blender/compositor/realtime_compositor/intern/compile_state.cc

### The change
```
diff --git a/source/blender/compositor/realtime_compositor/intern/compile_state.cc b/source/blender/compositor/realtime_compositor/intern/compile_state.cc
index 693174e793b..f0ceaab027d 100644
--- a/source/blender/compositor/realtime_compositor/intern/compile_state.cc
+++ b/source/blender/compositor/realtime_compositor/intern/compile_state.cc
@@ -48,60 +48,61 @@ Result &CompileState::get_result_from_output_socket(DOutputSocket output)
     NodeOperation *operation = node_operations_.lookup(output.node());
     return operation->get_result(output->identifier);
   }
 
   /* Otherwise, the output belongs to a node that was compiled into a shader operation, so
    * retrieve the internal identifier of that output and return a reference to the result from
    * that operation using the retrieved identifier. */
   ShaderOperation *operation = shader_operations_.lookup(output.node());
   return operation->get_result(operation->get_output_identifier_from_output_socket(output));
 }
 
 void CompileState::add_node_to_shader_compile_unit(DNode node)
 {
   shader_compile_unit_.add_new(node);
 
   /* If the domain of the shader compile unit is not yet determined or was determined to be
    * an identity domain, update it to be the computed domain of the node. */
   if (shader_compile_unit_domain_ == Domain::identity()) {
     shader_compile_unit_domain_ = compute_shader_node_domain(node);
   }
 }
 
 ShaderCompileUnit &CompileState::get_shader_compile_unit()
 {
   return shader_compile_unit_;
 }
 
 void CompileState::reset_shader_compile_unit()
 {
   shader_compile_unit_.clear();
+  shader_compile_unit_domain_ = Domain::Identity();
 }
 
 bool CompileState::should_compile_shader_compile_unit(DNode node)
 {
   /* If the shader compile unit is empty, then it can't be compiled yet. */
   if (shader_compile_unit_.is_empty()) {
     return false;
   }
 
   /* If the node is not a shader node, then it can't be added to the shader compile unit and the
    * shader compile unit is considered complete and should be compiled. */
   if (!is_shader_node(node)) {
     return true;
   }
 
   /* If the computed domain of the node doesn't matches the domain of the shader compile unit, then
    * it can't be added to the shader compile unit and the shader compile unit is considered
    * complete and should be compiled. Identity domains are an exception as they are always
    * compatible because they represents single values. */
   if (shader_compile_unit_domain_ != Domain::identity() &&
       shader_compile_unit_domain_ != compute_shader_node_domain(node))
   {
     return true;
   }
 
   /* Otherwise, the node is compatible and can be added to the compile unit and it shouldn't be
    * compiled just yet. */
   return false;
 }
 

```


## base: 5599172:rna_modifier.cc

commit 559917249997e9f916eb8d012bc8b2cf1689cc78 (2024-02-26): GPv3: Armature Modifier
file: source/blender/makesrna/intern/rna_modifier.cc

### The change
```
diff --git a/source/blender/makesrna/intern/rna_modifier.cc b/source/blender/makesrna/intern/rna_modifier.cc
index bc0c60440e8..7da71120825 100644
--- a/source/blender/makesrna/intern/rna_modifier.cc
+++ b/source/blender/makesrna/intern/rna_modifier.cc
@@ -342,60 +342,65 @@ const EnumPropertyItem rna_enum_object_modifier_type_items[] = {
     {eModifierType_GreasePencilNoise,
      "GREASE_PENCIL_NOISE",
      ICON_MOD_NOISE,
      "Noise",
      "Generate noise wobble in grease pencil strokes"},
     {eModifierType_GreasePencilOffset,
      "GREASE_PENCIL_OFFSET",
      ICON_MOD_OFFSET,
      "Offset",
      "Change stroke location, rotation, or scale"},
     {eModifierType_GreasePencilSmooth,
      "GREASE_PENCIL_SMOOTH",
      ICON_SMOOTHCURVE,
      "Smooth",
      "Smooth grease pencil strokes"},
     {eModifierType_GreasePencilThickness,
      "GREASE_PENCIL_THICKNESS",
      ICON_MOD_THICKNESS,
      "Thickness",
      "Change stroke thickness"},
     {eModifierType_GreasePencilLattice,
      "GREASE_PENCIL_LATTICE",
      ICON_MOD_LATTICE,
      "Lattice",
      "Deform strokes using a lattice object"},
     {eModifierType_GreasePencilDash,
      "GREASE_PENCIL_DASH",
      ICON_MOD_DASH,
      "Dot Dash",
      "Generate dot-dash styled strokes"},
+    {eModifierType_GreasePencilArmature,
+     "GREASE_PENCIL_ARMATURE",
+     ICON_MOD_ARMATURE,
+     "Armature",
+     "Deform stroke points using armature object"},
 
     RNA_ENUM_ITEM_HEADING(N_("Physics"), nullptr),
     {eModifierType_Cloth, "CLOTH", ICON_MOD_CLOTH, "Cloth", ""},
     {eModifierType_Collision, "COLLISION", ICON_MOD_PHYSICS, "Collision", ""},
     {eModifierType_DynamicPaint, "DYNAMIC_PAINT", ICON_MOD_DYNAMICPAINT, "Dynamic Paint", ""},
     {eModifierType_Explode,
      "EXPLODE",
      ICON_MOD_EXPLODE,
      "Explode",
      "Break apart the mesh faces and let them follow particles"},
     {eModifierType_Fluid, "FLUID", ICON_MOD_FLUIDSIM, "Fluid", ""},
     {eModifierType_Ocean, "OCEAN", ICON_MOD_OCEAN, "Ocean", "Generate a moving ocean surface"},
     {eModifierType_ParticleInstance,
      "PARTICLE_INSTANCE",
      ICON_MOD_PARTICLE_INSTANCE,
      "Particle Instance",
      ""},
     {eModifierType_ParticleSystem,
      "PARTICLE_SYSTEM",
      ICON_MOD_PARTICLES,
      "Particle System",
      "Spawn particles from the shape"},
     {eModifierType_Softbody, "SOFT_BODY", ICON_MOD_SOFT, "Soft Body", ""},
     {eModifierType_Surface, "SURFACE", ICON_MODIFIER, "Surface", ""},
     {0, nullptr, 0, nullptr, nullptr},
 };
 
 const EnumPropertyItem rna_enum_modifier_triangulate_quad_method_items[] = {
     {MOD_TRIANGULATE_QUAD_BEAUTY,
      "BEAUTY",
@@ -973,60 +978,61 @@ static void modifier_object_set(Object *self, Object **ob_p, int type, PointerRN
 }
 
 #  define RNA_MOD_OBJECT_SET(_type, _prop, _obtype) \
     static void rna_##_type##Modifier_##_prop##_set( \
         PointerRNA *ptr, PointerRNA value, ReportList * /*reports*/) \
     { \
       _type##ModifierData *tmd = (_type##ModifierData *)ptr->data; \
       modifier_object_set((Object *)ptr->owner_id, &tmd->_prop, _obtype, value); \
     }
 
 RNA_MOD_OBJECT_SET(Armature, object, OB_ARMATURE);
 RNA_MOD_OBJECT_SET(Array, start_cap, OB_MESH);
 RNA_MOD_OBJECT_SET(Array, end_cap, OB_MESH);
 RNA_MOD_OBJECT_SET(Array, curve_ob, OB_CURVES_LEGACY);
 RNA_MOD_OBJECT_SET(Boolean, object, OB_MESH);
 RNA_MOD_OBJECT_SET(Cast, object, OB_EMPTY);
 RNA_MOD_OBJECT_SET(Curve, object, OB_CURVES_LEGACY);
 RNA_MOD_OBJECT_SET(DataTransfer, ob_source, OB_MESH);
 RNA_MOD_OBJECT_SET(Lattice, object, OB_LATTICE);
 RNA_MOD_OBJECT_SET(Mask, ob_arm, OB_ARMATURE);
 RNA_MOD_OBJECT_SET(MeshDeform, object, OB_MESH);
 RNA_MOD_OBJECT_SET(NormalEdit, target, OB_EMPTY);
 RNA_MOD_OBJECT_SET(Shrinkwrap, target, OB_MESH);
 RNA_MOD_OBJECT_SET(Shrinkwrap, auxTarget, OB_MESH);
 RNA_MOD_OBJECT_SET(SurfaceDeform, target, OB_MESH);
 RNA_MOD_OBJECT_SET(GreasePencilMirror, object, OB_EMPTY);
 RNA_MOD_OBJECT_SET(GreasePencilTint, object, OB_EMPTY);
 RNA_MOD_OBJECT_SET(GreasePencilLattice, object, OB_LATTICE);
 RNA_MOD_OBJECT_SET(GreasePencilWeightProximity, object, OB_EMPTY);
 RNA_MOD_OBJECT_SET(GreasePencilHook, object, OB_EMPTY);
+RNA_MOD_OBJECT_SET(GreasePencilArmature, object, OB_ARMATURE);
 
 static void rna_HookModifier_object_set(PointerRNA *ptr,
                                         PointerRNA value,
                                         ReportList * /*reports*/)
 {
   Object *owner = (Object *)ptr->owner_id;
   HookModifierData *hmd = static_cast<HookModifierData *>(ptr->data);
   Object *ob = (Object *)value.data;
 
   hmd->object = ob;
   id_lib_extern((ID *)ob);
   BKE_object_modifier_hook_reset(owner, hmd);
 }
 
 static bool rna_HookModifier_object_override_apply(Main *bmain,
                                                    RNAPropertyOverrideApplyContext &rnaapply_ctx)
 {
   PointerRNA *ptr_dst = &rnaapply_ctx.ptr_dst;
   PointerRNA *ptr_src = &rnaapply_ctx.ptr_src;
   PointerRNA *ptr_storage = &rnaapply_ctx.ptr_storage;
   PropertyRNA *prop_dst = rnaapply_ctx.prop_dst;
   PropertyRNA *prop_src = rnaapply_ctx.prop_src;
   const int len_dst = rnaapply_ctx.len_src;
   const int len_src = rnaapply_ctx.len_src;
   const int len_storage = rnaapply_ctx.len_storage;
   IDOverrideLibraryPropertyOperation *opop = rnaapply_ctx.liboverride_operation;
 
   BLI_assert(len_dst == len_src && (!ptr_storage || len_dst == len_storage) && len_dst == 0);
   BLI_assert(opop->operation == LIBOVERRIDE_OP_REPLACE &&
              "Unsupported RNA override operation on Hook modifier target object pointer");
@@ -1921,60 +1927,61 @@ static void rna_GreasePencilModifier_material_set(PointerRNA *ptr,
     }
 
 RNA_MOD_GREASE_PENCIL_MATERIAL_FILTER_SET(GreasePencilColor);
 RNA_MOD_GREASE_PENCIL_MATERIAL_FILTER_SET(GreasePencilMirror);
 RNA_MOD_GREASE_PENCIL_MATERIAL_FILTER_SET(GreasePencilOffset);
 RNA_MOD_GREASE_PENCIL_MATERIAL_FILTER_SET(GreasePencilOpacity);
 RNA_MOD_GREASE_PENCIL_MATERIAL_FILTER_SET(GreasePencilSubdiv);
 RNA_MOD_GREASE_PENCIL_MATERIAL_FILTER_SET(GreasePencilTint);
 RNA_MOD_GREASE_PENCIL_MATERIAL_FILTER_SET(GreasePencilSmooth);
 RNA_MOD_GREASE_PENCIL_MATERIAL_FILTER_SET(GreasePencilNoise);
 RNA_MOD_GREASE_PENCIL_MATERIAL_FILTER_SET(GreasePencilThick);
 RNA_MOD_GREASE_PENCIL_MATERIAL_FILTER_SET(GreasePencilLattice);
 RNA_MOD_GREASE_PENCIL_MATERIAL_FILTER_SET(GreasePencilDash);
 RNA_MOD_GREASE_PENCIL_MATERIAL_FILTER_SET(GreasePencilMulti);
 RNA_MOD_GREASE_PENCIL_MATERIAL_FILTER_SET(GreasePencilLength);
 RNA_MOD_GREASE_PENCIL_MATERIAL_FILTER_SET(GreasePencilWeightAngle);
 RNA_MOD_GREASE_PENCIL_MATERIAL_FILTER_SET(GreasePencilArray);
 RNA_MOD_GREASE_PENCIL_MATERIAL_FILTER_SET(GreasePencilWeightProximity);
 RNA_MOD_GREASE_PENCIL_MATERIAL_FILTER_SET(GreasePencilHook);
 
 RNA_MOD_GREASE_PENCIL_VERTEX_GROUP_SET(GreasePencilOffset);
 RNA_MOD_GREASE_PENCIL_VERTEX_GROUP_SET(GreasePencilOpacity);
 RNA_MOD_GREASE_PENCIL_VERTEX_GROUP_SET(GreasePencilTint);
 RNA_MOD_GREASE_PENCIL_VERTEX_GROUP_SET(GreasePencilSmooth);
 RNA_MOD_GREASE_PENCIL_VERTEX_GROUP_SET(GreasePencilNoise);
 RNA_MOD_GREASE_PENCIL_VERTEX_GROUP_SET(GreasePencilThick);
 RNA_MOD_GREASE_PENCIL_VERTEX_GROUP_SET(GreasePencilLattice);
 RNA_MOD_GREASE_PENCIL_VERTEX_GROUP_SET(GreasePencilWeightAngle);
 RNA_MOD_GREASE_PENCIL_VERTEX_GROUP_SET(GreasePencilWeightProximity);
 RNA_MOD_GREASE_PENCIL_VERTEX_GROUP_SET(GreasePencilHook);
+RNA_MOD_GREASE_PENCIL_VERTEX_GROUP_SET(GreasePencilArmature);
 
 static void rna_GreasePencilLineartModifier_material_set(PointerRNA *ptr,
                                                          PointerRNA value,
                                                          ReportList *reports)
 {
   GreasePencilLineartModifierData *lmd = reinterpret_cast<GreasePencilLineartModifierData *>(
       ptr->data);
   Material **ma_target = &lmd->target_material;
 
   rna_GreasePencilModifier_material_set(ptr, value, reports, ma_target);
 }
 
 static void rna_GreasePencilOpacityModifier_opacity_factor_range(
     PointerRNA *ptr, float *min, float *max, float *softmin, float *softmax)
 {
   GreasePencilOpacityModifierData *omd = static_cast<GreasePencilOpacityModifierData *>(ptr->data);
 
   *min = 0.0f;
   *softmin = 0.0f;
   *softmax = (omd->flag & MOD_GREASE_PENCIL_OPACITY_USE_UNIFORM_OPACITY) ? 1.0f : 2.0f;
   *max = *softmax;
 }
 
 static void rna_GreasePencilOpacityModifier_opacity_factor_max_set(PointerRNA *ptr, float value)
 {
   GreasePencilOpacityModifierData *omd = static_cast<GreasePencilOpacityModifierData *>(ptr->data);
 
   omd->color_factor = (omd->flag & MOD_GREASE_PENCIL_OPACITY_USE_UNIFORM_OPACITY) ?
                           std::min(value, 1.0f) :
                           value;
@@ -9752,60 +9759,106 @@ static void rna_def_modifier_grease_pencil_weight_proximity(BlenderRNA *brna)
   /* Distance reference object */
   prop = RNA_def_property(srna, "object", PROP_POINTER, PROP_NONE);
   RNA_def_property_ui_text(prop, "Target Object", "Object used as distance reference");
   RNA_def_property_pointer_funcs(
       prop, nullptr, "rna_GreasePencilWeightProximityModifier_object_set", nullptr, nullptr);
   RNA_def_property_flag(prop, PROP_EDITABLE | PROP_ID_SELF_CHECK);
   RNA_def_property_update(prop, 0, "rna_Modifier_dependency_update");
 
   prop = RNA_def_property(srna, "distance_start", PROP_FLOAT, PROP_DISTANCE);
   RNA_def_property_float_sdna(prop, nullptr, "dist_start");
   RNA_def_property_range(prop, 0.0, FLT_MAX);
   RNA_def_property_ui_range(prop, 0.0, 1000.0, 1.0, 2);
   RNA_def_property_ui_text(prop, "Lowest", "Distance mapping to 0.0 weight");
   RNA_def_property_update(prop, 0, "rna_Modifier_update");
 
   prop = RNA_def_property(srna, "minimum_weight", PROP_FLOAT, PROP_FACTOR);
   RNA_def_property_float_sdna(prop, nullptr, "min_weight");
   RNA_def_property_ui_text(prop, "Minimum", "Minimum value for vertex weight");
   RNA_def_property_update(prop, 0, "rna_Modifier_update");
 
   prop = RNA_def_property(srna, "distance_end", PROP_FLOAT, PROP_DISTANCE);
   RNA_def_property_float_sdna(prop, nullptr, "dist_end");
   RNA_def_property_range(prop, 0.0, FLT_MAX);
   RNA_def_property_ui_range(prop, 0.0, 1000.0, 1.0, 2);
   RNA_def_property_ui_text(prop, "Highest", "Distance mapping to 1.0 weight");
   RNA_def_property_update(prop, 0, "rna_Modifier_update");
 
   RNA_define_lib_overridable(false);
 }
 
+static void rna_def_modifier_grease_pencil_armature(BlenderRNA *brna)
+{
+  StructRNA *srna;
+  PropertyRNA *prop;
+
+  srna = RNA_def_struct(brna, "GreasePencilArmatureModifier", "Modifier");
+  RNA_def_struct_ui_text(srna, "Armature Modifier", "Deform stroke points using armature object");
+  RNA_def_struct_sdna(srna, "GreasePencilArmatureModifierData");
+  RNA_def_struct_ui_icon(srna, ICON_MOD_ARMATURE);
+
+  rna_def_modifier_grease_pencil_vertex_group(
+      srna, "rna_GreasePencilArmatureModifier_vertex_group_name_set");
+
+  rna_def_modifier_panel_open_prop(srna, "open_influence_panel", 0);
+
+  RNA_define_lib_overridable(true);
+
+  prop = RNA_def_property(srna, "object", PROP_POINTER, PROP_NONE);
+  RNA_def_property_ui_text(prop, "Object", "Armature object to deform with");
+  RNA_def_property_pointer_funcs(prop,
+                                 nullptr,
+                                 "rna_GreasePencilArmatureModifier_object_set",
+                                 nullptr,
+                                 "rna_Armature_object_poll");
+  RNA_def_property_flag(prop, PROP_EDITABLE | PROP_ID_SELF_CHECK);
+  RNA_def_property_update(prop, 0, "rna_Modifier_dependency_update");
+
+  prop = RNA_def_property(srna, "use_bone_envelopes", PROP_BOOLEAN, PROP_NONE);
+  RNA_def_property_boolean_sdna(prop, nullptr, "deformflag", ARM_DEF_ENVELOPE);
+  RNA_def_property_ui_text(prop, "Use Bone Envelopes", "Bind Bone envelopes to armature modifier");
+  RNA_def_property_update(prop, 0, "rna_Modifier_update");
+
+  prop = RNA_def_property(srna, "use_vertex_groups", PROP_BOOLEAN, PROP_NONE);
+  RNA_def_property_boolean_sdna(prop, nullptr, "deformflag", ARM_DEF_VGROUP);
+  RNA_def_property_ui_text(prop, "Use Vertex Groups", "Bind vertex groups to armature modifier");
+  RNA_def_property_update(prop, 0, "rna_Modifier_update");
+
+  prop = RNA_def_property(srna, "use_deform_preserve_volume", PROP_BOOLEAN, PROP_NONE);
+  RNA_def_property_boolean_sdna(prop, nullptr, "deformflag", ARM_DEF_QUATERNION);
+  RNA_def_property_ui_text(
+      prop, "Preserve Volume", "Deform rotation interpolation with quaternions");
+  RNA_def_property_update(prop, 0, "rna_Modifier_update");
+
+  RNA_define_lib_overridable(false);
+}
+
 void RNA_def_modifier(BlenderRNA *brna)
 {
   StructRNA *srna;
   PropertyRNA *prop;
 
   /* data */
   srna = RNA_def_struct(brna, "Modifier", nullptr);
   RNA_def_struct_ui_text(srna, "Modifier", "Modifier affecting the geometry data of an object");
   RNA_def_struct_refine_func(srna, "rna_Modifier_refine");
   RNA_def_struct_path_func(srna, "rna_Modifier_path");
   RNA_def_struct_sdna(srna, "ModifierData");
   RNA_def_struct_ui_icon(srna, ICON_MODIFIER);
 
   /* strings */
   prop = RNA_def_property(srna, "name", PROP_STRING, PROP_NONE);
   RNA_def_property_string_funcs(prop, nullptr, nullptr, "rna_Modifier_name_set");
   RNA_def_property_ui_text(prop, "Name", "Modifier name");
   RNA_def_property_update(prop, NC_OBJECT | ND_MODIFIER | NA_RENAME, "rna_Modifier_name_update");
   RNA_def_struct_name_property(srna, prop);
 
   /* enums */
   prop = RNA_def_property(srna, "type", PROP_ENUM, PROP_NONE);
   RNA_def_property_clear_flag(prop, PROP_EDITABLE);
   RNA_def_property_enum_sdna(prop, nullptr, "type");
   RNA_def_property_enum_items(prop, rna_enum_object_modifier_type_items);
   RNA_def_property_ui_text(prop, "Type", "");
 
   /* flags */
   prop = RNA_def_property(srna, "show_viewport", PROP_BOOLEAN, PROP_NONE);
   RNA_def_property_boolean_sdna(prop, nullptr, "mode", eModifierMode_Realtime);
@@ -9938,33 +9991,34 @@ void RNA_def_modifier(BlenderRNA *brna)
   rna_def_modifier_weld(brna);
   rna_def_modifier_wireframe(brna);
   rna_def_modifier_datatransfer(brna);
   rna_def_modifier_normaledit(brna);
   rna_def_modifier_meshseqcache(brna);
   rna_def_modifier_surfacedeform(brna);
   rna_def_modifier_weightednormal(brna);
   rna_def_modifier_nodes(brna);
   rna_def_modifier_mesh_to_volume(brna);
   rna_def_modifier_volume_displace(brna);
   rna_def_modifier_volume_to_mesh(brna);
   rna_def_modifier_grease_pencil_opacity(brna);
   rna_def_modifier_grease_pencil_subdiv(brna);
   rna_def_modifier_grease_pencil_color(brna);
   rna_def_modifier_grease_pencil_tint(brna);
   rna_def_modifier_grease_pencil_smooth(brna);
   rna_def_modifier_grease_pencil_offset(brna);
   rna_def_modifier_grease_pencil_noise(brna);
   rna_def_modifier_grease_pencil_mirror(brna);
   rna_def_modifier_grease_pencil_thickness(brna);
   rna_def_modifier_grease_pencil_lattice(brna);
   rna_def_modifier_grease_pencil_dash_segment(brna);
   rna_def_modifier_grease_pencil_dash(brna);
   rna_def_modifier_grease_pencil_multiply(brna);
   rna_def_modifier_grease_pencil_length(brna);
   rna_def_modifier_grease_pencil_weight_angle(brna);
   rna_def_modifier_grease_pencil_array(brna);
   rna_def_modifier_grease_pencil_weight_proximity(brna);
   rna_def_modifier_grease_pencil_hook(brna);
   rna_def_modifier_grease_pencil_lineart(brna);
+  rna_def_modifier_grease_pencil_armature(brna);
 }
 
 #endif


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

  return rna_object_vgroup_name_index_length(ptr, emd->vgroup);
}

static void rna_ExplodeModifier_vgroup_set(PointerRNA *ptr, const char *value)
{
  ExplodeModifierData *emd = (ExplodeModifierData *)ptr->data;
  rna_object_vgroup_name_index_set(ptr, value, &emd->vgroup);
}

#  undef RNA_MOD_VGROUP_NAME_SET

/* UV layers */

#  define RNA_MOD_UVLAYER_NAME_SET(_type, _prop) \
    static void rna_##_type##Modifier_##_prop##_set(PointerRNA *ptr, const char *value) \
    { \
      _type##ModifierData *tmd = (_type##ModifierData *)ptr->data; \
      rna_object_uvlayer_name_set(ptr, value, tmd->_prop, sizeof(tmd->_prop)); \
    }

RNA_MOD_UVLAYER_NAME_SET(MappingInfo, uvlayer_name);
RNA_MOD_UVLAYER_NAME_SET(UVProject, uvlayer_name);
RNA_MOD_UVLAYER_NAME_SET(UVWarp, uvlayer_name);
RNA_MOD_UVLAYER_NAME_SET(WeightVGEdit, mask_tex_uvlayer_name);
RNA_MOD_UVLAYER_NAME_SET(WeightVGMix, mask_tex_uvlayer_name);
RNA_MOD_UVLAYER_NAME_SET(WeightVGProximity, mask_tex_uvlayer_name);

#  undef RNA_MOD_UVLAYER_NAME_SET

/* Objects */

static void modifier_object_set(Object *self, Object **ob_p, int type, PointerRNA value)
{
  Object *ob = static_cast<Object *>(value.data);

  if (!self || ob != self) {
    if (!ob || type == OB_EMPTY || ob->type == type) {
      id_lib_extern((ID *)ob);
      *ob_p = ob;
    }
  }

  return BKE_object_material_index_get(ob, ma) != -1;
}

/* Write material to a generic target pointer without the final modifier struct. */
static void rna_GreasePencilModifier_material_set(PointerRNA *ptr,
                                                  PointerRNA value,
                                                  ReportList *reports,
                                                  Material **ma_target)
{
  Object *ob = reinterpret_cast<Object *>(ptr->owner_id);
  Material *ma = reinterpret_cast<Material *>(value.owner_id);

  if (ma == nullptr || BKE_object_material_index_get(ob, ma) != -1) {
    id_lib_extern(reinterpret_cast<ID *>(ob));
    *ma_target = ma;
  }

```


## base: 6fea8ec:deg_debug_stats_gnuplot.cc

commit 6fea8ec1836880d1ab808d4d3c6821a7404d58e8 (2020-07-03): Clang-Tidy: Enable redundant static qualifier warning
file: source/blender/depsgraph/intern/debug/deg_debug_stats_gnuplot.cc

### The change
```
diff --git a/source/blender/depsgraph/intern/debug/deg_debug_stats_gnuplot.cc b/source/blender/depsgraph/intern/debug/deg_debug_stats_gnuplot.cc
index 78525ba6b69..515b53297b9 100644
--- a/source/blender/depsgraph/intern/debug/deg_debug_stats_gnuplot.cc
+++ b/source/blender/depsgraph/intern/debug/deg_debug_stats_gnuplot.cc
@@ -28,71 +28,70 @@
 
 #include "BLI_compiler_attrs.h"
 #include "BLI_math_base.h"
 
 #include "intern/depsgraph.h"
 #include "intern/node/deg_node_id.h"
 
 #include "DNA_ID.h"
 
 #define NL "\r\n"
 
 namespace deg = blender::deg;
 
 namespace blender {
 namespace deg {
 namespace {
 
 struct DebugContext {
   FILE *file;
   const Depsgraph *graph;
   const char *label;
   const char *output_filename;
 };
 
 struct StatsEntry {
   const IDNode *id_node;
   double time;
 };
 
 /* TODO(sergey): De-duplicate with graphviz relation debugger. */
-static void deg_debug_fprintf(const DebugContext &ctx, const char *fmt, ...)
-    ATTR_PRINTF_FORMAT(2, 3);
-static void deg_debug_fprintf(const DebugContext &ctx, const char *fmt, ...)
+void deg_debug_fprintf(const DebugContext &ctx, const char *fmt, ...) ATTR_PRINTF_FORMAT(2, 3);
+void deg_debug_fprintf(const DebugContext &ctx, const char *fmt, ...)
 {
   va_list args;
   va_start(args, fmt);
   vfprintf(ctx.file, fmt, args);
   va_end(args);
 }
 
-BLI_INLINE double get_node_time(const DebugContext & /*ctx*/, const Node *node)
+inline double get_node_time(const DebugContext & /*ctx*/, const Node *node)
 {
   // TODO(sergey): Figure out a nice way to define which exact time
   // we want to show.
   return node->stats.current_time;
 }
 
 bool stat_entry_comparator(const StatsEntry &a, const StatsEntry &b)
 {
   return a.time > b.time;
 }
 
 string gnuplotify_id_code(const string &name)
 {
   return string("") + name[0] + name[1];
 }
 
 string gnuplotify_name(const string &name)
 {
   string result = "";
   const int length = name.length();
   for (int i = 0; i < length; i++) {
     const char ch = name[i];
     if (ch == '_') {
       result += "\\\\\\";
     }
     result += ch;
   }
   return result;
 }
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

void deg_debug_fprintf(const DebugContext &ctx, const char *fmt, ...) ATTR_PRINTF_FORMAT(2, 3);
void deg_debug_fprintf(const DebugContext &ctx, const char *fmt, ...)
{
  va_list args;
  va_start(args, fmt);
  vfprintf(ctx.file, fmt, args);
  va_end(args);
}

void deg_debug_fprintf(const DebugContext &ctx, const char *fmt, ...)
{
  va_list args;
  va_start(args, fmt);
  vfprintf(ctx.file, fmt, args);
  va_end(args);
}

```


## base: b6c4233:memory.h

commit b6c4233b2872b786ce552490bd91bbd463d7fdb7 (2025-01-12): Refactor: Cycles: Remove now unused 3D image texture support
file: intern/cycles/device/memory.h

### The change
```
diff --git a/intern/cycles/device/memory.h b/intern/cycles/device/memory.h
index 6d978e98591..2d5f5f2ab99 100644
--- a/intern/cycles/device/memory.h
+++ b/intern/cycles/device/memory.h
@@ -208,61 +208,60 @@ template<> struct device_type_traits<half4> {
 
 template<> struct device_type_traits<uint64_t> {
   static const DataType data_type = TYPE_UINT64;
   static const size_t num_elements = 1;
   static_assert(sizeof(uint64_t) == num_elements * datatype_size(data_type));
 };
 
 /* Device Memory
  *
  * Base class for all device memory. This should not be allocated directly,
  * instead the appropriate subclass can be used. */
 
 class device_memory {
  public:
   size_t memory_size()
   {
     return data_size * data_elements * datatype_size(data_type);
   }
   size_t memory_elements_size(const int elements)
   {
     return elements * data_elements * datatype_size(data_type);
   }
 
   /* Data information. */
   DataType data_type;
   int data_elements;
   size_t data_size;
   size_t device_size;
   size_t data_width;
   size_t data_height;
-  size_t data_depth;
   MemoryType type;
   const char *name;
   string name_storage;
 
   /* Pointers. */
   Device *device;
   device_ptr device_pointer;
   void *host_pointer;
   void *shared_pointer;
   /* reference counter for shared_pointer */
   int shared_counter;
   bool move_to_host = false;
 
   virtual ~device_memory();
 
   void swap_device(Device *new_device, const size_t new_device_size, device_ptr new_device_ptr);
   void restore_device();
 
   bool is_resident(Device *sub_device) const;
   bool is_shared(Device *sub_device) const;
 
   /* No copying and allowed.
    *
    * This is because device implementation might need to register device memory in an allocation
    * map of some sort and use pointer as a key to identify blocks. Moving data from one place to
    * another bypassing device allocation routines will make those maps hard to maintain. */
   device_memory(const device_memory &) = delete;
   device_memory(device_memory &&other) noexcept = delete;
   device_memory &operator=(const device_memory &) = delete;
   device_memory &operator=(device_memory &&) = delete;
@@ -359,134 +358,130 @@ template<typename T> class device_only_memory : public device_memory {
 /* Device Vector
  *
  * Data vector to exchange data between host and device. Memory will be
  * allocated on the host first with alloc() and resize, and then filled
  * in and copied to the device with copy_to_device(). Or alternatively
  * allocated and set to zero on the device with zero_to_device().
  *
  * When using memory type MEM_GLOBAL, a pointer to this memory will be
  * automatically attached to kernel globals, using the provided name
  * matching an entry in kernel/data_arrays.h. */
 
 template<typename T> class device_vector : public device_memory {
  public:
   device_vector(Device *device, const char *name, MemoryType type)
       : device_memory(device, name, type)
   {
     data_type = device_type_traits<T>::data_type;
     data_elements = device_type_traits<T>::num_elements;
     modified = true;
     need_realloc_ = true;
 
     assert(data_elements > 0);
   }
 
   ~device_vector() override
   {
     free();
   }
 
   /* Host memory allocation. */
-  T *alloc(const size_t width, const size_t height = 0, const size_t depth = 0)
+  T *alloc(const size_t width, const size_t height = 0)
   {
-    size_t new_size = size(width, height, depth);
+    size_t new_size = size(width, height);
 
     if (new_size != data_size) {
       host_and_device_free();
       host_pointer = host_alloc(sizeof(T) * new_size);
       modified = true;
       assert(device_pointer == 0);
     }
 
     data_size = new_size;
     data_width = width;
     data_height = height;
-    data_depth = depth;
 
     return data();
   }
 
   /* Host memory resize. Only use this if the original data needs to be
    * preserved or memory needs to be initialized, it is faster to call
    * alloc() if it can be discarded. */
-  T *resize(const size_t width, const size_t height = 0, const size_t depth = 0)
+  T *resize(const size_t width, const size_t height = 0)
   {
-    size_t new_size = size(width, height, depth);
+    size_t new_size = size(width, height);
 
     if (new_size != data_size) {
       void *new_ptr = host_alloc(sizeof(T) * new_size);
 
       if (new_ptr) {
         size_t min_size = (new_size < data_size) ? new_size : data_size;
         for (size_t i = 0; i < min_size; i++) {
           ((T *)new_ptr)[i] = ((T *)host_pointer)[i];
         }
         for (size_t i = data_size; i < new_size; i++) {
           ((T *)new_ptr)[i] = T();
         }
       }
 
       host_and_device_free();
       host_pointer = new_ptr;
       assert(device_pointer == 0);
     }
 
     data_size = new_size;
     data_width = width;
     data_height = height;
-    data_depth = depth;
 
     return data();
   }
 
   /* Take over data from an existing array. */
   void steal_data(array<T> &from)
   {
     host_and_device_free();
 
     data_size = from.size();
     data_width = 0;
     data_height = 0;
-    data_depth = 0;
     host_pointer = from.steal_pointer();
     assert(device_pointer == 0);
   }
 
   /* Free device and host memory. */
   void free()
   {
     host_and_device_free();
 
     data_size = 0;
     data_width = 0;
     data_height = 0;
-    data_depth = 0;
     host_pointer = 0;
     modified = true;
     need_realloc_ = true;
     assert(device_pointer == 0);
   }
 
   void free_if_need_realloc(bool force_free)
   {
     if (need_realloc_ || force_free) {
       free();
     }
   }
 
   bool is_modified() const
   {
     return modified;
   }
 
   bool need_realloc()
   {
     return need_realloc_;
   }
 
   void tag_modified()
   {
     modified = true;
   }
 
   void tag_realloc()
   {
@@ -526,91 +521,91 @@ template<typename T> class device_vector : public device_memory {
   {
     if (!modified) {
       return;
     }
 
     copy_to_device();
   }
 
   void clear_modified()
   {
     modified = false;
     need_realloc_ = false;
   }
 
   void copy_from_device()
   {
     device_copy_from(0, data_width, (data_height == 0) ? 1 : data_height, sizeof(T));
   }
 
   void copy_from_device(const size_t y, const size_t w, size_t h)
   {
     device_copy_from(y, w, h, sizeof(T));
   }
 
   void zero_to_device()
   {
     device_zero();
   }
 
  protected:
-  size_t size(const size_t width, const size_t height, const size_t depth)
+  size_t size(const size_t width, const size_t height)
   {
-    return width * ((height == 0) ? 1 : height) * ((depth == 0) ? 1 : depth);
+    return width * ((height == 0) ? 1 : height);
   }
 };
 
 /* Device Sub Memory
  *
  * Pointer into existing memory. It is not allocated separately, but created
  * from an already allocated base memory. It is freed automatically when it
  * goes out of scope, which should happen before base memory is freed.
  *
  * NOTE: some devices require offset and size of the sub_ptr to be properly
  * aligned to device->mem_address_alingment(). */
 
 class device_sub_ptr {
  public:
   device_sub_ptr(device_memory &mem, const size_t offset, const size_t size);
   ~device_sub_ptr();
 
   device_ptr operator*() const
   {
     return ptr;
   }
 
  protected:
   /* No copying. */
   device_sub_ptr &operator=(const device_sub_ptr &);
 
   Device *device;
   device_ptr ptr;
 };
 
 /* Device Texture
  *
  * 2D or 3D image texture memory. */
 
 class device_texture : public device_memory {
  public:
   device_texture(Device *device,
                  const char *name,
                  const uint slot,
                  ImageDataType image_data_type,
                  InterpolationType interpolation,
                  ExtensionType extension);
   ~device_texture() override;
 
-  void *alloc(const size_t width, const size_t height, const size_t depth = 0);
+  void *alloc(const size_t width, const size_t height);
   void copy_to_device();
 
   uint slot = 0;
   TextureInfo info;
 
  protected:
-  size_t size(const size_t width, const size_t height, const size_t depth)
+  size_t size(const size_t width, const size_t height)
   {
-    return width * ((height == 0) ? 1 : height) * ((depth == 0) ? 1 : depth);
+    return width * ((height == 0) ? 1 : height);
   }
 };
 
 CCL_NAMESPACE_END


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

      : device_memory(device, name, type)
  {
    data_type = device_type_traits<T>::data_type;
    data_elements = device_type_traits<T>::num_elements;
    modified = true;
    need_realloc_ = true;

    assert(data_elements > 0);
  }

   * alloc() if it can be discarded. */
  T *resize(const size_t width, const size_t height = 0)
  {
    size_t new_size = size(width, height);

    if (new_size != data_size) {
      void *new_ptr = host_alloc(sizeof(T) * new_size);

      if (new_ptr) {
        size_t min_size = (new_size < data_size) ? new_size : data_size;
        for (size_t i = 0; i < min_size; i++) {
          ((T *)new_ptr)[i] = ((T *)host_pointer)[i];
        }
        for (size_t i = data_size; i < new_size; i++) {
          ((T *)new_ptr)[i] = T();
        }
      }

      host_and_device_free();
      host_pointer = new_ptr;
      assert(device_pointer == 0);
    }

    data_size = new_size;
    data_width = width;
    data_height = height;

    return data();
  }

  size_t size(const size_t width, const size_t height)
  {
    return width * ((height == 0) ? 1 : height);
  }

  size_t size(const size_t width, const size_t height)
  {
    return width * ((height == 0) ? 1 : height);
  }

```


## base: e6b3cc8:vk_command_builder.cc

commit e6b3cc8983295a4bfb095d37366ea07856a4f859 (2025-01-27): Vulkan: Device command builder
file: source/blender/gpu/vulkan/render_graph/vk_command_builder.cc

### The change
```
diff --git a/source/blender/gpu/vulkan/render_graph/vk_command_builder.cc b/source/blender/gpu/vulkan/render_graph/vk_command_builder.cc
index 9e4c7e4b3ba..2424eb97887 100644
--- a/source/blender/gpu/vulkan/render_graph/vk_command_builder.cc
+++ b/source/blender/gpu/vulkan/render_graph/vk_command_builder.cc
@@ -1,105 +1,108 @@
 /* SPDX-FileCopyrightText: 2024 Blender Authors
  *
  * SPDX-License-Identifier: GPL-2.0-or-later */
 
 /** \file
  * \ingroup gpu
  */
 
 #include "vk_command_builder.hh"
 #include "vk_backend.hh"
 #include "vk_render_graph.hh"
 #include "vk_to_string.hh"
 
 #include <sstream>
 
 namespace blender::gpu::render_graph {
 
 /* -------------------------------------------------------------------- */
 /** \name Build nodes
  * \{ */
 
 void VKCommandBuilder::build_nodes(VKRenderGraph &render_graph,
                                    VKCommandBufferInterface &command_buffer,
                                    Span<NodeHandle> node_handles)
 {
   groups_init(render_graph, node_handles);
   groups_extract_barriers(
       render_graph, node_handles, command_buffer.use_dynamic_rendering_local_read);
+}
 
-  command_buffer.begin_recording();
+void VKCommandBuilder::record_commands(VKRenderGraph &render_graph,
+                                       VKCommandBufferInterface &command_buffer,
+                                       Span<NodeHandle> node_handles)
+{
   groups_build_commands(render_graph, command_buffer, node_handles);
-  command_buffer.end_recording();
 }
 
 void VKCommandBuilder::groups_init(const VKRenderGraph &render_graph,
                                    Span<NodeHandle> node_handles)
 {
   group_nodes_.clear();
   IndexRange nodes_range = node_handles.index_range();
   while (!nodes_range.is_empty()) {
     IndexRange node_group = nodes_range.slice(0, 1);
     NodeHandle node_handle = node_handles[nodes_range.first()];
     const VKRenderGraphNode &node = render_graph.nodes_[node_handle];
     while (node_type_is_rendering(node.type) && node_group.size() < nodes_range.size()) {
       NodeHandle node_handle = node_handles[nodes_range[node_group.size()]];
       const VKRenderGraphNode &node = render_graph.nodes_[node_handle];
       if (!node_type_is_rendering(node.type) || node.type == VKNodeType::BEGIN_RENDERING) {
         break;
       }
       node_group = nodes_range.slice(0, node_group.size() + 1);
     }
 
     group_nodes_.append(node_group);
     nodes_range = nodes_range.drop_front(node_group.size());
   }
 }
 
 void VKCommandBuilder::groups_extract_barriers(VKRenderGraph &render_graph,
                                                Span<NodeHandle> node_handles,
                                                bool use_local_read)
 {
   barrier_list_.clear();
   vk_buffer_memory_barriers_.clear();
   vk_image_memory_barriers_.clear();
 
   LayeredImageTracker layered_tracker(*this);
 
   /* Extract barriers. */
   group_pre_barriers_.clear();
   group_post_barriers_.clear();
   node_pre_barriers_.resize(node_handles.size());
 
   /* Keep track of the post barriers that needs to be added. The pre barriers will be stored
-   * directly in `barrier_list_` but may not mingle with the pre barriers. Most barriers are group
-   * pre barriers. */
+   * directly in `barrier_list_` but may not mingle with the pre barriers. Most barriers are
+   * group pre barriers. */
   Vector<Barrier> post_barriers;
   /* Keep track of the node pre barriers that needs to be added. The pre barriers will be stored
    * directly in `barrier_list_` but may not mingle with the group barriers. */
   Vector<Barrier> node_pre_barriers;
 
   NodeHandle rendering_scope;
   bool rendering_active = false;
 
   for (const int64_t group_index : group_nodes_.index_range()) {
     /* Extract the pre-barriers of this group. */
     Barriers group_pre_barriers(barrier_list_.size(), 0);
     const GroupNodes &node_group = group_nodes_[group_index];
     for (const int64_t group_node_index : node_group) {
       NodeHandle node_handle = node_handles[group_node_index];
       VKRenderGraphNode &node = render_graph.nodes_[node_handle];
       Barrier barrier = {};
       build_pipeline_barriers(
           render_graph, node_handle, node.pipeline_stage_get(), layered_tracker, barrier);
       if (!barrier.is_empty()) {
 #if 0
         std::cout << __func__ << ": node_group=" << group_index
                   << ", node_group_range=" << node_group.first() << "-" << node_group.last()
                   << ", node_handle=" << node_handle << ", node_type=" << node.type
                   << ", debug_group=" << render_graph.full_debug_group(node_handle) << "\n";
         std::cout << __func__ << ": " << to_string_barrier(barrier);
 #endif
         barrier_list_.append(barrier);
       }
       /* Check for additional barriers when resuming rendering.
        *
@@ -130,62 +133,62 @@ void VKCommandBuilder::groups_extract_barriers(VKRenderGraph &render_graph,
         }
       }
 
       else if (rendering_active && !node_type_is_within_rendering(node.type)) {
         /* Suspend active rendering scope. */
         rendering_active = false;
 
         /* Any specific layout changes needs to be reverted, so the global resource state tracker
          * reflects the correct state. These barriers needs to be added as node post barriers.
          */
         Barrier barrier = {};
         layered_tracker.suspend(barrier, use_local_read);
         if (!barrier.is_empty()) {
           post_barriers.append(barrier);
         }
       }
 
       else if (!rendering_active && node_type_is_within_rendering(node.type)) {
         /* Resume rendering scope. */
         VKRenderGraphNode &rendering_node = render_graph.nodes_[rendering_scope];
         Barrier barrier = {};
         build_pipeline_barriers(render_graph,
                                 rendering_scope,
                                 rendering_node.pipeline_stage_get(),
                                 layered_tracker,
                                 barrier);
         if (!barrier.is_empty()) {
           barrier_list_.append(barrier);
         }
 
-        /* Resume layered tracking. Each layer that has an override will be transition back to the
-         * layer specific image layout. */
+        /* Resume layered tracking. Each layer that has an override will be transition back to
+         * the layer specific image layout. */
         barrier = {};
         layered_tracker.resume(barrier, use_local_read);
         if (!barrier.is_empty()) {
           barrier_list_.append(barrier);
         }
 
         rendering_active = true;
       }
 
       /* Extract pre barriers for nodes. */
       if (use_local_read && node_type_is_within_rendering(node.type) &&
           node_has_input_attachments(render_graph, node_handle))
       {
         Barrier barrier = {};
         build_pipeline_barriers(
             render_graph, node_handle, node.pipeline_stage_get(), layered_tracker, barrier, true);
         if (!barrier.is_empty()) {
           node_pre_barriers.append(barrier);
         }
       }
     }
     if (rendering_active) {
       /* Suspend layered image tracker. When active the next group will always be a compute/data
        * transfer group.
        *
        * Any specific layout changes needs to be reverted, so the global resource state tracker
        * reflects the correct state. These barriers needs to be added as node post barriers.
        */
       Barrier barrier = {};
       layered_tracker.suspend(barrier, use_local_read);


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

  LayeredImageTracker layered_tracker(*this);

  /* Extract barriers. */
  group_pre_barriers_.clear();
  group_post_barriers_.clear();
  node_pre_barriers_.resize(node_handles.size());

  /* Keep track of the post barriers that needs to be added. The pre barriers will be stored
   * directly in `barrier_list_` but may not mingle with the pre barriers. Most barriers are
   * group pre barriers. */
  Vector<Barrier> post_barriers;
  /* Keep track of the node pre barriers that needs to be added. The pre barriers will be stored
   * directly in `barrier_list_` but may not mingle with the group barriers. */
  Vector<Barrier> node_pre_barriers;

  NodeHandle rendering_scope;
  bool rendering_active = false;

  for (const int64_t group_index : group_nodes_.index_range()) {
    /* Extract the pre-barriers of this group. */
    Barriers group_pre_barriers(barrier_list_.size(), 0);
    const GroupNodes &node_group = group_nodes_[group_index];
    for (const int64_t group_node_index : node_group) {
      NodeHandle node_handle = node_handles[group_node_index];
      VKRenderGraphNode &node = render_graph.nodes_[node_handle];
      Barrier barrier = {};
      build_pipeline_barriers(
          render_graph, node_handle, node.pipeline_stage_get(), layered_tracker, barrier);
      if (!barrier.is_empty()) {
#if 0
        std::cout << __func__ << ": node_group=" << group_index
                  << ", node_group_range=" << node_group.first() << "-" << node_group.last()
                  << ", node_handle=" << node_handle << ", node_type=" << node.type
                  << ", debug_group=" << render_graph.full_debug_group(node_handle) << "\n";
        std::cout << __func__ << ": " << to_string_barrier(barrier);
#endif
        barrier_list_.append(barrier);
      }
      /* Check for additional barriers when resuming rendering.
       *
       * Between suspending rendering and resuming the state/layout of resources can change and
       * require additional barriers.
       */
      if (node.type == VKNodeType::BEGIN_RENDERING) {
        /* Begin rendering scope. */
        BLI_assert(!rendering_active);
        rendering_scope = node_handle;
        rendering_active = true;
        layered_tracker.begin(render_graph, node_handle);
      }

      else if (node.type == VKNodeType::END_RENDERING) {
        /* End rendering scope. */
        BLI_assert(rendering_active);
        rendering_scope = 0;
        rendering_active = false;

        /* Any specific layout changes needs to be reverted, so the global resource state tracker
         * reflects the correct state. These barriers needs to be added as node post barriers. We
         * assume that END_RENDERING is always the last node of a group. */
        Barrier barrier = {};
        layered_tracker.end(barrier, use_local_read);
        if (!barrier.is_empty()) {
          post_barriers.append(barrier);
        }
      }

      else if (rendering_active && !node_type_is_within_rendering(node.type)) {
        /* Suspend active rendering scope. */
        rendering_active = false;

        /* Any specific layout changes needs to be reverted, so the global resource state tracker
         * reflects the correct state. These barriers needs to be added as node post barriers.
         */
        Barrier barrier = {};
        layered_tracker.suspend(barrier, use_local_read);
        if (!barrier.is_empty()) {
          post_barriers.append(barrier);
        }
      }

      else if (!rendering_active && node_type_is_within_rendering(node.type)) {
        /* Resume rendering scope. */
        VKRenderGraphNode &rendering_node = render_graph.nodes_[rendering_scope];
        Barrier barrier = {};
        build_pipeline_barriers(render_graph,
                                rendering_scope,
                                rendering_node.pipeline_stage_get(),
                                layered_tracker,
                                barrier);
        if (!barrier.is_empty()) {
          barrier_list_.append(barrier);
        }

        /* Resume layered tracking. Each layer that has an override will be transition back to
         * the layer specific image layout. */
        barrier = {};
        layered_tracker.resume(barrier, use_local_read);
        if (!barrier.is_empty()) {
          barrier_list_.append(barrier);
        }

        rendering_active = true;
      }

      /* Extract pre barriers for nodes. */
      if (use_local_read && node_type_is_within_rendering(node.type) &&
          node_has_input_attachments(render_graph, node_handle))
      {
        Barrier barrier = {};
        build_pipeline_barriers(
            render_graph, node_handle, node.pipeline_stage_get(), layered_tracker, barrier, true);
        if (!barrier.is_empty()) {
          node_pre_barriers.append(barrier);
        }
      }
    }
    if (rendering_active) {
      /* Suspend layered image tracker. When active the next group will always be a compute/data
       * transfer group.
       *
       * Any specific layout changes needs to be reverted, so the global resource state tracker
       * reflects the correct state. These barriers needs to be added as node post barriers.
       */
      Barrier barrier = {};
      layered_tracker.suspend(barrier, use_local_read);
      if (!barrier.is_empty()) {
        post_barriers.append(barrier);
      }
      rendering_active = false;
    }

    /* Update the group pre and post barriers. Pre barriers are already stored in the
     * barrier_list_. The post barriers are appended after the pre barriers. */
    int64_t barrier_list_size = barrier_list_.size();
    group_pre_barriers_.append(group_pre_barriers.with_new_end(barrier_list_size));
    barrier_list_.extend(std::move(post_barriers));
    group_post_barriers_.append(
        IndexRange::from_begin_end(barrier_list_size, barrier_list_.size()));
    if (!node_pre_barriers.is_empty()) {
      barrier_list_size = barrier_list_.size();
      barrier_list_.extend(std::move(node_pre_barriers));
      /* Shift all node pre barrier references to the new location in the barrier_list_. */
      for (const int64_t group_node_index : node_group) {
        NodeHandle node_handle = node_handles[group_node_index];
        if (!node_pre_barriers_[node_handle].is_empty()) {
          node_pre_barriers_[node_handle].from_begin_size(
              node_pre_barriers_[node_handle].start() + barrier_list_size, 1);
        }
      }
    }
  }

      else if (!rendering_active && node_type_is_within_rendering(node.type)) {
        /* Resume rendering scope. */
        VKRenderGraphNode &rendering_node = render_graph.nodes_[rendering_scope];
        Barrier barrier = {};
        build_pipeline_barriers(render_graph,
                                rendering_scope,
                                rendering_node.pipeline_stage_get(),
                                layered_tracker,
                                barrier);
        if (!barrier.is_empty()) {
          barrier_list_.append(barrier);
        }

        /* Resume layered tracking. Each layer that has an override will be transition back to
         * the layer specific image layout. */
        barrier = {};
        layered_tracker.resume(barrier, use_local_read);
        if (!barrier.is_empty()) {
          barrier_list_.append(barrier);
        }

        rendering_active = true;
      }

```


## base: f5aaee3:userpref_ops.cc

commit f5aaee39d214c605b1bd85301e82c6342b19726a (2024-06-26): Extensions: prevent recursive file removal for corrupt repositories
file: source/blender/editors/space_userpref/userpref_ops.cc

### The change
```
diff --git a/source/blender/editors/space_userpref/userpref_ops.cc b/source/blender/editors/space_userpref/userpref_ops.cc
index 725c5aff6fb..7c961cb6ecd 100644
--- a/source/blender/editors/space_userpref/userpref_ops.cc
+++ b/source/blender/editors/space_userpref/userpref_ops.cc
@@ -635,60 +635,73 @@ static int preferences_extension_repo_remove_invoke(bContext *C,
   const char *confirm_text = remove_files ? IFACE_("Remove Repository & Files") :
                                             IFACE_("Remove Repository");
 
   return WM_operator_confirm_ex(
       C, op, nullptr, message.c_str(), confirm_text, ALERT_ICON_WARNING, true);
 }
 
 static int preferences_extension_repo_remove_exec(bContext *C, wmOperator *op)
 {
   const int index = RNA_int_get(op->ptr, "index");
   bool remove_files = RNA_boolean_get(op->ptr, "remove_files");
   bUserExtensionRepo *repo = static_cast<bUserExtensionRepo *>(
       BLI_findlink(&U.extension_repos, index));
   if (!repo) {
     return OPERATOR_CANCELLED;
   }
 
   Main *bmain = CTX_data_main(C);
   BKE_callback_exec_null(bmain, BKE_CB_EVT_EXTENSION_REPOS_UPDATE_PRE);
 
   if (remove_files) {
     if ((repo->flag & USER_EXTENSION_REPO_FLAG_USE_REMOTE_URL) == 0) {
       if (repo->source == USER_EXTENSION_REPO_SOURCE_SYSTEM) {
         /* The UI doesn't show this option, if it's accessed disallow it. */
         BKE_report(op->reports, RPT_WARNING, "Unable to remove files for \"System\" repositories");
         remove_files = false;
       }
     }
   }
 
+  if (remove_files) {
+    if (!BKE_preferences_extension_repo_module_is_valid(repo)) {
+      BKE_reportf(op->reports,
+                  RPT_WARNING,
+                  /* Account for it not being null terminated. */
+                  "Unable to remove files, the module name \"%.*s\" is invalid and "
+                  "could remove non-repository files",
+                  int(sizeof(repo->module)),
+                  repo->module);
+      remove_files = false;
+    }
+  }
+
   if (remove_files) {
     char dirpath[FILE_MAX];
     BKE_preferences_extension_repo_dirpath_get(repo, dirpath, sizeof(dirpath));
     if (dirpath[0] && BLI_is_dir(dirpath)) {
 
       /* Removing custom directories has the potential to remove user data
        * if users accidentally point this to their home directory or similar.
        * Even though the UI shows a warning, we better prevent any accidents
        * caused by recursive removal, see #119481.
        * Only check custom directories because the non-custom directory is always
        * a specific location under Blender's local extensions directory. */
       const bool recursive = (repo->flag & USER_EXTENSION_REPO_FLAG_USE_CUSTOM_DIRECTORY) == 0;
 
       /* Perform package manager specific clear operations,
        * needed when `recursive` is false so the empty directory can be removed.
        * If it's not empty there will be a warning that the directory couldn't be removed.
        * The user will have to do this manually which is good since unknown files
        * could be user data. */
       BKE_callback_exec_string(bmain, BKE_CB_EVT_EXTENSION_REPOS_FILES_CLEAR, dirpath);
 
       if (BLI_delete(dirpath, true, recursive) != 0) {
         BKE_reportf(op->reports,
                     RPT_WARNING,
                     "Unable to remove directory: %s",
                     errno ? strerror(errno) : "unknown");
       }
     }
   }
 
   BKE_preferences_extension_repo_remove(&U, repo);


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

  return WM_operator_confirm_ex(
      C, op, nullptr, message.c_str(), confirm_text, ALERT_ICON_WARNING, true);
}

static int preferences_extension_repo_remove_exec(bContext *C, wmOperator *op)
{
  const int index = RNA_int_get(op->ptr, "index");
  bool remove_files = RNA_boolean_get(op->ptr, "remove_files");
  bUserExtensionRepo *repo = static_cast<bUserExtensionRepo *>(
      BLI_findlink(&U.extension_repos, index));
  if (!repo) {
    return OPERATOR_CANCELLED;
  }

```


## base: 9992718:blender.cc

commit 9992718703dd8ae4a31c93665141a1dc9cb81b1c (2024-02-16): Cleanup: restore macro to avoid repetition for swapping values
file: source/blender/blenkernel/intern/blender.cc

### The change
```
diff --git a/source/blender/blenkernel/intern/blender.cc b/source/blender/blenkernel/intern/blender.cc
index f31efe1d26b..cb1d979979f 100644
--- a/source/blender/blenkernel/intern/blender.cc
+++ b/source/blender/blenkernel/intern/blender.cc
@@ -333,102 +333,106 @@ void BKE_blender_userdef_data_free(UserDef *userdef, bool clear_fonts)
     LISTBASE_FOREACH (uiFont *, font, &userdef->uifonts) {
       BLF_unload_id(font->blf_id);
     }
     BLF_default_set(-1);
   }
 
   BLI_freelistN(&userdef->autoexec_paths);
   BLI_freelistN(&userdef->script_directories);
   BLI_freelistN(&userdef->asset_libraries);
   BLI_freelistN(&userdef->extension_repos);
 
   BLI_freelistN(&userdef->uistyles);
   BLI_freelistN(&userdef->uifonts);
   BLI_freelistN(&userdef->themes);
 
 #undef U
 }
 
 /** \} */
 
 /* -------------------------------------------------------------------- */
 /** \name Blender Preferences (Application Templates)
  * \{ */
 
 void BKE_blender_userdef_app_template_data_swap(UserDef *userdef_a, UserDef *userdef_b)
 {
   /* TODO:
    * - various minor settings (add as needed).
    */
 
+#define VALUE_SWAP(id) \
+  { \
+    std::swap(userdef_a->id, userdef_b->id); \
+  }
+
 #define DATA_SWAP(id) \
   { \
     UserDef userdef_tmp; \
     memcpy(&(userdef_tmp.id), &(userdef_a->id), sizeof(userdef_tmp.id)); \
     memcpy(&(userdef_a->id), &(userdef_b->id), sizeof(userdef_tmp.id)); \
     memcpy(&(userdef_b->id), &(userdef_tmp.id), sizeof(userdef_tmp.id)); \
   } \
   ((void)0)
 
 #define FLAG_SWAP(id, ty, flags) \
   { \
     CHECK_TYPE(&(userdef_a->id), ty *); \
     const ty f = flags; \
     const ty a = userdef_a->id; \
     const ty b = userdef_b->id; \
     userdef_a->id = (userdef_a->id & ~f) | (b & f); \
     userdef_b->id = (userdef_b->id & ~f) | (a & f); \
   } \
   ((void)0)
 
-  std::swap(userdef_a->uistyles, userdef_b->uistyles);
-  std::swap(userdef_a->uifonts, userdef_b->uifonts);
-  std::swap(userdef_a->themes, userdef_b->themes);
-  std::swap(userdef_a->addons, userdef_b->addons);
-  std::swap(userdef_a->user_keymaps, userdef_b->user_keymaps);
-  std::swap(userdef_a->user_keyconfig_prefs, userdef_b->user_keyconfig_prefs);
+  VALUE_SWAP(uistyles);
+  VALUE_SWAP(uifonts);
+  VALUE_SWAP(themes);
+  VALUE_SWAP(addons);
+  VALUE_SWAP(user_keymaps);
+  VALUE_SWAP(user_keyconfig_prefs);
 
   DATA_SWAP(font_path_ui);
   DATA_SWAP(font_path_ui_mono);
   DATA_SWAP(keyconfigstr);
 
   DATA_SWAP(gizmo_flag);
   DATA_SWAP(app_flag);
 
   /* We could add others. */
   FLAG_SWAP(uiflag, int, USER_SAVE_PROMPT | USER_SPLASH_DISABLE | USER_SHOW_GIZMO_NAVIGATE);
 
   DATA_SWAP(ui_scale);
 
-#undef SWAP_TYPELESS
+#undef VALUE_SWAP
 #undef DATA_SWAP
-#undef LISTBASE_SWAP
 #undef FLAG_SWAP
 }
 
 void BKE_blender_userdef_app_template_data_set(UserDef *userdef)
 {
   BKE_blender_userdef_app_template_data_swap(&U, userdef);
   BKE_blender_userdef_data_free(userdef, true);
 }
 
 void BKE_blender_userdef_app_template_data_set_and_free(UserDef *userdef)
 {
   BKE_blender_userdef_app_template_data_set(userdef);
   MEM_freeN(userdef);
 }
 
 /** \} */
 
 /* -------------------------------------------------------------------- */
 /** \name Blender's AtExit
  *
  * \note Don't use MEM_mallocN so functions can be registered at any time.
  * \{ */
 
 static struct AtExitData {
   AtExitData *next;
 
   void (*func)(void *user_data);
   void *user_data;
 } *g_atexit = nullptr;
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

void BKE_blender_userdef_app_template_data_swap(UserDef *userdef_a, UserDef *userdef_b)
{
  /* TODO:
   * - various minor settings (add as needed).
   */

#define VALUE_SWAP(id) \
  { \
    std::swap(userdef_a->id, userdef_b->id); \
  }

#define DATA_SWAP(id) \
  { \
    UserDef userdef_tmp; \
    memcpy(&(userdef_tmp.id), &(userdef_a->id), sizeof(userdef_tmp.id)); \
    memcpy(&(userdef_a->id), &(userdef_b->id), sizeof(userdef_tmp.id)); \
    memcpy(&(userdef_b->id), &(userdef_tmp.id), sizeof(userdef_tmp.id)); \
  } \
  ((void)0)

#define FLAG_SWAP(id, ty, flags) \
  { \
    CHECK_TYPE(&(userdef_a->id), ty *); \
    const ty f = flags; \
    const ty a = userdef_a->id; \
    const ty b = userdef_b->id; \
    userdef_a->id = (userdef_a->id & ~f) | (b & f); \
    userdef_b->id = (userdef_b->id & ~f) | (a & f); \
  } \
  ((void)0)

  VALUE_SWAP(uistyles);
  VALUE_SWAP(uifonts);
  VALUE_SWAP(themes);
  VALUE_SWAP(addons);
  VALUE_SWAP(user_keymaps);
  VALUE_SWAP(user_keyconfig_prefs);

  DATA_SWAP(font_path_ui);
  DATA_SWAP(font_path_ui_mono);
  DATA_SWAP(keyconfigstr);

  DATA_SWAP(gizmo_flag);
  DATA_SWAP(app_flag);

  /* We could add others. */
  FLAG_SWAP(uiflag, int, USER_SAVE_PROMPT | USER_SPLASH_DISABLE | USER_SHOW_GIZMO_NAVIGATE);

  DATA_SWAP(ui_scale);

#undef VALUE_SWAP
#undef DATA_SWAP
#undef FLAG_SWAP
}

```


## base: b2653be:action.cc

commit b2653be057a86858a3ce9a892189a89278912a91 (2025-09-26): Anim: Place Pose Bone Gizmo at Custom Transform
file: source/blender/blenkernel/intern/action.cc

### The change
```
diff --git a/source/blender/blenkernel/intern/action.cc b/source/blender/blenkernel/intern/action.cc
index 4fe27af5a1b..08f33456219 100644
--- a/source/blender/blenkernel/intern/action.cc
+++ b/source/blender/blenkernel/intern/action.cc
@@ -1371,60 +1371,100 @@ void BKE_pose_ikparam_init(bPose *pose)
 
 /* only for real IK, not for auto-IK */
 static bool pose_channel_in_IK_chain(Object *ob, bPoseChannel *pchan, int level)
 {
   /* No need to check if constraint is active (has influence),
    * since all constraints with CONSTRAINT_IK_AUTO are active */
   LISTBASE_FOREACH (bConstraint *, con, &pchan->constraints) {
     if (con->type == CONSTRAINT_TYPE_KINEMATIC) {
       bKinematicConstraint *data = static_cast<bKinematicConstraint *>(con->data);
       if ((data->rootbone == 0) || (data->rootbone > level)) {
         if ((data->flag & CONSTRAINT_IK_AUTO) == 0) {
           return true;
         }
       }
     }
   }
   LISTBASE_FOREACH (Bone *, bone, &pchan->bone->childbase) {
     pchan = BKE_pose_channel_find_name(ob->pose, bone->name);
     if (pchan && pose_channel_in_IK_chain(ob, pchan, level + 1)) {
       return true;
     }
   }
   return false;
 }
 
 bool BKE_pose_channel_in_IK_chain(Object *ob, bPoseChannel *pchan)
 {
   return pose_channel_in_IK_chain(ob, pchan, 0);
 }
 
+static bool transform_follows_custom_tx(const bArmature *arm, const bPoseChannel *pchan)
+{
+  if (arm->flag & ARM_NO_CUSTOM) {
+    return false;
+  }
+
+  if (!pchan->custom || !pchan->custom_tx) {
+    return false;
+  }
+
+  return pchan->flag & POSE_TRANSFORM_AT_CUSTOM_TX;
+}
+
+void BKE_pose_channel_transform_orientation(const bArmature *arm,
+                                            const bPoseChannel *pose_bone,
+                                            float r_pose_orientation[3][3])
+{
+  if (!transform_follows_custom_tx(arm, pose_bone)) {
+    copy_m3_m4(r_pose_orientation, pose_bone->pose_mat);
+    return;
+  }
+
+  BLI_assert(pose_bone->custom_tx);
+
+  const bPoseChannel *custom_tx_bone = pose_bone->custom_tx;
+  copy_m3_m4(r_pose_orientation, custom_tx_bone->pose_mat);
+}
+
+void BKE_pose_channel_transform_location(const bArmature *arm,
+                                         const bPoseChannel *pose_bone,
+                                         float r_pose_space_pivot[3])
+{
+  if (!transform_follows_custom_tx(arm, pose_bone)) {
+    copy_v3_v3(r_pose_space_pivot, pose_bone->pose_mat[3]);
+    return;
+  }
+
+  copy_v3_v3(r_pose_space_pivot, pose_bone->custom_tx->pose_mat[3]);
+}
+
 void BKE_pose_channels_hash_ensure(bPose *pose)
 {
   if (!pose->chanhash) {
     pose->chanhash = BLI_ghash_str_new("make_pose_chan gh");
     LISTBASE_FOREACH (bPoseChannel *, pchan, &pose->chanbase) {
       BLI_ghash_insert(pose->chanhash, pchan->name, pchan);
     }
   }
 }
 
 void BKE_pose_channels_hash_free(bPose *pose)
 {
   if (pose->chanhash) {
     BLI_ghash_free(pose->chanhash, nullptr, nullptr);
     pose->chanhash = nullptr;
   }
 }
 
 static void pose_channels_remove_internal_links(Object *ob, bPoseChannel *unlinked_pchan)
 {
   LISTBASE_FOREACH (bPoseChannel *, pchan, &ob->pose->chanbase) {
     if (pchan->bbone_prev == unlinked_pchan) {
       pchan->bbone_prev = nullptr;
     }
     if (pchan->bbone_next == unlinked_pchan) {
       pchan->bbone_next = nullptr;
     }
     if (pchan->custom_tx == unlinked_pchan) {
       pchan->custom_tx = nullptr;
     }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

  return pose_channel_in_IK_chain(ob, pchan, 0);
}

static bool transform_follows_custom_tx(const bArmature *arm, const bPoseChannel *pchan)
{
  if (arm->flag & ARM_NO_CUSTOM) {
    return false;
  }

void BKE_pose_channel_transform_orientation(const bArmature *arm,
                                            const bPoseChannel *pose_bone,
                                            float r_pose_orientation[3][3])
{
  if (!transform_follows_custom_tx(arm, pose_bone)) {
    copy_m3_m4(r_pose_orientation, pose_bone->pose_mat);
    return;
  }

  BLI_assert(pose_bone->custom_tx);

  const bPoseChannel *custom_tx_bone = pose_bone->custom_tx;
  copy_m3_m4(r_pose_orientation, custom_tx_bone->pose_mat);
}

void BKE_pose_channel_transform_location(const bArmature *arm,
                                         const bPoseChannel *pose_bone,
                                         float r_pose_space_pivot[3])
{
  if (!transform_follows_custom_tx(arm, pose_bone)) {
    copy_v3_v3(r_pose_space_pivot, pose_bone->pose_mat[3]);
    return;
  }

  copy_v3_v3(r_pose_space_pivot, pose_bone->custom_tx->pose_mat[3]);
}

```


## base: 043d23e:curveprofile.cc

commit 043d23e9c637d59122161a8a2545dcd6231bcabd (2023-07-09): Cleanup: spelling of variable name
file: source/blender/blenkernel/intern/curveprofile.cc

### The change
```
diff --git a/source/blender/blenkernel/intern/curveprofile.cc b/source/blender/blenkernel/intern/curveprofile.cc
index a0b99f44cae..934ab2630ff 100644
--- a/source/blender/blenkernel/intern/curveprofile.cc
+++ b/source/blender/blenkernel/intern/curveprofile.cc
@@ -1002,65 +1002,65 @@ void BKE_curveprofile_update(CurveProfile *profile, const int update_flags)
         if (i == 0) {
           BKE_curveprofile_remove_point(profile, &points[1]);
         }
         else {
           BKE_curveprofile_remove_point(profile, &points[i]);
         }
         break; /* Assumes 1 deletion per update call is ok. */
       }
     }
   }
 
   /* Create the high resolution table for drawing and some evaluation functions. */
   curveprofile_make_table(profile);
 
   /* Store a table of samples for the segment locations for a preview and the table's user. */
   if (profile->segments_len > 0) {
     curveprofile_make_segments_table(profile);
   }
 }
 
 void BKE_curveprofile_evaluate_length_portion(const CurveProfile *profile,
                                               float length_portion,
                                               float *x_out,
                                               float *y_out)
 {
   const float total_length = curveprofile_total_length(profile);
   const float requested_length = length_portion * total_length;
 
   /* Find the last point along the path with a lower length portion than the input. */
   int i = 0;
-  float length_travelled = 0.0f;
-  while (length_travelled < requested_length) {
+  float length_traveled = 0.0f;
+  while (length_traveled < requested_length) {
     /* Check if we reached the last point before the final one. */
     if (i == BKE_curveprofile_table_size(profile) - 2) {
       break;
     }
     float new_length = curveprofile_distance_to_next_table_point(profile, i);
-    if (length_travelled + new_length >= requested_length) {
+    if (length_traveled + new_length >= requested_length) {
       break;
     }
-    length_travelled += new_length;
+    length_traveled += new_length;
     i++;
   }
 
   /* Now travel the remaining distance of length portion down the path to the next point and
    * find the location where we stop. */
   float distance_to_next_point = curveprofile_distance_to_next_table_point(profile, i);
-  float lerp_factor = (requested_length - length_travelled) / distance_to_next_point;
+  float lerp_factor = (requested_length - length_traveled) / distance_to_next_point;
 
 #ifdef DEBUG_CURVEPROFILE_EVALUATE
   printf("CURVEPROFILE EVALUATE\n");
   printf("  length portion input: %f\n", double(length_portion));
   printf("  requested path length: %f\n", double(requested_length));
   printf("  distance to next point: %f\n", double(distance_to_next_point));
-  printf("  length travelled: %f\n", double(length_travelled));
+  printf("  length traveled: %f\n", double(length_traveled));
   printf("  lerp-factor: %f\n", double(lerp_factor));
   printf("  ith point (%f, %f)\n", double(profile->path[i].x), double(profile->path[i].y));
   printf("  next point(%f, %f)\n", double(profile->path[i + 1].x), double(profile->path[i + 1].y));
 #endif
 
   *x_out = interpf(profile->table[i].x, profile->table[i + 1].x, lerp_factor);
   *y_out = interpf(profile->table[i].y, profile->table[i + 1].y, lerp_factor);
 }
 
 /** \} */


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

void BKE_curveprofile_evaluate_length_portion(const CurveProfile *profile,
                                              float length_portion,
                                              float *x_out,
                                              float *y_out)
{
  const float total_length = curveprofile_total_length(profile);
  const float requested_length = length_portion * total_length;

  /* Find the last point along the path with a lower length portion than the input. */
  int i = 0;
  float length_traveled = 0.0f;
  while (length_traveled < requested_length) {
    /* Check if we reached the last point before the final one. */
    if (i == BKE_curveprofile_table_size(profile) - 2) {
      break;
    }
    float new_length = curveprofile_distance_to_next_table_point(profile, i);
    if (length_traveled + new_length >= requested_length) {
      break;
    }
    length_traveled += new_length;
    i++;
  }

  /* Now travel the remaining distance of length portion down the path to the next point and
   * find the location where we stop. */
  float distance_to_next_point = curveprofile_distance_to_next_table_point(profile, i);
  float lerp_factor = (requested_length - length_traveled) / distance_to_next_point;

#ifdef DEBUG_CURVEPROFILE_EVALUATE
  printf("CURVEPROFILE EVALUATE\n");
  printf("  length portion input: %f\n", double(length_portion));
  printf("  requested path length: %f\n", double(requested_length));
  printf("  distance to next point: %f\n", double(distance_to_next_point));
  printf("  length traveled: %f\n", double(length_traveled));
  printf("  lerp-factor: %f\n", double(lerp_factor));
  printf("  ith point (%f, %f)\n", double(profile->path[i].x), double(profile->path[i].y));
  printf("  next point(%f, %f)\n", double(profile->path[i + 1].x), double(profile->path[i + 1].y));
#endif

  *x_out = interpf(profile->table[i].x, profile->table[i + 1].x, lerp_factor);
  *y_out = interpf(profile->table[i].y, profile->table[i + 1].y, lerp_factor);
}

```


## base: 8c846cc:BPy_Convert.cpp

commit 8c846cccd6bdfd3e90a695fabbf05f53e5466a57 (2020-11-09): Cleanup: clang-format
file: source/blender/freestyle/intern/python/BPy_Convert.cpp

### The change
```
diff --git a/source/blender/freestyle/intern/python/BPy_Convert.cpp b/source/blender/freestyle/intern/python/BPy_Convert.cpp
index 818f9cab429..f1d7a242a93 100644
--- a/source/blender/freestyle/intern/python/BPy_Convert.cpp
+++ b/source/blender/freestyle/intern/python/BPy_Convert.cpp
@@ -391,137 +391,142 @@ PyObject *BPy_CurvePoint_from_CurvePoint(CurvePoint &cp)
   ((BPy_CurvePoint *)py_cp)->cp = new CurvePoint(cp);
   ((BPy_CurvePoint *)py_cp)->py_if0D.if0D = ((BPy_CurvePoint *)py_cp)->cp;
   ((BPy_CurvePoint *)py_cp)->py_if0D.borrowed = false;
   return py_cp;
 }
 
 PyObject *BPy_directedViewEdge_from_directedViewEdge(ViewVertex::directedViewEdge &dve)
 {
   PyObject *py_dve = PyTuple_New(2);
   PyTuple_SET_ITEMS(
       py_dve, BPy_ViewEdge_from_ViewEdge(*(dve.first)), PyBool_from_bool(dve.second));
   return py_dve;
 }
 
 //==============================
 // Iterators
 //==============================
 
 PyObject *BPy_AdjacencyIterator_from_AdjacencyIterator(AdjacencyIterator &a_it)
 {
   PyObject *py_a_it = AdjacencyIterator_Type.tp_new(&AdjacencyIterator_Type, nullptr, nullptr);
   ((BPy_AdjacencyIterator *)py_a_it)->a_it = new AdjacencyIterator(a_it);
   ((BPy_AdjacencyIterator *)py_a_it)->py_it.it = ((BPy_AdjacencyIterator *)py_a_it)->a_it;
   ((BPy_AdjacencyIterator *)py_a_it)->at_start = true;
   return py_a_it;
 }
 
 PyObject *BPy_Interface0DIterator_from_Interface0DIterator(Interface0DIterator &if0D_it,
                                                            bool reversed)
 {
-  PyObject *py_if0D_it = Interface0DIterator_Type.tp_new(&Interface0DIterator_Type, nullptr, nullptr);
+  PyObject *py_if0D_it = Interface0DIterator_Type.tp_new(
+      &Interface0DIterator_Type, nullptr, nullptr);
   ((BPy_Interface0DIterator *)py_if0D_it)->if0D_it = new Interface0DIterator(if0D_it);
   ((BPy_Interface0DIterator *)py_if0D_it)->py_it.it =
       ((BPy_Interface0DIterator *)py_if0D_it)->if0D_it;
   ((BPy_Interface0DIterator *)py_if0D_it)->at_start = true;
   ((BPy_Interface0DIterator *)py_if0D_it)->reversed = reversed;
   return py_if0D_it;
 }
 
 PyObject *BPy_CurvePointIterator_from_CurvePointIterator(CurveInternal::CurvePointIterator &cp_it)
 {
   PyObject *py_cp_it = CurvePointIterator_Type.tp_new(&CurvePointIterator_Type, nullptr, nullptr);
   ((BPy_CurvePointIterator *)py_cp_it)->cp_it = new CurveInternal::CurvePointIterator(cp_it);
   ((BPy_CurvePointIterator *)py_cp_it)->py_it.it = ((BPy_CurvePointIterator *)py_cp_it)->cp_it;
   return py_cp_it;
 }
 
 PyObject *BPy_StrokeVertexIterator_from_StrokeVertexIterator(
     StrokeInternal::StrokeVertexIterator &sv_it, bool reversed)
 {
-  PyObject *py_sv_it = StrokeVertexIterator_Type.tp_new(&StrokeVertexIterator_Type, nullptr, nullptr);
+  PyObject *py_sv_it = StrokeVertexIterator_Type.tp_new(
+      &StrokeVertexIterator_Type, nullptr, nullptr);
   ((BPy_StrokeVertexIterator *)py_sv_it)->sv_it = new StrokeInternal::StrokeVertexIterator(sv_it);
   ((BPy_StrokeVertexIterator *)py_sv_it)->py_it.it = ((BPy_StrokeVertexIterator *)py_sv_it)->sv_it;
   ((BPy_StrokeVertexIterator *)py_sv_it)->at_start = true;
   ((BPy_StrokeVertexIterator *)py_sv_it)->reversed = reversed;
   return py_sv_it;
 }
 
 PyObject *BPy_SVertexIterator_from_SVertexIterator(ViewEdgeInternal::SVertexIterator &sv_it)
 {
   PyObject *py_sv_it = SVertexIterator_Type.tp_new(&SVertexIterator_Type, nullptr, nullptr);
   ((BPy_SVertexIterator *)py_sv_it)->sv_it = new ViewEdgeInternal::SVertexIterator(sv_it);
   ((BPy_SVertexIterator *)py_sv_it)->py_it.it = ((BPy_SVertexIterator *)py_sv_it)->sv_it;
   return py_sv_it;
 }
 
 PyObject *BPy_orientedViewEdgeIterator_from_orientedViewEdgeIterator(
     ViewVertexInternal::orientedViewEdgeIterator &ove_it, bool reversed)
 {
-  PyObject *py_ove_it = orientedViewEdgeIterator_Type.tp_new(&orientedViewEdgeIterator_Type, nullptr, nullptr);
+  PyObject *py_ove_it = orientedViewEdgeIterator_Type.tp_new(
+      &orientedViewEdgeIterator_Type, nullptr, nullptr);
   ((BPy_orientedViewEdgeIterator *)py_ove_it)->ove_it =
       new ViewVertexInternal::orientedViewEdgeIterator(ove_it);
   ((BPy_orientedViewEdgeIterator *)py_ove_it)->py_it.it =
       ((BPy_orientedViewEdgeIterator *)py_ove_it)->ove_it;
   ((BPy_orientedViewEdgeIterator *)py_ove_it)->at_start = true;
   ((BPy_orientedViewEdgeIterator *)py_ove_it)->reversed = reversed;
   return py_ove_it;
 }
 
 PyObject *BPy_ViewEdgeIterator_from_ViewEdgeIterator(ViewEdgeInternal::ViewEdgeIterator &ve_it)
 {
   PyObject *py_ve_it = ViewEdgeIterator_Type.tp_new(&ViewEdgeIterator_Type, nullptr, nullptr);
   ((BPy_ViewEdgeIterator *)py_ve_it)->ve_it = new ViewEdgeInternal::ViewEdgeIterator(ve_it);
   ((BPy_ViewEdgeIterator *)py_ve_it)->py_it.it = ((BPy_ViewEdgeIterator *)py_ve_it)->ve_it;
   return py_ve_it;
 }
 
 PyObject *BPy_ChainingIterator_from_ChainingIterator(ChainingIterator &c_it)
 {
   PyObject *py_c_it = ChainingIterator_Type.tp_new(&ChainingIterator_Type, nullptr, nullptr);
   ((BPy_ChainingIterator *)py_c_it)->c_it = new ChainingIterator(c_it);
   ((BPy_ChainingIterator *)py_c_it)->py_ve_it.py_it.it = ((BPy_ChainingIterator *)py_c_it)->c_it;
   return py_c_it;
 }
 
 PyObject *BPy_ChainPredicateIterator_from_ChainPredicateIterator(ChainPredicateIterator &cp_it)
 {
-  PyObject *py_cp_it = ChainPredicateIterator_Type.tp_new(&ChainPredicateIterator_Type, nullptr, nullptr);
+  PyObject *py_cp_it = ChainPredicateIterator_Type.tp_new(
+      &ChainPredicateIterator_Type, nullptr, nullptr);
   ((BPy_ChainPredicateIterator *)py_cp_it)->cp_it = new ChainPredicateIterator(cp_it);
   ((BPy_ChainPredicateIterator *)py_cp_it)->py_c_it.py_ve_it.py_it.it =
       ((BPy_ChainPredicateIterator *)py_cp_it)->cp_it;
   return py_cp_it;
 }
 
 PyObject *BPy_ChainSilhouetteIterator_from_ChainSilhouetteIterator(ChainSilhouetteIterator &cs_it)
 {
-  PyObject *py_cs_it = ChainSilhouetteIterator_Type.tp_new(&ChainSilhouetteIterator_Type, nullptr, nullptr);
+  PyObject *py_cs_it = ChainSilhouetteIterator_Type.tp_new(
+      &ChainSilhouetteIterator_Type, nullptr, nullptr);
   ((BPy_ChainSilhouetteIterator *)py_cs_it)->cs_it = new ChainSilhouetteIterator(cs_it);
   ((BPy_ChainSilhouetteIterator *)py_cs_it)->py_c_it.py_ve_it.py_it.it =
       ((BPy_ChainSilhouetteIterator *)py_cs_it)->cs_it;
   return py_cs_it;
 }
 
 //==============================
 // Python => C++
 //==============================
 
 bool bool_from_PyBool(PyObject *b)
 {
   return PyObject_IsTrue(b) != 0;
 }
 
 IntegrationType IntegrationType_from_BPy_IntegrationType(PyObject *obj)
 {
   return static_cast<IntegrationType>(PyLong_AsLong(obj));
 }
 
 Stroke::MediumType MediumType_from_BPy_MediumType(PyObject *obj)
 {
   return static_cast<Stroke::MediumType>(PyLong_AsLong(obj));
 }
 
 Nature::EdgeNature EdgeNature_from_BPy_Nature(PyObject *obj)
 {
   return static_cast<Nature::EdgeNature>(PyLong_AsLong(obj));
 }
 

```


## base: 17aca68:GHOST_WindowWayland.cc

commit 17aca6814642a0c1fa9fedd07f31a6ef1d3245dd (2023-12-18): Cleanup: tweaks to Wayland scale updating for new windows
file: intern/ghost/intern/GHOST_WindowWayland.cc

### The change
```
diff --git a/intern/ghost/intern/GHOST_WindowWayland.cc b/intern/ghost/intern/GHOST_WindowWayland.cc
index 22dd700a000..a1e2841b4e0 100644
--- a/intern/ghost/intern/GHOST_WindowWayland.cc
+++ b/intern/ghost/intern/GHOST_WindowWayland.cc
@@ -2317,190 +2317,183 @@ GHOST_TSuccess GHOST_WindowWayland::notify_decor_redraw()
 
 void GHOST_WindowWayland::outputs_changed_update_scale_tag()
 {
 #ifdef USE_EVENT_BACKGROUND_THREAD
 
   /* NOTE: if deferring causes problems, it could be isolated to the first scale initialization
    * See: #GWL_WindowFrame::is_scale_init. */
   gwl_window_pending_actions_tag(window_, PENDING_OUTPUT_SCALE_UPDATE_DEFERRED);
 #else
   outputs_changed_update_scale();
 #endif
 }
 
 bool GHOST_WindowWayland::outputs_changed_update_scale()
 {
 #ifdef USE_EVENT_BACKGROUND_THREAD
   if (system_->main_thread_id != std::this_thread::get_id()) {
     gwl_window_pending_actions_tag(window_, PENDING_OUTPUT_SCALE_UPDATE);
     return false;
   }
 #endif
   int fractional_scale_next = -1;
   int fractional_scale_from_output = 0;
 
   int scale_next = outputs_max_scale_or_default(outputs_get(), 0, &fractional_scale_from_output);
 
   if (UNLIKELY(scale_next == 0)) {
     return false;
   }
 
-  if (window_->wp.fractional_scale_handle) {
 #ifdef USE_EVENT_BACKGROUND_THREAD
-    std::lock_guard lock_frame_guard{window_->frame_pending_mutex};
+  std::lock_guard lock_frame_guard{window_->frame_pending_mutex};
 #endif
+
+  if (window_->wp.fractional_scale_handle) {
     /* Let the #wp_fractional_scale_v1_listener::preferred_scale callback handle
      * changes to the windows scale. */
     if (window_->frame_pending.fractional_scale_preferred != 0) {
       fractional_scale_next = window_->frame_pending.fractional_scale_preferred;
       scale_next = fractional_scale_next / FRACTIONAL_DENOMINATOR;
     }
   }
 
   if (fractional_scale_next == -1) {
     fractional_scale_next = fractional_scale_from_output;
     scale_next = fractional_scale_next / FRACTIONAL_DENOMINATOR;
   }
 
   bool changed = false;
 
-#ifdef USE_EVENT_BACKGROUND_THREAD
-  std::lock_guard lock_frame_guard{window_->frame_pending_mutex};
-#endif
-
-  bool force_frame_update = false;
-
-  bool is_fractional_prev = window_->frame.fractional_scale != 0;
+  const bool is_fractional_prev = window_->frame.fractional_scale != 0;
   const bool is_fractional_next = (fractional_scale_next % FRACTIONAL_DENOMINATOR) != 0;
 
   /* When non-fractional, never use fractional scaling! */
   window_->frame_pending.fractional_scale = is_fractional_next ? fractional_scale_next : 0;
   window_->frame_pending.buffer_scale = is_fractional_next ?
                                             1 :
                                             fractional_scale_next / FRACTIONAL_DENOMINATOR;
 
-  int fractional_scale_prev = window_->frame.fractional_scale ?
-                                  window_->frame.fractional_scale :
-                                  window_->frame.buffer_scale * FRACTIONAL_DENOMINATOR;
-  int scale_prev = fractional_scale_prev / FRACTIONAL_DENOMINATOR;
-  bool do_frame_resize = true;
+  const int fractional_scale_prev = window_->frame.fractional_scale ?
+                                        window_->frame.fractional_scale :
+                                        window_->frame.buffer_scale * FRACTIONAL_DENOMINATOR;
+  const int scale_prev = fractional_scale_prev / FRACTIONAL_DENOMINATOR;
+
+  /* Resizing implies updating. */
+  bool do_frame_resize = false;
+  bool do_frame_update = false;
 
   if (window_->frame_pending.is_scale_init == false) {
     window_->frame_pending.is_scale_init = true;
 
     /* NOTE(@ideasman42): Needed because new windows are created at their previous pixel-dimensions
      * as the window doesn't save it's DPI. Restore the window size under the assumption it's
      * opening on the same monitor so a window keeps it's previous size on a users system.
      *
      * To support anything more sophisticated, windows would need to be created with a scale
      * argument (representing the scale used when the window was stored, for e.g.). */
 
 #ifdef WITH_GHOST_WAYLAND_LIBDECOR
     if (use_libdecor) {
       /* LIBDECOR needs it's own logic, failing to do this causes the window border
        * not to follow the GHOST window on startup - with multiple monitors,
        * each with different fractional scale, see: #109194.
        *
        * Note that the window will show larger, then resize to be smaller soon
        * after opening, this would be nice to avoid but but would require DPI
        * to be stored in the window (as noted above). */
       int size_next[2] = {0, 0};
       int size_orig[2] = {0, 0};
 
       /* Leave `window_->frame_pending` as-is, only change the window frame. */
       for (size_t i = 0; i < ARRAY_SIZE(window_->frame_pending.size); i++) {
         const int value = size_next[i] ? window_->frame_pending.size[i] : window_->frame.size[i];
         size_orig[i] = value;
         if (is_fractional_prev || is_fractional_next) {
           size_next[i] = lroundf((value * double(FRACTIONAL_DENOMINATOR)) /
                                  double(fractional_scale_next));
         }
         else {
           size_next[i] = value / scale_prev;
         }
         if (window_->frame_pending.buffer_scale > 1) {
           gwl_round_int_by(&size_next[i], window_->frame_pending.buffer_scale);
         }
       }
 
       if (size_orig[0] != size_next[0] || size_orig[1] != size_next[1]) {
         GWL_LibDecor_Window &decor = *window_->libdecor;
         libdecor_state *state = libdecor_state_new(UNPACK2(size_next));
         libdecor_frame_commit(decor.frame, state, nullptr);
         libdecor_state_free(state);
       }
-
-      do_frame_resize = false;
-
-      force_frame_update = true;
     }
-    else
 #endif /* WITH_GHOST_WAYLAND_LIBDECOR */
+    /* Leave `window_->frame_pending` as-is, so changes are detected and updates are applied. */
+    do_frame_resize = false;
+    do_frame_update = true;
+  }
+  else {
+    /* Test if the scale changed. */
+    if ((fractional_scale_prev != fractional_scale_next) ||
+        (window_->frame_pending.buffer_scale != window_->frame.buffer_scale))
     {
-      is_fractional_prev = is_fractional_next;
-      scale_prev = scale_next;
-      fractional_scale_prev = fractional_scale_next;
-
-      /* Leave `window_->frame_pending` as-is, so changes are detected and updates are applied. */
-      force_frame_update = true;
+      do_frame_resize = true;
     }
   }
 
-  if ((fractional_scale_prev != fractional_scale_next) ||
-      (window_->frame_pending.buffer_scale != window_->frame.buffer_scale) ||
-      (force_frame_update == true))
-  {
+  if (do_frame_resize) {
     /* Resize the window failing to do so results in severe flickering with a
      * multi-monitor setup when multiple monitors have different scales.
      *
      * NOTE: some flickering is still possible even when resizing this
      * happens when dragging the right hand side of the title-bar in KDE
      * as expanding changed the size on the RHS, this may be up to the compositor to fix. */
-    if (do_frame_resize) {
-      for (size_t i = 0; i < ARRAY_SIZE(window_->frame_pending.size); i++) {
-        const int value = window_->frame_pending.size[i] ? window_->frame_pending.size[i] :
-                                                           window_->frame.size[i];
-        if (is_fractional_prev || is_fractional_next) {
-          window_->frame_pending.size[i] = lroundf(
-              (value * (double(fractional_scale_next)) / double(fractional_scale_prev)));
-        }
-        else {
-          window_->frame_pending.size[i] = (value * scale_next) / scale_prev;
-        }
-        if (window_->frame_pending.buffer_scale > 1) {
-          gwl_round_int_by(&window_->frame_pending.size[i], window_->frame_pending.buffer_scale);
-        }
+    for (size_t i = 0; i < ARRAY_SIZE(window_->frame_pending.size); i++) {
+      const int value = window_->frame_pending.size[i] ? window_->frame_pending.size[i] :
+                                                         window_->frame.size[i];
+      if (is_fractional_prev || is_fractional_next) {
+        window_->frame_pending.size[i] = lroundf((value * double(fractional_scale_next)) /
+                                                 double(fractional_scale_prev));
+      }
+      else {
+        window_->frame_pending.size[i] = (value * scale_next) / scale_prev;
+      }
+      if (window_->frame_pending.buffer_scale > 1) {
+        gwl_round_int_by(&window_->frame_pending.size[i], window_->frame_pending.buffer_scale);
       }
     }
+    do_frame_update = true;
+  }
 
+  if (do_frame_update) {
     gwl_window_frame_update_from_pending_no_lock(window_);
-
     changed = true;
   }
 
   return changed;
 }
 
 bool GHOST_WindowWayland::outputs_enter(GWL_Output *output)
 {
   std::vector<GWL_Output *> &outputs = window_->outputs;
   auto it = std::find(outputs.begin(), outputs.end(), output);
   if (it != outputs.end()) {
     return false;
   }
   outputs.push_back(output);
   return true;
 }
 
 bool GHOST_WindowWayland::outputs_leave(GWL_Output *output)
 {
   std::vector<GWL_Output *> &outputs = window_->outputs;
   auto it = std::find(outputs.begin(), outputs.end(), output);
   if (it == outputs.end()) {
     return false;
   }
   outputs.erase(it);
   return true;
 }
 
 #ifdef USE_EVENT_BACKGROUND_THREAD
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

      new GHOST_Event(system_->getMilliSeconds(), GHOST_kEventWindowUpdateDecor, this));
}

/** \} */

/* -------------------------------------------------------------------- */
/** \name Public WAYLAND Utility Functions
 *
 * Functionality only used for the WAYLAND implementation.
 * \{ */

void GHOST_WindowWayland::outputs_changed_update_scale_tag()
{
#ifdef USE_EVENT_BACKGROUND_THREAD

  /* NOTE: if deferring causes problems, it could be isolated to the first scale initialization
   * See: #GWL_WindowFrame::is_scale_init. */
  gwl_window_pending_actions_tag(window_, PENDING_OUTPUT_SCALE_UPDATE_DEFERRED);
#else
  outputs_changed_update_scale();
#endif
}

bool GHOST_WindowWayland::outputs_changed_update_scale()
{
#ifdef USE_EVENT_BACKGROUND_THREAD
  if (system_->main_thread_id != std::this_thread::get_id()) {
    gwl_window_pending_actions_tag(window_, PENDING_OUTPUT_SCALE_UPDATE);
    return false;
  }

     * argument (representing the scale used when the window was stored, for e.g.). */

#ifdef WITH_GHOST_WAYLAND_LIBDECOR
    if (use_libdecor) {
      /* LIBDECOR needs it's own logic, failing to do this causes the window border
       * not to follow the GHOST window on startup - with multiple monitors,
       * each with different fractional scale, see: #109194.
       *
       * Note that the window will show larger, then resize to be smaller soon
       * after opening, this would be nice to avoid but but would require DPI
       * to be stored in the window (as noted above). */
      int size_next[2] = {0, 0};
      int size_orig[2] = {0, 0};

      /* Leave `window_->frame_pending` as-is, only change the window frame. */
      for (size_t i = 0; i < ARRAY_SIZE(window_->frame_pending.size); i++) {
        const int value = size_next[i] ? window_->frame_pending.size[i] : window_->frame.size[i];
        size_orig[i] = value;
        if (is_fractional_prev || is_fractional_next) {
          size_next[i] = lroundf((value * double(FRACTIONAL_DENOMINATOR)) /
                                 double(fractional_scale_next));
        }
        else {
          size_next[i] = value / scale_prev;
        }
        if (window_->frame_pending.buffer_scale > 1) {
          gwl_round_int_by(&size_next[i], window_->frame_pending.buffer_scale);
        }
      }

      if (size_orig[0] != size_next[0] || size_orig[1] != size_next[1]) {
        GWL_LibDecor_Window &decor = *window_->libdecor;
        libdecor_state *state = libdecor_state_new(UNPACK2(size_next));
        libdecor_frame_commit(decor.frame, state, nullptr);
        libdecor_state_free(state);
      }
    }

```


## base: de13d0a:Silhouette.h

commit de13d0a80c3cb6a7445245b2999a29fe70e49953 (2019-02-18): doxygen: add newline after \file
file: source/blender/freestyle/intern/view_map/Silhouette.h

### The change
```
diff --git a/source/blender/freestyle/intern/view_map/Silhouette.h b/source/blender/freestyle/intern/view_map/Silhouette.h
index b0b1f198c21..8005203072d 100644
--- a/source/blender/freestyle/intern/view_map/Silhouette.h
+++ b/source/blender/freestyle/intern/view_map/Silhouette.h
@@ -1,51 +1,52 @@
 /*
  * This program is free software; you can redistribute it and/or
  * modify it under the terms of the GNU General Public License
  * as published by the Free Software Foundation; either version 2
  * of the License, or (at your option) any later version.
  *
  * This program is distributed in the hope that it will be useful,
  * but WITHOUT ANY WARRANTY; without even the implied warranty of
  * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
  * GNU General Public License for more details.
  *
  * You should have received a copy of the GNU General Public License
  * along with this program; if not, write to the Free Software Foundation,
  * Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
  */
 
 #ifndef __FREESTYLE_SILHOUETTE_H__
 #define __FREESTYLE_SILHOUETTE_H__
 
-/** \file \ingroup freestyle
- *  \brief Classes to define a silhouette structure
+/** \file
+ * \ingroup freestyle
+ * \brief Classes to define a silhouette structure
  */
 
 #include <float.h>
 #include <iostream>
 #include <set>
 #include <string>
 #include <vector>
 
 #include "Interface0D.h"
 #include "Interface1D.h"
 
 #include "../geometry/BBox.h"
 #include "../geometry/Geom.h"
 #include "../geometry/Polygon.h"
 
 #include "../scene_graph/FrsMaterial.h"
 
 #include "../system/Exception.h"
 #include "../system/FreestyleConfig.h"
 
 #include "../winged_edge/Curvature.h"
 
 #ifdef WITH_CXX_GUARDEDALLOC
 #include "MEM_guardedalloc.h"
 #endif
 
 using namespace std;
 
 namespace Freestyle {
 

```


## base: d13540f:usd_capi_export.cc

commit d13540fe7d60a32d80659b42e63bf3cb5644b075 (2025-07-30): Cleanup: rename locked interface setting functions
file: source/blender/io/usd/intern/usd_capi_export.cc

### The change
```
diff --git a/source/blender/io/usd/intern/usd_capi_export.cc b/source/blender/io/usd/intern/usd_capi_export.cc
index 98d9616c0a0..ff0cd288959 100644
--- a/source/blender/io/usd/intern/usd_capi_export.cc
+++ b/source/blender/io/usd/intern/usd_capi_export.cc
@@ -590,61 +590,61 @@ pxr::UsdStageRefPtr export_to_stage(const USDExportParams &params,
 
   if (params.use_instancing) {
     process_scene_graph_instances(params, usd_stage);
   }
 
   call_export_hooks(usd_stage, depsgraph, params.worker_status->reports);
 
   worker_status->progress = 0.88f;
   worker_status->do_update = true;
 
   /* Finish up by going back to the keyframe that was current before we started. */
   if (scene->r.cfra != orig_frame) {
     scene->r.cfra = orig_frame;
     BKE_scene_graph_update_for_newframe(depsgraph);
   }
 
   worker_status->progress = 0.9f;
   worker_status->do_update = true;
 
   return usd_stage;
 }
 
 static void export_startjob(void *customdata, wmJobWorkerStatus *worker_status)
 {
   ExportJobData *data = static_cast<ExportJobData *>(customdata);
   data->export_ok = false;
   data->start_time = timeit::Clock::now();
 
   G.is_rendering = true;
   if (data->wm) {
-    WM_set_locked_interface(data->wm, true);
+    WM_locked_interface_set(data->wm, true);
   }
   G.is_break = false;
 
   worker_status->progress = 0.01f;
   worker_status->do_update = true;
 
   /* Evaluate the depsgraph for exporting.
    *
    * Note that, unlike with its building, this is expected to be safe to perform from worker
    * thread, since UI is locked during export, so there should not be any more changes in the Main
    * original data concurrently done from the main thread at this point. All necessary (deferred)
    * changes are expected to have been triggered and processed during depsgraph building in
    * #USD_export. */
   BKE_scene_graph_update_tagged(data->depsgraph, data->bmain);
 
   worker_status->progress = 0.1f;
   worker_status->do_update = true;
   data->params.worker_status = worker_status;
 
   pxr::UsdStageRefPtr usd_stage = export_to_stage(
       data->params, data->depsgraph, data->unarchived_filepath);
   if (!usd_stage) {
     /* This happens when the USD JSON files cannot be found. When that happens,
      * the USD library doesn't know it has the functionality to write USDA and
      * USDC files, and creating a new UsdStage fails. */
     BKE_reportf(worker_status->reports,
                 RPT_ERROR,
                 "USD Export: unable to find suitable USD plugin to write %s",
                 data->unarchived_filepath);
     return;
@@ -698,61 +698,61 @@ static void export_endjob_usdz_cleanup(const ExportJobData *data)
                  "temporary directory for usdz export.");
   BLI_delete(usdc_temp_dir, true, true);
 }
 
 static void export_endjob(void *customdata)
 {
   ExportJobData *data = static_cast<ExportJobData *>(customdata);
 
   DEG_graph_free(data->depsgraph);
 
   if (data->targets_usdz()) {
     /* NOTE: call to #perform_usdz_conversion has to be done here instead of the main threaded
      * worker callback (#export_startjob) because USDZ conversion requires changing the current
      * working directory. This is not safe to do from a non-main thread. Once the USD library fix
      * this weird requirement, this call can be moved back at the end of #export_startjob, and not
      * block the main user interface anymore. */
     bool usd_conversion_success = perform_usdz_conversion(data);
     if (!usd_conversion_success) {
       data->export_ok = false;
     }
 
     export_endjob_usdz_cleanup(data);
   }
 
   if (!data->export_ok && BLI_exists(data->unarchived_filepath)) {
     BLI_delete(data->unarchived_filepath, false, false);
   }
 
   G.is_rendering = false;
   if (data->wm) {
-    WM_set_locked_interface(data->wm, false);
+    WM_locked_interface_set(data->wm, false);
   }
   report_job_duration(data);
 }
 
 /**
  * To create a USDZ file, we must first create a `.usd/a/c` file and then covert it to `.usdz`.
  * The temporary files will be created in Blender's temporary session storage.
  * The `.usdz` file will then be moved to `job->usdz_filepath`.
  */
 static void create_temp_path_for_usdz_export(const char *filepath,
                                              blender::io::usd::ExportJobData *job)
 {
   char usdc_file[FILE_MAX];
   STRNCPY(usdc_file, BLI_path_basename(filepath));
 
   if (BLI_path_extension_check(usdc_file, ".usdz")) {
     BLI_path_extension_replace(usdc_file, sizeof(usdc_file), ".usdc");
   }
 
   char usdc_temp_filepath[FILE_MAX];
   BLI_path_join(usdc_temp_filepath, FILE_MAX, BKE_tempdir_session(), "USDZ", usdc_file);
 
   STRNCPY(job->unarchived_filepath, usdc_temp_filepath);
   STRNCPY(job->usdz_filepath, filepath);
 }
 
 static void set_job_filepath(blender::io::usd::ExportJobData *job, const char *filepath)
 {
   if (BLI_path_extension_check_n(filepath, ".usdz", nullptr)) {
     create_temp_path_for_usdz_export(filepath, job);


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

  USDHierarchyIterator iter(bmain, depsgraph, usd_stage, params);

  worker_status->progress = 0.11f;
  worker_status->do_update = true;

  if (params.export_animation) {
    /* Writing the animated frames is not 100% of the work, here it's assumed to be 75% of it. */
    float progress_per_frame = 0.75f / std::max(1, (scene->r.efra - scene->r.sfra + 1));

    for (float frame = scene->r.sfra; frame <= scene->r.efra; frame++) {
      if (G.is_break || worker_status->stop) {
        break;
      }

      /* Update the scene for the next frame to render. */
      scene->r.cfra = int(frame);
      scene->r.subframe = frame - scene->r.cfra;
      BKE_scene_graph_update_for_newframe(depsgraph);

      iter.set_export_frame(frame);
      iter.iterate_and_write();

      worker_status->progress += progress_per_frame;
      worker_status->do_update = true;
    }
  }

    pxr::UsdGeomPointInstancer instancer(prim);
    pxr::SdfPathVector targets;
    if (instancer.GetPrototypesRel().GetTargets(&targets)) {
      for (const pxr::SdfPath &wrapper_path : targets) {
        collect_point_instancer_prototypes_and_set_extent(
            instancer, usd_stage, wrapper_path, proto_list);
      }
    }

```


## base: 58324f0:kernel.cpp

commit 58324f0c869b9c93ee3855e584517e32f6a76e99 (2022-10-14): Cycles: oneAPI: Make test kernel more representative
file: intern/cycles/kernel/device/oneapi/kernel.cpp

### The change
```
diff --git a/intern/cycles/kernel/device/oneapi/kernel.cpp b/intern/cycles/kernel/device/oneapi/kernel.cpp
index 7e41f14481b..40e0b1f0b2b 100644
--- a/intern/cycles/kernel/device/oneapi/kernel.cpp
+++ b/intern/cycles/kernel/device/oneapi/kernel.cpp
@@ -1,98 +1,117 @@
 /* SPDX-License-Identifier: Apache-2.0
  * Copyright 2021-2022 Intel Corporation */
 
 #ifdef WITH_ONEAPI
 
 #  include "kernel.h"
 #  include <iostream>
 #  include <map>
 #  include <set>
 
 #  include <CL/sycl.hpp>
 
 #  include "kernel/device/oneapi/compat.h"
 #  include "kernel/device/oneapi/globals.h"
 #  include "kernel/device/oneapi/kernel_templates.h"
 
 #  include "kernel/device/gpu/kernel.h"
 
 static OneAPIErrorCallback s_error_cb = nullptr;
 static void *s_error_user_ptr = nullptr;
 
 void oneapi_set_error_cb(OneAPIErrorCallback cb, void *user_ptr)
 {
   s_error_cb = cb;
   s_error_user_ptr = user_ptr;
 }
 
-/* NOTE(@nsirgien): Execution of this simple kernel will check basic functionality and
- * also trigger runtime compilation of all existing oneAPI kernels */
+/* NOTE(@nsirgien): Execution of this simple kernel will check basic functionality like
+ * memory allocations, memory transfers and execution of kernel with USM memory. */
 bool oneapi_run_test_kernel(SyclQueue *queue_)
 {
   assert(queue_);
   sycl::queue *queue = reinterpret_cast<sycl::queue *>(queue_);
-  size_t N = 8;
-  sycl::buffer<float, 1> A(N);
-  sycl::buffer<float, 1> B(N);
-
-  {
-    sycl::host_accessor A_host_acc(A, sycl::write_only);
-    for (size_t i = (size_t)0; i < N; i++)
-      A_host_acc[i] = rand() % 32;
-  }
+  const size_t N = 8;
+  const size_t memory_byte_size = sizeof(int) * N;
 
+  bool is_computation_correct = true;
   try {
-    queue->submit([&](sycl::handler &cgh) {
-      sycl::accessor A_acc(A, cgh, sycl::read_only);
-      sycl::accessor B_acc(B, cgh, sycl::write_only, sycl::no_init);
+    int *A_host = (int *)sycl::aligned_alloc_host(16, memory_byte_size, *queue);
+
+    for (size_t i = (size_t)0; i < N; i++) {
+      A_host[i] = rand() % 32;
+    }
+
+    int *A_device = (int *)sycl::malloc_device(memory_byte_size, *queue);
+    int *B_device = (int *)sycl::malloc_device(memory_byte_size, *queue);
+
+    queue->memcpy(A_device, A_host, memory_byte_size);
+    queue->wait_and_throw();
 
-      cgh.parallel_for(N, [=](sycl::id<1> idx) { B_acc[idx] = A_acc[idx] + idx.get(0); });
+    queue->submit([&](sycl::handler &cgh) {
+      cgh.parallel_for(N, [=](sycl::id<1> idx) { B_device[idx] = A_device[idx] + idx.get(0); });
     });
     queue->wait_and_throw();
 
-    sycl::host_accessor A_host_acc(A, sycl::read_only);
-    sycl::host_accessor B_host_acc(B, sycl::read_only);
+    int *B_host = (int *)sycl::aligned_alloc_host(16, memory_byte_size, *queue);
+
+    queue->memcpy(B_host, B_device, memory_byte_size);
+    queue->wait_and_throw();
 
     for (size_t i = (size_t)0; i < N; i++) {
-      float result = A_host_acc[i] + B_host_acc[i];
-      (void)result;
+      const int expected_result = i + A_host[i];
+      if (B_host[i] != expected_result) {
+        is_computation_correct = false;
+        if (s_error_cb) {
+          s_error_cb(("Incorrect result in test kernel execution -  expected " +
+                      std::to_string(expected_result) + ", got " + std::to_string(B_host[i]))
+                         .c_str(),
+                     s_error_user_ptr);
+        }
+      }
     }
+
+    sycl::free(A_host, *queue);
+    sycl::free(B_host, *queue);
+    sycl::free(A_device, *queue);
+    sycl::free(B_device, *queue);
+    queue->wait_and_throw();
   }
   catch (sycl::exception const &e) {
     if (s_error_cb) {
       s_error_cb(e.what(), s_error_user_ptr);
     }
     return false;
   }
 
-  return true;
+  return is_computation_correct;
 }
 
 /* TODO: Move device information to OneapiDevice initialized on creation and use it. */
 /* TODO: Move below function to oneapi/queue.cpp. */
 size_t oneapi_kernel_preferred_local_size(SyclQueue *queue,
                                           const DeviceKernel kernel,
                                           const size_t kernel_global_size)
 {
   assert(queue);
   (void)kernel_global_size;
   const static size_t preferred_work_group_size_intersect_shading = 32;
   const static size_t preferred_work_group_size_technical = 1024;
 
   size_t preferred_work_group_size = 0;
   switch (kernel) {
     case DEVICE_KERNEL_INTEGRATOR_INIT_FROM_CAMERA:
     case DEVICE_KERNEL_INTEGRATOR_INIT_FROM_BAKE:
     case DEVICE_KERNEL_INTEGRATOR_INTERSECT_CLOSEST:
     case DEVICE_KERNEL_INTEGRATOR_INTERSECT_SHADOW:
     case DEVICE_KERNEL_INTEGRATOR_INTERSECT_SUBSURFACE:
     case DEVICE_KERNEL_INTEGRATOR_INTERSECT_VOLUME_STACK:
     case DEVICE_KERNEL_INTEGRATOR_SHADE_BACKGROUND:
     case DEVICE_KERNEL_INTEGRATOR_SHADE_LIGHT:
     case DEVICE_KERNEL_INTEGRATOR_SHADE_SURFACE:
     case DEVICE_KERNEL_INTEGRATOR_SHADE_SURFACE_RAYTRACE:
     case DEVICE_KERNEL_INTEGRATOR_SHADE_SURFACE_MNEE:
     case DEVICE_KERNEL_INTEGRATOR_SHADE_VOLUME:
     case DEVICE_KERNEL_INTEGRATOR_SHADE_SHADOW:
       preferred_work_group_size = preferred_work_group_size_intersect_shading;
       break;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

void oneapi_set_error_cb(OneAPIErrorCallback cb, void *user_ptr)
{
  s_error_cb = cb;
  s_error_user_ptr = user_ptr;
}

bool oneapi_run_test_kernel(SyclQueue *queue_)
{
  assert(queue_);
  sycl::queue *queue = reinterpret_cast<sycl::queue *>(queue_);
  const size_t N = 8;
  const size_t memory_byte_size = sizeof(int) * N;

  bool is_computation_correct = true;
  try {
    int *A_host = (int *)sycl::aligned_alloc_host(16, memory_byte_size, *queue);

    for (size_t i = (size_t)0; i < N; i++) {
      A_host[i] = rand() % 32;
    }

    int *A_device = (int *)sycl::malloc_device(memory_byte_size, *queue);
    int *B_device = (int *)sycl::malloc_device(memory_byte_size, *queue);

    queue->memcpy(A_device, A_host, memory_byte_size);
    queue->wait_and_throw();

    queue->submit([&](sycl::handler &cgh) {
      cgh.parallel_for(N, [=](sycl::id<1> idx) { B_device[idx] = A_device[idx] + idx.get(0); });
    });
    queue->wait_and_throw();

    int *B_host = (int *)sycl::aligned_alloc_host(16, memory_byte_size, *queue);

    queue->memcpy(B_host, B_device, memory_byte_size);
    queue->wait_and_throw();

    for (size_t i = (size_t)0; i < N; i++) {
      const int expected_result = i + A_host[i];
      if (B_host[i] != expected_result) {
        is_computation_correct = false;
        if (s_error_cb) {
          s_error_cb(("Incorrect result in test kernel execution -  expected " +
                      std::to_string(expected_result) + ", got " + std::to_string(B_host[i]))
                         .c_str(),
                     s_error_user_ptr);
        }
      }
    }

    sycl::free(A_host, *queue);
    sycl::free(B_host, *queue);
    sycl::free(A_device, *queue);
    sycl::free(B_device, *queue);
    queue->wait_and_throw();
  }
  catch (sycl::exception const &e) {
    if (s_error_cb) {
      s_error_cb(e.what(), s_error_user_ptr);
    }
    return false;
  }

  return is_computation_correct;
}

```


## base: 64087c7:mesh_wrapper.cc

commit 64087c70d5229e56c4c16675b750f2f695e014d5 (2025-01-02): Cleanup: Move some mesh normals functions to C++ API
file: source/blender/blenkernel/intern/mesh_wrapper.cc

### The change
```
diff --git a/source/blender/blenkernel/intern/mesh_wrapper.cc b/source/blender/blenkernel/intern/mesh_wrapper.cc
index 63875d99557..6da805b877d 100644
--- a/source/blender/blenkernel/intern/mesh_wrapper.cc
+++ b/source/blender/blenkernel/intern/mesh_wrapper.cc
@@ -329,63 +329,65 @@ static Mesh *mesh_wrapper_ensure_subdivision(Mesh *mesh)
 
   /* Initialize the settings before ensuring the descriptor as this is checked to decide whether
    * subdivision is needed at all, and checking the descriptor status might involve checking if the
    * data is out-of-date, which is a very expensive operation. */
   subdiv::ToMeshSettings mesh_settings;
   mesh_settings.resolution = runtime_data->resolution;
   mesh_settings.use_optimal_display = runtime_data->use_optimal_display;
 
   if (mesh_settings.resolution < 3) {
     return mesh;
   }
 
   subdiv::Subdiv *subdiv = BKE_subsurf_modifier_subdiv_descriptor_ensure(
       runtime_data, mesh, false);
   if (subdiv == nullptr) {
     /* Happens on bad topology, but also on empty input mesh. */
     return mesh;
   }
   const bool use_clnors = runtime_data->use_loop_normals;
   if (use_clnors) {
     /* If custom normals are present and the option is turned on calculate the split
      * normals and clear flag so the normals get interpolated to the result mesh. */
     void *data = CustomData_add_layer(
         &mesh->corner_data, CD_NORMAL, CD_CONSTRUCT, mesh->corners_num);
     memcpy(data, mesh->corner_normals().data(), mesh->corner_normals().size_in_bytes());
   }
 
   Mesh *subdiv_mesh = subdiv::subdiv_to_mesh(subdiv, &mesh_settings, mesh);
 
   if (use_clnors) {
-    BKE_mesh_set_custom_normals(subdiv_mesh,
-                                static_cast<float(*)[3]>(CustomData_get_layer_for_write(
-                                    &subdiv_mesh->corner_data, CD_NORMAL, mesh->corners_num)));
+    mesh_set_custom_normals_normalized(
+        *subdiv_mesh,
+        {static_cast<float3 *>(CustomData_get_layer_for_write(
+             &subdiv_mesh->corner_data, CD_NORMAL, subdiv_mesh->corners_num)),
+         subdiv_mesh->corners_num});
     CustomData_free_layers(&subdiv_mesh->corner_data, CD_NORMAL, mesh->corners_num);
   }
 
   if (!ELEM(subdiv, runtime_data->subdiv_cpu, runtime_data->subdiv_gpu)) {
     subdiv::free(subdiv);
   }
 
   if (subdiv_mesh != mesh) {
     if (mesh->runtime->mesh_eval != nullptr) {
       BKE_id_free(nullptr, mesh->runtime->mesh_eval);
     }
     mesh->runtime->mesh_eval = subdiv_mesh;
     mesh->runtime->wrapper_type = ME_WRAPPER_TYPE_SUBD;
   }
 
   return mesh->runtime->mesh_eval;
 }
 
 Mesh *BKE_mesh_wrapper_ensure_subdivision(Mesh *mesh)
 {
   std::lock_guard lock{mesh->runtime->eval_mutex};
 
   if (mesh->runtime->wrapper_type == ME_WRAPPER_TYPE_SUBD) {
     return mesh->runtime->mesh_eval;
   }
 
   Mesh *result;
 
   /* Must isolate multithreaded tasks while holding a mutex lock. */
   blender::threading::isolate_task([&]() { result = mesh_wrapper_ensure_subdivision(mesh); });


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

int BKE_mesh_wrapper_face_len(const Mesh *mesh)
{
  switch (mesh->runtime->wrapper_type) {
    case ME_WRAPPER_TYPE_BMESH:
      return mesh->runtime->edit_mesh->bm->totface;
    case ME_WRAPPER_TYPE_MDATA:
    case ME_WRAPPER_TYPE_SUBD:
      return mesh->faces_num;
  }
  BLI_assert_unreachable();
  return -1;
}

```

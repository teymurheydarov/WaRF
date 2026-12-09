# Batch krita_fix: 46 candidates

## base: 26b9ff0:kis_sensor_selector.h

commit 26b9ff0fefff6e2582a2f56d566ca75fea7f0c95 (2009-06-17): move sensors to libpaintop
file: krita/plugins/paintops/libpaintop/kis_sensor_selector.h

### The change
```
diff --git a/krita/plugins/paintops/dynamicbrush/lib/ui/kis_sensor_selector.h b/krita/plugins/paintops/libpaintop/kis_sensor_selector.h
similarity index 93%
rename from krita/plugins/paintops/dynamicbrush/lib/ui/kis_sensor_selector.h
rename to krita/plugins/paintops/libpaintop/kis_sensor_selector.h
index 3bfdf0f005..383ccd94a2 100644
--- a/krita/plugins/paintops/dynamicbrush/lib/ui/kis_sensor_selector.h
+++ b/krita/plugins/paintops/libpaintop/kis_sensor_selector.h
@@ -1,52 +1,52 @@
 /*
  *  Copyright (c) 2007 Cyrille Berger <cberger@cberger.net>
  *
  *  This program is free software; you can redistribute it and/or modify
  *  it under the terms of the GNU Lesser General Public License as published by
  *  the Free Software Foundation; version 2 of the License.
  *
  *  This program is distributed in the hope that it will be useful,
  *  but WITHOUT ANY WARRANTY; without even the implied warranty of
  *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
  *  GNU General Public License for more details.
  *
  *  You should have received a copy of the GNU Lesser General Public License
  *  along with this program; if not, write to the Free Software
  *  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
  */
 
 #ifndef _KIS_SENSOR_SELECTOR_H_
 #define _KIS_SENSOR_SELECTOR_H_
 
 #include <QWidget>
 
-#include "dynamicbrush_export.h"
+#include <krita_export.h>
 
 class Ui_SensorSelector;
 class KisDynamicSensor;
 class QHBoxLayout;
 class KoID;
 
-class DYNAMIC_BRUSH_EXPORT KisSensorSelector : public QWidget
+class KRITAUI_EXPORT KisSensorSelector : public QWidget
 {
     Q_OBJECT
 public:
     KisSensorSelector(QWidget* parent);
 public:
     void setCurrent(KisDynamicSensor* sensor);
 signals:
     void sensorChanged(KisDynamicSensor* sensor);
     /**
      * This signal is emitted when the parameters of sensor are changed.
      */
     void parametersChanged();
 private slots:
     void setSensorId(const KoID& id);
 private:
     Ui_SensorSelector* sensorSelectorUI;
     QHBoxLayout* m_layout;
     QWidget* m_currentConfigWidget;
     KisDynamicSensor* m_currentSensor;
 };
 
 #endif


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 *  Copyright (c) 2007 Cyrille Berger <cberger@cberger.net>
 *
 *  This program is free software; you can redistribute it and/or modify
 *  it under the terms of the GNU Lesser General Public License as published by
 *  the Free Software Foundation; version 2 of the License.
 *
 *  This program is distributed in the hope that it will be useful,
 *  but WITHOUT ANY WARRANTY; without even the implied warranty of
 *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 *  GNU General Public License for more details.
 *
 *  You should have received a copy of the GNU Lesser General Public License
 *  along with this program; if not, write to the Free Software
 *  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
 */

#ifndef _KIS_SENSOR_SELECTOR_H_
#define _KIS_SENSOR_SELECTOR_H_

#include <QWidget>

#include <krita_export.h>

class Ui_SensorSelector;
class KisDynamicSensor;
class QHBoxLayout;
class KoID;

class KRITAUI_EXPORT KisSensorSelector : public QWidget
{
    Q_OBJECT
public:
    KisSensorSelector(QWidget* parent);
public:
    void setCurrent(KisDynamicSensor* sensor);
signals:
    void sensorChanged(KisDynamicSensor* sensor);
    /**
     * This signal is emitted when the parameters of sensor are changed.
     */
    void parametersChanged();
private slots:
    void setSensorId(const KoID& id);
private:
    Ui_SensorSelector* sensorSelectorUI;
    QHBoxLayout* m_layout;
    QWidget* m_currentConfigWidget;
    KisDynamicSensor* m_currentSensor;
};

```

### The later fix (cecc8ce6c2d7399c466886e848a1911a2e768379, 52 days later): fix exports
```
cecc8ce6c2d7399c466886e848a1911a2e768379
2009-08-08
fix exports

svn path=/trunk/koffice/; revision=1008613


diff --git a/krita/plugins/paintops/libpaintop/kis_sensor_selector.h b/krita/plugins/paintops/libpaintop/kis_sensor_selector.h
index 4ab037ea82..6c7f00c7db 100644
--- a/krita/plugins/paintops/libpaintop/kis_sensor_selector.h
+++ b/krita/plugins/paintops/libpaintop/kis_sensor_selector.h
@@ -25,11 +25,11 @@
 class Ui_SensorSelector;
 class KisDynamicSensor;
 class QHBoxLayout;
 class KoID;
 
-class KRITAUI_EXPORT KisSensorSelector : public QWidget
+class PAINTOP_EXPORT KisSensorSelector : public QWidget
 {
     Q_OBJECT
 public:
     KisSensorSelector(QWidget* parent);
 public:

```


## base: b7f11f5:kis_opengl_canvas2_p.h

commit b7f11f5a3ebabaaf1525dfcb8940fdd65627a9f3 (2014-03-04): krita: Look up the function pointers for the sync functions and use those
file: krita/ui/opengl/kis_opengl_canvas2_p.h

### The change
```
diff --git a/krita/ui/opengl/kis_opengl_canvas2_p.h b/krita/ui/opengl/kis_opengl_canvas2_p.h
index fe51ec05a2..20f63d95ce 100644
--- a/krita/ui/opengl/kis_opengl_canvas2_p.h
+++ b/krita/ui/opengl/kis_opengl_canvas2_p.h
@@ -225,68 +225,150 @@ namespace VSyncWorkaround {
                 if (glXGetSwapIntervalMESA) {
                     swap = glXGetSwapIntervalMESA();
                 } else {
                     qDebug() << "Couldn't load glXGetSwapIntervalMESA extension function";
                 }
 
                 result = !retval && !swap;
             } else {
                 qDebug() << "Couldn't load glXSwapIntervalMESA extension function";
             }
         } else {
             qDebug() << "There is neither GLX_EXT_swap_control or GLX_MESA_swap_control extension supported";
         }
 
         if (triedDisable && !result) {
             qCritical();
             qCritical() << "CRITICAL: Your video driver forbids disabling VSync!";
             qCritical() << "CRITICAL: Try toggling some VSync- or VBlank-related options in your driver configuration dialog.";
             qCritical() << "CRITICAL: NVIDIA users can do:";
             qCritical() << "CRITICAL: sudo nvidia-settings  >  (tab) OpenGL settings > Sync to VBlank  ( unchecked )";
             qCritical();
         }
 
         return result;
     }
 }
 
 #elif defined Q_WS_WIN
 
 #include <GL/wglew.h>
-
 namespace VSyncWorkaround {
     bool tryDisableVSync(QWidget *) {
         bool retval = false;
 
 #ifdef WGL_EXT_swap_control
         if (WGLEW_EXT_swap_control) {
             wglSwapIntervalEXT(0);
             int interval = wglGetSwapIntervalEXT();
 
             if (interval) {
                 qWarning() << "Failed to disable VSync with WGLEW_EXT_swap_control";
             }
 
             retval = !interval;
         } else {
             qWarning() << "WGL_EXT_swap_control extension is not available";
         }
 #else
         qWarning() << "GLEW WGL_EXT_swap_control extension is not compiled in";
 #endif
 
         return retval;
     }
 }
 
 #else  // !defined Q_OS_LINUX && !defined Q_WS_WIN
 
 namespace VSyncWorkaround {
     bool tryDisableVSync(QWidget *) {
         return false;
     }
 }
-
 #endif // defined Q_OS_LINUX
 
+#include <GL/glew.h>
+#include <QtOpenGL/QGLFormat>
+namespace Sync {
+    //For checking sync status
+    enum SyncStatus {
+        Signaled,
+        Unsignaled
+    };
+
+#ifndef GL_SYNC_CPU_COMMANDS_COMPLETE
+    #define GL_SYNC_CPU_COMMANDS_COMPLETE 0x9117
+#endif
+#ifndef GL_UNSIGNALED
+    #define GL_UNSIGNALED 0x9118
+#endif
+#ifndef GL_SIGNALED
+    #define GL_SIGNALED 0x9119
+#endif
+#ifndef GL_SYNC_STATUS
+    #define GL_SYNC_STATUS 0x9114
+#endif
+
+    //Function pointers for glFenceSync and glGetSynciv
+    typedef GLsync (*kis_glFenceSync)(GLenum, GLbitfield);
+    static kis_glFenceSync k_glFenceSync = 0;
+    typedef void (*kis_glGetSynciv)(GLsync, GLenum, GLsizei, GLsizei*, GLint*);
+    static kis_glGetSynciv k_glGetSynciv = 0;
+    typedef void (*kis_glDeleteSync)(GLsync);
+    static kis_glDeleteSync k_glDeleteSync = 0;
+
+    //Initialise the function pointers for glFenceSync and glGetSynciv
+    //Note: Assumes a current OpenGL context.
+    void init() {
+#if defined Q_OS_WIN
+        if(QGLFormat::openGLVersionFlags() & QGLFormat::OpenGL_Version_3_2) {
+            k_glFenceSync = (kis_glFenceSync)wglGetProcAddress("glFenceSync");
+            k_glGetSynciv = (kis_glGetSynciv)wglGetProcAddress("glGetSynciv");
+            k_glDeleteSync = (kis_glDeleteSync)wglGetProcAddress("glDeleteSync");
+        } else if(GLEW_ARB_sync) {
+            k_glFenceSync = (kis_glFenceSync)wglGetProcAddress("glFenceSyncARB");
+            k_glGetSynciv = (kis_glGetSynciv)wglGetProcAddress("glGetSyncivARB");
+            k_glDeleteSync = (kis_glDeleteSync)wglGetProcAddress("glDeleteSyncARB");
+        }
+#elif defined Q_OS_LINUX
+        if(QGLFormat::openGLVersionFlags() & QGLFormat::OpenGL_Version_3_2) {
+            k_glFenceSync = (kis_glFenceSync)VSyncWorkaround::qglx_getProcAddress("glFenceSync");
+            k_glGetSynciv = (kis_glGetSynciv)VSyncWorkaround::qglx_getProcAddress("glGetSynciv");
+            k_glDeleteSync = (kis_glDeleteSync)VSyncWorkaround::qglx_getProcAddress("glDeleteSync");
+        } else if(GLEW_ARB_sync) {
+            k_glFenceSync = (kis_glFenceSync)VSyncWorkaround::qglx_getProcAddress("glFenceSyncARB");
+            k_glGetSynciv = (kis_glGetSynciv)VSyncWorkaround::qglx_getProcAddress("glGetSyncivARB");
+            k_glDeleteSync = (kis_glDeleteSync)VSyncWorkaround::qglx_getProcAddress("glDeleteSyncARB");
+        }
+#endif
+        if(k_glFenceSync == 0 || k_glGetSynciv == 0 || k_glGetSynciv == 0) {
+            qWarning("Could not find sync functions, disabling sync notification.");
+        }
+    }
+
+    //Get a fence sync object from OpenGL
+    GLsync getSync() {
+        if(k_glFenceSync) {
+            return k_glFenceSync(GL_SYNC_CPU_COMMANDS_COMPLETE, 0);
+        }
+        return 0;
+    }
+
+    //Check the status of a sync object
+    SyncStatus syncStatus(GLsync syncObject) {
+        if(syncObject && k_glGetSynciv) {
+            GLint status = -1;
+            k_glGetSynciv(syncObject, GL_SYNC_STATUS, 1, 0, &status);
+            return status == GL_SIGNALED ? Sync::Signaled : Sync::Unsignaled;
+        }
+        return Sync::Signaled;
+    }
+
+    void deleteSync(GLsync syncObject) {
+        if(syncObject && k_glDeleteSync) {
+            k_glDeleteSync(syncObject);
+        }
+    }
+}
+
 #endif // HAVE_OPENGL
 #endif // KIS_OPENGL_CANVAS_2_P_H


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    bool tryDisableVSync(QWidget *) {
        return false;
    }

    typedef GLsync (*kis_glFenceSync)(GLenum, GLbitfield);
    static kis_glFenceSync k_glFenceSync = 0;
    typedef void (*kis_glGetSynciv)(GLsync, GLenum, GLsizei, GLsizei*, GLint*);
    static kis_glGetSynciv k_glGetSynciv = 0;
    typedef void (*kis_glDeleteSync)(GLsync);
    static kis_glDeleteSync k_glDeleteSync = 0;

    //Initialise the function pointers for glFenceSync and glGetSynciv
    //Note: Assumes a current OpenGL context.
    void init() {
#if defined Q_OS_WIN
        if(QGLFormat::openGLVersionFlags() & QGLFormat::OpenGL_Version_3_2) {
            k_glFenceSync = (kis_glFenceSync)wglGetProcAddress("glFenceSync");
            k_glGetSynciv = (kis_glGetSynciv)wglGetProcAddress("glGetSynciv");
            k_glDeleteSync = (kis_glDeleteSync)wglGetProcAddress("glDeleteSync");
        } else if(GLEW_ARB_sync) {
            k_glFenceSync = (kis_glFenceSync)wglGetProcAddress("glFenceSyncARB");
            k_glGetSynciv = (kis_glGetSynciv)wglGetProcAddress("glGetSyncivARB");
            k_glDeleteSync = (kis_glDeleteSync)wglGetProcAddress("glDeleteSyncARB");
        }
#elif defined Q_OS_LINUX
        if(QGLFormat::openGLVersionFlags() & QGLFormat::OpenGL_Version_3_2) {
            k_glFenceSync = (kis_glFenceSync)VSyncWorkaround::qglx_getProcAddress("glFenceSync");
            k_glGetSynciv = (kis_glGetSynciv)VSyncWorkaround::qglx_getProcAddress("glGetSynciv");
            k_glDeleteSync = (kis_glDeleteSync)VSyncWorkaround::qglx_getProcAddress("glDeleteSync");
        } else if(GLEW_ARB_sync) {
            k_glFenceSync = (kis_glFenceSync)VSyncWorkaround::qglx_getProcAddress("glFenceSyncARB");
            k_glGetSynciv = (kis_glGetSynciv)VSyncWorkaround::qglx_getProcAddress("glGetSyncivARB");
            k_glDeleteSync = (kis_glDeleteSync)VSyncWorkaround::qglx_getProcAddress("glDeleteSyncARB");
        }
#endif
        if(k_glFenceSync == 0 || k_glGetSynciv == 0 || k_glGetSynciv == 0) {
            qWarning("Could not find sync functions, disabling sync notification.");
        }
    }

    typedef void (*kis_glGetSynciv)(GLsync, GLenum, GLsizei, GLsizei*, GLint*);
    static kis_glGetSynciv k_glGetSynciv = 0;
    typedef void (*kis_glDeleteSync)(GLsync);
    static kis_glDeleteSync k_glDeleteSync = 0;

    //Initialise the function pointers for glFenceSync and glGetSynciv
    //Note: Assumes a current OpenGL context.
    void init() {
#if defined Q_OS_WIN
        if(QGLFormat::openGLVersionFlags() & QGLFormat::OpenGL_Version_3_2) {
            k_glFenceSync = (kis_glFenceSync)wglGetProcAddress("glFenceSync");
            k_glGetSynciv = (kis_glGetSynciv)wglGetProcAddress("glGetSynciv");
            k_glDeleteSync = (kis_glDeleteSync)wglGetProcAddress("glDeleteSync");
        } else if(GLEW_ARB_sync) {
            k_glFenceSync = (kis_glFenceSync)wglGetProcAddress("glFenceSyncARB");
            k_glGetSynciv = (kis_glGetSynciv)wglGetProcAddress("glGetSyncivARB");
            k_glDeleteSync = (kis_glDeleteSync)wglGetProcAddress("glDeleteSyncARB");
        }
#elif defined Q_OS_LINUX
        if(QGLFormat::openGLVersionFlags() & QGLFormat::OpenGL_Version_3_2) {
            k_glFenceSync = (kis_glFenceSync)VSyncWorkaround::qglx_getProcAddress("glFenceSync");
            k_glGetSynciv = (kis_glGetSynciv)VSyncWorkaround::qglx_getProcAddress("glGetSynciv");
            k_glDeleteSync = (kis_glDeleteSync)VSyncWorkaround::qglx_getProcAddress("glDeleteSync");
        } else if(GLEW_ARB_sync) {
            k_glFenceSync = (kis_glFenceSync)VSyncWorkaround::qglx_getProcAddress("glFenceSyncARB");
            k_glGetSynciv = (kis_glGetSynciv)VSyncWorkaround::qglx_getProcAddress("glGetSyncivARB");
            k_glDeleteSync = (kis_glDeleteSync)VSyncWorkaround::qglx_getProcAddress("glDeleteSyncARB");
        }
#endif
        if(k_glFenceSync == 0 || k_glGetSynciv == 0 || k_glGetSynciv == 0) {
            qWarning("Could not find sync functions, disabling sync notification.");
        }
    }

    typedef void (*kis_glDeleteSync)(GLsync);
    static kis_glDeleteSync k_glDeleteSync = 0;

    //Initialise the function pointers for glFenceSync and glGetSynciv
    //Note: Assumes a current OpenGL context.
    void init() {
#if defined Q_OS_WIN
        if(QGLFormat::openGLVersionFlags() & QGLFormat::OpenGL_Version_3_2) {
            k_glFenceSync = (kis_glFenceSync)wglGetProcAddress("glFenceSync");
            k_glGetSynciv = (kis_glGetSynciv)wglGetProcAddress("glGetSynciv");
            k_glDeleteSync = (kis_glDeleteSync)wglGetProcAddress("glDeleteSync");
        } else if(GLEW_ARB_sync) {
            k_glFenceSync = (kis_glFenceSync)wglGetProcAddress("glFenceSyncARB");
            k_glGetSynciv = (kis_glGetSynciv)wglGetProcAddress("glGetSyncivARB");
            k_glDeleteSync = (kis_glDeleteSync)wglGetProcAddress("glDeleteSyncARB");
        }
#elif defined Q_OS_LINUX
        if(QGLFormat::openGLVersionFlags() & QGLFormat::OpenGL_Version_3_2) {
            k_glFenceSync = (kis_glFenceSync)VSyncWorkaround::qglx_getProcAddress("glFenceSync");
            k_glGetSynciv = (kis_glGetSynciv)VSyncWorkaround::qglx_getProcAddress("glGetSynciv");
            k_glDeleteSync = (kis_glDeleteSync)VSyncWorkaround::qglx_getProcAddress("glDeleteSync");
        } else if(GLEW_ARB_sync) {
            k_glFenceSync = (kis_glFenceSync)VSyncWorkaround::qglx_getProcAddress("glFenceSyncARB");
            k_glGetSynciv = (kis_glGetSynciv)VSyncWorkaround::qglx_getProcAddress("glGetSyncivARB");
            k_glDeleteSync = (kis_glDeleteSync)VSyncWorkaround::qglx_getProcAddress("glDeleteSyncARB");
        }
#endif
        if(k_glFenceSync == 0 || k_glGetSynciv == 0 || k_glGetSynciv == 0) {
            qWarning("Could not find sync functions, disabling sync notification.");
        }
    }

    void init() {
#if defined Q_OS_WIN
        if(QGLFormat::openGLVersionFlags() & QGLFormat::OpenGL_Version_3_2) {
            k_glFenceSync = (kis_glFenceSync)wglGetProcAddress("glFenceSync");
            k_glGetSynciv = (kis_glGetSynciv)wglGetProcAddress("glGetSynciv");
            k_glDeleteSync = (kis_glDeleteSync)wglGetProcAddress("glDeleteSync");
        } else if(GLEW_ARB_sync) {
            k_glFenceSync = (kis_glFenceSync)wglGetProcAddress("glFenceSyncARB");
            k_glGetSynciv = (kis_glGetSynciv)wglGetProcAddress("glGetSyncivARB");
            k_glDeleteSync = (kis_glDeleteSync)wglGetProcAddress("glDeleteSyncARB");
        }
#elif defined Q_OS_LINUX
        if(QGLFormat::openGLVersionFlags() & QGLFormat::OpenGL_Version_3_2) {
            k_glFenceSync = (kis_glFenceSync)VSyncWorkaround::qglx_getProcAddress("glFenceSync");
            k_glGetSynciv = (kis_glGetSynciv)VSyncWorkaround::qglx_getProcAddress("glGetSynciv");
            k_glDeleteSync = (kis_glDeleteSync)VSyncWorkaround::qglx_getProcAddress("glDeleteSync");
        } else if(GLEW_ARB_sync) {
            k_glFenceSync = (kis_glFenceSync)VSyncWorkaround::qglx_getProcAddress("glFenceSyncARB");
            k_glGetSynciv = (kis_glGetSynciv)VSyncWorkaround::qglx_getProcAddress("glGetSyncivARB");
            k_glDeleteSync = (kis_glDeleteSync)VSyncWorkaround::qglx_getProcAddress("glDeleteSyncARB");
        }
#endif
        if(k_glFenceSync == 0 || k_glGetSynciv == 0 || k_glGetSynciv == 0) {
            qWarning("Could not find sync functions, disabling sync notification.");
        }
    }

    GLsync getSync() {
        if(k_glFenceSync) {
            return k_glFenceSync(GL_SYNC_CPU_COMMANDS_COMPLETE, 0);
        }
        return 0;
    }

            return k_glFenceSync(GL_SYNC_CPU_COMMANDS_COMPLETE, 0);
        }
        return 0;
    }

    //Check the status of a sync object
    SyncStatus syncStatus(GLsync syncObject) {
        if(syncObject && k_glGetSynciv) {
            GLint status = -1;
            k_glGetSynciv(syncObject, GL_SYNC_STATUS, 1, 0, &status);
            return status == GL_SIGNALED ? Sync::Signaled : Sync::Unsignaled;
        }
        return Sync::Signaled;
    }

    void deleteSync(GLsync syncObject) {
        if(syncObject && k_glDeleteSync) {
            k_glDeleteSync(syncObject);
        }
    }
}

#endif // HAVE_OPENGL
#endif // KIS_OPENGL_CANVAS_2_P_H

    SyncStatus syncStatus(GLsync syncObject) {
        if(syncObject && k_glGetSynciv) {
            GLint status = -1;
            k_glGetSynciv(syncObject, GL_SYNC_STATUS, 1, 0, &status);
            return status == GL_SIGNALED ? Sync::Signaled : Sync::Unsignaled;
        }
        return Sync::Signaled;
    }

    void deleteSync(GLsync syncObject) {
        if(syncObject && k_glDeleteSync) {
            k_glDeleteSync(syncObject);
        }
    }

```

### The later fix (49eccab8712fc7d4084c6f39a96e23a4568db8eb, 0 days later): Use the ARB functions, the others crash in windows x86
```
49eccab8712fc7d4084c6f39a96e23a4568db8eb
2014-03-04
Use the ARB functions, the others crash in windows x86



diff --git a/krita/ui/opengl/kis_opengl_canvas2_p.h b/krita/ui/opengl/kis_opengl_canvas2_p.h
index 20f63d95ce..e7460fac2c 100644
--- a/krita/ui/opengl/kis_opengl_canvas2_p.h
+++ b/krita/ui/opengl/kis_opengl_canvas2_p.h
@@ -18,10 +18,11 @@
 
 #ifndef KIS_OPENGL_CANVAS_2_P_H
 #define KIS_OPENGL_CANVAS_2_P_H
 
 #include <opengl/kis_opengl.h>
+#include <KoConfig.h>
 
 #ifdef HAVE_OPENGL
 
 /**
  * This is a workaround for a very slow updates in OpenGL canvas (~6ms).
@@ -318,29 +319,30 @@ namespace Sync {
 
     //Initialise the function pointers for glFenceSync and glGetSynciv
     //Note: Assumes a current OpenGL context.
     void init() {
 #if defined Q_OS_WIN
-        if(QGLFormat::openGLVersionFlags() & QGLFormat::OpenGL_Version_3_2) {
-            k_glFenceSync = (kis_glFenceSync)wglGetProcAddress("glFenceSync");
-            k_glGetSynciv = (kis_glGetSynciv)wglGetProcAddress("glGetSynciv");
-            k_glDeleteSync = (kis_glDeleteSync)wglGetProcAddress("glDeleteSync");
-        } else if(GLEW_ARB_sync) {
+#ifndef 
+        //if(QGLFormat::openGLVersionFlags() & QGLFormat::OpenGL_Version_3_2) {
+        //    k_glFenceSync = (kis_glFenceSync)wglGetProcAddress("glFenceSync");
+        //    k_glGetSynciv = (kis_glGetSynciv)wglGetProcAddress("glGetSynciv");
+        //    k_glDeleteSync = (kis_glDeleteSync)wglGetProcAddress("glDeleteSync");
+        //} else if(GLEW_ARB_sync) {
             k_glFenceSync = (kis_glFenceSync)wglGetProcAddress("glFenceSyncARB");
             k_glGetSynciv = (kis_glGetSynciv)wglGetProcAddress("glGetSyncivARB");
             k_glDeleteSync = (kis_glDeleteSync)wglGetProcAddress("glDeleteSyncARB");
-        }
+       //}
 #elif defined Q_OS_LINUX
-        if(QGLFormat::openGLVersionFlags() & QGLFormat::OpenGL_Version_3_2) {
-            k_glFenceSync = (kis_glFenceSync)VSyncWorkaround::qglx_getProcAddress("glFenceSync");
-            k_glGetSynciv = (kis_glGetSynciv)VSyncWorkaround::qglx_getProcAddress("glGetSynciv");
-            k_glDeleteSync = (kis_glDeleteSync)VSyncWorkaround::qglx_getProcAddress("glDeleteSync");
-        } else if(GLEW_ARB_sync) {
+        //if(QGLFormat::openGLVersionFlags() & QGLFormat::OpenGL_Version_3_2) {
+        //    k_glFenceSync = (kis_glFenceSync)VSyncWorkaround::qglx_getProcAddress("glFenceSync");
+        //    k_glGetSynciv = (kis_glGetSynciv)VSyncWorkaround::qglx_getProcAddress("glGetSynciv");
+        //    k_glDeleteSync = (kis_glDeleteSync)VSyncWorkaround::qglx_getProcAddress("glDeleteSync");
+        //} else if(GLEW_ARB_sync) {
             k_glFenceSync = (kis_glFenceSync)VSyncWorkaround::qglx_getProcAddress("glFenceSyncARB");
             k_glGetSynciv = (kis_glGetSynciv)VSyncWorkaround::qglx_getProcAddress("glGetSyncivARB");
             k_glDeleteSync = (kis_glDeleteSync)VSyncWorkaround::qglx_getProcAddress("glDeleteSyncARB");
-        }
+        //}
 #endif
         if(k_glFenceSync == 0 || k_glGetSynciv == 0 || k_glGetSynciv == 0) {
             qWarning("Could not find sync functions, disabling sync notification.");
         }
     }

```


## base: 74dddc0:kis_color_selector.cpp

commit 74dddc0cf8668845520799139a0a6e80cc14188a (2011-05-22): work on colour preview, minimal shade selector needs to be refactored
file: krita/plugins/extensions/dockers/advancedcolorselector/kis_color_selector.cpp

### The change
```
diff --git a/krita/plugins/extensions/dockers/advancedcolorselector/kis_color_selector.cpp b/krita/plugins/extensions/dockers/advancedcolorselector/kis_color_selector.cpp
index 957ceff6a9..7b70229455 100644
--- a/krita/plugins/extensions/dockers/advancedcolorselector/kis_color_selector.cpp
+++ b/krita/plugins/extensions/dockers/advancedcolorselector/kis_color_selector.cpp
@@ -220,95 +220,97 @@ void KisColorSelector::resizeEvent(QResizeEvent* e) {
         }
     }
 
     KisColorSelectorBase::resizeEvent(e);
 }
 
 void KisColorSelector::mousePressEvent(QMouseEvent* e)
 {
     e->setAccepted(false);
     KisColorSelectorBase::mousePressEvent(e);
 
     if(!e->isAccepted()) {
         if(m_mainComponent->wantsGrab(e->x(), e->y()))
             m_grabbingComponent=m_mainComponent;
         else if(m_subComponent->wantsGrab(e->x(), e->y()))
             m_grabbingComponent=m_subComponent;
 
         mouseEvent(e);
     }
 }
 
 void KisColorSelector::mouseMoveEvent(QMouseEvent* e)
 {
     KisColorSelectorBase::mouseMoveEvent(e);
     
     mouseEvent(e);
 }
 
 void KisColorSelector::mouseReleaseEvent(QMouseEvent* e)
 {
+    KisColorSelectorBase::mouseReleaseEvent(e);
     if(m_lastColor!=m_currentColor && m_currentColor.isValid()) {
         m_lastColor=m_currentColor;
         ColorRole role;
         if(e->button() == Qt::LeftButton)
             role=Foreground;
         else
             role=Background;
         commitColor(KoColor(m_currentColor, colorSpace()), role);
     }
     e->accept();
     m_grabbingComponent=0;
 }
 
 bool KisColorSelector::displaySettingsButton()
 {
     if(dynamic_cast<KisColorSelectorContainer*>(parent())!=0)
         return true;
     else
         return false;
 }
 
 void KisColorSelector::setColor(const QColor &color)
 {
     m_mainComponent->setColor(color);
     m_subComponent->setColor(color);
     m_lastColor=color;
     update();
 }
 
 void KisColorSelector::mouseEvent(QMouseEvent *e)
 {
     if(m_grabbingComponent && (e->buttons()&Qt::LeftButton || e->buttons()&Qt::RightButton)) {
         m_grabbingComponent->mouseEvent(e->x(), e->y());
 
         m_currentColor=m_mainComponent->currentColor();
+        updateColorPreview(m_currentColor);
     }
 }
 
 void KisColorSelector::init()
 {
     setAcceptDrops(true);
 
     m_ring = new KisColorSelectorRing(this);
     m_triangle = new KisColorSelectorTriangle(this);
     m_slider = new KisColorSelectorSimple(this);
     m_square = new KisColorSelectorSimple(this);
     m_wheel = new KisColorSelectorWheel(this);
 
     if(displaySettingsButton()) {
         m_button = new QPushButton(this);
         m_button->setIcon(KIcon("configure"));
         connect(m_button, SIGNAL(clicked()), SIGNAL(settingsButtonClicked()));
     }
 
     // a tablet can send many more signals, than a mouse
     // this causes many repaints, if updating after every signal.
     // a workaround with a timer can fix that.
     m_updateTimer = new QTimer(this);
     m_updateTimer->setInterval(1);
     m_updateTimer->setSingleShot(true);
 
     connect(m_updateTimer,      SIGNAL(timeout()), this,  SLOT(update()));
 
     setMinimumSize(40, 40);
 }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        else if(m_subComponent->wantsGrab(e->x(), e->y()))
            m_grabbingComponent=m_subComponent;

        mouseEvent(e);
    }
}

void KisColorSelector::mouseMoveEvent(QMouseEvent* e)
{
    KisColorSelectorBase::mouseMoveEvent(e);
    
    mouseEvent(e);
}

void KisColorSelector::mouseReleaseEvent(QMouseEvent* e)
{
    KisColorSelectorBase::mouseReleaseEvent(e);
    if(m_lastColor!=m_currentColor && m_currentColor.isValid()) {
        m_lastColor=m_currentColor;
        ColorRole role;
        if(e->button() == Qt::LeftButton)
            role=Foreground;
        else
            role=Background;
        commitColor(KoColor(m_currentColor, colorSpace()), role);
    }
    e->accept();
    m_grabbingComponent=0;
}

bool KisColorSelector::displaySettingsButton()
{
    if(dynamic_cast<KisColorSelectorContainer*>(parent())!=0)
        return true;
    else
        return false;
}

void KisColorSelector::setColor(const QColor &color)
{
    m_mainComponent->setColor(color);
    m_subComponent->setColor(color);
    m_lastColor=color;
    update();
}

void KisColorSelector::mouseEvent(QMouseEvent *e)
{
    if(m_grabbingComponent && (e->buttons()&Qt::LeftButton || e->buttons()&Qt::RightButton)) {
        m_grabbingComponent->mouseEvent(e->x(), e->y());

        m_currentColor=m_mainComponent->currentColor();
        updateColorPreview(m_currentColor);
    }
}

void KisColorSelector::init()
{
    setAcceptDrops(true);

    m_ring = new KisColorSelectorRing(this);
    m_triangle = new KisColorSelectorTriangle(this);
    m_slider = new KisColorSelectorSimple(this);
    m_square = new KisColorSelectorSimple(this);
    m_wheel = new KisColorSelectorWheel(this);

    if(displaySettingsButton()) {
        m_button = new QPushButton(this);
        m_button->setIcon(KIcon("configure"));
        connect(m_button, SIGNAL(clicked()), SIGNAL(settingsButtonClicked()));
    }

    // a tablet can send many more signals, than a mouse
    // this causes many repaints, if updating after every signal.
    // a workaround with a timer can fix that.
    m_updateTimer = new QTimer(this);
    m_updateTimer->setInterval(1);
    m_updateTimer->setSingleShot(true);

    connect(m_updateTimer,      SIGNAL(timeout()), this,  SLOT(update()));

    setMinimumSize(40, 40);
}

```

### The later fix (4082dc4bdb8d2ad06d77f47183151d1b27664b5e, 150 days later): bug 281039
```
4082dc4bdb8d2ad06d77f47183151d1b27664b5e
2011-10-19
bug 281039

the color preview block keeps showing colors if the image is grayscale


diff --git a/krita/plugins/extensions/dockers/advancedcolorselector/kis_color_selector.cpp b/krita/plugins/extensions/dockers/advancedcolorselector/kis_color_selector.cpp
index 5afe753125..f4cbb8ae5f 100644
--- a/krita/plugins/extensions/dockers/advancedcolorselector/kis_color_selector.cpp
+++ b/krita/plugins/extensions/dockers/advancedcolorselector/kis_color_selector.cpp
@@ -284,11 +284,12 @@ void KisColorSelector::mouseEvent(QMouseEvent *e)
 {
     if(m_grabbingComponent && (e->buttons()&Qt::LeftButton || e->buttons()&Qt::RightButton)) {
         m_grabbingComponent->mouseEvent(e->x(), e->y());
 
         m_currentColor=m_mainComponent->currentColor();
-        updateColorPreview(m_currentColor);
+        KoColor kocolor(m_currentColor, colorSpace());
+        updateColorPreview(kocolor.toQColor());
     }
 }
 
 void KisColorSelector::init()
 {

```


## base: 1a2dd97:KisMergeLabeledLayersCommand.cpp

commit 1a2dd9786eb4622bf596b0593b7a4a1ee9e21935 (2024-03-20): Fix crash on KisMergeLabeledLayersCommand when using color labeled transform masks
file: libs/image/commands_new/KisMergeLabeledLayersCommand.cpp

### The change
```
diff --git a/libs/image/commands_new/KisMergeLabeledLayersCommand.cpp b/libs/image/commands_new/KisMergeLabeledLayersCommand.cpp
index 729f62d1db..03e06869db 100644
--- a/libs/image/commands_new/KisMergeLabeledLayersCommand.cpp
+++ b/libs/image/commands_new/KisMergeLabeledLayersCommand.cpp
@@ -67,128 +67,133 @@ KisMergeLabeledLayersCommand::KisMergeLabeledLayersCommand(KisImageSP image,
     KIS_ASSERT(newRefPaintDevice);
     if (image->animationInterface()->hasAnimation()) {
         m_refImage->animationInterface()->switchCurrentTimeAsync(image->animationInterface()->currentTime());
         m_refImage->waitForDone();
     }
 }
 
 KisMergeLabeledLayersCommand::~KisMergeLabeledLayersCommand()
 {}
 
 void KisMergeLabeledLayersCommand::undo()
 {
     KUndo2Command::undo();
 }
 
 void KisMergeLabeledLayersCommand::redo()
 {
     if (m_refImage) {
         mergeLabeledLayers();
     }
     KUndo2Command::redo();
 }
 
 KisPaintDeviceSP KisMergeLabeledLayersCommand::createRefPaintDevice(KisImageSP originalImage, QString name)
 {
     return KisPaintDeviceSP(new KisPaintDevice(originalImage->colorSpace(), name));
 }
 
 QPair<KisNodeSP, QPair<bool, bool>> KisMergeLabeledLayersCommand::collectNode(KisNodeSP node) const
 {
-    KisNodeSP transformedNode = nullptr;
-    bool visitNextSibling, visitChildren;
+    if (!node->parent()) {
+        // This is the root node. Do not use nor visit the siblings,
+        // but always visit the children
+        return {nullptr, {false, true}};
+    }
+
+    if (node->inherits("KisMask")) {
+        // This is the a mask node. Do not use, nor visit the siblings,
+        // nor visit the children
+        return {nullptr, {false, false}};
+    }
 
     if (!node->visible()) {
-        // Do not visit the children if the node is hidden but visit the next sibling
-        visitNextSibling = true;
-        visitChildren = false;
+        // Do not use the node and do not visit the children if the node is
+        // hidden, but do visit the next sibling
+        return {nullptr, {true, false}};
+    }
 
-    } else if (!m_selectedLabels.contains(node->colorLabelIndex())) {
-        // If the node is not labeled appropriately it's children are still
-        // visited if it is a group, as well as the next sibling
-        visitNextSibling = true;
-        visitChildren = true;
+    if (!m_selectedLabels.contains(node->colorLabelIndex())) {
+        // Do not use this node if it is not labeled appropriately. The children
+        // should still be visited if it is a group. The next sibling should
+        // also be visited
+        return {nullptr, {true, node->inherits("KisGroupLayer")}};
+    }
 
-    } else if (node->inherits("KisCloneLayer")) {
+    if (node->inherits("KisCloneLayer")) {
         // Make a copy of the clone layer as a paint layer. The source layer
         // may not be color labeled and therefore not added to the temporary
         // image. So this ensures that the real contents are represented
         // in any case
         KisCloneLayerSP cloneLayer = dynamic_cast<KisCloneLayer*>(node.data());
-        transformedNode = cloneLayer->reincarnateAsPaintLayer();
-        // The next sibling is visited. Although this is not a group
-        // and does not have children, visitChildren is initialized to true
-        visitNextSibling = true;
-        visitChildren = true;
-
-    } else if (node->inherits("KisAdjustmentLayer")) {
+        KisNodeSP transformedNode = cloneLayer->reincarnateAsPaintLayer();
+        // Use the transformed node. The next sibling is visited, but not the
+        // children, which may be some masks
+        return {transformedNode, {true, false}};
+    }
+    
+    if (node->inherits("KisAdjustmentLayer")) {
         // Similar to the clone layer case. The filter layer uses the
         // composition of the layers below as source to apply the effect
         // so we must use a paint layer representation of the result
         // because the next sibling nodes may not be color labeled and
-        // therefore not added to the temporary image.
+        // therefore not added to the temporary image
         KisPaintDeviceSP proj = new KisPaintDevice(*(node->projection()));
-        KisPaintLayerSP newLayer = new KisPaintLayer(node->image(), node->name(), node->opacity(), proj);
-        newLayer->setX(newLayer->x() + node->x());
-        newLayer->setY(newLayer->y() + node->y());
-        newLayer->mergeNodeProperties(node->nodeProperties());
-        transformedNode = newLayer;
-        // This new node already has the contents of the next layers on
-        // the same level baked, so the next sibling nodes are not visited.
-        // Although this is not a group and does not have children,
-        // visitChildren is initialized to true
-        visitNextSibling = false;
-        visitChildren = true;
-
-    } else if (node->inherits("KisGroupLayer")) {
+        KisPaintLayerSP transformedNode = new KisPaintLayer(node->image(), node->name(), node->opacity(), proj);
+        transformedNode->setX(transformedNode->x() + node->x());
+        transformedNode->setY(transformedNode->y() + node->y());
+        transformedNode->mergeNodeProperties(node->nodeProperties());
+        // Use the transformed node. This new node already has the contents of
+        // the next layers on the same level baked, so the next sibling nodes
+        // are not visited. Do not visit the children, which may be some masks
+        return {transformedNode, {false, false}};
+    }
+    
+    if (node->inherits("KisGroupLayer")) {
         if (m_groupSelectionPolicy == GroupSelectionPolicy_NeverSelect ||
             (m_groupSelectionPolicy == GroupSelectionPolicy_SelectIfColorLabeled && node->colorLabelIndex() == 0)) {
-            // If the node is a group and should not be selected, it's children
-            // are still visited as well as the next sibling
-            visitNextSibling = true;
-            visitChildren = true;
-
+            // If this group node should not be used (that is, the projection of
+            // it's contents), it's children are always visited as well as
+            // the next sibling
+            return {nullptr, {true, true}};
         } else {
-            // Just add the group node, which adds also all the children
-            transformedNode = node;
-            // This group node already has all the children, so the child nodes
-            // are not visited. The next sibling is visited
-            visitNextSibling = true;
-            visitChildren = false;
+            // If this group node should be used (that is, the projection of
+            // it's contents), just add the node, which adds
+            // also all the children. This group node already has all the
+            // children, so the child nodes are not visited.
+            // The next sibling is visited
+            return {node, {true, false}};
         }
-    } else {
-        transformedNode = node;
-        visitNextSibling = true;
-        visitChildren = true;
     }
     
-    return {transformedNode, {visitNextSibling, visitChildren}};
+    // By default, visit the next sibling, but not the children
+    return {node, {true, false}};
 }
 
 bool KisMergeLabeledLayersCommand::collectNodes(KisNodeSP node, QList<KisNodeSP> &nodeList, ReferenceNodeInfoList &nodeInfoList) const
 {
     QPair<KisNodeSP, QPair<bool, bool>> result = collectNode(node);
     KisNodeSP collectedNode = result.first;
     const bool visitNextSibling = result.second.first;
     const bool visitChildren = result.second.second;
 
     if (collectedNode) {
         // If the node should be selected, it is added to the list
         nodeList << collectedNode;
         // Store additional info to check if the new list of reference nodes
         // is different. Use the original node to extract the info
         if (hastToCheckForChangesInNodes()) {
             const QUuid uuid = node->uuid();
             const int sequenceNumber = node->projection()->sequenceNumber();
             const int opacity = node->opacity();
             nodeInfoList.append({uuid, sequenceNumber, opacity});
         }
     }
 
     if (visitChildren) {
         node = node->lastChild();
         while (node) {
             const bool mustVisitNextSibling = collectNodes(node, nodeList, nodeInfoList);
             if (!mustVisitNextSibling) {
                 break;
             }
             node = node->prevSibling();


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return KisPaintDeviceSP(new KisPaintDevice(originalImage->colorSpace(), name));
}

QPair<KisNodeSP, QPair<bool, bool>> KisMergeLabeledLayersCommand::collectNode(KisNodeSP node) const
{
    if (!node->parent()) {
        // This is the root node. Do not use nor visit the siblings,
        // but always visit the children
        return {nullptr, {false, true}};
    }

```

### The later fix (66dd431ca6d548ca7e169cc7c66568df3243f417, 43 days later): Fix issue in KisMergeLabeledLayersCommand when masks where involved
```
66dd431ca6d548ca7e169cc7c66568df3243f417
2024-05-02
Fix issue in KisMergeLabeledLayersCommand when masks where involved

BUG:486419


diff --git a/libs/image/commands_new/KisMergeLabeledLayersCommand.cpp b/libs/image/commands_new/KisMergeLabeledLayersCommand.cpp
index 03e06869db..e0a9547bbf 100644
--- a/libs/image/commands_new/KisMergeLabeledLayersCommand.cpp
+++ b/libs/image/commands_new/KisMergeLabeledLayersCommand.cpp
@@ -99,13 +99,13 @@ QPair<KisNodeSP, QPair<bool, bool>> KisMergeLabeledLayersCommand::collectNode(Ki
         // but always visit the children
         return {nullptr, {false, true}};
     }
 
     if (node->inherits("KisMask")) {
-        // This is the a mask node. Do not use, nor visit the siblings,
-        // nor visit the children
-        return {nullptr, {false, false}};
+        // This is the a mask node. Do not use, nor visit the children,
+        // but visit the siblings as they may be normal layers
+        return {nullptr, {true, false}};
     }
 
     if (!node->visible()) {
         // Do not use the node and do not visit the children if the node is
         // hidden, but do visit the next sibling
@@ -179,11 +179,11 @@ bool KisMergeLabeledLayersCommand::collectNodes(KisNodeSP node, QList<KisNodeSP>
     if (collectedNode) {
         // If the node should be selected, it is added to the list
         nodeList << collectedNode;
         // Store additional info to check if the new list of reference nodes
         // is different. Use the original node to extract the info
-        if (hastToCheckForChangesInNodes()) {
+        if (hasToCheckForChangesInNodes()) {
             const QUuid uuid = node->uuid();
             const int sequenceNumber = node->projection()->sequenceNumber();
             const int opacity = node->opacity();
             nodeInfoList.append({uuid, sequenceNumber, opacity});
         }
@@ -208,15 +208,15 @@ void KisMergeLabeledLayersCommand::mergeLabeledLayers()
     QList<KisNodeSP> currentNodesList;
     ReferenceNodeInfoList currentNodeInfoList;
 
     collectNodes(m_currentRoot, currentNodesList, currentNodeInfoList);
 
-    if (hastToCheckForChangesInNodes()) {
+    if (hasToCheckForChangesInNodes()) {
         *m_newRefNodeInfoList = currentNodeInfoList;
     }
-    
-    if (hastToCheckForChangesInNodes() && !m_forceRegeneration && (currentNodeInfoList == *m_prevRefNodeInfoList)) {
+
+    if (hasToCheckForChangesInNodes() && !m_forceRegeneration && (currentNodeInfoList == *m_prevRefNodeInfoList)) {
         m_newRefPaintDevice->prepareClone(m_prevRefPaintDevice);
         m_newRefPaintDevice->makeCloneFromRough(m_prevRefPaintDevice, m_prevRefPaintDevice->extent());
     } else {
         QList<KisNodeSP> currentNodesListCopy;
         for (KisNodeSP node : currentNodesList) {
@@ -270,9 +270,9 @@ void KisMergeLabeledLayersCommand::mergeLabeledLayers()
     // KisImage should be deleted only in the GUI thread (it has timers)
     makeKisDeleteLaterWrapper(m_refImage)->deleteLater();
     m_refImage.clear();
 }
 
-bool KisMergeLabeledLayersCommand::hastToCheckForChangesInNodes() const
+bool KisMergeLabeledLayersCommand::hasToCheckForChangesInNodes() const
 {
     return m_prevRefNodeInfoList && m_newRefNodeInfoList && m_prevRefPaintDevice;
 }

```


## base: a8a6e3b:brushhud_dock.cpp

commit a8a6e3b34ecb025938e1cb25978f9d6c0e94ba77 (2024-02-07): Try to fix leaked widgets
file: plugins/dockers/brushhud/brushhud_dock.cpp

### The change
```
diff --git a/plugins/dockers/brushhud/brushhud_dock.cpp b/plugins/dockers/brushhud/brushhud_dock.cpp
index 02343da8dd..9923924183 100644
--- a/plugins/dockers/brushhud/brushhud_dock.cpp
+++ b/plugins/dockers/brushhud/brushhud_dock.cpp
@@ -5,36 +5,40 @@
  */
 
 #include "brushhud_dock.h"
 
 #include <klocalizedstring.h>
 
 #include <KoCanvasResourceProvider.h>
 #include <KoCanvasBase.h>
 
 #include "kis_brush_hud.h"
 #include "kis_canvas2.h"
 #include "KisViewManager.h"
 
 
 BrushHudDock::BrushHudDock( )
     : QDockWidget(i18nc("@title:window On-Canvas Brush Editor docker", "On-Canvas Brush Editor"))
     , m_canvas(0)
 {
 }
 
 void BrushHudDock::setCanvas(KoCanvasBase *canvas)
 {
     setEnabled(canvas != 0);
 
     if (m_canvas) {
         m_canvas->disconnectCanvasObserver(this);
     }
 
     m_canvas = dynamic_cast<KisCanvas2*>(canvas);
 
-    if (!m_canvas || !m_canvas->viewManager() || !m_canvas->resourceManager()) return;
-
-    m_brushHud = new KisBrushHud(m_canvas->viewManager()->canvasResourceProvider(), this);
-    setWidget(m_brushHud);
+    if (m_canvas && m_canvas->viewManager() && m_canvas->resourceManager()) {
+        m_brushHud = new KisBrushHud(m_canvas->viewManager()->canvasResourceProvider(), this);
+        setWidget(m_brushHud);
+    }
+    else {
+        setWidget(nullptr);
+        delete m_brushHud;
+    }
 }
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    : QDockWidget(i18nc("@title:window On-Canvas Brush Editor docker", "On-Canvas Brush Editor"))
    , m_canvas(0)
{
}

```

### The later fix (6d4f4d254fdd2687141c5dcff9e02dcda9999b27, 2 days later): Fix crash on Windows (double-delete)
```
6d4f4d254fdd2687141c5dcff9e02dcda9999b27
2024-02-09
Fix crash on Windows (double-delete)



diff --git a/plugins/dockers/brushhud/brushhud_dock.cpp b/plugins/dockers/brushhud/brushhud_dock.cpp
index 9923924183..66294a65c2 100644
--- a/plugins/dockers/brushhud/brushhud_dock.cpp
+++ b/plugins/dockers/brushhud/brushhud_dock.cpp
@@ -36,9 +36,8 @@ void BrushHudDock::setCanvas(KoCanvasBase *canvas)
         m_brushHud = new KisBrushHud(m_canvas->viewManager()->canvasResourceProvider(), this);
         setWidget(m_brushHud);
     }
     else {
         setWidget(nullptr);
-        delete m_brushHud;
     }
 }
 

```


## base: e8b886e:KisDynamicSensorFactoryRegistry.h

commit e8b886e9edab3fdd3c3907b2870ebb1a23122f13 (2022-09-14): Implement the first lager-based version of KisCurveOptionWidget
file: plugins/paintops/libpaintop/KisDynamicSensorFactoryRegistry.h

### The change
```
diff --git a/plugins/paintops/libpaintop/KisDynamicSensorFactoryRegistry.h b/plugins/paintops/libpaintop/KisDynamicSensorFactoryRegistry.h
new file mode 100644
index 0000000000..b0251d82cf
--- /dev/null
+++ b/plugins/paintops/libpaintop/KisDynamicSensorFactoryRegistry.h
@@ -0,0 +1,36 @@
+/*
+ *  SPDX-FileCopyrightText: 2022 Dmitry Kazakov <dimula73@gmail.com>
+ *
+ *  SPDX-License-Identifier: GPL-2.0-or-later
+ */
+#ifndef KISDYNAMICSENSORFACTORYREGISTRY_H
+#define KISDYNAMICSENSORFACTORYREGISTRY_H
+
+#include "KoGenericRegistry.h"
+#include "KisDynamicSensorFactory.h"
+#include "kritapaintop_export.h"
+
+class KRITAPIGMENT_EXPORT KisDynamicSensorFactoryRegistry : public KoGenericRegistry<KisDynamicSensorFactory*>
+{
+public:
+    KisDynamicSensorFactoryRegistry();
+    ~KisDynamicSensorFactoryRegistry();
+
+    static KisDynamicSensorFactoryRegistry* instance();
+
+private:
+    void addImpl(const KoID &id,
+                 int minimumValue,
+                 int maximumValue,
+                 const QString &minimumLabel,
+                 const QString &maximumLabel,
+                 const QString &valueSuffix);
+    void addImpl(const KoID &id,
+                 int minimumValue,
+                 int maximumValue,
+                 const QString &minimumLabel,
+                 std::function<QString(int)> calcMaximumLabel,
+                 const QString &valueSuffix);
+};
+
+#endif // KISDYNAMICSENSORFACTORYREGISTRY_H


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    void addImpl(const KoID &id,
                 int minimumValue,
                 int maximumValue,
                 const QString &minimumLabel,
                 const QString &maximumLabel,
                 const QString &valueSuffix);
    void addImpl(const KoID &id,
                 int minimumValue,
                 int maximumValue,
                 const QString &minimumLabel,
                 std::function<QString(int)> calcMaximumLabel,
                 const QString &valueSuffix);
};

#endif // KISDYNAMICSENSORFACTORYREGISTRY_H

    void addImpl(const KoID &id,
                 int minimumValue,
                 int maximumValue,
                 const QString &minimumLabel,
                 std::function<QString(int)> calcMaximumLabel,
                 const QString &valueSuffix);
};

#endif // KISDYNAMICSENSORFACTORYREGISTRY_H

```

### The later fix (f2b8b86c6a27d66d5c89bf9920e470a2a522cc23, 9 days later): Fix compilation on Windows
```
f2b8b86c6a27d66d5c89bf9920e470a2a522cc23
2022-09-23
Fix compilation on Windows



diff --git a/plugins/paintops/libpaintop/KisDynamicSensorFactoryRegistry.h b/plugins/paintops/libpaintop/KisDynamicSensorFactoryRegistry.h
index 95089d1e80..624d50e186 100644
--- a/plugins/paintops/libpaintop/KisDynamicSensorFactoryRegistry.h
+++ b/plugins/paintops/libpaintop/KisDynamicSensorFactoryRegistry.h
@@ -8,11 +8,11 @@
 
 #include "KoGenericRegistry.h"
 #include "KisDynamicSensorFactory.h"
 #include "kritapaintop_export.h"
 
-class KRITAPIGMENT_EXPORT KisDynamicSensorFactoryRegistry : public KoGenericRegistry<KisDynamicSensorFactory*>
+class PAINTOP_EXPORT KisDynamicSensorFactoryRegistry : public KoGenericRegistry<KisDynamicSensorFactory*>
 {
 public:
     KisDynamicSensorFactoryRegistry();
     ~KisDynamicSensorFactoryRegistry();
 

```


## base: 6191b91:kis_zoom_action.h

commit 6191b915c0e8ccb407986bd4fec3df1451b6c8b0 (2020-10-05): Add Fit To Height zooming and shortcut
file: libs/ui/input/kis_zoom_action.h

### The change
```
diff --git a/libs/ui/input/kis_zoom_action.h b/libs/ui/input/kis_zoom_action.h
index 78de9831bb..165b1ef55f 100644
--- a/libs/ui/input/kis_zoom_action.h
+++ b/libs/ui/input/kis_zoom_action.h
@@ -13,56 +13,57 @@
  *
  *  You should have received a copy of the GNU General Public License
  *  along with this program; if not, write to the Free Software
  *  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
  */
 
 #ifndef KIS_ZOOM_ACTION_H
 #define KIS_ZOOM_ACTION_H
 
 #include "kis_abstract_input_action.h"
 
 /**
  * \brief Zoom Canvas implementation of KisAbstractInputAction.
  *
  * The Zoom Canvas action zooms the canvas.
  */
 class KisZoomAction : public KisAbstractInputAction
 {
 public:
     /**
      * The different behaviours for this action.
      */
     enum Shortcuts {
         ZoomModeShortcut, ///< Toggle zoom mode.
         DiscreteZoomModeShortcut, ///< Toggle discrete zoom mode
         ZoomInShortcut, ///< Zoom in by a fixed amount.
         ZoomOutShortcut, ///< Zoom out by a fixed amount.
         ZoomResetShortcut, ///< Reset zoom to 100%.
         ZoomToPageShortcut, ///< Zoom fit to page.
         ZoomToWidthShortcut, ///< Zoom fit to width.
+        ZoomToHeightShortcut, ///< Zoom fit to height.
         RelativeZoomModeShortcut, ///< Toggle zoom mode relative to cursor
         RelativeDiscreteZoomModeShortcut ///< Toggle discrete zoom mode relative to cursor
     };
     explicit KisZoomAction();
     ~KisZoomAction() override;
 
     int priority() const override;
 
     void activate(int shortcut) override;
     void deactivate(int shortcut) override;
 
     void begin(int shortcut, QEvent *event = 0) override;
     void inputEvent(QEvent* event) override;
     void cursorMovedAbsolute(const QPointF &startPos, const QPointF &pos) override;
 
     bool isShortcutRequired(int shortcut) const override;
     bool supportsHiResInputEvents() const override;
 
     KisInputActionGroup inputActionGroup(int shortcut) const override;
 
 private:
     class Private;
     Private * const d;
 };
 
 #endif // KIS_ZOOM_ACTION_H


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 * Copyright (C) 2012 Arjen Hiemstra <ahiemstra@heimr.nl>
 *
 *  This program is free software; you can redistribute it and/or modify
 *  it under the terms of the GNU General Public License as published by
 *  the Free Software Foundation; either version 2 of the License, or
 *  (at your option) any later version.
 *
 *  This program is distributed in the hope that it will be useful,
 *  but WITHOUT ANY WARRANTY; without even the implied warranty of
 *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 *  GNU General Public License for more details.
 *
 *  You should have received a copy of the GNU General Public License
 *  along with this program; if not, write to the Free Software
 *  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
 */

#ifndef KIS_ZOOM_ACTION_H
#define KIS_ZOOM_ACTION_H

#include "kis_abstract_input_action.h"

/**
 * \brief Zoom Canvas implementation of KisAbstractInputAction.
 *
 * The Zoom Canvas action zooms the canvas.
 */
class KisZoomAction : public KisAbstractInputAction
{
public:
    /**
     * The different behaviours for this action.
     */
    enum Shortcuts {
        ZoomModeShortcut, ///< Toggle zoom mode.
        DiscreteZoomModeShortcut, ///< Toggle discrete zoom mode
        ZoomInShortcut, ///< Zoom in by a fixed amount.
        ZoomOutShortcut, ///< Zoom out by a fixed amount.
        ZoomResetShortcut, ///< Reset zoom to 100%.
        ZoomToPageShortcut, ///< Zoom fit to page.
        ZoomToWidthShortcut, ///< Zoom fit to width.
        ZoomToHeightShortcut, ///< Zoom fit to height.
        RelativeZoomModeShortcut, ///< Toggle zoom mode relative to cursor
        RelativeDiscreteZoomModeShortcut ///< Toggle discrete zoom mode relative to cursor
    };
    explicit KisZoomAction();
    ~KisZoomAction() override;

    int priority() const override;

    void activate(int shortcut) override;
    void deactivate(int shortcut) override;

    void begin(int shortcut, QEvent *event = 0) override;
    void inputEvent(QEvent* event) override;
    void cursorMovedAbsolute(const QPointF &startPos, const QPointF &pos) override;

    bool isShortcutRequired(int shortcut) const override;
    bool supportsHiResInputEvents() const override;

    KisInputActionGroup inputActionGroup(int shortcut) const override;

private:
    class Private;
    Private * const d;
};

```

### The later fix (3e810e688744494fcef98f5d75e9cdc7e564e6f8, 0 days later): Fix Zoom Shortcut ordering
```
3e810e688744494fcef98f5d75e9cdc7e564e6f8
2020-10-05
Fix Zoom Shortcut ordering

Previous commit inserted ZoomToHeightShortcut after ZoomToWidthShortcut
in Shortcuts enum. This result in RelativeZoomModeShortcut's
combinations to shortcut to "Fit Page Height" instead.

Fixed by moving ZoomToHeightShortcut to end of enum.

BUG:410929


diff --git a/libs/ui/input/kis_zoom_action.h b/libs/ui/input/kis_zoom_action.h
index 165b1ef55f..bd774eaa3a 100644
--- a/libs/ui/input/kis_zoom_action.h
+++ b/libs/ui/input/kis_zoom_action.h
@@ -38,13 +38,13 @@ public:
         ZoomInShortcut, ///< Zoom in by a fixed amount.
         ZoomOutShortcut, ///< Zoom out by a fixed amount.
         ZoomResetShortcut, ///< Reset zoom to 100%.
         ZoomToPageShortcut, ///< Zoom fit to page.
         ZoomToWidthShortcut, ///< Zoom fit to width.
-        ZoomToHeightShortcut, ///< Zoom fit to height.
         RelativeZoomModeShortcut, ///< Toggle zoom mode relative to cursor
-        RelativeDiscreteZoomModeShortcut ///< Toggle discrete zoom mode relative to cursor
+        RelativeDiscreteZoomModeShortcut, ///< Toggle discrete zoom mode relative to cursor
+        ZoomToHeightShortcut ///< Zoom fit to height.
     };
     explicit KisZoomAction();
     ~KisZoomAction() override;
 
     int priority() const override;

```


## base: 6ddc510:kis_opengl.cpp

commit 6ddc51090990c7e270540d83f9e7a129132f4ccf (2017-08-19): Attempt to restore OpenGL 2.1 support on non-OSX systems
file: libs/ui/opengl/kis_opengl.cpp

### The change
```
diff --git a/libs/ui/opengl/kis_opengl.cpp b/libs/ui/opengl/kis_opengl.cpp
index 39c341cfe4..8d66c13373 100644
--- a/libs/ui/opengl/kis_opengl.cpp
+++ b/libs/ui/opengl/kis_opengl.cpp
@@ -244,35 +244,36 @@ void KisOpenGL::setDefaultFormat(bool enableDebug, bool debugSynchronous)
     if (defaultFormatIsSet) {
         return;
     }
     defaultFormatIsSet = true;
     QSurfaceFormat format;
 #ifdef Q_OS_OSX
     format.setVersion(3, 2);
     format.setProfile(QSurfaceFormat::CoreProfile);
 #else
     // XXX This can be removed once we move to Qt5.7
     format.setVersion(3, 0);
     format.setProfile(QSurfaceFormat::CompatibilityProfile);
     format.setOptions(QSurfaceFormat::DeprecatedFunctions);
 #endif
     format.setDepthBufferSize(24);
     format.setStencilBufferSize(8);
     format.setSwapBehavior(QSurfaceFormat::DoubleBuffer);
     format.setSwapInterval(0); // Disable vertical refresh syncing
     isDebugEnabled = enableDebug;
     if (enableDebug) {
         format.setOption(QSurfaceFormat::DebugContext, true);
         isDebugSynchronous = debugSynchronous;
         qDebug() << "QOpenGLDebugLogger will be enabled, synchronous:" << debugSynchronous;
     }
     QSurfaceFormat::setDefaultFormat(format);
 }
 
 bool KisOpenGL::hasOpenGL()
 {
 #ifdef Q_OS_OSX
-    return (glMajorVersion >= 3 && glMinorVersion >= 2);
+    return ((glMajorVersion * 100 + glMinorVersion) >= 302);
 #else
-    return (glMajorVersion >= 3 && supportsDeprecatedFunctions);
+    return (glMajorVersion >= 3 && supportsDeprecatedFunctions) ||
+           ((glMajorVersion * 100 + glMinorVersion) == 201);
 #endif
 }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    QString version((const char*)f->glGetString(GL_VERSION));
    log.write(version.toLatin1());
    log.close();

    // Check if we have a bugged driver that needs fence workaround
    bool isOnX11 = false;
#ifdef HAVE_X11
    isOnX11 = true;
#endif

    if ((isOnX11 && Renderer.startsWith("AMD")) || cfg.forceOpenGLFenceWorkaround()) {
        NeedsFenceWorkaround = true;
    }

```

### The later fix (0ee46367ccdf2dbf1b25773818dc9000139227ec, 5 days later): Fix check for opengl
```
0ee46367ccdf2dbf1b25773818dc9000139227ec
2017-08-24
Fix check for opengl



diff --git a/libs/ui/opengl/kis_opengl.cpp b/libs/ui/opengl/kis_opengl.cpp
index 258bcc66d6..1577fb0f24 100644
--- a/libs/ui/opengl/kis_opengl.cpp
+++ b/libs/ui/opengl/kis_opengl.cpp
@@ -359,9 +359,9 @@ void KisOpenGL::setDefaultFormat(bool enableDebug, bool debugSynchronous)
 bool KisOpenGL::hasOpenGL()
 {
 #ifdef Q_OS_OSX
     return ((glMajorVersion * 100 + glMinorVersion) >= 302);
 #else
-    return (glMajorVersion >= 3 && supportsDeprecatedFunctions) ||
+    return (glMajorVersion >= 3 && (supportsDeprecatedFunctions || hasOpenGLES())) ||
            ((glMajorVersion * 100 + glMinorVersion) == 201);
 #endif
 }

```


## base: b6561de:KisWelcomePageWidget.cpp

commit b6561ded9afbf5933ebfd43cbc1d220c05ef031b (2018-06-29): Do some layout tweaks based on feedback
file: libs/ui/KisWelcomePageWidget.cpp

### The change
```
diff --git a/libs/ui/KisWelcomePageWidget.cpp b/libs/ui/KisWelcomePageWidget.cpp
index 965180e04a..3019873749 100644
--- a/libs/ui/KisWelcomePageWidget.cpp
+++ b/libs/ui/KisWelcomePageWidget.cpp
@@ -3,145 +3,185 @@
  *
  * This library is free software; you can redistribute it and/or
  * modify it under the terms of the GNU Library General Public
  * License as published by the Free Software Foundation; either
  * version 2 of the License, or (at your option) any later version.
  *
  * This library is distributed in the hope that it will be useful,
  * but WITHOUT ANY WARRANTY; without even the implied warranty of
  * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
  * Library General Public License for more details.
  *
  * You should have received a copy of the GNU Library General Public License
  * along with this library; see the file COPYING.LIB.  If not, write to
  * the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor,
  * Boston, MA 02110-1301, USA.
  */
 
 #include "KisWelcomePageWidget.h"
 #include <QDebug>
 #include <QDesktopServices>
 #include "kis_action_manager.h"
 #include "kactioncollection.h"
 #include "kis_action.h"
 
 #include "KConfigGroup"
 #include "KSharedConfig"
 
 #include <QListWidget>
 #include <QListWidgetItem>
 #include "kis_icon_utils.h"
+#include "krita_utils.h"
 #include "KoStore.h"
 
 
 KisWelcomePageWidget::KisWelcomePageWidget(QWidget *parent)
 {
    Q_UNUSED(parent);
    setupUi(this);
 
    recentDocumentsListView->viewport()->setAutoFillBackground(false);
    recentDocumentsListView->setSpacing(5);
+
+
+
+   QColor textColor = qApp->palette().color(QPalette::Text);
+   QColor backgroundColor = qApp->palette().color(QPalette::Background);
+
+   // make the welcome screen labels a subtle color so it doesn't clash with the main UI elements
+   QColor blendedColor = KritaUtils::blendColors(textColor, backgroundColor, 0.8);
+   QString blendedStyle = QString("color: ").append(blendedColor.name());
+
+
+   // what labels to change the color...
+   startTitleLabel->setStyleSheet(blendedStyle);
+   recentDocumentsLabel->setStyleSheet(blendedStyle);
+   helpTitleLabel->setStyleSheet(blendedStyle);
+   manualLink->setStyleSheet(blendedStyle);
+   gettingStartedLink->setStyleSheet(blendedStyle);
+   supportKritaLink->setStyleSheet(blendedStyle);
+   userCommunityLink->setStyleSheet(blendedStyle);
+   kritaWebsiteLink->setStyleSheet(blendedStyle);
+   sourceCodeLink->setStyleSheet(blendedStyle);
+
+   recentDocumentsListView->setStyleSheet(blendedStyle);
+
+   newFileLink->setStyleSheet(blendedStyle);
+   openFileLink->setStyleSheet(blendedStyle);
+   dragImageHereLabel->setStyleSheet(blendedStyle);
+
+
+
+   // add icons for new and open settings to make them stand out a bit more
+   openFileLink->setIconSize(QSize(30, 30));
+   newFileLink->setIconSize(QSize(30, 30));
+   openFileLink->setIcon(KisIconUtils::loadIcon("document-open"));
+   newFileLink->setIcon(KisIconUtils::loadIcon("document-new"));
+
+   // giving the drag area messaging a dotted border
+   QString dottedBorderStyle = QString("border: 2px dotted ").append(blendedColor.name());
+   dragImageHereLabel->setStyleSheet(dottedBorderStyle);
 }
 
 KisWelcomePageWidget::~KisWelcomePageWidget()
 {
 }
 
 void KisWelcomePageWidget::setMainWindow(KisMainWindow* mainWin)
 {
     if (mainWin) {
         mainWindow = mainWin;
 
 
         // set the shortcut links from actions
         newFileLinkShortcut->setText(QString("(") + mainWin->viewManager()->actionManager()->actionByName("file_new")->shortcut().toString() + QString(")"));
         openFileShortcut->setText(QString("(") + mainWin->viewManager()->actionManager()->actionByName("file_open")->shortcut().toString() + QString(")"));
 
 
         // grab recent files data
         recentFilesModel = new QStandardItemModel();
+        int recentDocumentsIterator = mainWindow->recentFilesUrls().length() > 5 ? 5 : mainWindow->recentFilesUrls().length(); // grab at most 5
 
-        for (int i = 0; i < mainWindow->recentFilesUrls().length(); i++ ) {
+        for (int i = 0; i < recentDocumentsIterator; i++ ) {
 
            QStandardItem *recentItem = new QStandardItem(1,2); // 1 row, 1 column
            QString recentFileUrlPath = mainWindow->recentFilesUrls().at(i).toString();
            QString fileName = recentFileUrlPath.split("/").last();
 
 
            // get thumbnail -- almost all Krita-supported formats save a thumbnail
            // this was mostly copied from the KisAutoSaveRecorvery file
            KoStore* store = KoStore::createStore(QUrl(recentFileUrlPath), KoStore::Read);
            if (store) {
                if(store->open(QString("Thumbnails/thumbnail.png"))
                   || store->open(QString("preview.png"))) {
 
                    QByteArray bytes = store->read(store->size());
                    store->close();
                    QImage img;
                    img.loadFromData(bytes);
                    recentItem->setIcon(QIcon(QPixmap::fromImage(img)));
                }else {
                    recentItem->setIcon(KisIconUtils::loadIcon("document-export"));
                }
 
                delete store;
            } else {
                recentItem->setIcon(KisIconUtils::loadIcon("document-export"));
            }
 
 
            // set the recent object with the data
            recentItem->setText(fileName); // what to display for the item
            recentItem->setToolTip(recentFileUrlPath);
 
            recentFilesModel->appendRow(recentItem);
         }
 
         recentDocumentsListView->setIconSize(QSize(48, 48));
         recentDocumentsListView->setModel(recentFilesModel);
         connect(recentDocumentsListView, SIGNAL(clicked(QModelIndex)), this, SLOT(recentDocumentClicked(QModelIndex)));
 
 
         // we need the view manager to actually call actions, so don't create the connections
         // until after the view manager is set
         connect(newFileLink, SIGNAL(clicked(bool)), this, SLOT(slotNewFileClicked()));
         connect(openFileLink, SIGNAL(clicked(bool)), this, SLOT(slotOpenFileClicked()));
 
         // URL link connections
         connect(manualLink, SIGNAL(clicked(bool)), this, SLOT(slotGoToManual()));
 
         connect(gettingStartedLink, SIGNAL(clicked(bool)), this, SLOT(slotGettingStarted()));
         connect(supportKritaLink, SIGNAL(clicked(bool)), this, SLOT(slotSupportKrita()));
         connect(userCommunityLink, SIGNAL(clicked(bool)), this, SLOT(slotUserCommunity()));
         connect(kritaWebsiteLink, SIGNAL(clicked(bool)), this, SLOT(slotKritaWebsite()));
         connect(sourceCodeLink, SIGNAL(clicked(bool)), this, SLOT(slotSourceCode()));
-
     }
 }
 
 
 void KisWelcomePageWidget::recentDocumentClicked(QModelIndex index)
 {
     QString fileUrl = index.data(Qt::ToolTipRole).toString();
     mainWindow->openDocument(QUrl(fileUrl), KisMainWindow::None );
 }
 
 
 void KisWelcomePageWidget::slotNewFileClicked()
 {
     mainWindow->slotFileNew();
 }
 
 void KisWelcomePageWidget::slotOpenFileClicked()
 {
     mainWindow->slotFileOpen();
 }
 
 void KisWelcomePageWidget::slotGoToManual()
 {
     QDesktopServices::openUrl(QUrl("https://docs.krita.org"));
 }
 
 void KisWelcomePageWidget::slotGettingStarted()
 {
     QDesktopServices::openUrl(QUrl("https://docs.krita.org/en/user_manual/getting_started.html"));
 }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 * Copyright (C) 2018 Scott Petrovic <scottpetrovic@gmail.com>
 *
 * This library is free software; you can redistribute it and/or
 * modify it under the terms of the GNU Library General Public
 * License as published by the Free Software Foundation; either
 * version 2 of the License, or (at your option) any later version.
 *
 * This library is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
 * Library General Public License for more details.
 *
 * You should have received a copy of the GNU Library General Public License
 * along with this library; see the file COPYING.LIB.  If not, write to
 * the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor,
 * Boston, MA 02110-1301, USA.
 */

#include "KisWelcomePageWidget.h"
#include <QDebug>
#include <QDesktopServices>
#include "kis_action_manager.h"
#include "kactioncollection.h"
#include "kis_action.h"

#include "KConfigGroup"
#include "KSharedConfig"

#include <QListWidget>
#include <QListWidgetItem>
#include "kis_icon_utils.h"
#include "krita_utils.h"
#include "KoStore.h"


KisWelcomePageWidget::KisWelcomePageWidget(QWidget *parent)
{
   Q_UNUSED(parent);
   setupUi(this);

   recentDocumentsListView->viewport()->setAutoFillBackground(false);
   recentDocumentsListView->setSpacing(5);



   QColor textColor = qApp->palette().color(QPalette::Text);
   QColor backgroundColor = qApp->palette().color(QPalette::Background);

   // make the welcome screen labels a subtle color so it doesn't clash with the main UI elements
   QColor blendedColor = KritaUtils::blendColors(textColor, backgroundColor, 0.8);
   QString blendedStyle = QString("color: ").append(blendedColor.name());


   // what labels to change the color...
   startTitleLabel->setStyleSheet(blendedStyle);
   recentDocumentsLabel->setStyleSheet(blendedStyle);
   helpTitleLabel->setStyleSheet(blendedStyle);
   manualLink->setStyleSheet(blendedStyle);
   gettingStartedLink->setStyleSheet(blendedStyle);
   supportKritaLink->setStyleSheet(blendedStyle);
   userCommunityLink->setStyleSheet(blendedStyle);
   kritaWebsiteLink->setStyleSheet(blendedStyle);
   sourceCodeLink->setStyleSheet(blendedStyle);

   recentDocumentsListView->setStyleSheet(blendedStyle);

   newFileLink->setStyleSheet(blendedStyle);
   openFileLink->setStyleSheet(blendedStyle);
   dragImageHereLabel->setStyleSheet(blendedStyle);



   // add icons for new and open settings to make them stand out a bit more
   openFileLink->setIconSize(QSize(30, 30));
   newFileLink->setIconSize(QSize(30, 30));
   openFileLink->setIcon(KisIconUtils::loadIcon("document-open"));
   newFileLink->setIcon(KisIconUtils::loadIcon("document-new"));

   // giving the drag area messaging a dotted border
   QString dottedBorderStyle = QString("border: 2px dotted ").append(blendedColor.name());
   dragImageHereLabel->setStyleSheet(dottedBorderStyle);
}

```

### The later fix (9b83d259a8ea54e6273f636506b245253bb90eac, 4 days later): Fix inconsistent colors on welcome screen. Don't show empty parenthesis if no shortcut assigned for new/open
```
9b83d259a8ea54e6273f636506b245253bb90eac
2018-07-03
Fix inconsistent colors on welcome screen. Don't show empty parenthesis if no shortcut assigned for new/open



diff --git a/libs/ui/KisWelcomePageWidget.cpp b/libs/ui/KisWelcomePageWidget.cpp
index 9458c41dbb..bb93b504f5 100644
--- a/libs/ui/KisWelcomePageWidget.cpp
+++ b/libs/ui/KisWelcomePageWidget.cpp
@@ -51,13 +51,19 @@ void KisWelcomePageWidget::setMainWindow(KisMainWindow* mainWin)
 {
     if (mainWin) {
         mainWindow = mainWin;
 
 
-        // set the shortcut links from actions
-        newFileLinkShortcut->setText(QString("(") + mainWin->viewManager()->actionManager()->actionByName("file_new")->shortcut().toString() + QString(")"));
-        openFileShortcut->setText(QString("(") + mainWin->viewManager()->actionManager()->actionByName("file_open")->shortcut().toString() + QString(")"));
+        // set the shortcut links from actions (only if a shortcut exists)
+        if ( mainWin->viewManager()->actionManager()->actionByName("file_new")->shortcut().toString() != "") {
+            newFileLinkShortcut->setText(QString("(") + mainWin->viewManager()->actionManager()->actionByName("file_new")->shortcut().toString() + QString(")"));
+        }
+
+        if (mainWin->viewManager()->actionManager()->actionByName("file_open")->shortcut().toString()  != "") {
+            openFileShortcut->setText(QString("(") + mainWin->viewManager()->actionManager()->actionByName("file_open")->shortcut().toString() + QString(")"));
+        }
+
 
         populateRecentDocuments();
         connect(recentDocumentsListView, SIGNAL(clicked(QModelIndex)), this, SLOT(recentDocumentClicked(QModelIndex)));
 
 
@@ -100,11 +106,11 @@ void KisWelcomePageWidget::slotUpdateThemeColors()
 
     QColor textColor = qApp->palette().color(QPalette::Text);
     QColor backgroundColor = qApp->palette().color(QPalette::Background);
 
     // make the welcome screen labels a subtle color so it doesn't clash with the main UI elements
-    QColor blendedColor = KritaUtils::blendColors(textColor, backgroundColor, 0.65);
+    QColor blendedColor = KritaUtils::blendColors(textColor, backgroundColor, 0.8);
     QString blendedStyle = QString("color: ").append(blendedColor.name());
 
 
     // what labels to change the color...
     startTitleLabel->setStyleSheet(blendedStyle);
@@ -114,19 +120,21 @@ void KisWelcomePageWidget::slotUpdateThemeColors()
     gettingStartedLink->setStyleSheet(blendedStyle);
     supportKritaLink->setStyleSheet(blendedStyle);
     userCommunityLink->setStyleSheet(blendedStyle);
     kritaWebsiteLink->setStyleSheet(blendedStyle);
     sourceCodeLink->setStyleSheet(blendedStyle);
+    newFileLinkShortcut->setStyleSheet(blendedStyle);
+    openFileShortcut->setStyleSheet(blendedStyle);
 
     recentDocumentsListView->setStyleSheet(blendedStyle);
 
     newFileLink->setStyleSheet(blendedStyle);
     openFileLink->setStyleSheet(blendedStyle);
-    dragImageHereLabel->setStyleSheet(blendedStyle);
+
 
     // giving the drag area messaging a dotted border
-    QString dottedBorderStyle = QString("border: 2px dotted ").append(blendedColor.name());
+    QString dottedBorderStyle = QString("border: 2px dotted ").append(blendedColor.name()).append("; color:").append(blendedColor.name()).append( ";");
     dragImageHereLabel->setStyleSheet(dottedBorderStyle);
 
 
     // make drop area QFrame have a dotted line
     dropFrameBorder->setObjectName("dropAreaIndicator");

```


## base: 4152879:KisWatershedWorkerTest.cpp

commit 4152879657dd18e4f3ff2e38d53453464e547bd2 (2017-11-09): Implement the first version of the Watershed algorithm for Colorize Mask
file: libs/image/tests/KisWatershedWorkerTest.cpp

### The change
```
diff --git a/libs/image/tests/KisWatershedWorkerTest.cpp b/libs/image/tests/KisWatershedWorkerTest.cpp
new file mode 100644
index 0000000000..2e85557e08
--- /dev/null
+++ b/libs/image/tests/KisWatershedWorkerTest.cpp
@@ -0,0 +1,76 @@
+/*
+ *  Copyright (c) 2017 Dmitry Kazakov <dimula73@gmail.com>
+ *
+ *  This program is free software; you can redistribute it and/or modify
+ *  it under the terms of the GNU General Public License as published by
+ *  the Free Software Foundation; either version 2 of the License, or
+ *  (at your option) any later version.
+ *
+ *  This program is distributed in the hope that it will be useful,
+ *  but WITHOUT ANY WARRANTY; without even the implied warranty of
+ *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+ *  GNU General Public License for more details.
+ *
+ *  You should have received a copy of the GNU General Public License
+ *  along with this program; if not, write to the Free Software
+ *  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
+ */
+
+#include "KisWatershedWorkerTest.h"
+
+#include <QTest>
+
+#include "kis_paint_device.h"
+#include "kis_painter.h"
+
+#include "kis_paint_device_debug_utils.h"
+
+#include "kis_gaussian_kernel.h"
+#include "krita_utils.h"
+
+#include "lazybrush/kis_lazy_fill_tools.h"
+#include "testutil.h"
+
+
+#include <lazybrush/KisWatershedWorker.h>
+
+inline KisPaintDeviceSP loadTestImage(const QString &name, bool convertToAlpha)
+{
+    QImage image(TestUtil::fetchDataFileLazy(name));
+    KisPaintDeviceSP dev = new KisPaintDevice(KoColorSpaceRegistry::instance()->rgb8());
+    dev->convertFromQImage(image, 0);
+
+    if (convertToAlpha) {
+        dev = KisPainter::convertToAlphaAsAlpha(dev);
+    }
+
+    return dev;
+}
+
+void KisWatershedWorkerTest::testWorker()
+{
+    KisPaintDeviceSP mainDev = loadTestImage("fill1_main.png", false);
+    KisPaintDeviceSP aLabelDev = loadTestImage("fill1_a_extra.png", true);
+    KisPaintDeviceSP bLabelDev = loadTestImage("fill1_b.png", true);
+    KisPaintDeviceSP resultColoring = new KisPaintDevice(mainDev->colorSpace());
+
+    KisPaintDeviceSP filteredMainDev = KisPainter::convertToAlphaAsGray(mainDev);
+    const QRect filterRect = filteredMainDev->exactBounds();
+    KisGaussianKernel::applyLoG(filteredMainDev,
+                                filterRect,
+                                2,
+                                QBitArray(), 0);
+
+    KisLazyFillTools::normalizeAlpha8Device(filteredMainDev, filterRect);
+
+    KIS_DUMP_DEVICE_2(filteredMainDev, filterRect, "main", "dd");
+    KIS_DUMP_DEVICE_2(aLabelDev, filterRect, "alabel", "dd");
+
+    KisWatershedWorker worker(filteredMainDev, resultColoring, filterRect);
+    worker.addKeyStroke(aLabelDev, KoColor(Qt::red, mainDev->colorSpace()));
+    worker.addKeyStroke(bLabelDev, KoColor(Qt::blue, mainDev->colorSpace()));
+    worker.run();
+
+}
+
+QTEST_MAIN(KisWatershedWorkerTest)


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 *  Copyright (c) 2017 Dmitry Kazakov <dimula73@gmail.com>
 *
 *  This program is free software; you can redistribute it and/or modify
 *  it under the terms of the GNU General Public License as published by
 *  the Free Software Foundation; either version 2 of the License, or
 *  (at your option) any later version.
 *
 *  This program is distributed in the hope that it will be useful,
 *  but WITHOUT ANY WARRANTY; without even the implied warranty of
 *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 *  GNU General Public License for more details.
 *
 *  You should have received a copy of the GNU General Public License
 *  along with this program; if not, write to the Free Software
 *  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
 */

#include "KisWatershedWorkerTest.h"

#include <QTest>

#include "kis_paint_device.h"
#include "kis_painter.h"

#include "kis_paint_device_debug_utils.h"

#include "kis_gaussian_kernel.h"
#include "krita_utils.h"

#include "lazybrush/kis_lazy_fill_tools.h"
#include "testutil.h"


#include <lazybrush/KisWatershedWorker.h>

inline KisPaintDeviceSP loadTestImage(const QString &name, bool convertToAlpha)
{
    QImage image(TestUtil::fetchDataFileLazy(name));
    KisPaintDeviceSP dev = new KisPaintDevice(KoColorSpaceRegistry::instance()->rgb8());
    dev->convertFromQImage(image, 0);

    if (convertToAlpha) {
        dev = KisPainter::convertToAlphaAsAlpha(dev);
    }

    return dev;
}

    QImage image(TestUtil::fetchDataFileLazy(name));
    KisPaintDeviceSP dev = new KisPaintDevice(KoColorSpaceRegistry::instance()->rgb8());
    dev->convertFromQImage(image, 0);

    if (convertToAlpha) {
        dev = KisPainter::convertToAlphaAsAlpha(dev);
    }

    KisWatershedWorker worker(filteredMainDev, resultColoring, filterRect);
    worker.addKeyStroke(aLabelDev, KoColor(Qt::red, mainDev->colorSpace()));
    worker.addKeyStroke(bLabelDev, KoColor(Qt::blue, mainDev->colorSpace()));
    worker.run();

}

QTEST_MAIN(KisWatershedWorkerTest)

```

### The later fix (7fcdca5bd0b3f8c10003650f51a5451a0f799b64, 8 days later): Fix watershed worker's unittest
```
7fcdca5bd0b3f8c10003650f51a5451a0f799b64
2017-11-17
Fix watershed worker's unittest



diff --git a/libs/image/tests/KisWatershedWorkerTest.cpp b/libs/image/tests/KisWatershedWorkerTest.cpp
index 7ce11cf229..a952a28713 100644
--- a/libs/image/tests/KisWatershedWorkerTest.cpp
+++ b/libs/image/tests/KisWatershedWorkerTest.cpp
@@ -97,24 +97,24 @@ void KisWatershedWorkerTest::testWorkerSmall()
     KisWatershedWorker worker(filteredMainDev, resultColoring, filterRect);
     worker.addKeyStroke(aLabelDev, KoColor(Qt::red, mainDev->colorSpace()));
     worker.addKeyStroke(bLabelDev, KoColor(Qt::blue, mainDev->colorSpace()));
     worker.run();
 
-    QCOMPARE(worker.testingGroupPositiveEdge(1, 0), 31);
+    QCOMPARE(worker.testingGroupPositiveEdge(1, 0), 35);
     QCOMPARE(worker.testingGroupNegativeEdge(1, 0), 0);
-    QCOMPARE(worker.testingGroupForeignEdge(1, 0), 9);
+    QCOMPARE(worker.testingGroupForeignEdge(1, 0), 5);
 
-    QCOMPARE(worker.testingGroupPositiveEdge(1, 255), 2);
-    QCOMPARE(worker.testingGroupNegativeEdge(1, 255), 11);
-    QCOMPARE(worker.testingGroupForeignEdge(1, 255), 5);
+    QCOMPARE(worker.testingGroupPositiveEdge(1, 255), 3);
+    QCOMPARE(worker.testingGroupNegativeEdge(1, 255), 15);
+    QCOMPARE(worker.testingGroupForeignEdge(1, 255), 8);
 
-    QCOMPARE(worker.testingGroupPositiveEdge(2, 0), 21);
+    QCOMPARE(worker.testingGroupPositiveEdge(2, 0), 22);
     QCOMPARE(worker.testingGroupNegativeEdge(2, 0), 0);
-    QCOMPARE(worker.testingGroupForeignEdge(2, 0), 7);
+    QCOMPARE(worker.testingGroupForeignEdge(2, 0), 6);
 
-    QCOMPARE(worker.testingGroupPositiveEdge(2, 255), 2);
-    QCOMPARE(worker.testingGroupNegativeEdge(2, 255), 5);
+    QCOMPARE(worker.testingGroupPositiveEdge(2, 255), 1);
+    QCOMPARE(worker.testingGroupNegativeEdge(2, 255), 6);
     QCOMPARE(worker.testingGroupForeignEdge(2, 255), 7);
 }
 
 void KisWatershedWorkerTest::testWorkerSmallWithAllies()
 {
@@ -139,75 +139,52 @@ void KisWatershedWorkerTest::testWorkerSmallWithAllies()
     KisWatershedWorker worker(filteredMainDev, resultColoring, filterRect);
     worker.addKeyStroke(aLabelDev, KoColor(Qt::red, mainDev->colorSpace()));
     worker.addKeyStroke(bLabelDev, KoColor(Qt::blue, mainDev->colorSpace()));
     worker.run();
 
-    QCOMPARE(worker.testingGroupPositiveEdge(1, 0), 25);
+    QCOMPARE(worker.testingGroupPositiveEdge(1, 0), 29);
     QCOMPARE(worker.testingGroupNegativeEdge(1, 0), 0);
-    QCOMPARE(worker.testingGroupForeignEdge(1, 0), 4);
+    QCOMPARE(worker.testingGroupForeignEdge(1, 0), 0);
     QCOMPARE(worker.testingGroupAllyEdge(1, 0), 1);
 
-    QCOMPARE(worker.testingGroupPositiveEdge(1, 255), 1);
-    QCOMPARE(worker.testingGroupNegativeEdge(1, 255), 7);
-    QCOMPARE(worker.testingGroupForeignEdge(1, 255), 2);
-    QCOMPARE(worker.testingGroupAllyEdge(1, 255), 4);
-    QCOMPARE(worker.testingGroupConflicts(1, 255, 3), 2);
+    QCOMPARE(worker.testingGroupPositiveEdge(1, 255), 2);
+    QCOMPARE(worker.testingGroupNegativeEdge(1, 255), 11);
+    QCOMPARE(worker.testingGroupForeignEdge(1, 255), 4);
+    QCOMPARE(worker.testingGroupAllyEdge(1, 255), 5);
+    QCOMPARE(worker.testingGroupConflicts(1, 255, 3), 4);
 
-    QCOMPARE(worker.testingGroupPositiveEdge(2, 0), 15);
+    QCOMPARE(worker.testingGroupPositiveEdge(2, 0), 16);
     QCOMPARE(worker.testingGroupNegativeEdge(2, 0), 0);
-    QCOMPARE(worker.testingGroupForeignEdge(2, 0), 4);
+    QCOMPARE(worker.testingGroupForeignEdge(2, 0), 5);
     QCOMPARE(worker.testingGroupAllyEdge(2, 0), 1);
-    QCOMPARE(worker.testingGroupConflicts(2, 0, 3), 4);
+    QCOMPARE(worker.testingGroupConflicts(2, 0, 3), 5);
 
     QCOMPARE(worker.testingGroupPositiveEdge(2, 255), 1);
-    QCOMPARE(worker.testingGroupNegativeEdge(2, 255), 6);
+    QCOMPARE(worker.testingGroupNegativeEdge(2, 255), 7);
     QCOMPARE(worker.testingGroupForeignEdge(2, 255), 1);
-    QCOMPARE(worker.testingGroupAllyEdge(2, 255), 4);
+    QCOMPARE(worker.testingGroupAllyEdge(2, 255), 5);
     QCOMPARE(worker.testingGroupConflicts(2, 255, 3), 1);
 
-    QCOMPARE(worker.testingGroupPositiveEdge(3, 0), 14);
+    QCOMPARE(worker.testingGroupPositiveEdge(3, 0), 13);
     QCOMPARE(worker.testingGroupNegativeEdge(3, 0), 0);
-    QCOMPARE(worker.testingGroupForeignEdge(3, 0), 4);
+    QCOMPARE(worker.testingGroupForeignEdge(3, 0), 5);
     QCOMPARE(worker.testingGroupAllyEdge(3, 0), 0);
-    QCOMPARE(worker.testingGroupConflicts(3, 0, 2), 4);
+    QCOMPARE(worker.testingGroupConflicts(3, 0, 2), 5);
 
-    QCOMPARE(worker.testingGroupPositiveEdge(3, 255), 2);
-    QCOMPARE(worker.testingGroupNegativeEdge(3, 255), 5);
-    QCOMPARE(worker.testingGroupForeignEdge(3, 255), 7);
+    QCOMPARE(worker.testingGroupPositiveEdge(3, 255), 1);
+    QCOMPARE(worker.testingGroupNegativeEdge(3, 255), 4);
+    QCOMPARE(worker.testingGroupForeignEdge(3, 255), 5);
     QCOMPARE(worker.testingGroupAllyEdge(3, 255), 0);
-    QCOMPARE(worker.testingGroupConflicts(3, 255, 1), 2);
+    QCOMPARE(worker.testingGroupConflicts(3, 255, 1), 4);
     QCOMPARE(worker.testingGroupConflicts(3, 255, 2), 1);
 
     worker.testingTryRemoveGroup(2, 0);
-    // TODO:verify numbers!
-}
-
-void KisWatershedWorkerTest::testWorkerSmallWithAscending()
-{
-    KisPaintDeviceSP mainDev = loadTestImage("fill5_main.png", false);
-    KisPaintDeviceSP aLabelDev = loadTestImage("fill5_a_extra_fuzzy.png", true);
-    KisPaintDeviceSP bLabelDev = loadTestImage("fill5_b.png", true);
-    KisPaintDeviceSP resultColoring = new KisPaintDevice(mainDev->colorSpace());
-
-    KisPaintDeviceSP filteredMainDev = KisPainter::convertToAlphaAsGray(mainDev);
-    const QRect filterRect = filteredMainDev->exactBounds();
-//    KisGaussianKernel::applyLoG(filteredMainDev,
-//                                filterRect,
-//                                2,
-//                                QBitArray(), 0);
-
-    KisLazyFillTools::normalizeAndInvertAlpha8Device(filteredMainDev, filterRect);
-
-    KIS_DUMP_DEVICE_2(filteredMainDev, filterRect, "main", "dd");
-    KIS_DUMP_DEVICE_2(aLabelDev, filterRect, "alabel", "dd");
-    KIS_DUMP_DEVICE_2(bLabelDev, filterRect, "blabel", "dd");
-
-    KisWatershedWorker worker(filteredMainDev, resultColoring, filterRect);
-    worker.addKeyStroke(aLabelDev, KoColor(Qt::red, mainDev->colorSpace()));
-    worker.addKeyStroke(bLabelDev, KoColor(Qt::blue, mainDev->colorSpace()));
-    worker.run();
 
-    worker.testingTryRemoveGroup(3, 0);
-    // TODO:verify numbers!
+    // check the group was really removed!
+    QCOMPARE(worker.testingGroupPositiveEdge(2, 0), 0);
+    QCOMPARE(worker.testingGroupNegativeEdge(2, 0), 0);
+    QCOMPARE(worker.testingGroupForeignEdge(2, 0), 0);
+    QCOMPARE(worker.testingGroupAllyEdge(2, 0), 0);
+    QCOMPARE(worker.testingGroupConflicts(2, 0, 3), 0);
 }
 
 QTEST_MAIN(KisWatershedWorkerTest)

```


## base: f2f791d:dlg_create_bundle.h

commit f2f791d4bc488d96c265b7990dcdf686dfe7f1db (2020-02-21): Fix saving bundle metadata to configuration
file: plugins/extensions/resourcemanager/dlg_create_bundle.h

### The change
```
diff --git a/plugins/extensions/resourcemanager/dlg_create_bundle.h b/plugins/extensions/resourcemanager/dlg_create_bundle.h
index 64e5c40c51..c243bcdfa0 100644
--- a/plugins/extensions/resourcemanager/dlg_create_bundle.h
+++ b/plugins/extensions/resourcemanager/dlg_create_bundle.h
@@ -29,60 +29,63 @@ class WdgDlgCreateBundle;
 }
 
 class DlgCreateBundle : public KoDialog
 {
     Q_OBJECT
 
 public:
     explicit DlgCreateBundle(KoResourceBundleSP bundle = nullptr, QWidget *parent = 0);
     ~DlgCreateBundle() override;
 
     QString bundleName() const;
     QString authorName() const;
     QString email() const;
     QString website() const;
     QString license() const;
     QString description() const;
     QString saveLocation() const;
     QString previewImage() const;
 
     QStringList selectedBrushes() const { return m_selectedBrushes; }
     QStringList selectedPresets() const { return m_selectedPresets; }
     QStringList selectedGradients() const { return m_selectedGradients; }
     QStringList selectedPatterns() const { return m_selectedPatterns; }
     QStringList selectedPalettes() const { return m_selectedPalettes; }
     QStringList selectedWorkspaces() const { return m_selectedWorkspaces; }
     QStringList selectedGamutMasks() const { return m_selectedGamutMasks; }
 
 private Q_SLOTS:
 
     void accept() override;
+    void reject() override;
+
     void selectSaveLocation();
     void addSelected();
     void removeSelected();
     void resourceTypeSelected(int idx);
     void getPreviewImage();
+    void saveToConfiguration();
 
 
 private:
 
     void putResourcesInTheBundle() const;
 
     QWidget *m_page;
     Ui::WdgDlgCreateBundle *m_ui;
 
     QList<int> m_selectedResourcesIds;
 
     QStringList m_selectedBrushes;
     QStringList m_selectedPresets;
     QStringList m_selectedGradients;
     QStringList m_selectedPatterns;
     QStringList m_selectedPalettes;
     QStringList m_selectedWorkspaces;
     QStringList m_selectedGamutMasks;
 
     QString m_previewImage;
 
     KoResourceBundleSP m_bundle;
 };
 
 #endif // KOBUNDLECREATIONWIDGET_H


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    void reject() override;

    void selectSaveLocation();
    void addSelected();
    void removeSelected();
    void resourceTypeSelected(int idx);
    void getPreviewImage();
    void saveToConfiguration();


private:

    void putResourcesInTheBundle() const;

    QWidget *m_page;
    Ui::WdgDlgCreateBundle *m_ui;

    QList<int> m_selectedResourcesIds;

    QStringList m_selectedBrushes;
    QStringList m_selectedPresets;
    QStringList m_selectedGradients;
    QStringList m_selectedPatterns;
    QStringList m_selectedPalettes;
    QStringList m_selectedWorkspaces;
    QStringList m_selectedGamutMasks;

    QString m_previewImage;

    KoResourceBundleSP m_bundle;
};

#endif // KOBUNDLECREATIONWIDGET_H

    void saveToConfiguration();


private:

    void putResourcesInTheBundle() const;

    QWidget *m_page;
    Ui::WdgDlgCreateBundle *m_ui;

    QList<int> m_selectedResourcesIds;

    QStringList m_selectedBrushes;
    QStringList m_selectedPresets;
    QStringList m_selectedGradients;
    QStringList m_selectedPatterns;
    QStringList m_selectedPalettes;
    QStringList m_selectedWorkspaces;
    QStringList m_selectedGamutMasks;

    QString m_previewImage;

    KoResourceBundleSP m_bundle;
};

#endif // KOBUNDLECREATIONWIDGET_H

```

### The later fix (11422dd744e27b16adb8bd2ba93bc1dfb255de82, 10 days later): Fix remembering the bundle name after saving it
```
11422dd744e27b16adb8bd2ba93bc1dfb255de82
2020-03-02
Fix remembering the bundle name after saving it

Before this commit, the bundle name would be remembered so creating a
new bundle would by defalt cause issues regarding overwriting a file.
This commit makes sure the bundle name, description and image is cleared
after successful saving of the bundle.


diff --git a/plugins/extensions/resourcemanager/dlg_create_bundle.h b/plugins/extensions/resourcemanager/dlg_create_bundle.h
index 70e36092f5..373895b08c 100644
--- a/plugins/extensions/resourcemanager/dlg_create_bundle.h
+++ b/plugins/extensions/resourcemanager/dlg_create_bundle.h
@@ -54,11 +54,11 @@ private Q_SLOTS:
     void selectSaveLocation();
     void addSelected();
     void removeSelected();
     void resourceTypeSelected(int idx);
     void getPreviewImage();
-    void saveToConfiguration();
+    void saveToConfiguration(bool full);
     void slotEmbedTags();
     QVector<KisTagSP> getTagsForEmbeddingInResource(QVector<KisTagSP> resourceTags) const;
 
 
 private:

```


## base: f427932:kis_mypaint_surface.cpp

commit f427932094a7903259e3d274f50ff11b47c97b9d (2020-06-25): Slight change in dabrect
file: plugins/paintops/mypaint/kis_mypaint_surface.cpp

### The change
```
diff --git a/plugins/paintops/mypaint/kis_mypaint_surface.cpp b/plugins/paintops/mypaint/kis_mypaint_surface.cpp
index a0b22d3263..2dbbac1632 100644
--- a/plugins/paintops/mypaint/kis_mypaint_surface.cpp
+++ b/plugins/paintops/mypaint/kis_mypaint_surface.cpp
@@ -26,78 +26,78 @@ KisMyPaintSurface::KisMyPaintSurface(KisPainter *painter, KisNodeSP node)
     m_surface->get_color = this->get_color;
 }
 
 /*GIMP's draw_dab and get_color code*/
 int KisMyPaintSurface::draw_dab(MyPaintSurface *self, float x, float y, float radius, float color_r, float color_g,
                                 float color_b, float opaque, float hardness, float color_a,
                                 float aspect_ratio, float angle, float lock_alpha, float colorize) {
 
     const float one_over_radius2 = 1.0f / (radius * radius);
     const double angle_rad = angle / 360 * 2 * M_PI;
     const float cs = cos(angle_rad);
     const float sn = sin(angle_rad);
     float normal_mode;
     float segment1_slope;
     float segment2_slope;
     float r_aa_start;
 
     hardness = CLAMP (hardness, 0.0f, 1.0f);
     segment1_slope = -(1.0f / hardness - 1.0f);
     segment2_slope = -hardness / (1.0f - hardness);
     aspect_ratio = max(1.0f, aspect_ratio);
 
     r_aa_start = radius - 1.0f;
     r_aa_start = max(r_aa_start, 0.0f);
     r_aa_start = (r_aa_start * r_aa_start) / aspect_ratio;
 
     normal_mode = opaque * (1.0f - colorize);
     colorize = opaque * colorize;
 
     const KoColorSpace *colorSpace = painter()->device()->colorSpace();
-    const QPoint pt = QPoint(x - radius, y - radius);
-    const QSize sz = QSize(2 * radius, 2 * radius);
+    const QPoint pt = QPoint(x - radius - 1, y - radius - 1);
+    const QSize sz = QSize(2 * (radius+1), 2 * (radius+1));
 
     const QRect dabRectAligned = QRect(pt, sz);
     const QPointF center = QPointF(x, y);
 
     QColor color = QColor(color_r*255, color_g*255, color_b*255, color_a*255);
     KisAlgebra2D::OuterCircle outer(center, radius);
 
     KisSequentialIterator it(painter()->device(), dabRectAligned);
 
     while(it.nextPixel()) {
 
         QPoint pt(it.x(), it.y());
 
-        qreal value = outer.fadeSq(pt);
+        //qreal value = outer.fadeSq(pt);
 
-        if(value > 1.0)
+        if(outer.value(pt) > 0.0)
             continue;
 
         qreal rr, base_alpha, alpha, dst_alpha, r, g, b, a;
         qreal opacity;
 
         if (radius < 3.0) {
             rr = calculate_rr_antialiased (it.x(), it.y(), x, y, aspect_ratio, sn, cs, one_over_radius2, r_aa_start);
         }
         else {
             rr = calculate_rr (it.x(), it.y(), x, y, aspect_ratio, sn, cs, one_over_radius2);
         }
 
         //qDebug() << colorSpace;
 //        KoColor dstPixel(colorSpace);
 //        QColor dstQColor;
         //colorSpace->toQColor(it.rawData(), &dstQColor);
 
      //   memcpy(dstPixel.data(), it.rawData(), painter()->device()->pixelSize());
        // qDebug() << dstPixel;
         //dstPixel.toQColor(&dstQColor);
         //qDebug() << dstPixel.data()[0] << " " << dstPixel.data()[1] << " " << dstPixel.data()[2] << " " <<dstPixel.data()[3];
         //qDebug() << dstPixel;
         //dstPixel.
         //qDebug() << dstQColor;
 
         base_alpha = calculate_alpha_for_rr (rr, hardness, segment1_slope, segment2_slope);
         alpha = base_alpha * normal_mode;
 
         //dstPixel.toQColor().getRgbF(&r, &g, &b, &dst_alpha);
         //dstQColor.getRgbF(&r, &g, &b, &dst_alpha);


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        QPoint pt(it.x(), it.y());

        //qreal value = outer.fadeSq(pt);

        if(outer.value(pt) > 0.0)
            continue;

        qreal rr, base_alpha, alpha, dst_alpha, r, g, b, a;
        qreal opacity;

        if (radius < 3.0) {
            rr = calculate_rr_antialiased (it.x(), it.y(), x, y, aspect_ratio, sn, cs, one_over_radius2, r_aa_start);
        }

```

### The later fix (219edc0e6a52d2916f995b481a96115c29779593, 1 days later): Fix for 1pixel preset
```
219edc0e6a52d2916f995b481a96115c29779593
2020-06-26
Fix for 1pixel preset



diff --git a/plugins/paintops/mypaint/kis_mypaint_surface.cpp b/plugins/paintops/mypaint/kis_mypaint_surface.cpp
index 0786ae4df4..18454d9e22 100644
--- a/plugins/paintops/mypaint/kis_mypaint_surface.cpp
+++ b/plugins/paintops/mypaint/kis_mypaint_surface.cpp
@@ -88,11 +88,11 @@ int KisMyPaintSurface::drawDabImpl(MyPaintSurface *self, float x, float y, float
 
         QPoint pt(it.x(), it.y());
 
         //qreal value = outer.fadeSq(pt);
 
-        if(outer.value(pt) > 0.0)
+        if(outer.fadeSq(pt) > 1.0f)
             continue;
 
         qreal rr, base_alpha, alpha, dst_alpha, r, g, b, a;
         qreal opacity;
 

```


## base: a65662a:KoTextEditor.cpp

commit a65662ad36804c4999064b3d2486db762333e0f3 (2012-02-21): Turn the delete upside down so now:  deleteChar()  deletePreviousChar() are the primary entry (and not internal methods)
file: libs/kotext/KoTextEditor.cpp

### The change
```
diff --git a/libs/kotext/KoTextEditor.cpp b/libs/kotext/KoTextEditor.cpp
index 8ac671b91e..ce2a88bc0f 100644
--- a/libs/kotext/KoTextEditor.cpp
+++ b/libs/kotext/KoTextEditor.cpp
@@ -1,34 +1,35 @@
 /* This file is part of the KDE project
  * Copyright (C) 2009 Pierre Stirnweiss <pstirnweiss@googlemail.com>
  * Copyright (C) 2006-2010 Thomas Zander <zander@kde.org>
  * Copyright (c) 2011 Boudewijn Rempt <boud@kogmbh.com>
+ * Copyright (C) 2011-2012 C. Boemann <cbo@boemann.dk>
  *
  * This library is free software; you can redistribute it and/or
  * modify it under the terms of the GNU Library General Public
  * License as published by the Free Software Foundation; either
  * version 2 of the License, or (at your option) any later version.
  *
  * This library is distributed in the hope that it will be useful,
  * but WITHOUT ANY WARRANTY; without even the implied warranty of
  * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
  * Library General Public License for more details.
  *
  * You should have received a copy of the GNU Library General Public License
  * along with this library; see the file COPYING.LIB.  If not, write to
  * the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor,
  * Boston, MA 02110-1301, USA.
  */
 
 #include "KoTextEditor.h"
 #include "KoTextEditor_p.h"
 
 #include "KoDocumentRdfBase.h"
 #include "KoBookmark.h"
 #include "KoInlineTextObjectManager.h"
 #include <KoOdf.h>
 #include <KoInlineNote.h>
 #include <KoTextPaste.h>
 #include <KoShapeController.h>
 #include <KoTextOdfSaveHelper.h>
 #include "KoTextAnchor.h"
 #include "KoTextDocument.h"
@@ -779,101 +780,60 @@ void KoTextEditor::setTextBackgroundColor(const QColor &color)
     if (isEditProtected()) {
         return;
     }
 
     d->updateState(KoTextEditor::Private::Format, i18n("Set Background Color"));
     QTextCharFormat format;
     format.setBackground(QBrush(color));
     QTextCharFormat prevFormat(d->caret.charFormat());
     d->caret.mergeCharFormat(format);
     registerTrackedChange(d->caret, KoGenChange::FormatChange, i18n("Set Background Color"), format, prevFormat, false);
     d->updateState(KoTextEditor::Private::NoOp);
     emit textFormatChanged();
 }
 
 void KoTextEditor::setTextColor(const QColor &color)
 {
     if (isEditProtected()) {
         return;
     }
 
     d->updateState(KoTextEditor::Private::Format, i18n("Set Text Color"));
     QTextCharFormat format;
     format.setForeground(QBrush(color));
     QTextCharFormat prevFormat(d->caret.charFormat());
     d->caret.mergeCharFormat(format);
     registerTrackedChange(d->caret, KoGenChange::FormatChange, i18n("Set Text Color"), format, prevFormat, false);
     d->updateState(KoTextEditor::Private::NoOp);
     emit textFormatChanged();
 }
 
-class KoTextVisitor
-{
-public:
-    KoTextVisitor(KoTextEditor *editor)
-        : m_abortVisiting(false)
-        , m_editor(editor)
-    {
-    }
-
-    virtual ~KoTextVisitor() {}
-    // called whenever a visit was prevented by editprotection
-    virtual void nonVisit() {}
-
-    virtual void visitFragmentSelection(QTextCursor )
-    {
-    }
-
-    // The default implementation calls visitFragmentSelection on each fragment.intersect.selection
-    virtual void visitBlock(QTextBlock block, const QTextCursor &caret)
-    {
-        for (QTextBlock::iterator it = block.begin(); it != block.end(); ++it) {
-            QTextCursor fragmentSelection(caret);
-            fragmentSelection.setPosition(qMax(caret.selectionStart(), it.fragment().position()));
-            fragmentSelection.setPosition(qMin(caret.selectionEnd(), it.fragment().position() + it.fragment().length()), QTextCursor::KeepAnchor);
-
-            if (fragmentSelection.anchor() >= fragmentSelection.position()) {
-                continue;
-            }
-
-            visitFragmentSelection(fragmentSelection);
-        }
-    }
-
-    bool abortVisiting() { return m_abortVisiting;}
-    void setAbortVisiting(bool abort) {m_abortVisiting = abort;}
-    KoTextEditor * editor() {return m_editor;}
-private:
-    bool m_abortVisiting;
-    KoTextEditor *m_editor;
-};
-
 class SetCharacterStyleVisitor : public KoTextVisitor
 {
 public:
     SetCharacterStyleVisitor(KoTextEditor *editor, KoCharacterStyle *style)
         : KoTextVisitor(editor)
         , m_style(style)
     {
     }
 
     virtual void visitBlock(QTextBlock block, const QTextCursor &caret)
     {
         m_newFormat = block.charFormat();
         m_style->applyStyle(m_newFormat);
         m_style->ensureMinimalProperties(m_newFormat);
 
         KoTextVisitor::visitBlock(block, caret);
 
         QList<QTextCharFormat>::Iterator it = m_formats.begin();
         foreach(QTextCursor cursor, m_cursors) {
             QTextFormat prevFormat(cursor.charFormat());
             cursor.setCharFormat(*it);
             editor()->registerTrackedChange(cursor, KoGenChange::FormatChange, i18n("Set Character Style"), *it, prevFormat, false);
             ++it;
         }
     }
 
     virtual void visitFragmentSelection(QTextCursor fragmentSelection)
     {
         QTextCharFormat format = m_newFormat;
         fragmentSelection.charFormat();
@@ -1296,102 +1256,102 @@ bool KoTextEditor::paste(KoTextEditor *editor,
             bool weOwnRdfModel = true;
             rdfModel = Soprano::createModel();
             if (rdf) {
                 delete rdfModel;
                 rdfModel = rdf->model();
                 weOwnRdfModel = false;
             }
 #endif
 
             //kDebug() << "pasting odf text";
             KoTextPaste paste(this, shapeController, rdfModel);
             paste.paste(odfType, data);
             //kDebug() << "done with pasting odf";
 
 #ifdef SHOULD_BUILD_RDF
             if (rdf) {
                 rdf->updateInlineRdfStatements(d->document);
             }
             if (weOwnRdfModel && rdfModel) {
                 delete rdfModel;
             }
 #endif
         }
     }
 
     endEditBlock();
 
     return true;
 }
 
-void KoTextEditor::deleteChar(MoveOperation direction, KoShapeController *shapeController)
+void KoTextEditor::deleteChar(bool previous, KoShapeController *shapeController)
 {
     if (isEditProtected()) {
         return;
     }
 
     // Find out if we should track changes or not
     KoChangeTracker *ct = KoTextDocument(d->document).changeTracker();
     bool trackChanges = false;
     if (ct && ct->recordChanges()) {
         trackChanges = true;
     }
 
-    if (direction == PreviousChar) {
+    if (previous) {
         if (d->caret.block().blockFormat().hasProperty(KoParagraphStyle::HiddenByTable)) {
             movePosition(QTextCursor::PreviousCharacter);
             return; // it becomes just a cursor movement;
         }
     } else {
         QTextCursor tmpCursor = d->caret;
         tmpCursor.movePosition(QTextCursor::NextCharacter);
         if (tmpCursor.block().blockFormat().hasProperty(KoParagraphStyle::HiddenByTable)) {
             movePosition(QTextCursor::NextCharacter);
             return; // it becomes just a cursor movement;
         }
 
     }
 
     if (trackChanges) {
-        if (direction == PreviousChar) {
+        if (previous) {
             addCommand(new ChangeTrackedDeleteCommand(ChangeTrackedDeleteCommand::PreviousChar,
                                                       d->document,
                                                       shapeController));
         }
         else {
             addCommand(new ChangeTrackedDeleteCommand(ChangeTrackedDeleteCommand::NextChar,
                                                       d->document,
                                                       shapeController));
         }
     }
     else {
-        if (direction == PreviousChar) {
+        if (previous) {
             addCommand(new DeleteCommand(DeleteCommand::PreviousChar,
                                          d->document,
                                          shapeController));
         }
         else {
             addCommand(new DeleteCommand(DeleteCommand::NextChar,
                                          d->document,
                                          shapeController));
         }
     }
 }
 
 void KoTextEditor::toggleListNumbering(bool numberingEnabled)
 {
     if (isEditProtected()) {
         return;
     }
 
     addCommand(new ListItemNumberingCommand(block(), numberingEnabled));
     emit textFormatChanged();
 }
 
 void KoTextEditor::setListProperties(const KoListLevelProperties &llp,
                                      ChangeListFlags flags)
 {
     if (isEditProtected()) {
         return;
     }
 
     if (flags & AutoListStyle && d->caret.block().textList() == 0) {
@@ -1436,160 +1396,147 @@ bool KoTextEditor::atEnd() const
 {
     QVariant resource = d->caret.document()->resource(KoTextDocument::AuxillaryFrame,
     KoTextDocument::AuxillaryFrameURL);
     QTextFrame *auxFrame = resource.value<QTextFrame *>();
     if (auxFrame) {
         if (d->caret.position() == auxFrame->firstPosition() - 1) {
             return true;
         }
         return false;
     }
     return d->caret.atEnd();
 }
 
 bool KoTextEditor::atStart() const
 {
     return d->caret.atStart();
 }
 
 QTextBlock KoTextEditor::block() const
 {
     return d->caret.block();
 }
 
 QTextCharFormat KoTextEditor::blockCharFormat() const
 {
     return d->caret.blockCharFormat();
 }
 
 QTextBlockFormat KoTextEditor::blockFormat() const
 {
-    return d->caret.blockFormat();
+     return d->caret.blockFormat();
 }
 
 int KoTextEditor::blockNumber() const
 {
     return d->caret.blockNumber();
 }
 
 QTextCharFormat KoTextEditor::charFormat() const
 {
     return d->caret.charFormat();
 }
 
 void KoTextEditor::clearSelection()
 {
     d->caret.clearSelection();
 }
 
 int KoTextEditor::columnNumber() const
 {
     return d->caret.columnNumber();
 }
 
 void KoTextEditor::deleteChar()
 {
     if (isEditProtected()) {
         return;
     }
 
     if (!d->caret.hasSelection()) {
         if (d->caret.atEnd())
             return;
 
         // We also need to refuse delete if it will delete a note frame
         QTextCursor after(d->caret);
         after.movePosition(QTextCursor::NextCharacter);
 
         QTextFrame *beforeFrame = d->caret.currentFrame();
         while (qobject_cast<QTextTable *>(beforeFrame)) {
             beforeFrame = beforeFrame->parentFrame();
         }
 
         QTextFrame *afterFrame = after.currentFrame();
         while (qobject_cast<QTextTable *>(afterFrame)) {
             afterFrame = afterFrame->parentFrame();
         }
         if (beforeFrame != afterFrame) {
             return;
         }
     }
 
-    QTextCharFormat charFormat = d->caret.charFormat();
-
-    if (!d->caret.hasSelection())
-        d->caret.movePosition(QTextCursor::NextCharacter, QTextCursor::KeepAnchor);
-
-    d->caret.deleteChar();
-
-    d->caret.setCharFormat(charFormat);
+    deleteChar(false, 0);
 
     emit cursorPositionChanged();
 }
 
 void KoTextEditor::deletePreviousChar()
 {
     if (isEditProtected()) {
         return;
     }
 
     if (!d->caret.hasSelection()) {
         if (d->caret.atStart())
             return;
 
         // We also need to refuse delete if it will delete a note frame
         QTextCursor after(d->caret);
         after.movePosition(QTextCursor::PreviousCharacter);
 
         QTextFrame *beforeFrame = d->caret.currentFrame();
         while (qobject_cast<QTextTable *>(beforeFrame)) {
             beforeFrame = beforeFrame->parentFrame();
         }
 
         QTextFrame *afterFrame = after.currentFrame();
         while (qobject_cast<QTextTable *>(afterFrame)) {
             afterFrame = afterFrame->parentFrame();
         }
 
         if (beforeFrame != afterFrame) {
             return;
         }
     }
 
-    QTextCharFormat charFormat = d->caret.charFormat();
-
-    if (!d->caret.hasSelection())
-        d->caret.movePosition(QTextCursor::PreviousCharacter, QTextCursor::KeepAnchor);
-
-    d->caret.deleteChar();
+    deleteChar(true, 0);
 
-    d->caret.setCharFormat(charFormat);
     emit cursorPositionChanged();
 }
 
 const QTextDocument *KoTextEditor::document() const
 {
     return d->caret.document();
 }
 
 bool KoTextEditor::hasComplexSelection() const
 {
     return d->caret.hasComplexSelection();
 }
 
 bool KoTextEditor::hasSelection() const
 {
     return d->caret.hasSelection();
 }
 
 
 class ProtectionCheckVisitor : public KoTextVisitor
 {
 public:
     ProtectionCheckVisitor(const KoTextEditor *editor)
         : KoTextVisitor(const_cast<KoTextEditor *>(editor))
     {
     }
 
     // override super's implementation to not waste cpu cycles
     virtual void visitBlock(QTextBlock , const QTextCursor &)
     {


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 * Copyright (C) 2011-2012 C. Boemann <cbo@boemann.dk>
 *
 * This library is free software; you can redistribute it and/or
 * modify it under the terms of the GNU Library General Public
 * License as published by the Free Software Foundation; either
 * version 2 of the License, or (at your option) any later version.
 *
 * This library is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
 * Library General Public License for more details.
 *
 * You should have received a copy of the GNU Library General Public License
 * along with this library; see the file COPYING.LIB.  If not, write to
 * the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor,
 * Boston, MA 02110-1301, USA.
 */

#include "KoTextEditor.h"
#include "KoTextEditor_p.h"

#include "KoDocumentRdfBase.h"
#include "KoBookmark.h"
#include "KoInlineTextObjectManager.h"
#include <KoOdf.h>
#include <KoInlineNote.h>
#include <KoTextPaste.h>
#include <KoShapeController.h>
#include <KoTextOdfSaveHelper.h>
#include "KoTextAnchor.h"
#include "KoTextDocument.h"
#include "KoTextDrag.h"
#include "KoTextLocator.h"
#include "KoTextOdfSaveHelper.h"
#include "KoTableOfContentsGeneratorInfo.h"
#include "KoBibliographyInfo.h"
#include "changetracker/KoChangeTracker.h"
#include "changetracker/KoChangeTrackerElement.h"
#include "changetracker/KoDeleteChangeMarker.h"
#include "styles/KoCharacterStyle.h"
#include "styles/KoParagraphStyle.h"
#include "styles/KoStyleManager.h"
#include "styles/KoTableCellStyle.h"
#include "styles/KoTableColumnStyle.h"
#include "styles/KoTableRowStyle.h"
#include "KoTableColumnAndRowStyleManager.h"
#include "commands/DeleteTableRowCommand.h"
#include "commands/DeleteTableColumnCommand.h"
#include "commands/InsertTableRowCommand.h"
#include "commands/InsertTableColumnCommand.h"
#include "commands/TextPasteCommand.h"
#include "commands/ChangeTrackedDeleteCommand.h"
#include "commands/ListItemNumberingCommand.h"
#include "commands/ChangeListCommand.h"
#include "commands/InsertInlineObjectCommand.h"
#include "commands/DeleteCommand.h"
#include "commands/DeleteAnchorsCommand.h"
#include "KoInlineCite.h"
#include <KoShapeCreateCommand.h>

#include <KLocale>
#include <kundo2stack.h>

#include <QApplication>
#include <QFontDatabase>
#include <QTextBlock>
#include <QTextBlockFormat>
#include <QTextCharFormat>
#include <QTextDocument>
#include <QTextDocumentFragment>
#include <QTextFormat>
#include <QTextTable>
#include <QTextTableCell>
#include <QTimer>
#include <QString>
#include <kundo2command.h>

#include <kdebug.h>
#include "KoTextDebug.h"

#ifdef SHOULD_BUILD_RDF
#include <rdf/KoDocumentRdf.h>
#else
#include "KoTextSopranoRdfModel_p.h"
#endif

Q_DECLARE_METATYPE(QTextFrame*)

/*Private*/

KoTextEditor::Private::Private(KoTextEditor *qq, QTextDocument *document)
    : q(qq)
    , document (document)
    , addNewCommand(true)
    , inCustomCommand(0)
    , editProtectionCached(false)
{
    caret = QTextCursor(document);
    editorState = NoOp;
}

            KoTextPaste paste(this, shapeController, rdfModel);
            paste.paste(odfType, data);
            //kDebug() << "done with pasting odf";

#ifdef SHOULD_BUILD_RDF
            if (rdf) {
                rdf->updateInlineRdfStatements(d->document);
            }

    emit textFormatChanged();
}


int KoTextEditor::anchor() const
{
    return d->caret.anchor();
}

bool KoTextEditor::atBlockEnd() const
{
    return d->caret.atBlockEnd();
}

bool KoTextEditor::atBlockStart() const
{
    return d->caret.atBlockStart();
}

bool KoTextEditor::atEnd() const
{
    QVariant resource = d->caret.document()->resource(KoTextDocument::AuxillaryFrame,
    KoTextDocument::AuxillaryFrameURL);
    QTextFrame *auxFrame = resource.value<QTextFrame *>();
    if (auxFrame) {
        if (d->caret.position() == auxFrame->firstPosition() - 1) {
            return true;
        }
        return false;
    }

        QTextCursor after(d->caret);
        after.movePosition(QTextCursor::NextCharacter);

        QTextFrame *beforeFrame = d->caret.currentFrame();
        while (qobject_cast<QTextTable *>(beforeFrame)) {
            beforeFrame = beforeFrame->parentFrame();
        }

        QTextCursor after(d->caret);
        after.movePosition(QTextCursor::PreviousCharacter);

        QTextFrame *beforeFrame = d->caret.currentFrame();
        while (qobject_cast<QTextTable *>(beforeFrame)) {
            beforeFrame = beforeFrame->parentFrame();
        }

```

### The later fix (2fb822c20e809f834c77d99535b7a9c6d00c5327, 0 days later): Fix delete command stuff
```
2fb822c20e809f834c77d99535b7a9c6d00c5327
2012-02-21
Fix delete command stuff



diff --git a/libs/kotext/KoTextEditor.cpp b/libs/kotext/KoTextEditor.cpp
index 90d79407af..4ed33200a4 100644
--- a/libs/kotext/KoTextEditor.cpp
+++ b/libs/kotext/KoTextEditor.cpp
@@ -1283,17 +1283,18 @@ bool KoTextEditor::paste(KoTextEditor *editor,
     endEditBlock();
 
     return true;
 }
 
-//TODO use the KoTextDocument shapeController. Then remove the parameter sent from TextTool
-void KoTextEditor::deleteChar(bool previous, KoShapeController *shapeController)
+void KoTextEditor::deleteChar(bool previous)
 {
     if (isEditProtected()) {
         return;
     }
 
+    KoShapeController *shapeController = KoTextDocument(d->document).shapeController();
+
     // Find out if we should track changes or not
     KoChangeTracker *ct = KoTextDocument(d->document).changeTracker();
     bool trackChanges = false;
     if (ct && ct->recordChanges()) {
         trackChanges = true;
@@ -1475,11 +1476,11 @@ void KoTextEditor::deleteChar()
         if (beforeFrame != afterFrame) {
             return;
         }
     }
 
-    deleteChar(false, 0);
+    deleteChar(false);
 
     emit cursorPositionChanged();
 }
 
 void KoTextEditor::deletePreviousChar()
@@ -1509,11 +1510,11 @@ void KoTextEditor::deletePreviousChar()
         if (beforeFrame != afterFrame) {
             return;
         }
     }
 
-    deleteChar(true, 0);
+    deleteChar(true);
 
     emit cursorPositionChanged();
 }
 
 const QTextDocument *KoTextEditor::document() const

```


## base: 4d75660:KoMainWindow.cpp

commit 4d756605cf9fd9b0214e88f652e8d642ba97175b (2013-09-30): Do not save an unmodified document
file: libs/main/KoMainWindow.cpp

### The change
```
diff --git a/libs/main/KoMainWindow.cpp b/libs/main/KoMainWindow.cpp
index d5fbde05e7..10cef0ede0 100644
--- a/libs/main/KoMainWindow.cpp
+++ b/libs/main/KoMainWindow.cpp
@@ -814,60 +814,63 @@ bool KoMainWindow::exportConfirmation(const QByteArray &outputFormat)
                   i18n("<qt>Saving as a %1 may result in some loss of formatting."
                        "<p>Do you still want to save in this format?</qt>",
                        QString("<b>%1</b>").arg(comment)),      // in case we want to remove the bold later
                   i18n("Confirm Save"),
                   KStandardGuiItem::save(),
                   KStandardGuiItem::cancel(),
                   "NonNativeSaveConfirmation"
               );
     } else { // File --> Export
         ret = KMessageBox::warningContinueCancel
               (
                   this,
                   i18n("<qt>Exporting as a %1 may result in some loss of formatting."
                        "<p>Do you still want to export to this format?</qt>",
                        QString("<b>%1</b>").arg(comment)),      // in case we want to remove the bold later
                   i18n("Confirm Export"),
                   KGuiItem(i18n("Export")),
                   KStandardGuiItem::cancel(),
                   "NonNativeExportConfirmation" // different to the one used for Save (above)
               );
     }
 
     return (ret == KMessageBox::Continue);
 }
 
 bool KoMainWindow::saveDocument(bool saveas, bool silent)
 {
     if (!d->rootDocument || !d->rootPart) {
         return true;
     }
+    if (!d->rootDocument->isModified()) {
+        return true;
+    }
 
     bool reset_url;
 
     if (d->rootPart->url().isEmpty()) {
         emit saveDialogShown();
         reset_url = true;
         saveas = true;
     } else {
         reset_url = false;
     }
 
     connect(d->rootDocument, SIGNAL(sigProgress(int)), this, SLOT(slotProgress(int)));
     connect(d->rootPart, SIGNAL(completed()), this, SLOT(slotSaveCompleted()));
     connect(d->rootPart, SIGNAL(canceled(const QString &)), this, SLOT(slotSaveCanceled(const QString &)));
 
     KUrl oldURL = d->rootPart->url();
     QString oldFile = d->rootPart->localFilePath();
 
     QByteArray _native_format = d->rootDocument->nativeFormatMimeType();
     QByteArray oldOutputFormat = d->rootDocument->outputMimeType();
 
     int oldSpecialOutputFlag = d->rootDocument->specialOutputFlag();
 
     KUrl suggestedURL = d->rootPart->url();
 
     QStringList mimeFilter = KoFilterManager::mimeFilter(_native_format,
             KoFilterManager::Export, d->rootDocument->extraNativeMimeTypes(KoDocument::ForExport));
 
     if (!mimeFilter.contains(oldOutputFormat) && !isExporting()) {
         kDebug(30003) << "KoMainWindow::saveDocument no export filter for" << oldOutputFormat;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    emit loadCompleted();
}

void KoMainWindow::slotLoadCanceled(const QString & errMsg)
{
    kDebug(30003) << "KoMainWindow::slotLoadCanceled";
    if (!errMsg.isEmpty())   // empty when canceled by user
        KMessageBox::error(this, errMsg);
    // ... can't delete the document, it's the one who emitted the signal...

    KoPart* newpart = qobject_cast<KoPart*>(sender());
    Q_ASSERT(newpart);
    disconnect(newpart->document(), SIGNAL(sigProgress(int)), this, SLOT(slotProgress(int)));
    disconnect(newpart, SIGNAL(completed()), this, SLOT(slotLoadCompleted()));
    disconnect(newpart, SIGNAL(canceled(const QString &)), this, SLOT(slotLoadCanceled(const QString &)));
}

void KoMainWindow::slotSaveCanceled(const QString &errMsg)
{
    kDebug(30003) << "KoMainWindow::slotSaveCanceled";
    if (!errMsg.isEmpty())   // empty when canceled by user
        KMessageBox::error(this, errMsg);
    slotSaveCompleted();
}

void KoMainWindow::slotSaveCompleted()
{
    kDebug(30003) << "KoMainWindow::slotSaveCompleted";
    KoPart* pPart = (KoPart *)(sender());
    disconnect(pPart->document(), SIGNAL(sigProgress(int)), this, SLOT(slotProgress(int)));
    disconnect(pPart, SIGNAL(completed()), this, SLOT(slotSaveCompleted()));
    disconnect(pPart, SIGNAL(canceled(const QString &)),
               this, SLOT(slotSaveCanceled(const QString &)));

    if (d->deferredClosingEvent) {
        KParts::MainWindow::closeEvent(d->deferredClosingEvent);
    }

```

### The later fix (c0107f12dc4eccd305257ff6ea18d9c882c9487a, 1 days later): fix saveas/export/specialoutput
```
c0107f12dc4eccd305257ff6ea18d9c882c9487a
2013-10-01
fix saveas/export/specialoutput



diff --git a/libs/main/KoMainWindow.cpp b/libs/main/KoMainWindow.cpp
index 22fcc71dd1..d33cae9a75 100644
--- a/libs/main/KoMainWindow.cpp
+++ b/libs/main/KoMainWindow.cpp
@@ -866,11 +866,11 @@ bool KoMainWindow::exportConfirmation(const QByteArray &outputFormat)
 bool KoMainWindow::saveDocument(bool saveas, bool silent, int specialOutputFlag)
 {
     if (!d->rootDocument || !d->rootPart) {
         return true;
     }
-    if (!d->rootDocument->isModified()) {
+    if (!saveas && !isExporting() && !specialOutputFlag && !d->rootDocument->isModified()) {
         return true;
     }
 
     bool reset_url;
 

```


## base: 563aa38:kis_image.cc

commit 563aa3809b042640ffda3c8d009f002be67798ce (2005-11-10): Fix crash when images are copied then deleted.
file: krita/core/kis_image.cc

### The change
```
diff --git a/krita/core/kis_image.cc b/krita/core/kis_image.cc
index 8334599ca2..3b0ecb4134 100644
--- a/krita/core/kis_image.cc
+++ b/krita/core/kis_image.cc
@@ -421,60 +421,61 @@ namespace {
             }
 
         virtual void unexecute()
             {
                 execute();
             }
 
     private:
         KisUndoAdapter *m_adapter;
         KisLayerSP m_layer;
         KisImageSP m_img;
         QString m_name;
         Q_INT32 m_opacity;
         KisCompositeOp m_compositeOp;
     };
 
 
 }
 
 KisImage::KisImage(KisUndoAdapter *adapter, Q_INT32 width, Q_INT32 height,  KisColorSpace * colorSpace, const QString& name)
 {
     init(adapter, width, height, colorSpace, name);
     setName(name);
     m_dcop = 0L;
 }
 
 KisImage::KisImage(const KisImage& rhs) : QObject(), KShared(rhs)
 {
     m_dcop = 0L;
     if (this != &rhs) {
+        m_private = rhs.m_private;
         m_undoHistory = rhs.m_undoHistory;
         m_uri = rhs.m_uri;
         m_name = QString::null;
         m_width = rhs.m_width;
         m_height = rhs.m_height;
         m_xres = rhs.m_xres;
         m_yres = rhs.m_yres;
         m_unit = rhs.m_unit;
         m_colorSpace = rhs.m_colorSpace;
         m_dirty = rhs.m_dirty;
         m_adapter = rhs.m_adapter;
 
         m_bkg = new KisBackground();
         Q_CHECK_PTR(m_bkg);
 
         m_projection = new KisLayer(this, "projection", OPACITY_OPAQUE);
         Q_CHECK_PTR(m_projection);
 
         m_layers.reserve(rhs.m_layers.size());
 
         for (vKisLayerSP_cit it = rhs.m_layers.begin(); it != rhs.m_layers.end(); ++it) {
             KisLayerSP layer = new KisLayer(**it);
             Q_CHECK_PTR(layer);
 
             layer -> setImage(this);
             m_layers.push_back(layer);
             m_layerStack.push_back(layer);
             m_activeLayer = layer;
         }
 

```

### The later fix (890aa79b099f0ca456ab4883434eb1f6ab56ecd9, 17 days later): fix crash when exporting an image twice
```
890aa79b099f0ca456ab4883434eb1f6ab56ecd9
2005-11-27
fix crash when exporting an image twice

svn path=/trunk/koffice/; revision=483617


diff --git a/krita/core/kis_image.cc b/krita/core/kis_image.cc
index 78f144c804..87cb88e7c7 100644
--- a/krita/core/kis_image.cc
+++ b/krita/core/kis_image.cc
@@ -446,11 +446,11 @@ KisImage::KisImage(KisUndoAdapter *adapter, Q_INT32 width, Q_INT32 height,  KisC
 
 KisImage::KisImage(const KisImage& rhs) : QObject(), KShared(rhs)
 {
     m_dcop = 0L;
     if (this != &rhs) {
-        m_private = rhs.m_private;
+        m_private = new KisImagePrivate(*rhs.m_private);
         m_undoHistory = rhs.m_undoHistory;
         m_uri = rhs.m_uri;
         m_name = QString::null;
         m_width = rhs.m_width;
         m_height = rhs.m_height;

```


## base: e98c88d:kis_hsv_adjustment_filter.cpp

commit e98c88d466ecd2d3d10cbf42bb1578aa98af1aa4 (2016-03-01): turn the HSV filter back to Hsliders instead of input field sliders. There have been a few requests. Other programs seem to have this UI style as well.
file: plugins/filters/colorsfilters/kis_hsv_adjustment_filter.cpp

### The change
```
diff --git a/plugins/filters/colorsfilters/kis_hsv_adjustment_filter.cpp b/plugins/filters/colorsfilters/kis_hsv_adjustment_filter.cpp
index fcac273e9d..fdee0d0acc 100644
--- a/plugins/filters/colorsfilters/kis_hsv_adjustment_filter.cpp
+++ b/plugins/filters/colorsfilters/kis_hsv_adjustment_filter.cpp
@@ -50,126 +50,149 @@ KoColorTransformation* KisHSVAdjustmentFilter::createTransformation(const KoColo
 
         }
         params["s"] = config->getInt("s", 0) * 0.01;
         params["v"] = config->getInt("v", 0) * 0.01;
 
         params["type"] = config->getInt("type", 1);
         params["colorize"] = config->getBool("colorize", false);
         params["lumaRed"]   = cs->lumaCoefficients()[0];
         params["lumaGreen"] = cs->lumaCoefficients()[1];
         params["lumaBlue"]  = cs->lumaCoefficients()[2];
     }
     return cs->createColorTransformation("hsv_adjustment", params);
 }
 
 KisFilterConfiguration* KisHSVAdjustmentFilter::factoryConfiguration(const KisPaintDeviceSP) const
 {
     KisColorTransformationConfiguration* config = new KisColorTransformationConfiguration(id().id(), 1);
     config->setProperty("h", 0);
     config->setProperty("s", 0);
     config->setProperty("v", 0);
     config->setProperty("type", 1);
     config->setProperty("colorize", false);
     return config;
 }
 
 KisHSVConfigWidget::KisHSVConfigWidget(QWidget * parent, Qt::WFlags f) : KisConfigWidget(parent, f)
 {
     m_page = new Ui_WdgHSVAdjustment();
     m_page->setupUi(this);
 
-    m_page->hue->setRange(-180, 180, 0);
-    m_page->hue->setValue(0);
+    m_page->hueSlider->setRange(-180, 180);
+    m_page->hueSlider->setValue(0);
+    m_page->hueSpinBox->setRange(-180, 180);
+    m_page->hueSpinBox->setValue(0);
 
-    m_page->saturation->setRange(-100, 100, 0);
-    m_page->saturation->setValue(0);
 
-    m_page->value->setRange(-100, 100, 0);
-    m_page->value->setValue(0);
+    m_page->saturationSlider->setRange(-100, 100);
+    m_page->saturationSlider->setValue(0);
+    m_page->saturationSpinBox->setRange(-100, 100);
+    m_page->saturationSpinBox->setValue(0);
+
+
+
+    m_page->valueSlider->setRange(-100, 100);
+    m_page->valueSlider->setValue(0);
+    m_page->valueSpinBox->setRange(-100, 100);
+    m_page->valueSpinBox->setValue(0);
 
     connect(m_page->cmbType, SIGNAL(activated(int)), SLOT(switchType(int)));
-    connect(m_page->hue, SIGNAL(valueChanged(qreal)), SIGNAL(sigConfigurationItemChanged()));
-    connect(m_page->value, SIGNAL(valueChanged(qreal)), SIGNAL(sigConfigurationItemChanged()));
-    connect(m_page->saturation, SIGNAL(valueChanged(qreal)), SIGNAL(sigConfigurationItemChanged()));
     connect(m_page->chkColorize, SIGNAL(toggled(bool)), SLOT(switchColorize(bool)));
+
+
+    // connect horizontal sliders
+    connect(m_page->hueSlider, SIGNAL(valueChanged(int)), SIGNAL(sigConfigurationItemChanged()));
+    connect(m_page->saturationSlider, SIGNAL(valueChanged(int)), SIGNAL(sigConfigurationItemChanged()));
+    connect(m_page->valueSlider, SIGNAL(valueChanged(int)), SIGNAL(sigConfigurationItemChanged()));
+
+    connect(m_page->hueSpinBox, SIGNAL(valueChanged(int)), m_page->hueSlider, SLOT(setValue(int)));
+    connect(m_page->saturationSpinBox, SIGNAL(valueChanged(int)), m_page->saturationSlider, SLOT(setValue(int)));
+    connect(m_page->valueSpinBox, SIGNAL(valueChanged(int)), m_page->valueSlider, SLOT(setValue(int)));
+
+    connect(m_page->hueSlider, SIGNAL(valueChanged(int)), m_page->hueSpinBox, SLOT(setValue(int)));
+    connect(m_page->saturationSlider, SIGNAL(valueChanged(int)), m_page->saturationSpinBox, SLOT(setValue(int)));
+    connect(m_page->valueSlider, SIGNAL(valueChanged(int)), m_page->valueSpinBox, SLOT(setValue(int)));
+
 }
 
 KisHSVConfigWidget::~KisHSVConfigWidget()
 {
     delete m_page;
 }
 
 KisPropertiesConfiguration * KisHSVConfigWidget::configuration() const
 {
     KisColorTransformationConfiguration* c = new KisColorTransformationConfiguration(KisHSVAdjustmentFilter::id().id(), 0);
-    c->setProperty("h", m_page->hue->value());
-    c->setProperty("s", m_page->saturation->value());
-    c->setProperty("v", m_page->value->value());
+    c->setProperty("h", m_page->hueSlider->value());
+    c->setProperty("s", m_page->saturationSlider->value());
+    c->setProperty("v", m_page->valueSlider->value());
     c->setProperty("type", m_page->cmbType->currentIndex());
     c->setProperty("colorize", m_page->chkColorize->isChecked());
     return c;
 }
 
 void KisHSVConfigWidget::setConfiguration(const KisPropertiesConfiguration * config)
 {
     m_page->cmbType->setCurrentIndex(config->getInt("type", 1));
-    m_page->hue->setValue(config->getInt("h", 0));
-    m_page->saturation->setValue(config->getInt("s", 0));
-    m_page->value->setValue(config->getInt("v", 0));
+    m_page->hueSlider->setValue(config->getInt("h", 0));
+    m_page->saturationSlider->setValue(config->getInt("s", 0));
+    m_page->valueSlider->setValue(config->getInt("v", 0));
     m_page->chkColorize->setChecked(config->getBool("colorize", false));
     switchType(m_page->cmbType->currentIndex());
 }
 
 void KisHSVConfigWidget::switchType(int index)
 {
     emit sigConfigurationItemChanged();
     m_page->label->setText(i18n("Hue:"));
     m_page->label_2->setText(i18n("Saturation:"));
-    m_page->hue->setMinimum(-180);
-    m_page->hue->setMaximum(180);
+    m_page->hueSlider->setMinimum(-180);
+    m_page->hueSlider->setMaximum(180);
     switch(index) {
     case 0:
         m_page->label_3->setText(i18n("Value:"));
         return;
     case 1:
         m_page->label_3->setText(i18n("Lightness:"));
         return;
     case 2:
         m_page->label_3->setText(i18n("Intensity:"));
         return;
     case 3:
         m_page->label_3->setText(i18n("Luma:"));
         return;
     case 4:
         m_page->label->setText(i18n("Yellow-Blue:"));
         m_page->label_2->setText(i18n("Green-Red:"));
         m_page->label_3->setText(i18n("Luma:"));
-        m_page->hue->setRange(-100, 100, 0);
-        m_page->hue->setValue(0);
+        m_page->hueSlider->setRange(-100, 100);
+        m_page->hueSlider->setValue(0);
     default:
         m_page->label_3->setText(i18n("Lightness:"));
     }
     
 
 }
 
 void KisHSVConfigWidget::switchColorize(bool toggle)
 {
     if (toggle) {
-        m_page->hue->setMinimum(0);
-        m_page->hue->setMaximum(360);
-        m_page->saturation->setMinimum(0);
-        m_page->saturation->setMaximum(100);
-        if (m_page->saturation->value() < m_page->saturation->minimum() || m_page->saturation->value() > m_page->saturation->maximum()) {
-            m_page->saturation->setValue(50);
+        m_page->hueSlider->setMinimum(0);
+        m_page->hueSlider->setMaximum(360);
+
+        m_page->saturationSlider->setMinimum(0);
+        m_page->saturationSlider->setMaximum(100);
+
+        if (m_page->saturationSlider->value() < m_page->saturationSlider->minimum() || m_page->saturationSlider->value() > m_page->saturationSlider->maximum()) {
+            m_page->saturationSlider->setValue(50);
         }
         switchType(1);
     }
     else {
-        m_page->hue->setMinimum(-180);
-        m_page->hue->setMaximum(180);
-        m_page->saturation->setMinimum(-100);
-        m_page->saturation->setMaximum(100);
+        m_page->hueSlider->setMinimum(-180);
+        m_page->hueSlider->setMaximum(180);
+        m_page->saturationSlider->setMinimum(-100);
+        m_page->saturationSlider->setMaximum(100);
 
     }
     emit sigConfigurationItemChanged();
 }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        : KisColorTransformationFilter(id(), categoryAdjust(), i18n("&HSV Adjustment..."))
{
    setShortcut(QKeySequence(Qt::CTRL + Qt::Key_U));
    setSupportsPainting(true);
}

    emit sigConfigurationItemChanged();
    m_page->label->setText(i18n("Hue:"));
    m_page->label_2->setText(i18n("Saturation:"));
    m_page->hueSlider->setMinimum(-180);
    m_page->hueSlider->setMaximum(180);
    switch(index) {
    case 0:
        m_page->label_3->setText(i18n("Value:"));
        return;
    case 1:
        m_page->label_3->setText(i18n("Lightness:"));
        return;
    case 2:
        m_page->label_3->setText(i18n("Intensity:"));
        return;
    case 3:
        m_page->label_3->setText(i18n("Luma:"));
        return;
    case 4:
        m_page->label->setText(i18n("Yellow-Blue:"));
        m_page->label_2->setText(i18n("Green-Red:"));
        m_page->label_3->setText(i18n("Luma:"));
        m_page->hueSlider->setRange(-100, 100);
        m_page->hueSlider->setValue(0);
    default:
        m_page->label_3->setText(i18n("Lightness:"));
    }

```

### The later fix (8b7a11de6ac1a985048ba9f0bccb9a20cf66c007, 134 days later): Fix HSV/HSL filter widget slider management
```
8b7a11de6ac1a985048ba9f0bccb9a20cf66c007
2016-07-13
Fix HSV/HSL filter widget slider management

Summary:
Fix for https://bugs.kde.org/show_bug.cgi?id=363882 and related issues in the HSV/HSL filter dialog.

Moves the fragile conditionals to a more data driven model.

Reviewers: dkazakov, #krita, rempt

Reviewed By: #krita, rempt

Subscribers: rempt, dkazakov, woltherav

Differential Revision: https://phabricator.kde.org/D2115


diff --git a/plugins/filters/colorsfilters/kis_hsv_adjustment_filter.cpp b/plugins/filters/colorsfilters/kis_hsv_adjustment_filter.cpp
index d5584f6d8f..83d1c5b383 100644
--- a/plugins/filters/colorsfilters/kis_hsv_adjustment_filter.cpp
+++ b/plugins/filters/colorsfilters/kis_hsv_adjustment_filter.cpp
@@ -23,10 +23,68 @@
 #include <kis_selection.h>
 #include <kis_paint_device.h>
 #include <kis_processing_information.h>
 #include <KoColorProfile.h>
 
+namespace {
+struct SliderConfig {
+    QString m_text;
+    int m_minimum;
+    int m_maximum;
+
+    inline void apply(QSpinBox* spinBox, QSlider* slider, QLabel* label) const
+    {
+        label->setText(m_text);
+        slider->setMinimum(m_minimum);
+        slider->setMaximum(m_maximum);
+        spinBox->setMinimum(m_minimum);
+        spinBox->setMaximum(m_maximum);
+
+        int sliderValue = slider->value();
+        if (sliderValue < m_minimum || sliderValue > m_maximum) {
+            slider->setValue((m_minimum + m_maximum) / 2);
+        }
+    }
+
+    inline double normalize(int value) const
+    {
+        return (double)value / (double)m_maximum;
+    }
+};
+
+struct WidgetSlidersConfig {
+    SliderConfig m_sliders[3];
+};
+
+#define PERCENT_FIELD_REL(x) {x, -100, 100}
+#define PERCENT_FIELD_ABS(x) {x,    0, 100}
+#define DEGREES_FIELD_REL(x) {x, -180, 180}
+#define DEGREES_FIELD_ABS(x) {x,    0, 360}
+#define HSX_CONFIGS(x) { \
+        { {DEGREES_FIELD_REL(i18n("Hue:")), PERCENT_FIELD_REL(i18n("Saturation:")), PERCENT_FIELD_REL(x)} }, \
+        { {DEGREES_FIELD_ABS(i18n("Hue:")), PERCENT_FIELD_ABS(i18n("Saturation:")), PERCENT_FIELD_REL(x)} } \
+}
+
+const WidgetSlidersConfig WIDGET_CONFIGS[][2] = {
+    // Hue/Saturation/Value
+    HSX_CONFIGS(i18n("Value:")),
+    // Hue/Saturation/Lightness
+    HSX_CONFIGS(i18n("Lightness:")),
+    // Hue/Saturation/Intensity
+    HSX_CONFIGS(i18n("Intensity:")),
+    // Hue/Saturation/Luminosity
+    HSX_CONFIGS(i18n("Luma:")),
+    // Blue Chroma/Red Chroma/Luma
+    {{ {PERCENT_FIELD_REL(i18n("Yellow-Blue:")), PERCENT_FIELD_REL(i18n("Green-Red:")), PERCENT_FIELD_REL(i18n("Luma:"))} },
+        { {PERCENT_FIELD_ABS(i18n("Yellow-Blue:")), PERCENT_FIELD_ABS(i18n("Green-Red:")), PERCENT_FIELD_REL(i18n("Luma:"))} }}
+};
+
+inline const WidgetSlidersConfig& getCurrentWidgetConfig(int type, bool colorize) {
+    return WIDGET_CONFIGS[type][colorize ? 1 : 0];
+}
+}
+
 KisHSVAdjustmentFilter::KisHSVAdjustmentFilter()
         : KisColorTransformationFilter(id(), categoryAdjust(), i18n("&HSV Adjustment..."))
 {
     setShortcut(QKeySequence(Qt::CTRL + Qt::Key_U));
     setSupportsPainting(true);
@@ -40,22 +98,20 @@ KisConfigWidget * KisHSVAdjustmentFilter::createConfigurationWidget(QWidget* par
 
 KoColorTransformation* KisHSVAdjustmentFilter::createTransformation(const KoColorSpace* cs, const KisFilterConfiguration* config) const
 {
     QHash<QString, QVariant> params;
     if (config) {
-        if (config->getBool("colorize")) {
-               params["h"] = config->getDouble("h", 0.5) / 360.0;
-        }
-        else {
-            params["h"] = config->getDouble("h", 0) / 180.0;
+        int type = config->getInt("type", 1);
+        bool colorize = config->getBool("colorize", false);
+        const WidgetSlidersConfig& widgetConfig = getCurrentWidgetConfig(type, colorize);
 
-        }
-        params["s"] = config->getInt("s", 0) * 0.01;
-        params["v"] = config->getInt("v", 0) * 0.01;
+        params["h"] = widgetConfig.m_sliders[0].normalize(config->getInt("h", 0));
+        params["s"] = widgetConfig.m_sliders[1].normalize(config->getInt("s", 0));
+        params["v"] = widgetConfig.m_sliders[2].normalize(config->getInt("v", 0));
 
-        params["type"] = config->getInt("type", 1);
-        params["colorize"] = config->getBool("colorize", false);
+        params["type"] = type;
+        params["colorize"] = colorize;
         params["lumaRed"]   = cs->lumaCoefficients()[0];
         params["lumaGreen"] = cs->lumaCoefficients()[1];
         params["lumaBlue"]  = cs->lumaCoefficients()[2];
     }
     return cs->createColorTransformation("hsv_adjustment", params);
@@ -75,30 +131,12 @@ KisFilterConfiguration* KisHSVAdjustmentFilter::factoryConfiguration(const KisPa
 KisHSVConfigWidget::KisHSVConfigWidget(QWidget * parent, Qt::WFlags f) : KisConfigWidget(parent, f)
 {
     m_page = new Ui_WdgHSVAdjustment();
     m_page->setupUi(this);
 
-    m_page->hueSlider->setRange(-180, 180);
-    m_page->hueSlider->setValue(0);
-    m_page->hueSpinBox->setRange(-180, 180);
-    m_page->hueSpinBox->setValue(0);
-
-
-    m_page->saturationSlider->setRange(-100, 100);
-    m_page->saturationSlider->setValue(0);
-    m_page->saturationSpinBox->setRange(-100, 100);
-    m_page->saturationSpinBox->setValue(0);
-
-
-
-    m_page->valueSlider->setRange(-100, 100);
-    m_page->valueSlider->setValue(0);
-    m_page->valueSpinBox->setRange(-100, 100);
-    m_page->valueSpinBox->setValue(0);
-
-    connect(m_page->cmbType, SIGNAL(activated(int)), SLOT(switchType(int)));
-    connect(m_page->chkColorize, SIGNAL(toggled(bool)), SLOT(switchColorize(bool)));
+    connect(m_page->cmbType, SIGNAL(activated(int)), this, SLOT(configureSliderLimitsAndLabels()));
+    connect(m_page->chkColorize, SIGNAL(toggled(bool)), this, SLOT(configureSliderLimitsAndLabels()));
 
 
     // connect horizontal sliders
     connect(m_page->hueSlider, SIGNAL(valueChanged(int)), SIGNAL(sigConfigurationItemChanged()));
     connect(m_page->saturationSlider, SIGNAL(valueChanged(int)), SIGNAL(sigConfigurationItemChanged()));
@@ -131,67 +169,22 @@ KisPropertiesConfiguration * KisHSVConfigWidget::configuration() const
 }
 
 void KisHSVConfigWidget::setConfiguration(const KisPropertiesConfiguration * config)
 {
     m_page->cmbType->setCurrentIndex(config->getInt("type", 1));
+    m_page->chkColorize->setChecked(config->getBool("colorize", false));
     m_page->hueSlider->setValue(config->getInt("h", 0));
     m_page->saturationSlider->setValue(config->getInt("s", 0));
     m_page->valueSlider->setValue(config->getInt("v", 0));
-    m_page->chkColorize->setChecked(config->getBool("colorize", false));
-    switchType(m_page->cmbType->currentIndex());
-}
-
-void KisHSVConfigWidget::switchType(int index)
-{
-    emit sigConfigurationItemChanged();
-    m_page->label->setText(i18n("Hue:"));
-    m_page->label_2->setText(i18n("Saturation:"));
-
-    switch(index) {
-    case 0:
-        m_page->label_3->setText(i18n("Value:"));
-        return;
-    case 1:
-        m_page->label_3->setText(i18n("Lightness:"));
-        return;
-    case 2:
-        m_page->label_3->setText(i18n("Intensity:"));
-        return;
-    case 3:
-        m_page->label_3->setText(i18n("Luma:"));
-        return;
-    case 4:
-        m_page->label->setText(i18n("Yellow-Blue:"));
-        m_page->label_2->setText(i18n("Green-Red:"));
-        m_page->label_3->setText(i18n("Luma:"));
-        m_page->hueSlider->setRange(-100, 100);
-        m_page->hueSlider->setValue(0);
-    default:
-        m_page->label_3->setText(i18n("Lightness:"));
-    }
-    
-
+    configureSliderLimitsAndLabels();
 }
 
-void KisHSVConfigWidget::switchColorize(bool toggle)
+void KisHSVConfigWidget::configureSliderLimitsAndLabels()
 {
-    if (toggle) {
-        m_page->hueSlider->setMinimum(0);
-        m_page->hueSlider->setMaximum(360);
+    const WidgetSlidersConfig& widget = getCurrentWidgetConfig(m_page->cmbType->currentIndex(), m_page->chkColorize->isChecked());
 
-        m_page->saturationSlider->setMinim
[... fix diff cut ...]
```


## base: 4a9a54f:KisTag.cpp

commit 4a9a54ffef7f5cbedfd53eb322852889c96a2fa5 (2021-12-11): Make tags dynamically translatable
file: libs/resources/KisTag.cpp

### The change
```
diff --git a/libs/resources/KisTag.cpp b/libs/resources/KisTag.cpp
index f3bf076b84..d6dedbc52b 100644
--- a/libs/resources/KisTag.cpp
+++ b/libs/resources/KisTag.cpp
@@ -1,228 +1,293 @@
 /*
  * SPDX-FileCopyrightText: 2018 Boudewijn Rempt <boud@valdyas.org>
  *
  * SPDX-License-Identifier: LGPL-2.0-or-later
  */
 
 #include "KisTag.h"
 
 #include <QIODevice>
 #include <QLocale>
 #include <QBuffer>
 #include <QByteArray>
 #include <QStandardPaths>
 #include <QFile>
+#include <QTextCodec>
+#include <QTextStream>
 
 #include <KLocalizedString>
 
-#include "kconfigini_p.h"
-#include "kconfigbackend_p.h"
-#include "kconfigdata.h"
-
 #include <kis_debug.h>
 
-const QByteArray KisTag::s_group {"Desktop Entry"};
-const QByteArray KisTag::s_type {"Type"};
-const QByteArray KisTag::s_tag {"Tag"};
-const QByteArray KisTag::s_name {"Name"};
-const QByteArray KisTag::s_resourceType {"ResourceType"};
-const QByteArray KisTag::s_url {"URL"};
-const QByteArray KisTag::s_comment {"Comment"};
-const QByteArray KisTag::s_defaultResources {"Default Resources"};
-
-static QString currentLocale()
-{
-    const QStringList languages = KLocalizedString::languages();
-    if (languages.isEmpty()) {
-        return QLocale().name();
-    } else {
-        return languages.first();
-    }
-}
+const QString KisTag::s_group {"Desktop Entry"};
+const QString KisTag::s_type {"Type"};
+const QString KisTag::s_tag {"Tag"};
+const QString KisTag::s_name {"Name"};
+const QString KisTag::s_resourceType {"ResourceType"};
+const QString KisTag::s_url {"URL"};
+const QString KisTag::s_comment {"Comment"};
+const QString KisTag::s_defaultResources {"Default Resources"};
+const QString KisTag::s_desktop {"[Desktop Entry]"};
 
 class KisTag::Private {
 public:
     bool valid {false};
     QString url; // This is the actual tag
-    QString name; // The translated tag name
-    QString comment; // The translated tag comment
+    QString name;
+    QString comment;
+    QMap<QString, QString> names; // The translated tag names
+    QMap<QString, QString> comments; // The translated tag comments
     QStringList defaultResources; // The list of resources as defined in the tag file
     QString resourceType; // The resource type this tag can be applied to
-    KEntryMap map;
     QString filename; // the original filename for the tag
     int id {-1};
     bool active{true};
 };
 
 KisTag::KisTag()
     : d(new Private)
 {
 }
 
 KisTag::~KisTag()
 {
 }
 
 KisTag::KisTag(const KisTag &rhs)
     : d(new Private)
 {
     *this = rhs;
 }
 
 KisTag &KisTag::operator=(const KisTag &rhs)
 {
     if (this != &rhs) {
         d->valid = rhs.d->valid;
         d->url = rhs.d->url;
         d->name = rhs.d->name;
-        d->resourceType = rhs.d->resourceType;
         d->comment = rhs.d->comment;
-        d->defaultResources = rhs.d->defaultResources;
-        d->map = rhs.d->map;
+        d->names = rhs.d->names;
+        d->comments = rhs.d->comments;
+        d->defaultResources = rhs.d->defaultResources;        d->resourceType = rhs.d->resourceType;
         d->filename = rhs.d->filename;
+        d->id = rhs.d->id;
+        d->active = rhs.d->active;
     }
     return *this;
 }
 
 KisTagSP KisTag::clone() const
 {
     return KisTagSP(new KisTag(*this));
 }
 
+QString KisTag::currentLocale()
+{
+    return QLocale().bcp47Name().split('-').first();
+}
+
 bool KisTag::valid() const
 {
     return d->valid;
 }
 
 int KisTag::id() const
 {
     return d->id;
 }
 
 bool KisTag::active() const
 {
     return d->active;
 }
 
 QString KisTag::filename()
 {
     return d->filename;
 }
 
 void KisTag::setFilename(const QString &filename)
 {
     d->filename = filename;
 }
 
-QString KisTag::name() const
+QString KisTag::name(bool translated) const
 {
+    if (translated && d->names.contains(currentLocale())) {
+        return d->names[currentLocale()];
+    }
+    Q_ASSERT(!d->name.isEmpty());
     return d->name;
 }
 
 void KisTag::setName(const QString &name)
 {
-    d->map.setEntry(s_group, s_name, name, KEntryMap::EntryDirty);
     d->name = name;
 }
 
+QMap<QString, QString> KisTag::names() const
+{
+    return d->names;
+}
+
+void KisTag::setNames(const QMap<QString, QString> &names)
+{
+    d->names = names;
+}
+
+QString KisTag::comment(bool translated) const
+{
+    if (translated && d->comments.contains(currentLocale())) {
+        return d->comments[currentLocale()];
+    }
+    return d->comment;
+}
+
+void KisTag::setComment(const QString comment)
+{
+    d->comment = comment;
+}
+
 QString KisTag::url() const
 {
     return d->url;
 }
 
 void KisTag::setUrl(const QString &url)
 {
-    d->map.setEntry(s_group, s_url, url, KEntryMap::EntryDirty);
     d->url = url;
 }
 
-QString KisTag::comment() const
+
+QMap<QString, QString> KisTag::comments() const
 {
-    return d->comment;
+    return d->comments;
 }
 
-void KisTag::setComment(const QString &comment)
+void KisTag::setComments(const QMap<QString, QString> &comments)
 {
-    d->map.setEntry(s_group, s_comment, comment, KEntryMap::EntryDirty);
-    d->comment = comment;
+    d->comments = comments;
 }
 
 QString KisTag::resourceType() const
 {
     return d->resourceType;
 }
 
 void KisTag::setResourceType(const QString &resourceType)
 {
     d->resourceType = resourceType;
 }
 
 QStringList KisTag::defaultResources() const
 {
     return d->defaultResources;
 }
 
 void KisTag::setDefaultResources(const QStringList &defaultResources)
 {
     d->defaultResources = defaultResources;
 }
 
 bool KisTag::load(QIODevice &io)
 {
     if (!io.isOpen()) {
         io.open(QIODevice::ReadOnly);
     }
     KIS_ASSERT(io.isOpen());
 
-    KConfigIniBackend ini;
-    KConfigBackend::ParseInfo r = ini.parseConfigIO(io, currentLocale().toUtf8(), d->map, KConfigBackend::ParseOption::ParseGlobal, false);
-    if (r != KConfigBackend::ParseInfo::ParseOk) {
-        qWarning() << "Could not load this tag file" << r;
+    const QList<QByteArray> lines = io.readAll().split('\n');
+    if (lines.length() < 6 ) {
+        qWarning()  << d->filename << ": Incomplete tag file" << lines.length();
         return false;
     }
-
-    QString t = d->map.getEntry(s_group, s_type);
-    if (t != s_tag) {
-        qWarning() << "Not a tag desktop file" << t;
+    if (lines[0].toUpper() != s_desktop.toUpper()) {
+        qWarning()  << d->filename << ":Invalid tag file" << lines[0];
         return false;
     }
 
-    d->url = d->map.getEntry(s_group, s_url);
-    d->name = d->map.getEntry(s_group, s_name, QString(), KEntryMap::SearchLocalized);
-    d->resourceType = d->map.getEntry(s_group, s_resourceType, QString(), KEntryMap::SearchLocalized);
-    d->comment = d->map.getEntry(s_group, s_comment, QString(), KEntryMap::SearchLocalized);
-    d->defaultResources = d->map.getEntry(s_group, s_defaultResources, QString()).split(',', QString::SkipEmptyParts);
-    d->valid = true;
+    for (int i = 1; i < lines.length(); ++i) {
+
+        QString line = QString::fromUtf8(lines[i]);
+
+        if (line.isEmpty()) {
+            continue;
+        }
+
+        if (!line.contains("=")) {
+            qWarning() << "Found invalid line:" << line;
+            continue;
+        }
+        int isPos = line.indexOf("=");
+        QString key = line.left(isPos);
+        QString value = line.right(line.size() - (isPos + 1));
+
+        if (key == s_url) {
+            d->url = value;
+        }
+        else if (key == s_resourceType) {
+            d->resourceType = value;
+        }
+        else if (key == s_defaultResources) {
+            d->defaultResources = value.split(',', QString::SkipEmptyParts);
+        }
+        else if (key == s_name) {
+            d->name = value;
+        }
+        else if (key == s_comment) {
+            d->comment = value;
+        }
+        else if (key.startsWith(s_name + "[")) {
+            int start = key.indexOf('[') + 1;
+            int len = key.size() - (s_name.size() + 2);
+            QString language = key.mid(start, len);
+            d->names[language] = value;
+        }
+        else if (key.startsWith(s_comment + "[")) {
+            int start = key.indexOf('[') + 1;
+            int len = key.size() - (s_comment.size() + 2);
+            QString language = key.mid(start, len);
+            d->comments[language] = value;
+        }
+    }
 
     return true;
 }
 
 bool KisTag::save(QIODevice &io)
 {
-    KConfigIniBackend ini;
-    d->map.setEntry(s_group, s_type, s_tag, KEntryMap::EntryDirty);
-    d->map.setEntry(s_group, s_url, d->url, KEntryMap::EntryDirty);
-    d->map.setEntry(s_group, s_name, d->name, KEntryMap::EntryDirty);
-    d->map.setEntry(s_group, s_resourceType, d->resourceType, KEntryMap::EntryDirty);
-    d->map.setEntry(s_group, s_comment, d->comment, KEntryMap::EntryDirty);
-    d->map.setEntry(s_group, s_defaultResources, d->defaultResources.join(','), KEntryMap::EntryDirty);
+    QTextStream stream(&io);
+    stream << s_desktop << '\n';
+    stream << s_type << '=' << s_tag << '\n';
+    stream << s_url << '=' << d->url << '\n';
+    stream << s_resourceType << '=' << d->resourceType << '\n';
+    stream << s_name << '=' << d->name << '\n';
+    stream << s_comment << '=' << d->comment << '\n';
+    stream << s_defaultResources << '=' << d->defaultResources.join(',') << '\n';
+
+    Q_FOREACH(const QString &language, d->names) {
+        stream << s_name << '[' << language << "]=" << d->names[language] << '\n';
+    }
 
-    ini.writeEntries(currentLocale().toUtf8(), io, d->map);
-    return true;
+    Q_FOREACH(const QString &language, d->comments) {
+        stream << s_comment << '[' << language << "]=" << d->comments[language] << '\n';
+    }
+
+    return false;
 }
 
 void KisTag::setId(int id)
 {
     d->id = id;
 }
 
 void KisTag::setActive(bool active)
 {
     d->active = active;
 }
 
 void KisTag::setValid(bool valid)
 {
     d->valid = valid;
 }
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    : d(new Private)
{
    *this = rhs;
}

    return KisTagSP(new KisTag(*this));
}

QString KisTag::currentLocale()
{
    return QLocale().bcp47Name().split('-').first();
}

bool KisTag::valid() const
{
    return d->valid;
}

int KisTag::id() const
{
    return d->id;
}

bool KisTag::active() const
{
    return d->active;
}

QString KisTag::filename()
{
    return d->filename;
}

void KisTag::setFilename(const QString &filename)
{
    d->filename = filename;
}

QString KisTag::name(bool translated) const
{
    if (translated && d->names.contains(currentLocale())) {
        return d->names[currentLocale()];
    }

    return QLocale().bcp47Name().split('-').first();
}

bool KisTag::valid() const
{
    return d->valid;
}

int KisTag::id() const
{
    return d->id;
}

bool KisTag::active() const
{
    return d->active;
}

QString KisTag::filename()
{
    return d->filename;
}

void KisTag::setFilename(const QString &filename)
{
    d->filename = filename;
}

QString KisTag::name(bool translated) const
{
    if (translated && d->names.contains(currentLocale())) {
        return d->names[currentLocale()];
    }

        else if (key == s_resourceType) {
            d->resourceType = value;
        }

        else if (key == s_defaultResources) {
            d->defaultResources = value.split(',', QString::SkipEmptyParts);
        }

        else if (key == s_name) {
            d->name = value;
        }

        else if (key == s_comment) {
            d->comment = value;
        }

        else if (key.startsWith(s_name + "[")) {
            int start = key.indexOf('[') + 1;
            int len = key.size() - (s_name.size() + 2);
            QString language = key.mid(start, len);
            d->names[language] = value;
        }

        else if (key.startsWith(s_comment + "[")) {
            int start = key.indexOf('[') + 1;
            int len = key.size() - (s_comment.size() + 2);
            QString language = key.mid(start, len);
            d->comments[language] = value;
        }

    QTextStream stream(&io);
    stream << s_desktop << '\n';
    stream << s_type << '=' << s_tag << '\n';
    stream << s_url << '=' << d->url << '\n';
    stream << s_resourceType << '=' << d->resourceType << '\n';
    stream << s_name << '=' << d->name << '\n';
    stream << s_comment << '=' << d->comment << '\n';
    stream << s_defaultResources << '=' << d->defaultResources.join(',') << '\n';

    Q_FOREACH(const QString &language, d->names) {
        stream << s_name << '[' << language << "]=" << d->names[language] << '\n';
    }

```

### The later fix (2dabd9497a0fa54ca02fc13e86329a3d05e2fbcb, 3 days later): Fix loading translations for combined locales
```
2dabd9497a0fa54ca02fc13e86329a3d05e2fbcb
2021-12-14
Fix loading translations for combined locales



diff --git a/libs/resources/KisTag.cpp b/libs/resources/KisTag.cpp
index cd7ef11b29..99ffc5ed6e 100644
--- a/libs/resources/KisTag.cpp
+++ b/libs/resources/KisTag.cpp
@@ -81,11 +81,11 @@ KisTagSP KisTag::clone() const
     return KisTagSP(new KisTag(*this));
 }
 
 QString KisTag::currentLocale()
 {
-    return QLocale().bcp47Name().split('-').first();
+    return QLocale().bcp47Name().replace('-', '_');
 }
 
 bool KisTag::valid() const
 {
     return d->valid;

```


## base: 5d5e865:kis_my_paintop.cpp

commit 5d5e865bac74b7f2ba9e670ef43f65b8d7583048 (2020-06-22): fixed eraser not working
file: plugins/paintops/mypaint/kis_my_paintop.cpp

### The change
```
diff --git a/plugins/paintops/mypaint/kis_my_paintop.cpp b/plugins/paintops/mypaint/kis_my_paintop.cpp
index 10d53992f2..62eb49949f 100644
--- a/plugins/paintops/mypaint/kis_my_paintop.cpp
+++ b/plugins/paintops/mypaint/kis_my_paintop.cpp
@@ -1,55 +1,63 @@
 #include "kis_my_paintop.h"
 
 #include "kis_paintop.h"
 #include "kis_spacing_information.h"
 #include "kis_my_paintop_settings.h"
 #include <kis_paint_information.h>
 #include <kis_brush_based_paintop_settings.h>
 #include <kis_painter.h>
 #include <KoColorConversions.h>
 #include <kis_paintop_plugin_utils.h>
 
 #include <libmypaint/mypaint-brush.h>
 #include <QDebug>
 #include <QtMath>
 
 
 KisMyPaintOp::KisMyPaintOp(const KisPaintOpSettingsSP settings, KisPainter * painter, KisNodeSP node, KisImageSP image)
     : KisPaintOp (painter) {
 
     m_node = node;
     m_brush = new KisMyPaintBrush();
     m_surface = new KisMyPaintSurface(this->painter(), m_node);
 
     m_brush->apply(settings);
-    m_brush->setColor(this->painter()->paintColor());
+
+    if(mypaint_brush_get_base_value(m_brush->brush(), MYPAINT_BRUSH_SETTING_ERASER)) {
+
+        m_brush->setColor(this->painter()->backgroundColor());
+        mypaint_brush_set_base_value(m_brush->brush(), MYPAINT_BRUSH_SETTING_ERASER, false);
+    }
+    else {
+        m_brush->setColor(this->painter()->paintColor());
+    }
 
     //mypaint_brush_set_base_value(m_brush->brush(), MYPAINT_BRUSH_SETTING_RADIUS_LOGARITHMIC, 2.0);
 
     m_settings = settings;
 
     dtime = -1;
     m_radius = exp(3.3);
 }
 
 KisMyPaintOp::~KisMyPaintOp() {
 
     delete m_brush;
     delete m_surface;
 }
 
 KisSpacingInformation KisMyPaintOp::paintAt(const KisPaintInformation& info) {
 
     if(!painter()) {
         return KisSpacingInformation(1.0);
     }
 
     if(dtime < 0) {
         mypaint_brush_stroke_to(m_brush->brush(), m_surface->surface(), info.pos().x(), info.pos().y(), info.pressure(),
                                info.xTilt(), info.yTilt(), 1.0f);
 
         dtime = 0.015;
     }
     else {
         dtime = (info.currentTime() - dtime)*0.001;
     }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    : KisPaintOp (painter) {

    m_node = node;
    m_brush = new KisMyPaintBrush();
    m_surface = new KisMyPaintSurface(this->painter(), m_node);

    m_brush->apply(settings);

    if(mypaint_brush_get_base_value(m_brush->brush(), MYPAINT_BRUSH_SETTING_ERASER)) {

        m_brush->setColor(this->painter()->backgroundColor());
        mypaint_brush_set_base_value(m_brush->brush(), MYPAINT_BRUSH_SETTING_ERASER, false);
    }
    else {
        m_brush->setColor(this->painter()->paintColor());
    }

    //mypaint_brush_set_base_value(m_brush->brush(), MYPAINT_BRUSH_SETTING_RADIUS_LOGARITHMIC, 2.0);

    m_settings = settings;

    dtime = -1;
    m_radius = exp(3.3);
}

```

### The later fix (c9edcef762b9f1b755ffa24deb39a61d0a38b4e2, 1 days later): Fix for splatter-04 preset
```
c9edcef762b9f1b755ffa24deb39a61d0a38b4e2
2020-06-23
Fix for splatter-04 preset



diff --git a/plugins/paintops/mypaint/kis_my_paintop.cpp b/plugins/paintops/mypaint/kis_my_paintop.cpp
index 62eb49949f..e93ededf18 100644
--- a/plugins/paintops/mypaint/kis_my_paintop.cpp
+++ b/plugins/paintops/mypaint/kis_my_paintop.cpp
@@ -21,11 +21,11 @@ KisMyPaintOp::KisMyPaintOp(const KisPaintOpSettingsSP settings, KisPainter * pai
     m_brush = new KisMyPaintBrush();
     m_surface = new KisMyPaintSurface(this->painter(), m_node);
 
     m_brush->apply(settings);
 
-    if(mypaint_brush_get_base_value(m_brush->brush(), MYPAINT_BRUSH_SETTING_ERASER)) {
+    if(qRound(mypaint_brush_get_base_value(m_brush->brush(), MYPAINT_BRUSH_SETTING_ERASER))) {
 
         m_brush->setColor(this->painter()->backgroundColor());
         mypaint_brush_set_base_value(m_brush->brush(), MYPAINT_BRUSH_SETTING_ERASER, false);
     }
     else {

```


## base: c24eecb:KisTemplateCreateDia.cpp

commit c24eecb6ba7e53e88ad272cf25cc1983784eb8d8 (2016-06-09): BUG: 362064 Fix saving templates
file: libs/ui/KisTemplateCreateDia.cpp

### The change
```
diff --git a/libs/ui/KisTemplateCreateDia.cpp b/libs/ui/KisTemplateCreateDia.cpp
index b501f3da89..3b90f76ee3 100644
--- a/libs/ui/KisTemplateCreateDia.cpp
+++ b/libs/ui/KisTemplateCreateDia.cpp
@@ -68,61 +68,60 @@ public:
 
     KisTemplateTree m_tree;
     QLineEdit *m_name;
     QRadioButton *m_default;
     QRadioButton *m_custom;
     QPushButton *m_select;
     QLabel *m_preview;
     QString m_customFile;
     QPixmap m_customPixmap;
     QTreeWidget *m_groups;
     QPushButton *m_add;
     QPushButton *m_remove;
     QCheckBox *m_defaultTemplate;
     QString m_filePath;
     QPixmap m_thumbnail;
     bool m_changed;
 };
 
 
 /****************************************************************************
  *
  * Class: KisTemplateCreateDia
  *
  ****************************************************************************/
 
 KisTemplateCreateDia::KisTemplateCreateDia(const QString &templatesResourcePath,
                                            const QString &filePath, const QPixmap &thumbnail, QWidget *parent)
   : KoDialog(parent)
   , d(new KisTemplateCreateDiaPrivate(templatesResourcePath, filePath, thumbnail))
 {
-
     setButtons( KoDialog::Ok|KoDialog::Cancel );
     setDefaultButton( KoDialog::Ok );
     setCaption( i18n( "Create Template" ) );
     setModal( true );
     setObjectName( "template create dia" );
 
     QWidget *mainwidget = mainWidget();
     QHBoxLayout *mbox=new QHBoxLayout( mainwidget );
     QVBoxLayout* leftbox = new QVBoxLayout();
     mbox->addLayout( leftbox );
 
     QLabel *label=new QLabel(i18nc("Template name", "Name:"), mainwidget);
     QHBoxLayout *namefield=new QHBoxLayout();
     leftbox->addLayout( namefield );
     namefield->addWidget(label);
     d->m_name=new QLineEdit(mainwidget);
     d->m_name->setFocus();
     connect(d->m_name, SIGNAL(textChanged(const QString &)),
             this, SLOT(slotNameChanged(const QString &)));
     namefield->addWidget(d->m_name);
 
     label=new QLabel(i18n("Group:"), mainwidget);
     leftbox->addWidget(label);
     d->m_groups = new QTreeWidget(mainwidget);
     leftbox->addWidget(d->m_groups);
     d->m_groups->setColumnCount(1);
     d->m_groups->setHeaderHidden(true);
     d->m_groups->setRootIsDecorated(true);
     d->m_groups->setSortingEnabled(true);
 
@@ -146,238 +145,233 @@ KisTemplateCreateDia::KisTemplateCreateDia(const QString &templatesResourcePath,
     d->m_default=new QRadioButton(i18n("&Preview"), pixbox);
     d->m_default->setChecked(true);
     connect(d->m_default, SIGNAL(clicked()), this, SLOT(slotDefault()));
     pixlayout->addWidget(d->m_default);
     QHBoxLayout *custombox=new QHBoxLayout();
     d->m_custom=new QRadioButton(i18n("Custom:"), pixbox);
     d->m_custom->setChecked(false);
     connect(d->m_custom, SIGNAL(clicked()), this, SLOT(slotCustom()));
     custombox->addWidget(d->m_custom);
     d->m_select=new QPushButton(i18n("&Select..."), pixbox);
     connect(d->m_select, SIGNAL(clicked()), this, SLOT(slotSelect()));
     custombox->addWidget(d->m_select);
     custombox->addStretch(1);
     pixlayout->addLayout(custombox);
     d->m_preview=new QLabel(pixbox); // setPixmap() -> auto resize?
     pixlayout->addWidget(d->m_preview, 0, Qt::AlignCenter);
     pixlayout->addStretch(1);
 
     d->m_defaultTemplate = new QCheckBox( i18n("Use the new template as default"), mainwidget );
     d->m_defaultTemplate->setChecked( true );
     d->m_defaultTemplate->setToolTip(i18n("Use the new template every time Krita starts"));
     rightbox->addWidget( d->m_defaultTemplate );
 
     enableButtonOk(false);
     d->m_changed=false;
     updatePixmap();
 
     connect(d->m_groups, SIGNAL(itemSelectionChanged()), this, SLOT(slotSelectionChanged()));
 
     d->m_remove->setEnabled(d->m_groups->currentItem());
-    connect(this,SIGNAL(okClicked()),this,SLOT(slotOk()));
+    connect(this, SIGNAL(okClicked()), this, SLOT(slotOk()));
 }
 
 KisTemplateCreateDia::~KisTemplateCreateDia() {
     delete d;
 }
 
 void KisTemplateCreateDia::slotSelectionChanged()
 {
     const QTreeWidgetItem* item = d->m_groups->currentItem();
     d->m_remove->setEnabled( item );
     if ( ! item )
         return;
 
     if ( item->parent() != 0 )
     {
         d->m_name->setText( item->text( 0 ) );
     }
 }
 
 void KisTemplateCreateDia::createTemplate(const QString &templatesResourcePath,
                                          const char *suffix,
                                          KisDocument *document, QWidget *parent)
 {
-    QTemporaryFile *tempFile = new QTemporaryFile(QDir::tempPath() + QLatin1String("/krita_XXXXXX") + QLatin1String(QLatin1String(suffix)));
-    //Check that creation of temp file was successful
-    if (!tempFile->open()) {
-        delete tempFile;
-        qWarning("Creation of temporary file to store template failed.");
+    Q_UNUSED(suffix);
+    QString fileName;
+    {
+        QTemporaryFile tempFile;
+        if (!tempFile.open()) {
+            qWarning("Creation of temporary file to store template failed.");
+            return;
+        }
+        fileName = tempFile.fileName();
+    }
+    bool retval = document->saveNativeFormat(fileName);
+    if (!retval) {
+        qWarning("Could not save template");
         return;
     }
-    const QString fileName = tempFile->fileName();
-    tempFile->close(); // need to close on Windows before we can open it again to save
-    delete tempFile; // now the file has disappeared and we can create a new file with the generated name
-
-    document->saveNativeFormat(fileName);
-
     const QPixmap thumbnail = document->generatePreview(QSize(thumbnailExtent, thumbnailExtent));
-
     KisTemplateCreateDia *dia = new KisTemplateCreateDia(templatesResourcePath, fileName, thumbnail, parent);
     dia->exec();
     delete dia;
 
     QDir d;
     d.remove(fileName);
 }
 
 static void
 saveAsQuadraticPng(const QPixmap &pixmap, const QString &fileName)
 {
     QImage icon = pixmap.toImage();
     icon = icon.convertToFormat(QImage::Format_ARGB32);
     const int iconExtent = qMax(icon.width(), icon.height());
     icon = icon.copy((icon.width() - iconExtent) / 2, (icon.height() - iconExtent) / 2, iconExtent, iconExtent);
     icon.save(fileName, "PNG");
 }
 
 void KisTemplateCreateDia::slotOk() {
 
     // get the current item, if there is one...
     QTreeWidgetItem *item = d->m_groups->currentItem();
     if(!item)
         item = d->m_groups->topLevelItem(0);
     if(!item) {    // safe :)
         d->m_tree.writeTemplateTree();
         slotButtonClicked( KoDialog::Cancel );
         return;
     }
     // is it a group or a template? anyway - get the group :)
     if(item->parent() != 0)
         item=item->parent();
     if(!item) {    // *very* safe :P
         d->m_tree.writeTemplateTree();
         slotButtonClicked( KoDialog::Cancel );
         return;
     }
 
     KisTemplateGroup *group=d->m_tree.find(item->text(0));
     if(!group) {    // even safer
         d->m_tree.writeTemplateTree();
         slotButtonClicked( KoDialog::Cancel );
         return;
     }
 
     if(d->m_name->text().isEmpty()) {
         d->m_tree.writeTemplateTree();
         slotButtonClicked( KoDialog::Cancel );
         return;
     }
 
     // copy the tmp file and the picture the app provides
     QString dir = KoResourcePaths::saveLocation("data", d->m_tree.templatesResourcePath());
-    dir+=group->name();
-    QString templateDir=dir+"/.source/";
-    QString iconDir=dir+"/.icon/";
+    dir += group->name();
+    QString templateDir = dir+"/.source/";
+    QString iconDir = dir+"/.icon/";
 
-    QString file=KisTemplates::trimmed(d->m_name->text());
-    QString tmpIcon=".icon/"+file;
-    tmpIcon+=".png";
+    QString file = KisTemplates::trimmed(d->m_name->text());
+    QString tmpIcon = ".icon/"+file;
+    tmpIcon += ".png";
     QString icon=iconDir+file;
-    icon+=".png";
+    icon += ".png";
 
-    // try to find the extension for the template file :P
-    const int pos = d->m_filePath.lastIndexOf(QLatin1Char('.'));
-    QString ext;
-    if ( pos > -1 )
-        ext = d->m_filePath.mid(pos);
-    else
-        warnUI << "Template extension not found!";
+    QString ext = ".kra";
 
-    QUrl dest;
-    dest.setPath(templateDir+file+ext);
-    if (QFile::exists(dest.toLocalFile())) {
+    QString dest = templateDir + file + ext;
+    if (QFile::exists(dest)) {
         do {
-            file.prepend( '_' );
-            dest.setPath( templateDir + file + ext );
+            file = file.prepend( '_' );
+            dest = templateDir + file + ext;
             tmpIcon=".icon/" + file + ".png";
             icon=iconDir + file + ".png";
         }
-        while (QFile(dest.toLocalFile()).exists());
+        while (QFile(dest).exists());
     }
     bool ignore = false;
-    dbgUI <<"Trying to create template:" << d->m_name->text() <<"URL=" <<".source/"+file+ext <<" ICON=" << tmpIcon;
-    KisTemplate *t=new KisTemplate(d->m_name->text(), QString(), ".source/"+file+ext, tmpIcon, "", "", false, true);
+    KisTemplate *t = new KisTemplate(d->m_name->text(), QString(), ".source/ "+ file + ext, tmpIcon, "", "", false, true);
     if (!group->add(t)) {
         KisTemplate *existingTemplate=group->find(d->m_name->text());
         if (existingTemplate && !existingTemplate->isHidden()) {
             if (QMessageBox::warning(this,
                                      i18nc("@title:window", "Krita"),
                                      i18n("Do you really want to overwrite the existing '%1' template?", existingTemplate->name()),
                                      QMessageBox::Yes | QMessageBox::No, QMessageBox::Yes) == QMessageBox::Yes) {
                 group->add(t, true);
             }
             else {
                 delete t;
                 return;
             }
         }
         else {
             ignore = true;
         }
     }
 
     QDir path;
     if (!path.mkpath(templateDir) || !path.mkpath(iconDir)) {
         d->m_tree.writeTemplateTree();
         slotButtonClicked( KoDialog::Cancel );
         return;
     }
 
-    QUrl orig;
-    orig.setPath(d->m_filePath);
+    QString orig;
+    orig = d->m_filePath;
     // don't overwrite the hidden template file with a new non-hidden one
-    if ( !ignore )
-    {
-        QFile::copy(d->m_filePath, dest.toLocalFile());
+    if (!ignore) {
+        if (!QFile::copy(d->m_filePath, dest)) {
+            qWarning(QString("Could not copy %1 to %2.").arg(d->m_filePath).arg(dest).toUtf8());
+        }
+
         // save the picture as icon
         if(d->m_default->isChecked() && !d->m_thumbnail.isNull()) {
             saveAsQuadraticPng(d->m_thumbnail, icon);
         } else if(!d->m_customPixmap.isNull()) {
             saveAsQuadraticPng(d->m_customPixmap, icon);
         } else {
             warnUI << "Could not save the preview picture!";
         }
     }
 
     // if there's a .directory file, we copy this one, too
     bool ready=false;
     QStringList tmp=group->dirs();
     for(QStringList::ConstIterator it=tmp.constBegin(); it!=tmp.constEnd() && !ready; ++it) {
         if((*it).contains(dir)==0) {
-            orig.setPath( (*it)+".directory" );
+            orig = (*it) + ".directory";
             // Check if we can read the file
-            if (QFile(orig.toLocalFile()).exists()) {
-                dest.setPath(dir + "/.directory");
+            if (QFile(orig).exists()) {
+                dest = dir + "/.directory";
                 // We copy the file with overwrite
-                if (!QFile(orig.toLocalFile()).copy(dest.toLocalFile())) {
-                    warnKrita << "Failed to copy from" << orig.toLocalFile() << "to" << dest.toLocalFile();
+                if (!QFile(orig).copy(dest)) {
+                    warnKrita << "Failed to copy from" << orig << "to" << dest;
                 }
                 ready = true;
             }
         }
     }
 
     d->m_tree.writeTemplateTree();
 
     if ( d->m_defaultTemplate->isChecked() )
     {
 
       KConfigGroup grp( KSharedConfig::openConfig(), "TemplateChooserDialog");
       grp.writeEntry( "LastReturnType", "Template" );
       grp.writePathEntry( "FullTemplateName", dir + '/' + t->file() );
       grp.writePathEntry( "AlwaysUseTemplate", dir + '/' + t->file() );
     }
 }
 
 void KisTemplateCreateDia::slotDefault() {
 
     d->m_default->setChecked(true);
     d->m_custom->setChecked(false);
     updatePixmap();
 }
 
 void KisTemplateCreateDia::slotCustom() {
 
     d->m_default->setChecked(false);
     d->m_custom->setChecked(true);
     if(d->m_customFile.isEmpty())


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

  : KoDialog(parent)
  , d(new KisTemplateCreateDiaPrivate(templatesResourcePath, filePath, thumbnail))
{
    setButtons( KoDialog::Ok|KoDialog::Cancel );
    setDefaultButton( KoDialog::Ok );
    setCaption( i18n( "Create Template" ) );
    setModal( true );
    setObjectName( "template create dia" );

    QWidget *mainwidget = mainWidget();
    QHBoxLayout *mbox=new QHBoxLayout( mainwidget );
    QVBoxLayout* leftbox = new QVBoxLayout();
    mbox->addLayout( leftbox );

    QLabel *label=new QLabel(i18nc("Template name", "Name:"), mainwidget);
    QHBoxLayout *namefield=new QHBoxLayout();
    leftbox->addLayout( namefield );
    namefield->addWidget(label);
    d->m_name=new QLineEdit(mainwidget);
    d->m_name->setFocus();
    connect(d->m_name, SIGNAL(textChanged(const QString &)),
            this, SLOT(slotNameChanged(const QString &)));
    namefield->addWidget(d->m_name);

    label=new QLabel(i18n("Group:"), mainwidget);
    leftbox->addWidget(label);
    d->m_groups = new QTreeWidget(mainwidget);
    leftbox->addWidget(d->m_groups);
    d->m_groups->setColumnCount(1);
    d->m_groups->setHeaderHidden(true);
    d->m_groups->setRootIsDecorated(true);
    d->m_groups->setSortingEnabled(true);

    fillGroupTree();
    d->m_groups->sortItems(0, Qt::AscendingOrder);

    QHBoxLayout *bbox=new QHBoxLayout();
    leftbox->addLayout( bbox );
    d->m_add=new QPushButton(i18n("&Add Group..."), mainwidget);
    connect(d->m_add, SIGNAL(clicked()), this, SLOT(slotAddGroup()));
    bbox->addWidget(d->m_add);
    d->m_remove=new QPushButton(i18n("&Remove"), mainwidget);
    connect(d->m_remove, SIGNAL(clicked()), this, SLOT(slotRemove()));
    bbox->addWidget(d->m_remove);

    QVBoxLayout *rightbox=new QVBoxLayout();
    mbox->addLayout( rightbox );
    QGroupBox *pixbox = new QGroupBox(i18n("Picture"), mainwidget);
    rightbox->addWidget(pixbox);
    QVBoxLayout *pixlayout=new QVBoxLayout(pixbox );
    d->m_default=new QRadioButton(i18n("&Preview"), pixbox);
    d->m_default->setChecked(true);
    connect(d->m_default, SIGNAL(clicked()), this, SLOT(slotDefault()));
    pixlayout->addWidget(d->m_default);
    QHBoxLayout *custombox=new QHBoxLayout();
    d->m_custom=new QRadioButton(i18n("Custom:"), pixbox);
    d->m_custom->setChecked(false);
    connect(d->m_custom, SIGNAL(clicked()), this, SLOT(slotCustom()));
    custombox->addWidget(d->m_custom);
    d->m_select=new QPushButton(i18n("&Select..."), pixbox);
    connect(d->m_select, SIGNAL(clicked()), this, SLOT(slotSelect()));
    custombox->addWidget(d->m_select);
    custombox->addStretch(1);
    pixlayout->addLayout(custombox);
    d->m_preview=new QLabel(pixbox); // setPixmap() -> auto resize?
    pixlayout->addWidget(d->m_preview, 0, Qt::AlignCenter);
    pixlayout->addStretch(1);

    d->m_defaultTemplate = new QCheckBox( i18n("Use the new template as default"), mainwidget );
    d->m_defaultTemplate->setChecked( true );
    d->m_defaultTemplate->setToolTip(i18n("Use the new template every time Krita starts"));
    rightbox->addWidget( d->m_defaultTemplate );

    enableButtonOk(false);
    d->m_changed=false;
    updatePixmap();

    connect(d->m_groups, SIGNAL(itemSelectionChanged()), this, SLOT(slotSelectionChanged()));

    d->m_remove->setEnabled(d->m_groups->currentItem());
    connect(this, SIGNAL(okClicked()), this, SLOT(slotOk()));
}

```

### The later fix (fcd632f69e5a4980255f0c53115c8463a397047f, 4 days later): Fix security issue: KisTemplateCreateDia.cpp:323:95: error: format not a string literal and no format arguments [-Werror=format-security]
```
fcd632f69e5a4980255f0c53115c8463a397047f
2016-06-13
Fix security issue: KisTemplateCreateDia.cpp:323:95: error: format not a string literal and no format arguments [-Werror=format-security]



diff --git a/libs/ui/KisTemplateCreateDia.cpp b/libs/ui/KisTemplateCreateDia.cpp
index 3b90f76ee3..e0886e3875 100644
--- a/libs/ui/KisTemplateCreateDia.cpp
+++ b/libs/ui/KisTemplateCreateDia.cpp
@@ -318,11 +318,11 @@ void KisTemplateCreateDia::slotOk() {
     QString orig;
     orig = d->m_filePath;
     // don't overwrite the hidden template file with a new non-hidden one
     if (!ignore) {
         if (!QFile::copy(d->m_filePath, dest)) {
-            qWarning(QString("Could not copy %1 to %2.").arg(d->m_filePath).arg(dest).toUtf8());
+            qWarning() << QString("Could not copy %1 to %2.").arg(d->m_filePath).arg(dest).toUtf8();
         }
 
         // save the picture as icon
         if(d->m_default->isChecked() && !d->m_thumbnail.isNull()) {
             saveAsQuadraticPng(d->m_thumbnail, icon);

```


## base: 70e96b4:kis_node_property_list_command.cpp

commit 70e96b4a8ddfdc62935c464a6c5622568254523a (2023-04-19): Don't start image recalculation when layer-locked property is changed
file: libs/image/commands/kis_node_property_list_command.cpp

### The change
```
diff --git a/libs/image/commands/kis_node_property_list_command.cpp b/libs/image/commands/kis_node_property_list_command.cpp
index 7c7a43ba73..bd23a0ac36 100644
--- a/libs/image/commands/kis_node_property_list_command.cpp
+++ b/libs/image/commands/kis_node_property_list_command.cpp
@@ -42,77 +42,84 @@ QSet<QString> changedProperties(const KisBaseNode::PropertyList &before,
     /// therefore we can just iterate over teh bigger list
     const KisBaseNode::PropertyList &list1 = before.size() >= after.size() ? before : after;
     const KisBaseNode::PropertyList &list2 = before.size() >= after.size() ? after : before;
 
     Q_FOREACH (const KisBaseNode::Property &prop, list1) {
         if (prop.state != valueForId(prop.id, list2)) {
             changedIds.insert(prop.id);
         }
     }
 
     return changedIds;
 }
 
 }
 
 
 KisNodePropertyListCommand::KisNodePropertyListCommand(KisNodeSP node, KisBaseNode::PropertyList newPropertyList)
     : KisNodeCommand(kundo2_i18n("Property Changes"), node),
       m_newPropertyList(newPropertyList),
       m_oldPropertyList(node->sectionModelProperties())
     /**
      * TODO instead of "Property Changes" check which property
      * has been changed and display either lock/unlock, visible/hidden
      * or "Property Changes" (this require new strings)
      */
 {
 }
 
 void KisNodePropertyListCommand::redo()
 {
-
     const KisBaseNode::PropertyList propsBefore = m_node->sectionModelProperties();
-    if (changedProperties(propsBefore, m_newPropertyList).isEmpty()) return;
+    const QSet<QString> changed = changedProperties(propsBefore, m_newPropertyList);
+    if (changed.isEmpty()) return;
 
     const QRect oldExtent = m_node->projectionPlane()->tightUserVisibleBounds();
     m_node->setSectionModelProperties(m_newPropertyList);
-    doUpdate(propsBefore, m_node->sectionModelProperties(), oldExtent | m_node->projectionPlane()->tightUserVisibleBounds());
+
+    if (!propsWithNoUpdates().contains(changed)) {
+        doUpdate(propsBefore, m_node->sectionModelProperties(), oldExtent | m_node->projectionPlane()->tightUserVisibleBounds());
+    }
 }
 
 void KisNodePropertyListCommand::undo()
 {
     const KisBaseNode::PropertyList propsBefore = m_node->sectionModelProperties();
-    if (changedProperties(propsBefore, m_oldPropertyList).isEmpty()) return;
+    const QSet<QString> changed = changedProperties(propsBefore, m_newPropertyList);
+    if (changed.isEmpty()) return;
 
     const QRect oldExtent = m_node->projectionPlane()->tightUserVisibleBounds();
     m_node->setSectionModelProperties(m_oldPropertyList);
-    doUpdate(propsBefore, m_node->sectionModelProperties(), oldExtent | m_node->projectionPlane()->tightUserVisibleBounds());
+
+    if (!propsWithNoUpdates().contains(changed)) {
+        doUpdate(propsBefore, m_node->sectionModelProperties(), oldExtent | m_node->projectionPlane()->tightUserVisibleBounds());
+    }
 }
 
 int KisNodePropertyListCommand::id() const
 {
     return KisCommandUtils::NodePropertyListCommandId;
 }
 
 bool KisNodePropertyListCommand::mergeWith(const KUndo2Command *command)
 {
     const KisNodePropertyListCommand *other =
         dynamic_cast<const KisNodePropertyListCommand*>(command);
 
     if (other && other->m_node == m_node &&
         (changedProperties(m_oldPropertyList, m_newPropertyList).isEmpty() ||
          changedProperties(m_oldPropertyList, m_newPropertyList) ==
              changedProperties(other->m_oldPropertyList, other->m_newPropertyList))) {
 
         KIS_SAFE_ASSERT_RECOVER_NOOP(m_newPropertyList == other->m_oldPropertyList);
         m_newPropertyList = other->m_newPropertyList;
         return true;
     }
 
     return false;
 }
 
 bool KisNodePropertyListCommand::canMergeWith(const KUndo2Command *command) const
 {
     const KisNodePropertyListCommand *other =
         dynamic_cast<const KisNodePropertyListCommand*>(command);
 
@@ -169,60 +176,76 @@ void KisNodePropertyListCommand::doUpdate(const KisBaseNode::PropertyList &oldPr
         if (prop.id == KisLayerPropertiesIcons::passThrough.id()) {
             newPassThroughValue = prop.state.toBool();
         }
         if (prop.id == KisLayerPropertiesIcons::visible.id()) {
             newVisibilityValue = prop.state.toBool();
         }
     }
 
     if (oldPassThroughValue && !newPassThroughValue) {
         KisLayerSP layer(qobject_cast<KisLayer*>(m_node.data()));
         KisImageSP image = layer->image().toStrongRef();
         if (image) {
             image->refreshGraphAsync(layer);
         }
     } else if ((m_node->parent() && !oldPassThroughValue && newPassThroughValue) ||
                (oldPassThroughValue && newPassThroughValue &&
                 !oldVisibilityValue && newVisibilityValue)) {
 
         KisLayerSP layer(qobject_cast<KisLayer*>(m_node->parent().data()));
         KisImageSP image = layer->image().toStrongRef();
         if (image) {
             image->refreshGraphAsync(layer);
         }
     } else if (checkOnionSkinChanged(oldPropertyList, newPropertyList)) {
         m_node->setDirtyDontResetAnimationCache(totalUpdateExtent);
     } else {
         m_node->setDirty(totalUpdateExtent); // TODO check if visibility was actually changed or not
     }
 }
 
+const QSet<QString>& KisNodePropertyListCommand::propsWithNoUpdates()
+{
+    static const QSet<QString> noUpdates {
+        KisLayerPropertiesIcons::locked.id(),
+        KisLayerPropertiesIcons::alphaLocked.id(),
+        KisLayerPropertiesIcons::selectionActive.id(),
+        KisLayerPropertiesIcons::colorLabelIndex.id(),
+        KisLayerPropertiesIcons::colorizeNeedsUpdate.id(),
+        KisLayerPropertiesIcons::colorizeEditKeyStrokes.id(),
+        KisLayerPropertiesIcons::colorizeShowColoring.id(),
+        KisLayerPropertiesIcons::openFileLayerFile.id(),
+        KisLayerPropertiesIcons::layerError.id()
+    };
+    return noUpdates;
+}
+
 void KisNodePropertyListCommand::setNodePropertiesAutoUndo(KisNodeSP node, KisImageSP image, PropertyList proplist)
 {
     const QSet<QString> properties = changedProperties(node->sectionModelProperties(), proplist);
 
     const bool undo = !properties.isEmpty() &&
             properties != QSet<QString>{KisLayerPropertiesIcons::colorizeNeedsUpdate.id()} &&
             properties != QSet<QString>{KisLayerPropertiesIcons::openFileLayerFile.id()};
 
     QScopedPointer<KUndo2Command> cmd(new KisNodePropertyListCommand(node, proplist));
 
     if (undo) {
         image->undoAdapter()->addCommand(cmd.take());
     }
     else {
         /**
          * HACK ALERT!
          *
          * Here we start a fake legacy stroke, so that all the LoD planes would
          * be invalidated. Ideally, we should refactor this method and avoid
          * resetting LoD planes when node visibility changes, Instead there should
          * be two commands executes: LoD agnostic one (which sets the properties
          * themselves), and two LoD-specific update commands: one for lodN and
          * another one for lod0.
          */
 
         struct SimpleLodResettingStroke : public KisSimpleStrokeStrategy {
             SimpleLodResettingStroke(KUndo2Command *cmd)
                 : KisSimpleStrokeStrategy(QLatin1String("SimpleLodResettingStroke")),
                   m_cmd(cmd)
             {


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    : KisNodeCommand(kundo2_i18n("Property Changes"), node),
      m_newPropertyList(newPropertyList),
      m_oldPropertyList(node->sectionModelProperties())
    /**
     * TODO instead of "Property Changes" check which property
     * has been changed and display either lock/unlock, visible/hidden
     * or "Property Changes" (this require new strings)
     */
{
}

        KisLayerSP layer(qobject_cast<KisLayer*>(m_node->parent().data()));
        KisImageSP image = layer->image().toStrongRef();
        if (image) {
            image->refreshGraphAsync(layer);
        }

```

### The later fix (aab9b9144102cd205d13e4ffab8f5b6cd7cf2342, 25 days later): Fix undo of layer properties
```
aab9b9144102cd205d13e4ffab8f5b6cd7cf2342
2023-05-14
Fix undo of layer properties

Apparently a copy & paste mishap of 70e96b4a


diff --git a/libs/image/commands/kis_node_property_list_command.cpp b/libs/image/commands/kis_node_property_list_command.cpp
index bd23a0ac36..022a3cbc0b 100644
--- a/libs/image/commands/kis_node_property_list_command.cpp
+++ b/libs/image/commands/kis_node_property_list_command.cpp
@@ -82,11 +82,11 @@ void KisNodePropertyListCommand::redo()
 }
 
 void KisNodePropertyListCommand::undo()
 {
     const KisBaseNode::PropertyList propsBefore = m_node->sectionModelProperties();
-    const QSet<QString> changed = changedProperties(propsBefore, m_newPropertyList);
+    const QSet<QString> changed = changedProperties(propsBefore, m_oldPropertyList);
     if (changed.isEmpty()) return;
 
     const QRect oldExtent = m_node->projectionPlane()->tightUserVisibleBounds();
     m_node->setSectionModelProperties(m_oldPropertyList);
 

```


## base: eff1fe3:KoResourcePaths.cpp

commit eff1fe311c2a3dd323a3cf4bac75840caef07c45 (2022-08-09): Fix duplicate entries in the Python plugin manager
file: libs/resources/KoResourcePaths.cpp

### The change
```
diff --git a/libs/resources/KoResourcePaths.cpp b/libs/resources/KoResourcePaths.cpp
index 12b5214803..656d82220f 100644
--- a/libs/resources/KoResourcePaths.cpp
+++ b/libs/resources/KoResourcePaths.cpp
@@ -363,69 +363,64 @@ QString KoResourcePaths::findResourceInternal(const QString &type, const QString
     QString resource = QStandardPaths::locate(QStandardPaths::AppDataLocation, fileName, QStandardPaths::LocateFile);
 
     if (resource.isEmpty()) {
         Q_FOREACH (const QString &alias, aliases) {
             resource = QStandardPaths::locate(d->mapTypeToQStandardPaths(type), alias + '/' + fileName, QStandardPaths::LocateFile);
             if (QFile::exists(resource)) {
                 break;
             }
         }
     }
     if (resource.isEmpty() || !QFile::exists(resource)) {
         QString approot = getApplicationRoot();
         Q_FOREACH (const QString &alias, aliases) {
             resource = approot + "/share/" + alias + '/' + fileName;
             if (QFile::exists(resource)) {
                 break;
             }
         }
     }
     if (resource.isEmpty() || !QFile::exists(resource)) {
         QString approot = getApplicationRoot();
         Q_FOREACH (const QString &alias, aliases) {
             resource = approot + "/share/krita/" + alias + '/' + fileName;
             if (QFile::exists(resource)) {
                 break;
             }
         }
     }
 
     if (resource.isEmpty() || !QFile::exists(resource)) {
-        QString extraResourceDirs = qgetenv("EXTRA_RESOURCE_DIRS");
-        KConfigGroup cfg(KSharedConfig::openConfig(), "");
-        QString customPath = cfg.readEntry(KisResourceLocator::resourceLocationKey, "");
-        if (!customPath.isEmpty()) {
-            extraResourceDirs = extraResourceDirs + ":" + customPath;
-        }
+        QStringList extraResourceDirs = findExtraResourceDirs();
 
         if (!extraResourceDirs.isEmpty()) {
-            Q_FOREACH(const QString &extraResourceDir, extraResourceDirs.split(':', QString::SkipEmptyParts)) {
+            Q_FOREACH(const QString &extraResourceDir, extraResourceDirs) {
                 if (aliases.isEmpty()) {
                     resource = extraResourceDir + '/' + fileName;
                     dbgResources<< "\t4" << resource;
                     if (QFile::exists(resource)) {
                         break;
                     }
                 }
                 else {
                     Q_FOREACH (const QString &alias, aliases) {
                         resource = extraResourceDir + '/' + alias + '/' + fileName;
                         dbgResources<< "\t4" << resource;
                         if (QFile::exists(resource)) {
                             break;
                         }
                     }
                 }
             }
         }
     }
 
     dbgResources<< "findResource: type" << type << "filename" << fileName << "resource" << resource;
     Q_ASSERT(!resource.isEmpty());
     return resource;
 }
 
 
 QStringList filesInDir(const QString &startdir, const QString & filter, bool recursive)
 {
     dbgResources << "filesInDir: startdir" << startdir << "filter" << filter << "recursive" << recursive;
     QStringList result;
@@ -497,75 +492,64 @@ QStringList KoResourcePaths::findAllResourcesInternal(const QString &type,
                                                       const QString &_filter,
                                                       SearchOptions options) const
 {
     dbgResources << "=====================================================";
     dbgResources << type << _filter << QStandardPaths::standardLocations(d->mapTypeToQStandardPaths(type));
 
     bool recursive = options & KoResourcePaths::Recursive;
 
     dbgResources << "findAllResources: type" << type << "filter" << _filter << "recursive" << recursive;
 
     QStringList aliases = d->aliases(type);
     QString filter = _filter;
 
     // In cases where the filter  is like "color-schemes/*.colors" instead of "*.kpp", used with unregistered resource types
     if (filter.indexOf('*') > 0) {
         aliases << filter.split('*').first();
         filter = '*' + filter.split('*')[1];
         dbgResources << "Split up alias" << aliases << "filter" << filter;
     }
 
     QStringList resources;
     if (aliases.isEmpty()) {
         QStringList standardResources =
                 QStandardPaths::locateAll(d->mapTypeToQStandardPaths(type),
                                           filter, QStandardPaths::LocateFile);
         dbgResources << "standardResources" << standardResources;
         appendResources(&resources, standardResources, true);
         dbgResources << "1" << resources;
     }
 
-    QString extraResourceDirs = qgetenv("EXTRA_RESOURCE_DIRS");
-    KConfigGroup cfg(KSharedConfig::openConfig(), "");
-    QString customPath = cfg.readEntry(KisResourceLocator::resourceLocationKey, "");
-    if (!customPath.isEmpty()) {
-        extraResourceDirs = extraResourceDirs + ":" + customPath;
-    }
-
-    dbgResources << "extraResourceDirs" << extraResourceDirs;
-
-    if (getAppDataLocation() != QStandardPaths::writableLocation(QStandardPaths::AppDataLocation)) {
-        extraResourceDirs = extraResourceDirs + ":" + getAppDataLocation();
-    }
+    QStringList extraResourceDirs = findExtraResourceDirs();
 
     if (!extraResourceDirs.isEmpty()) {
-        Q_FOREACH(const QString &extraResourceDir, extraResourceDirs.split(':', QString::SkipEmptyParts)) {
+        Q_FOREACH(const QString &extraResourceDir, extraResourceDirs) {
             if (aliases.isEmpty()) {
                 appendResources(&resources, filesInDir(extraResourceDir + '/' + type, filter, recursive), true);
             }
             else {
                 Q_FOREACH (const QString &alias, aliases) {
                     appendResources(&resources, filesInDir(extraResourceDir + '/' + alias + '/', filter, recursive), true);
                 }
             }
         }
 
     }
 
     dbgResources << "\tresources from qstandardpaths:" << resources.size();
 
     Q_FOREACH (const QString &alias, aliases) {
         dbgResources << "\t\talias:" << alias;
         QStringList dirs;
 
         QFileInfo dirInfo(alias);
         if (dirInfo.exists() && dirInfo.isDir() && dirInfo.isAbsolute()) {
             dirs << alias;
         } else {
             dirs << QStandardPaths::locateAll(d->mapTypeToQStandardPaths(type), alias, QStandardPaths::LocateDirectory)
                  << getInstallationPrefix() + "share/" + alias + "/"
                  << getInstallationPrefix() + "share/krita/" + alias + "/";
         }
 
         Q_FOREACH (const QString &dir, dirs) {
             appendResources(&resources,
                             filesInDir(dir, filter, recursive),
@@ -658,30 +642,48 @@ QString KoResourcePaths::saveLocationInternal(const QString &type, const QString
 }
 
 QString KoResourcePaths::locateInternal(const QString &type, const QString &filename)
 {
     QStringList aliases = d->aliases(type);
 
     QStringList locations;
     if (aliases.isEmpty()) {
         locations << QStandardPaths::locate(d->mapTypeToQStandardPaths(type), filename, QStandardPaths::LocateFile);
     }
 
     Q_FOREACH (const QString &alias, aliases) {
         locations << QStandardPaths::locate(d->mapTypeToQStandardPaths(type),
                                             (alias.endsWith('/') ? alias : alias + '/') + filename, QStandardPaths::LocateFile);
     }
     dbgResources << "locate: type" << type << "filename" << filename << "locations" << locations;
     if (locations.size() > 0) {
         return locations.first();
     }
     else {
         return "";
     }
 }
 
 QString KoResourcePaths::locateLocalInternal(const QString &type, const QString &filename, bool createDir)
 {
     QString path = saveLocationInternal(type, "", createDir);
     dbgResources << "locateLocal: type" << type << "filename" << filename << "CreateDir" << createDir << "path" << path;
     return path + '/' + filename;
 }
+
+QStringList KoResourcePaths::findExtraResourceDirs() const
+{
+
+    QStringList extraResourceDirs = QString::fromUtf8(qgetenv("EXTRA_RESOURCE_DIRS")).split(';');
+
+    KConfigGroup cfg(KSharedConfig::openConfig(), "");
+    QString customPath = cfg.readEntry(KisResourceLocator::resourceLocationKey, "");
+    if (!customPath.isEmpty()) {
+        extraResourceDirs << customPath;
+    }
+
+    if (getAppDataLocation() != QStandardPaths::writableLocation(QStandardPaths::AppDataLocation)) {
+        extraResourceDirs << getAppDataLocation();
+    }
+
+    return extraResourceDirs;
+}


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return cleanup(s_instance->locateLocalInternal(type, filename, createDir));
}

void KoResourcePaths::addResourceTypeInternal(const QString &type, const QString &basetype,
                                              const QString &relativename,
                                              bool priority)
{
    Q_UNUSED(basetype);
    if (relativename.isEmpty()) return;

    QString copy = relativename;

    Q_ASSERT(basetype == "data");

    if (!copy.endsWith(QLatin1Char('/'))) {
        copy += QLatin1Char('/');
    }

QStringList filesInDir(const QString &startdir, const QString & filter, bool recursive)
{
    dbgResources << "filesInDir: startdir" << startdir << "filter" << filter << "recursive" << recursive;
    QStringList result;

    // First the entries in this path
    QStringList nameFilters;
    nameFilters << filter;
    const QStringList fileNames = QDir(startdir).entryList(nameFilters, QDir::Files | QDir::CaseSensitive, QDir::Name);
    dbgResources << "\tFound:" << fileNames.size() << ":" << fileNames;
    Q_FOREACH (const QString &fileName, fileNames) {
        QString file = startdir + '/' + fileName;
        result << file;
    }

    // And then everything underneath, if recursive is specified
    if (recursive) {
        const QStringList entries = QDir(startdir).entryList(QDir::Dirs | QDir::NoDotAndDotDot);
        Q_FOREACH (const QString &subdir, entries) {
            dbgResources << "\tGoing to look in subdir" << subdir << "of" << startdir;
            result << filesInDir(startdir + '/' + subdir, filter, recursive);
        }
    }
    return result;
}

    QDir d(path);
    if (!d.exists() && create) {
        d.mkpath(path);
    }

    KConfigGroup cfg(KSharedConfig::openConfig(), "");
    QString customPath = cfg.readEntry(KisResourceLocator::resourceLocationKey, "");
    if (!customPath.isEmpty()) {
        extraResourceDirs << customPath;
    }

```

### The later fix (99644fa7bee1f2ae1b6787a4b5c2ee79a7b528e2, 14 days later): KoResourcePaths: fix regression when enumerating resource directories
```
99644fa7bee1f2ae1b6787a4b5c2ee79a7b528e2
2022-08-23
KoResourcePaths: fix regression when enumerating resource directories

Before commit 985ba60efb40f0cf46f50ab3803943d27c0dec55, all checks
for extra resource directories were made via QString::split with
SkipEmptyParts. This behaviour was removed, which means that if
EXTRA_RESOURCE_VARIABLES has an empty value, the resource loader will
try to hit an UNC network path for every non-empty folder.

CCBUG: 457348

BUG: 458188


diff --git a/libs/resources/KoResourcePaths.cpp b/libs/resources/KoResourcePaths.cpp
index 6b42aec5d8..a6ff4ae603 100644
--- a/libs/resources/KoResourcePaths.cpp
+++ b/libs/resources/KoResourcePaths.cpp
@@ -697,15 +697,17 @@ QString KoResourcePaths::locateLocalInternal(const QString &type, const QString
     return path + '/' + filename;
 }
 
 QStringList KoResourcePaths::findExtraResourceDirs() const
 {
+    QStringList extraResourceDirs =
+        QString::fromUtf8(qgetenv("EXTRA_RESOURCE_DIRS"))
+            .split(';', QString::SkipEmptyParts);
 
-    QStringList extraResourceDirs = QString::fromUtf8(qgetenv("EXTRA_RESOURCE_DIRS")).split(';');
-
-    KConfigGroup cfg(KSharedConfig::openConfig(), "");
-    QString customPath = cfg.readEntry(KisResourceLocator::resourceLocationKey, "");
+    const KConfigGroup cfg(KSharedConfig::openConfig(), "");
+    const QString customPath =
+        cfg.readEntry(KisResourceLocator::resourceLocationKey, "");
     if (!customPath.isEmpty()) {
         extraResourceDirs << customPath;
     }
 
     if (getAppDataLocation() != QStandardPaths::writableLocation(QStandardPaths::AppDataLocation)) {

```


## base: 0e1087d:PerspectiveAssistant.cc

commit 0e1087dbe54b5c8279adadd5c491a14934012e9a (2015-01-07): Fix bug 342101
file: krita/plugins/assistants/RulerAssistant/PerspectiveAssistant.cc

### The change
```
diff --git a/krita/plugins/assistants/RulerAssistant/PerspectiveAssistant.cc b/krita/plugins/assistants/RulerAssistant/PerspectiveAssistant.cc
index 7b6f8613ba..744a6ef629 100644
--- a/krita/plugins/assistants/RulerAssistant/PerspectiveAssistant.cc
+++ b/krita/plugins/assistants/RulerAssistant/PerspectiveAssistant.cc
@@ -1,58 +1,59 @@
 /*
  * Copyright (c) 2008 Cyrille Berger <cberger@cberger.net>
  * Copyright (c) 2010 Geoffry Song <goffrie@gmail.com>
  *
  *  This program is free software; you can redistribute it and/or modify
  *  it under the terms of the GNU Lesser General Public License as published by
  *  the Free Software Foundation; version 2 of the License.
  *
  *  This program is distributed in the hope that it will be useful,
  *  but WITHOUT ANY WARRANTY; without even the implied warranty of
  *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
  *  GNU General Public License for more details.
  *
  *  You should have received a copy of the GNU Lesser General Public License
  *  along with this program; if not, write to the Free Software
  *  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
  */
 
 #include "PerspectiveAssistant.h"
 
 #include "kis_debug.h"
 #include <klocale.h>
 
 #include <QPainter>
 #include <QLinearGradient>
 #include <QTransform>
 
 #include "kis_coordinates_converter.h"
+#include "kis_algebra_2d.h"
 
 #include <math.h>
 #include <limits>
 
 PerspectiveAssistant::PerspectiveAssistant(QObject *parent)
         : KisAbstractPerspectiveGrid(parent)
         , KisPaintingAssistant("perspective", i18n("Perspective assistant"))
 {
 }
 
 // squared distance from a point to a line
 inline qreal distsqr(const QPointF& pt, const QLineF& line)
 {
     // distance = |(p2 - p1) x (p1 - pt)| / |p2 - p1|
 
     // magnitude of (p2 - p1) x (p1 - pt)
     const qreal cross = (line.dx() * (line.y1() - pt.y()) - line.dy() * (line.x1() - pt.x()));
 
     return cross * cross / (line.dx() * line.dx() + line.dy() * line.dy());
 }
 
 QPointF PerspectiveAssistant::project(const QPointF& pt, const QPointF& strokeBegin)
 {
     const static QPointF nullPoint(std::numeric_limits<qreal>::quiet_NaN(), std::numeric_limits<qreal>::quiet_NaN());
     Q_ASSERT(handles().size() == 4);
     if (m_snapLine.isNull()) {
         QPolygonF poly;
         QTransform transform;
         if (!getTransform(poly, transform)) return nullPoint;
         // avoid problems with multiple assistants: only snap if starting in the grid
@@ -169,98 +170,103 @@ inline QPainterPath drawX(const QPointF& pt)
 {
     QPainterPath path;
     path.moveTo(QPointF(pt.x() - 5.0, pt.y() - 5.0)); path.lineTo(QPointF(pt.x() + 5.0, pt.y() + 5.0));
     path.moveTo(QPointF(pt.x() - 5.0, pt.y() + 5.0)); path.lineTo(QPointF(pt.x() + 5.0, pt.y() - 5.0));
     return path;
 }
 
 void PerspectiveAssistant::drawAssistant(QPainter& gc, const QRectF& updateRect, const KisCoordinatesConverter* converter, bool cached, KisCanvas2* canvas, bool assistantVisible, bool previewVisible)
 {
     gc.save();
     gc.resetTransform();
     QTransform initialTransform = converter->documentToWidgetTransform();
     //QTransform reverseTransform = converter->widgetToDocument();
     QPolygonF poly;
     QTransform transform; // unused, but computed for caching purposes
     if (getTransform(poly, transform) && assistantVisible==true) {
         // draw vanishing points
         QPointF intersection(0, 0);
         if (QLineF(poly[0], poly[1]).intersect(QLineF(poly[2], poly[3]), &intersection) != QLineF::NoIntersection) {
             drawPath(gc, drawX(initialTransform.map(intersection)));
         }
         if (QLineF(poly[1], poly[2]).intersect(QLineF(poly[3], poly[0]), &intersection) != QLineF::NoIntersection) {
             drawPath(gc, drawX(initialTransform.map(intersection)));
         }
     }
 
     if (outline()==true && getTransform(poly, transform) && previewVisible==true){
         //find vanishing point, find mouse, draw line between both.
         QPainterPath path2;
         QPointF intersection(0, 0);//this is the position of the vanishing point.
-        QPointF delta(0,0);//this is the difference between the vanishing point and the mouse-position//
         QPointF mousePos(0,0);
-        QPointF endPoint(0,0);//this is the final point that the line is being extended to, we seek it just outside the view port//
-    
+        QLineF snapLine;
+        QRect viewport= gc.viewport();
+        QRect bounds;
+        
         if (canvas){
             //simplest, cheapest way to get the mouse-position//
             mousePos= canvas->canvasWidget()->mapFromGlobal(QCursor::pos());
         }
         else {
             //...of course, you need to have access to a canvas-widget for that.//
             mousePos = QCursor::pos();//this'll give an offset//
             dbgFile<<"canvas does not exist, you may have passed arguments incorrectly:"<<canvas;
         }
         //figure out if point is in the perspective grid//
         if (poly.containsPoint(initialTransform.inverted().map(mousePos), Qt::OddEvenFill)==true){
             if (QLineF(poly[0], poly[1]).intersect(QLineF(poly[2], poly[3]), &intersection) != QLineF::NoIntersection) {
-                path2.moveTo(initialTransform.map(intersection));
-                path2.lineTo(mousePos);
-                delta= mousePos-initialTransform.map(intersection);
-                //qDebug()<<delta;
-                endPoint=mousePos+delta;
-                do {
-                    endPoint=endPoint+delta;
+                snapLine = QLineF(initialTransform.map(intersection), mousePos);
+                KisAlgebra2D::intersectLineRect(snapLine, viewport);
+                bounds= QRect(snapLine.p1().toPoint(), snapLine.p2().toPoint());
+                QPainterPath path;
+                if (bounds.contains(intersection.toPoint())){
+                    path2.moveTo(intersection);
+                    path2.lineTo(snapLine.p1());
+                }
+                else {
+                    path2.moveTo(snapLine.p1());
+                    path2.lineTo(snapLine.p2());
                 }
-                while (gc.viewport().contains(endPoint.toPoint(), false)==true);
-
-                path2.lineTo(endPoint);
             }
             if (QLineF(poly[1], poly[2]).intersect(QLineF(poly[3], poly[0]), &intersection) != QLineF::NoIntersection) {
-                path2.moveTo(initialTransform.map(intersection));
-                path2.lineTo(mousePos);
-                delta= mousePos-initialTransform.map(intersection);
-                endPoint=mousePos+delta;
-                do {
-                    endPoint=endPoint+delta;
+                snapLine = QLineF(initialTransform.map(intersection), mousePos);
+                KisAlgebra2D::intersectLineRect(snapLine, viewport);
+                bounds= QRect(snapLine.p1().toPoint(), snapLine.p2().toPoint());
+                QPainterPath path;
+                if (bounds.contains(intersection.toPoint())){
+                    path2.moveTo(intersection);
+                    path2.lineTo(snapLine.p1());
+                }
+                else {
+                    path2.moveTo(snapLine.p1());
+                    path2.lineTo(snapLine.p2());
                 }
-                while (gc.viewport().contains(endPoint.toPoint(), false)==true);
-                path2.lineTo(endPoint);
             }
             drawPreview(gc, path2);
         }
     }
 
     gc.restore();
 
     KisPaintingAssistant::drawAssistant(gc, updateRect, converter, cached,canvas, assistantVisible, previewVisible);
 }
 
 void PerspectiveAssistant::drawCache(QPainter& gc, const KisCoordinatesConverter *converter, bool assistantVisible)
 {
     if (assistantVisible==false) {
         return;
     }
     gc.setTransform(converter->documentToWidgetTransform());
     QPolygonF poly;
     QTransform transform;
     if (!getTransform(poly, transform)) {
         // color red for an invalid transform, but not for an incomplete one
         if(handles().size() == 4)
         {
             gc.setPen(QColor(255, 0, 0, 125));
             gc.drawPolygon(poly);
         } else {
             QPainterPath path;
             path.addPolygon(poly);
             drawPath(gc, path, snapping());
         }
     } else {


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 * Copyright (c) 2010 Geoffry Song <goffrie@gmail.com>
 *
 *  This program is free software; you can redistribute it and/or modify
 *  it under the terms of the GNU Lesser General Public License as published by
 *  the Free Software Foundation; version 2 of the License.
 *
 *  This program is distributed in the hope that it will be useful,
 *  but WITHOUT ANY WARRANTY; without even the implied warranty of
 *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 *  GNU General Public License for more details.
 *
 *  You should have received a copy of the GNU Lesser General Public License
 *  along with this program; if not, write to the Free Software
 *  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
 */

#include "PerspectiveAssistant.h"

#include "kis_debug.h"
#include <klocale.h>

#include <QPainter>
#include <QLinearGradient>
#include <QTransform>

#include "kis_coordinates_converter.h"
#include "kis_algebra_2d.h"

#include <math.h>
#include <limits>

PerspectiveAssistant::PerspectiveAssistant(QObject *parent)
        : KisAbstractPerspectiveGrid(parent)
        , KisPaintingAssistant("perspective", i18n("Perspective assistant"))
{
}

        QPointF mousePos(0,0);
        QLineF snapLine;
        QRect viewport= gc.viewport();
        QRect bounds;
        
        if (canvas){
            //simplest, cheapest way to get the mouse-position//
            mousePos= canvas->canvasWidget()->mapFromGlobal(QCursor::pos());
        }

```

### The later fix (78dc68da39705e9705f72ed32081eca178ea02d1, 46 days later): Fix misalignment in perspective assistant previews
```
78dc68da39705e9705f72ed32081eca178ea02d1
2015-02-22
Fix misalignment in perspective assistant previews



diff --git a/krita/plugins/assistants/RulerAssistant/PerspectiveAssistant.cc b/krita/plugins/assistants/RulerAssistant/PerspectiveAssistant.cc
index 3efc4e1fec..484fe7d7e5 100644
--- a/krita/plugins/assistants/RulerAssistant/PerspectiveAssistant.cc
+++ b/krita/plugins/assistants/RulerAssistant/PerspectiveAssistant.cc
@@ -210,32 +210,36 @@ void PerspectiveAssistant::drawAssistant(QPainter& gc, const QRectF& updateRect,
             //...of course, you need to have access to a canvas-widget for that.//
             mousePos = QCursor::pos();//this'll give an offset//
             dbgFile<<"canvas does not exist, you may have passed arguments incorrectly:"<<canvas;
         }
         //figure out if point is in the perspective grid//
+        QPointF intersectTransformed(0, 0); //dummy for holding transformed intersection so the code is more readable.
+
         if (poly.containsPoint(initialTransform.inverted().map(mousePos), Qt::OddEvenFill)==true){
             if (QLineF(poly[0], poly[1]).intersect(QLineF(poly[2], poly[3]), &intersection) != QLineF::NoIntersection) {
-                snapLine = QLineF(initialTransform.map(intersection), mousePos);
+                intersectTransformed = initialTransform.map(intersection); 
+                snapLine = QLineF(intersectTransformed, mousePos);
                 KisAlgebra2D::intersectLineRect(snapLine, viewport);
                 bounds= QRect(snapLine.p1().toPoint(), snapLine.p2().toPoint());
                 QPainterPath path;
-                if (bounds.contains(intersection.toPoint())){
-                    path2.moveTo(intersection);
+                if (bounds.contains(intersectTransformed.toPoint())){
+                    path2.moveTo(intersectTransformed);
                     path2.lineTo(snapLine.p1());
                 }
                 else {
                     path2.moveTo(snapLine.p1());
                     path2.lineTo(snapLine.p2());
                 }
             }
             if (QLineF(poly[1], poly[2]).intersect(QLineF(poly[3], poly[0]), &intersection) != QLineF::NoIntersection) {
-                snapLine = QLineF(initialTransform.map(intersection), mousePos);
+                intersectTransformed = initialTransform.map(intersection); 
+                snapLine = QLineF(intersectTransformed, mousePos);
                 KisAlgebra2D::intersectLineRect(snapLine, viewport);
                 bounds= QRect(snapLine.p1().toPoint(), snapLine.p2().toPoint());
                 QPainterPath path;
-                if (bounds.contains(intersection.toPoint())){
-                    path2.moveTo(intersection);
+                if (bounds.contains(intersectTransformed.toPoint())){
+                    path2.moveTo(intersectTransformed);
                     path2.lineTo(snapLine.p1());
                 }
                 else {
                     path2.moveTo(snapLine.p1());
                     path2.lineTo(snapLine.p2());

```


## base: 6144b63:KoSvgTextShape_p.h

commit 6144b634c53641c6df23dab689f39e415764fb82 (2024-02-06): Implement basic range-based rich text editing.
file: libs/flake/text/KoSvgTextShape_p.h

### The change
```
diff --git a/libs/flake/text/KoSvgTextShape_p.h b/libs/flake/text/KoSvgTextShape_p.h
index 608dffd85d..46d5e86208 100644
--- a/libs/flake/text/KoSvgTextShape_p.h
+++ b/libs/flake/text/KoSvgTextShape_p.h
@@ -454,61 +454,63 @@ public:
                                                                                                         bool skipZeroWidth = false)
     {
         auto it = tree.depthFirstTailBegin();
         for (; it != tree.depthFirstTailEnd(); it++) {
             if (childCount(siblingCurrent(it)) > 0) {
                 continue;
             }
             int length = it->numChars(false);
             if (length == 0 && skipZeroWidth) {
                 continue;
             }
 
             if (sought == currentIndex || (sought > currentIndex && sought < currentIndex + length)) {
                 break;
             } else {
                 currentIndex += length;
             }
         }
         return it;
     }
     /**
      * @brief splitContentElement
      * split the contentElement in tree at index into two nodes.
      * @param tree -- tree to work on.
      * @param index -- index
      * @return whether it was successful.
      */
     static bool splitContentElement(KisForest<KoSvgTextContentElement> &tree, int index) {
         int currentIndex = 0;
         auto contentElement = findTextContentElementForIndex(tree, currentIndex, index, true);
-        if (contentElement.node()) {
+        if (contentElement.node()
+                && index > currentIndex
+                && index < currentIndex + contentElement->numChars(false)) {
             KoSvgTextContentElement duplicate = KoSvgTextContentElement();
             duplicate.text = contentElement->text;
             int start = index - currentIndex;
             int length = contentElement->numChars(false) - start;
             int zero = 0;
             duplicate.removeText(start, length);
             // TODO: handle localtransforms better; annoyingly, this requires whitespace handling
 
             if (siblingCurrent(contentElement) != tree.childBegin()
                     && !contentElement->textPath
                     && contentElement->textLength.isAuto
                     && contentElement->localTransformations.isEmpty()) {
                 contentElement->removeText(zero, start);
                 duplicate.properties = contentElement->properties;
                 tree.insert(siblingCurrent(contentElement), duplicate);
             } else {
                 KoSvgTextContentElement duplicate2 = KoSvgTextContentElement();
                 duplicate2.text = contentElement->text;
                 duplicate2.removeText(zero, start);
                 contentElement->text.clear();
                 duplicate.properties.inheritFrom(contentElement->properties);
                 duplicate2.properties.inheritFrom(contentElement->properties);
                 tree.insert(childBegin(contentElement), duplicate);
                 tree.insert(childEnd(contentElement), duplicate2);
             }
             return true;
         }
         return false;
     }
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    void paintDebug(QPainter &painter,
                    const QVector<CharacterResult> &result,
                    int &currentIndex);

    /// Get the number of characters for the whole subtree of this node.
    static int numChars(KisForest<KoSvgTextContentElement>::child_iterator parent, bool withControls = false) {
        int count = parent->numChars(withControls);
        for (auto it = KisForestDetail::childBegin(parent); it != KisForestDetail::childEnd(parent); it++) {
            count += numChars(it, withControls);
        }
        return count;
    }

```

### The later fix (c39e4a1f3527792ab835e3645826ac90a04912b9, 18 days later): Fix crash when inserting rich text at the start of the text root.
```
c39e4a1f3527792ab835e3645826ac90a04912b9
2024-02-24
Fix crash when inserting rich text at the start of the text root.



diff --git a/libs/flake/text/KoSvgTextShape_p.h b/libs/flake/text/KoSvgTextShape_p.h
index 2223106ae2..a9d957fd7b 100644
--- a/libs/flake/text/KoSvgTextShape_p.h
+++ b/libs/flake/text/KoSvgTextShape_p.h
@@ -480,12 +480,13 @@ public:
      * @return whether it was successful.
      */
     static bool splitContentElement(KisForest<KoSvgTextContentElement> &tree, int index) {
         int currentIndex = 0;
         auto contentElement = findTextContentElementForIndex(tree, currentIndex, index, true);
+        bool suitableStartIndex = siblingCurrent(contentElement) == tree.childBegin()? index >= currentIndex: index > currentIndex;
         if (contentElement != tree.depthFirstTailEnd()
-                && index > currentIndex
+                && suitableStartIndex
                 && index < currentIndex + contentElement->numChars(false)) {
             KoSvgTextContentElement duplicate = KoSvgTextContentElement();
             duplicate.text = contentElement->text;
             int start = index - currentIndex;
             int length = contentElement->numChars(false) - start;

```


## base: ca4c371:KoCompositeOpCopy2.h

commit ca4c37134ab6b1f20a5e2b12f65c4bcc93bb777b (2013-12-03): Fix KoCompositeOpCopy2 to handle source alpha channel properly
file: libs/pigment/compositeops/KoCompositeOpCopy2.h

### The change
```
diff --git a/libs/pigment/compositeops/KoCompositeOpCopy2.h b/libs/pigment/compositeops/KoCompositeOpCopy2.h
index 09047956fd..a4bd4787fb 100644
--- a/libs/pigment/compositeops/KoCompositeOpCopy2.h
+++ b/libs/pigment/compositeops/KoCompositeOpCopy2.h
@@ -25,50 +25,56 @@
 
 #include "KoCompositeOpBase.h"
 
 /**
  * Generic implementation of the COPY composite op which respects selection.
  *
  * Note: this composite op is necessary with the deform brush and should not
  * be hidden.
  */
 template<class Traits>
 class KoCompositeOpCopy2: public KoCompositeOpBase< Traits, KoCompositeOpCopy2<Traits> >
 {
     typedef KoCompositeOpBase< Traits, KoCompositeOpCopy2<Traits> > base_class;
     typedef typename Traits::channels_type                          channels_type;
 
     static const qint32 channels_nb = Traits::channels_nb;
     static const qint32 alpha_pos   = Traits::alpha_pos;
 
 public:
     KoCompositeOpCopy2(const KoColorSpace* cs)
         : base_class(cs, COMPOSITE_COPY, i18n("Copy"), KoCompositeOp::categoryMisc()) { }
 
 public:
     template<bool alphaLocked, bool allChannelFlags>
     inline static channels_type composeColorChannels(const channels_type* src, channels_type srcAlpha,
                                                      channels_type*       dst, channels_type dstAlpha, channels_type maskAlpha,
                                                      channels_type opacity, const QBitArray& channelFlags) {
         using namespace Arithmetic;
         opacity = mul(maskAlpha, opacity);
 
-        if(dstAlpha != zeroValue<channels_type>()) {
-            // blend the color channels
+        if(dstAlpha == zeroValue<channels_type>() ||
+           (srcAlpha == unitValue<channels_type>() &&
+            opacity == unitValue<channels_type>())) {
+
+
+            // don't blend if the color of the destination is undefined (has zero opacity)
+            // copy the source channel instead
             for(qint32 i=0; i<channels_nb; ++i)
                 if(i != alpha_pos && (allChannelFlags || channelFlags.testBit(i)))
-                    dst[i] = lerp(dst[i], src[i], opacity);
+                    dst[i] = src[i];
         }
         else {
-            // don't blend if the color of the destination is undefined (has zero opacity)
-            // copy the source channel instead
+            channels_type srcBlend = mul(opacity, srcAlpha);
+
+            // blend the color channels
             for(qint32 i=0; i<channels_nb; ++i)
                 if(i != alpha_pos && (allChannelFlags || channelFlags.testBit(i)))
-                    dst[i] = src[i];
+                    dst[i] = lerp(dst[i], src[i], srcBlend);
         }
 
         // blend the alpha channel
         return lerp(dstAlpha, srcAlpha, opacity);
     }
 };
 
 #endif // KO_COMPOSITEOP_COPY2_H


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        : base_class(cs, COMPOSITE_COPY, i18n("Copy"), KoCompositeOp::categoryMisc()) { }

public:
    template<bool alphaLocked, bool allChannelFlags>
    inline static channels_type composeColorChannels(const channels_type* src, channels_type srcAlpha,
                                                     channels_type*       dst, channels_type dstAlpha, channels_type maskAlpha,
                                                     channels_type opacity, const QBitArray& channelFlags) {
        using namespace Arithmetic;
        opacity = mul(maskAlpha, opacity);

        if(dstAlpha == zeroValue<channels_type>() ||
           (srcAlpha == unitValue<channels_type>() &&
            opacity == unitValue<channels_type>())) {


            // don't blend if the color of the destination is undefined (has zero opacity)
            // copy the source channel instead
            for(qint32 i=0; i<channels_nb; ++i)
                if(i != alpha_pos && (allChannelFlags || channelFlags.testBit(i)))
                    dst[i] = src[i];
        }
        else {
            channels_type srcBlend = mul(opacity, srcAlpha);

            // blend the color channels
            for(qint32 i=0; i<channels_nb; ++i)
                if(i != alpha_pos && (allChannelFlags || channelFlags.testBit(i)))
                    dst[i] = lerp(dst[i], src[i], srcBlend);
        }

        // blend the alpha channel
        return lerp(dstAlpha, srcAlpha, opacity);
    }

```

### The later fix (8500b058ffd2d9b05f6bd3f495773ab5ce8485f3, 2 days later): Fix the mixing problem of COMPOSITE_COPY
```
8500b058ffd2d9b05f6bd3f495773ab5ce8485f3
2013-12-05
Fix the mixing problem of COMPOSITE_COPY

The mixing must happen *only* when the mask is present. The non-unit
source alpha channel is not enough reason for mixing, just copy it.


diff --git a/libs/pigment/compositeops/KoCompositeOpCopy2.h b/libs/pigment/compositeops/KoCompositeOpCopy2.h
index a4bd4787fb..3baec4b400 100644
--- a/libs/pigment/compositeops/KoCompositeOpCopy2.h
+++ b/libs/pigment/compositeops/KoCompositeOpCopy2.h
@@ -51,21 +51,27 @@ public:
                                                      channels_type opacity, const QBitArray& channelFlags) {
         using namespace Arithmetic;
         opacity = mul(maskAlpha, opacity);
 
         if(dstAlpha == zeroValue<channels_type>() ||
-           (srcAlpha == unitValue<channels_type>() &&
-            opacity == unitValue<channels_type>())) {
+           opacity == unitValue<channels_type>()) {
 
 
             // don't blend if the color of the destination is undefined (has zero opacity)
             // copy the source channel instead
             for(qint32 i=0; i<channels_nb; ++i)
                 if(i != alpha_pos && (allChannelFlags || channelFlags.testBit(i)))
                     dst[i] = src[i];
         }
         else {
+            /**
+             * In case the mask is not opaque, we should also pre-blend
+             * the source pixel alpha channel to the mask. Otherwise
+             * the blacks of the fully transparent source pixel will
+             * be mixed into destination event when the source alpha
+             * is negligible.
+             */
             channels_type srcBlend = mul(opacity, srcAlpha);
 
             // blend the color channels
             for(qint32 i=0; i<channels_nb; ++i)
                 if(i != alpha_pos && (allChannelFlags || channelFlags.testBit(i)))

```


## base: 9ae336e:KoColorSpace.cpp

commit 9ae336ed94207bab7885010720647814c9648e9d (2016-06-14): Cache the color space engine to make it faster
file: libs/pigment/KoColorSpace.cpp

### The change
```
diff --git a/libs/pigment/KoColorSpace.cpp b/libs/pigment/KoColorSpace.cpp
index df441e0248..a0bea21fe6 100644
--- a/libs/pigment/KoColorSpace.cpp
+++ b/libs/pigment/KoColorSpace.cpp
@@ -40,60 +40,61 @@
 
 #include <QThreadStorage>
 #include <QByteArray>
 #include <QBitArray>
 #include <QPolygonF>
 #include <QPointF>
 
 #include <math.h>
 
 KoColorSpace::KoColorSpace()
         : d(new Private())
 {
 }
 
 KoColorSpace::KoColorSpace(const QString &id, const QString &name, KoMixColorsOp* mixColorsOp, KoConvolutionOp* convolutionOp)
         : d(new Private())
 {
     d->id = id;
     d->idNumber = KoUniqueNumberForIdServer::instance()->numberForId(d->id);
     d->name = name;
     d->mixColorsOp = mixColorsOp;
     d->convolutionOp = convolutionOp;
     d->transfoToRGBA16 = 0;
     d->transfoFromRGBA16 = 0;
     d->transfoToLABA16 = 0;
     d->transfoFromLABA16 = 0;
     d->gamutXYY = QPolygonF();
     d->TRCXYY = QPolygonF();
     d->colorants = QVector <qreal> (0);
     d->lumaCoefficients = QVector <qreal> (0);
+    d->iccEngine = 0;
     d->deletability = NotOwnedByRegistry;
 }
 
 KoColorSpace::~KoColorSpace()
 {
     Q_ASSERT(d->deletability != OwnedByRegistryDoNotDelete);
 
     qDeleteAll(d->compositeOps);
     Q_FOREACH (KoChannelInfo * channel, d->channels) {
         delete channel;
     }
     if (d->deletability == NotOwnedByRegistry) {
         KoColorConversionCache* cache = KoColorSpaceRegistry::instance()->colorConversionCache();
         if (cache) {
             cache->colorSpaceIsDestroyed(this);
         }
     }
     delete d->mixColorsOp;
     delete d->convolutionOp;
     delete d->transfoToRGBA16;
     delete d->transfoFromRGBA16;
     delete d->transfoToLABA16;
     delete d->transfoFromLABA16;
     delete d;
 }
 
 bool KoColorSpace::operator==(const KoColorSpace& rhs) const
 {
     const KoColorProfile* p1 = rhs.profile();
     const KoColorProfile* p2 = profile();
@@ -424,64 +425,66 @@ bool KoColorSpace::convertPixelsTo(const quint8 * src,
                                    quint32 numPixels,
                                    KoColorConversionTransformation::Intent renderingIntent,
                                    KoColorConversionTransformation::ConversionFlags conversionFlags) const
 {
     if (*this == *dstColorSpace) {
         if (src != dst) {
             memcpy(dst, src, numPixels * sizeof(quint8) * pixelSize());
         }
     } else {
         KoCachedColorConversionTransformation cct = KoColorSpaceRegistry::instance()->colorConversionCache()->cachedConverter(this, dstColorSpace, renderingIntent, conversionFlags);
         cct.transformation()->transform(src, dst, numPixels);
     }
     return true;
 }
 bool KoColorSpace::proofPixelsTo(const quint8 * src,
                                    quint8 * dst,
                                    const KoColorSpace * dstColorSpace,
                                    const KoColorSpace * proofingSpace,
                                    quint32 numPixels,
                                    KoColorConversionTransformation::Intent renderingIntent,
                                    KoColorConversionTransformation::ConversionFlags conversionFlags) const
 {
     /*if (*this == *dstColorSpace) {
         if (src != dst) {
             memcpy(dst, src, numPixels * sizeof(quint8) * pixelSize());
         }
         return true;
     }*/
     // Only the icc engine can do this kind of stuff
     //Can we cache this, maybe???
-    KoColorSpaceEngine *engine = KoColorSpaceEngineRegistry::instance()->get("icc");
-    //qDebug() << ">>>>>>>>>>>>>>>>>>>> we got a proofing engine";
-    if (!engine) return false;
-    KoColorConversionTransformation *transform = engine->createColorProofingTransformation(this, dstColorSpace, proofingSpace, renderingIntent, conversionFlags);
+    if (d->iccEngine) {
+        d->iccEngine = KoColorSpaceEngineRegistry::instance()->get("icc");
+        //qDebug() << ">>>>>>>>>>>>>>>>>>>> we got a proofing engine";
+    }
+    if (!d->iccEngine) return false;
+    KoColorConversionTransformation *transform = d->iccEngine->createColorProofingTransformation(this, dstColorSpace, proofingSpace, renderingIntent, conversionFlags);
 
     Q_UNUSED(transform);
 
     delete transform;
     return true;
 }
 
 void KoColorSpace::bitBlt(const KoColorSpace* srcSpace, const KoCompositeOp::ParameterInfo& params, const KoCompositeOp* op,
                           KoColorConversionTransformation::Intent renderingIntent,
                           KoColorConversionTransformation::ConversionFlags conversionFlags) const
 {
     Q_ASSERT_X(*op->colorSpace() == *this, "KoColorSpace::bitBlt", QString("Composite op is for color space %1 (%2) while this is %3 (%4)").arg(op->colorSpace()->id()).arg(op->colorSpace()->profile()->name()).arg(id()).arg(profile()->name()).toLatin1());
 
     if(params.rows <= 0 || params.cols <= 0)
         return;
 
     if(!(*this == *srcSpace)) {
          if (preferCompositionInSourceColorSpace() &&
              srcSpace->hasCompositeOp(op->id())) {
 
              quint32           conversionDstBufferStride = params.cols * srcSpace->pixelSize();
              QVector<quint8> * conversionDstCache        = threadLocalConversionCache(params.rows * conversionDstBufferStride);
              quint8*           conversionDstData         = conversionDstCache->data();
 
              for(qint32 row=0; row<params.rows; row++) {
                  convertPixelsTo(params.dstRowStart + row * params.dstRowStride,
                                  conversionDstData  + row * conversionDstBufferStride, srcSpace, params.cols,
                                  renderingIntent, conversionFlags);
              }
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        : d(new Private())
{
    d->id = id;
    d->idNumber = KoUniqueNumberForIdServer::instance()->numberForId(d->id);
    d->name = name;
    d->mixColorsOp = mixColorsOp;
    d->convolutionOp = convolutionOp;
    d->transfoToRGBA16 = 0;
    d->transfoFromRGBA16 = 0;
    d->transfoToLABA16 = 0;
    d->transfoFromLABA16 = 0;
    d->gamutXYY = QPolygonF();
    d->TRCXYY = QPolygonF();
    d->colorants = QVector <qreal> (0);
    d->lumaCoefficients = QVector <qreal> (0);
    d->iccEngine = 0;
    d->deletability = NotOwnedByRegistry;
}

```

### The later fix (f643fc7bc2deb9317b6b7ef299f9d76a0c4e2160, 0 days later): Fix softproofing
```
f643fc7bc2deb9317b6b7ef299f9d76a0c4e2160
2016-06-14
Fix softproofing

It's slow again :/


diff --git a/libs/pigment/KoColorSpace.cpp b/libs/pigment/KoColorSpace.cpp
index a0bea21fe6..d328511ad3 100644
--- a/libs/pigment/KoColorSpace.cpp
+++ b/libs/pigment/KoColorSpace.cpp
@@ -450,18 +450,19 @@ bool KoColorSpace::proofPixelsTo(const quint8 * src,
         }
         return true;
     }*/
     // Only the icc engine can do this kind of stuff
     //Can we cache this, maybe???
-    if (d->iccEngine) {
+    if (!d->iccEngine) {
         d->iccEngine = KoColorSpaceEngineRegistry::instance()->get("icc");
-        //qDebug() << ">>>>>>>>>>>>>>>>>>>> we got a proofing engine";
+        qDebug() << ">>>>>>>>>>>>>>>>>>>> we got a proofing engine";
     }
     if (!d->iccEngine) return false;
     KoColorConversionTransformation *transform = d->iccEngine->createColorProofingTransformation(this, dstColorSpace, proofingSpace, renderingIntent, conversionFlags);
 
-    Q_UNUSED(transform);
+    //Q_UNUSED(transform);
+    transform->transform(src, dst, numPixels);
 
     delete transform;
     return true;
 }
 

```


## base: efd237f:kis_paintop_preset.cpp

commit efd237f261a5f25249d9b5fb0e93216f1aa5fa18 (2021-07-06): Implement loading and saving of embedded resources in a  preset
file: libs/image/brushengine/kis_paintop_preset.cpp

### The change
```
diff --git a/libs/image/brushengine/kis_paintop_preset.cpp b/libs/image/brushengine/kis_paintop_preset.cpp
index d95010478e..be98055a45 100644
--- a/libs/image/brushengine/kis_paintop_preset.cpp
+++ b/libs/image/brushengine/kis_paintop_preset.cpp
@@ -1,58 +1,60 @@
 /* This file is part of the KDE project
  * SPDX-FileCopyrightText: 2008 Boudewijn Rempt <boud@valdyas.org>
  * SPDX-FileCopyrightText: 2009 Sven Langkamp <sven.langkamp@gmail.com>
  *
  * SPDX-License-Identifier: LGPL-2.0-or-later
  */
 #include <brushengine/kis_paintop_preset.h>
 
 #include <QFile>
 #include <QSize>
 #include <QImage>
 #include <QImageWriter>
 #include <QImageReader>
 #include <QDomDocument>
 #include <QBuffer>
 
 #include <KisResourceDirtyStateSaver.h>
 
 #include <brushengine/kis_paintop_settings.h>
 #include "kis_paintop_registry.h"
 #include "kis_painter.h"
 #include <brushengine/kis_paint_information.h>
 #include "kis_paint_device.h"
 #include "kis_image.h"
 #include "kis_paintop_settings_update_proxy.h"
 #include <brushengine/kis_paintop_config_widget.h>
 #include <KisRequiredResourcesOperators.h>
 #include <KoLocalStrokeCanvasResources.h>
+#include <KisResourceLoaderRegistry.h>
+#include <KisResourceModel.h>
 
 #include <KoStore.h>
 
 struct Q_DECL_HIDDEN KisPaintOpPreset::Private {
     Private(KisPaintOpPreset *q)
     {
         proxyParent = new ProxyParent(q);
     }
 
     QPointer<ProxyParent> proxyParent{0};
     KisPaintOpSettingsSP settings {0};
     QPointer<KisPaintopSettingsUpdateProxy> updateProxy {0};
 };
 
 
 KisPaintOpPreset::KisPaintOpPreset()
     : KoResource(QString())
     , d(new Private(this))
 {
 }
 
 KisPaintOpPreset::KisPaintOpPreset(const QString & fileName)
     : KoResource(fileName)
     , d(new Private(this))
 {
 }
 
 KisPaintOpPreset::~KisPaintOpPreset()
 {
     delete d;
@@ -124,101 +126,168 @@ void KisPaintOpPreset::setSettings(KisPaintOpSettingsSP settings)
         d->settings->setUpdateProxy(updateProxy());
 
         if (oldOptionsWidget) {
             oldOptionsWidget->setConfigurationSafe(d->settings);
             d->settings->setOptionsWidget(oldOptionsWidget);
         }
     }
 
     setValid(d->settings);
 
     if (d->updateProxy) {
         d->updateProxy->notifyUniformPropertiesChanged();
         d->updateProxy->notifySettingsChanged();
     }
 }
 
 KisPaintOpSettingsSP KisPaintOpPreset::settings() const
 {
     Q_ASSERT(d->settings);
     Q_ASSERT(!d->settings->getString("paintop", QString()).isEmpty());
 
     return d->settings;
 }
 
 bool KisPaintOpPreset::loadFromDevice(QIODevice *dev, KisResourcesInterfaceSP resourcesInterface)
 {
     QImageReader reader(dev, "PNG");
 
     QString version = reader.text("version");
     QString preset = reader.text("preset");
-
+    int resourceCount = reader.text("embbeded_resources").toInt();
     dbgImage << version;
 
-    if (version != "2.2") {
+    if (!(version == "2.2" || "5.0")) {
         return false;
     }
 
     QImage img;
     if (!reader.read(&img)) {
         dbgImage << "Fail to decode PNG";
         return false;
     }
 
     //Workaround for broken presets
     //Presets was saved with nested cdata section
     preset.replace("<curve><![CDATA[", "<curve>");
     preset.replace("]]></curve>", "</curve>");
 
     QDomDocument doc;
     if (!doc.setContent(preset)) {
         return false;
     }
 
+    if (version == "5.0" && resourceCount > 0) {
+        // Load the embedded resources
+        QDomNode n = doc.firstChild();
+        while (!n.isNull()) {
+            QDomElement e = n.toElement();
+            if (!e.isNull()) {
+                if (e.tagName() == "resources") {
+                    QDomNode n2 = n.firstChild();
+                    while (!n2.isNull()) {
+                        n2 = n2.nextSibling();
+                        QDomElement e2 = n2.toElement();
+                        QString resourceType = e2.attribute("type");
+                        QString md5sum = e2.attribute("md5sum");
+                        QString name = e2.attribute("name");
+
+                        KisResourceModel model(resourceType);
+
+                        QVector<KoResourceSP> existingResources = model.resourcesForMD5(QByteArray::fromHex(md5sum.toLatin1()));
+
+                        if (existingResources.size() == 0) {
+                             QByteArray ba = QByteArray::fromBase64(e2.text().toLatin1());
+                             QVector<KisResourceLoaderBase*> resourceLoaders = KisResourceLoaderRegistry::instance()->resourceTypeLoaders(resourceType);
+                             Q_FOREACH(KisResourceLoaderBase *loader, resourceLoaders) {
+                                 QBuffer buf(&ba);
+                                 buf.open(QBuffer::ReadOnly);
+                                 KoResourceSP res = loader->load(name, buf, resourcesInterface);
+                                 if (res) {
+                                     model.addResource(res, "memory");
+                                 }
+                             }
+                        }
+                    }
+                    break;
+                }
+            }
+            n = n.nextSibling();
+        }
+    }
+
     fromXML(doc.documentElement(), resourcesInterface);
 
     if (!d->settings) {
         return false;
     }
     setValid(true);
     setImage(img);
 
     return true;
 }
 
 void KisPaintOpPreset::toXML(QDomDocument& doc, QDomElement& elt) const
 {
     QString paintopid = d->settings->getString("paintop", QString());
 
     elt.setAttribute("paintopid", paintopid);
     elt.setAttribute("name", name());
 
+    QList<KoResourceSP> resources = linkedResources(resourcesInterface());
+    resources += embeddedResources(resourcesInterface());
+
+    elt.setAttribute("embedded_resources", resources.count());
+
+    if (!resources.isEmpty()) {
+        QDomElement resourcesElement = doc.createElement("resources");
+        elt.appendChild(resourcesElement);
+        Q_FOREACH(KoResourceSP resource, resources) {
+
+            QByteArray ba;
+            QBuffer buf(&ba);
+            buf.open(QBuffer::WriteOnly);
+            bool r = resource->saveToDevice(&buf);
+            buf.close();
+            if (r) {
+                QDomText text = doc.createCDATASection(QString::fromLatin1(ba.toBase64()));
+                QDomElement e = doc.createElement("resource");
+                e.setAttribute("type", resource->resourceType().first);
+                e.setAttribute("md5sum", QString::fromLatin1(resource->md5().toHex()));
+                e.setAttribute("name", resource->name());
+                e.appendChild(text);
+                resourcesElement.appendChild(e);
+
+            }
+        }
+    }
+
     // sanitize the settings
     bool hasTexture = d->settings->getBool("Texture/Pattern/Enabled");
     if (!hasTexture) {
         Q_FOREACH (const QString & key, d->settings->getProperties().keys()) {
             if (key.startsWith("Texture") && key != "Texture/Pattern/Enabled") {
                 d->settings->removeProperty(key);
             }
         }
     }
 
     d->settings->toXML(doc, elt);
 }
 
 void KisPaintOpPreset::fromXML(const QDomElement& presetElt, KisResourcesInterfaceSP resourcesInterface)
 {
     setName(presetElt.attribute("name"));
     QString paintopid = presetElt.attribute("paintopid");
 
     if (!metadata().contains("paintopid")) {
         addMetaData("paintopid", paintopid);
     }
 
     if (paintopid.isEmpty()) {
         dbgImage << "No paintopid attribute";
         setValid(false);
         return;
     }
 
     if (KisPaintOpRegistry::instance()->get(paintopid) == 0) {
         dbgImage << "No paintop " << paintopid;
@@ -228,64 +297,66 @@ void KisPaintOpPreset::fromXML(const QDomElement& presetElt, KisResourcesInterfa
 
     KoID id(paintopid, QString());
 
     KisPaintOpSettingsSP settings = KisPaintOpRegistry::instance()->createSettings(id, resourcesInterface);
     if (!settings) {
         setValid(false);
         warnKrita << "Could not load settings for preset" << paintopid;
         return;
     }
 
     settings->fromXML(presetElt);
     // sanitize the settings
     bool hasTexture = settings->getBool("Texture/Pattern/Enabled");
     if (!hasTexture) {
         Q_FOREACH (const QString & key, settings->getProperties().keys()) {
             if (key.startsWith("Texture") && key != "Texture/Pattern/Enabled") {
                 settings->removeProperty(key);
             }
         }
     }
     setSettings(settings);
 
 }
 
 bool KisPaintOpPreset::saveToDevice(QIODevice *dev) const
 {
     QImageWriter writer(dev, "PNG");
 
     QDomDocument doc;
     QDomElement root = doc.createElement("Preset");
+
     toXML(doc, root);
+
     doc.appendChild(root);
 
-    writer.setText("version", "2.2");
+    writer.setText("version", "5.0");
     writer.setText("preset", doc.toString());
 
     QImage img;
 
     if (image().isNull()) {
         img = QImage(1, 1, QImage::Format_RGB32);
     } else {
         img = image();
     }
 
     return writer.write(img);
 
 }
 
 QPointer<KisPaintopSettingsUpdateProxy> KisPaintOpPreset::updateProxy() const
 {
     if (!d->updateProxy) {
         d->updateProxy = new KisPaintopSettingsUpdateProxy(d->proxyParent);
     }
     return d->updateProxy;
 }
 
 QPointer<KisPaintopSettingsUpdateProxy> KisPaintOpPreset::updateProxyNoCreate() const
 {
     return d->updateProxy;
 }
 
 QList<KisUniformPaintOpPropertySP> KisPaintOpPreset::uniformProperties()
 {
     return d->settings->uniformProperties(d->settings);


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    QImageReader reader(dev, "PNG");

    QString version = reader.text("version");
    QString preset = reader.text("preset");
    int resourceCount = reader.text("embbeded_resources").toInt();
    dbgImage << version;

    if (!(version == "2.2" || "5.0")) {
        return false;
    }

                        KisResourceModel model(resourceType);

                        QVector<KoResourceSP> existingResources = model.resourcesForMD5(QByteArray::fromHex(md5sum.toLatin1()));

                        if (existingResources.size() == 0) {
                             QByteArray ba = QByteArray::fromBase64(e2.text().toLatin1());
                             QVector<KisResourceLoaderBase*> resourceLoaders = KisResourceLoaderRegistry::instance()->resourceTypeLoaders(resourceType);
                             Q_FOREACH(KisResourceLoaderBase *loader, resourceLoaders) {
                                 QBuffer buf(&ba);
                                 buf.open(QBuffer::ReadOnly);
                                 KoResourceSP res = loader->load(name, buf, resourcesInterface);
                                 if (res) {
                                     model.addResource(res, "memory");
                                 }
                             }
                        }

                                 QBuffer buf(&ba);
                                 buf.open(QBuffer::ReadOnly);
                                 KoResourceSP res = loader->load(name, buf, resourcesInterface);
                                 if (res) {
                                     model.addResource(res, "memory");
                                 }

            QBuffer buf(&ba);
            buf.open(QBuffer::WriteOnly);
            bool r = resource->saveToDevice(&buf);
            buf.close();
            if (r) {
                QDomText text = doc.createCDATASection(QString::fromLatin1(ba.toBase64()));
                QDomElement e = doc.createElement("resource");
                e.setAttribute("type", resource->resourceType().first);
                e.setAttribute("md5sum", QString::fromLatin1(resource->md5().toHex()));
                e.setAttribute("name", resource->name());
                e.appendChild(text);
                resourcesElement.appendChild(e);

            }

    QImageWriter writer(dev, "PNG");

    QDomDocument doc;
    QDomElement root = doc.createElement("Preset");

    toXML(doc, root);

    doc.appendChild(root);

    writer.setText("version", "5.0");
    writer.setText("preset", doc.toString());

    QImage img;

    if (image().isNull()) {
        img = QImage(1, 1, QImage::Format_RGB32);
    } else {
        img = image();
    }

```

### The later fix (66990410e8c13552e5fa599c204b228f8d1b8e2d, 38 days later): Fix typo
```
66990410e8c13552e5fa599c204b228f8d1b8e2d
2021-08-13
Fix typo



diff --git a/libs/image/brushengine/kis_paintop_preset.cpp b/libs/image/brushengine/kis_paintop_preset.cpp
index 70335ea993..1fccca69b5 100644
--- a/libs/image/brushengine/kis_paintop_preset.cpp
+++ b/libs/image/brushengine/kis_paintop_preset.cpp
@@ -152,11 +152,11 @@ bool KisPaintOpPreset::loadFromDevice(QIODevice *dev, KisResourcesInterfaceSP re
 {
     QImageReader reader(dev, "PNG");
 
     QString version = reader.text("version");
     QString preset = reader.text("preset");
-    int resourceCount = reader.text("embbeded_resources").toInt();
+    int resourceCount = reader.text("embedded_resources").toInt();
     dbgImage << version;
 
     if (!(version == "2.2" || "5.0")) {
         return false;
     }

```


## base: 60d29cb:KoToolManager.cpp

commit 60d29cbab65ff53586a123ac3a98843d254fcb15 (2009-01-01): Fixes: Weird behavior with columns: it's possible to click and         show the cursor in a column where the flow of text hasn't arrived at all yet. Details: Add a check in the text tool that we should not try to make a shape the     active shape if that shape doesn't contain text.     Add a check that we don't active an already active tool.
file: libs/flake/KoToolManager.cpp

### The change
```
diff --git a/libs/flake/KoToolManager.cpp b/libs/flake/KoToolManager.cpp
index 0eb377fed2..421e2fecbe 100644
--- a/libs/flake/KoToolManager.cpp
+++ b/libs/flake/KoToolManager.cpp
@@ -274,60 +274,62 @@ void KoToolManager::toolActivated(ToolHelper *tool)
 
     d->canvasData->activeToolId = tool->id();
     d->canvasData->activationShapeId = tool->activationShapeId();
 
     switchTool(t, false);
 }
 
 void KoToolManager::switchTool(const QString &id, bool temporary)
 {
     if (d->canvasData->activeTool && temporary)
         d->canvasData->stack.push(d->canvasData->activeToolId);
     d->canvasData->activeToolId = id;
     KoTool *tool = d->canvasData->allTools.value(id);
     if (! tool) {
         kWarning(30006) << "KoToolManager::switchTool() " << (temporary ? "temporary" : "") << " got request to unknown tool: '" << id << "'\n";
         return;
     }
 
     foreach(ToolHelper *th, d->tools) {
         if (th->id() == id) {
             d->canvasData->activationShapeId = th->activationShapeId();
             break;
         }
     }
 
     switchTool(tool, temporary);
 }
 
 void KoToolManager::switchTool(KoTool *tool, bool temporary)
 {
+    if (d->canvasData->activeTool == tool)
+        return;
     Q_ASSERT(tool);
     if (d->canvasData == 0)
         return;
 
     bool newActiveTool = d->canvasData->activeTool != 0;
 
     if (newActiveTool) {
         d->canvasData->activeTool->repaintDecorations();
         // check if this tool is inputDeviceAgnostic and used by other devices, in which case we should not deactivate.
         QList<CanvasData*> items = d->canvasses[d->canvasData->canvas];
         foreach(CanvasData *cd, items) {
             if (cd == d->canvasData) continue;
             if (cd->activeTool == d->canvasData->activeTool) {
                 newActiveTool = false;
                 break;
             }
         }
     }
 
     if (newActiveTool) {
         foreach(KAction *action, d->canvasData->activeTool->actions())
             action->setEnabled(false);
         // repaint the decorations before we deactivate the tool as it might deleted
         // data needed for the repaint
         d->canvasData->activeTool->deactivate();
         disconnect(d->canvasData->activeTool, SIGNAL(cursorChanged(QCursor)),
                    this, SLOT(updateCursor(QCursor)));
         disconnect(d->canvasData->activeTool, SIGNAL(activateTool(const QString &)),
                    this, SLOT(switchToolRequested(const QString &)));
         disconnect(d->canvasData->activeTool, SIGNAL(activateTemporary(const QString &)),

```

### The later fix (47c47a26c81c1d9fef4378c40af63c4bed281bd9, 2 days later): Fixes: dockers of default tool not showing up in kpresenter. Details: Switching to the default tool when its already the default tool     is ok since we still need to create the dockers after the initial     construction.     This still avoids switching to the text tool while we are already on     the text tool (for example) and bugs that follow with that.
```
47c47a26c81c1d9fef4378c40af63c4bed281bd9
2009-01-03
Fixes: dockers of default tool not showing up in kpresenter. Details: Switching to the default tool when its already the default tool     is ok since we still need to create the dockers after the initial     construction.     This still avoids switching to the text tool while we are already on     the text tool (for example) and bugs that follow with that.

svn path=/trunk/koffice/; revision=904822


diff --git a/libs/flake/KoToolManager.cpp b/libs/flake/KoToolManager.cpp
index 421e2fecbe..9c9dabbc58 100644
--- a/libs/flake/KoToolManager.cpp
+++ b/libs/flake/KoToolManager.cpp
@@ -299,15 +299,15 @@ void KoToolManager::switchTool(const QString &id, bool temporary)
     switchTool(tool, temporary);
 }
 
 void KoToolManager::switchTool(KoTool *tool, bool temporary)
 {
-    if (d->canvasData->activeTool == tool)
-        return;
     Q_ASSERT(tool);
     if (d->canvasData == 0)
         return;
+    if (d->canvasData->activeTool == tool && tool->toolId() != KoInteractionTool_ID)
+        return;
 
     bool newActiveTool = d->canvasData->activeTool != 0;
 
     if (newActiveTool) {
         d->canvasData->activeTool->repaintDecorations();

```


## base: 02cbd21:kis_doc.cc

commit 02cbd214d95789b8b4984eb859194ffe933c2466 (2006-09-29): associate krita to the OpenRaster mimetype save the layer stack structure, the name and position of layers
file: krita/ui/kis_doc.cc

### The change
```
diff --git a/krita/ui/kis_doc.cc b/krita/ui/kis_doc.cc
index 56b534c1c7..c499bfb8f3 100644
--- a/krita/ui/kis_doc.cc
+++ b/krita/ui/kis_doc.cc
@@ -1,109 +1,113 @@
 /*
  *  Copyright (c) 1999 Matthias Elter  <me@kde.org>
  *  Copyright (c) 2000 John Califf  <jcaliff@compuzone.net>
  *  Copyright (c) 2001 Toshitaka Fujioka  <fujioka@kde.org>
  *  Copyright (c) 2002, 2003 Patrick Julien <freak@codepimps.org>
  *
  *  This program is free software; you can redistribute it and/or modify
  *  it under the terms of the GNU General Public License as published by
  *  the Free Software Foundation; either version 2 of the License, or
  *  (at your option) any later version.
  *
  *  This program is distributed in the hope that it will be useful,
  *  but WITHOUT ANY WARRANTY; without even the implied warranty of
  *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
  *  GNU General Public License for more details.
  *
  *  You should have received a copy of the GNU General Public License
  *  along with this program; if not, write to the Free Software
  *  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
  */
 
+#include "kis_doc.h"
+
 // Qt
 #include <QApplication>
 #include <qdom.h>
 #include <QImage>
 #include <QPainter>
 #include <q3tl.h>
 #include <QStringList>
 #include <QWidget>
 #include <q3paintdevicemetrics.h>
 
 // KDE
 #include <kapplication.h>
 #include <kcommand.h>
 #include <kdebug.h>
 #include <kimageio.h>
 #include <kfiledialog.h>
 #include <kglobal.h>
 #include <kmimetype.h>
 #include <knotifyclient.h>
 #include <klocale.h>
 #include <kmessagebox.h>
 
 // KOffice
+#include <KoApplication.h>
+#include <KoColorSpace.h>
+#include <KoColorSpaceRegistry.h>
+#include <KoColorProfile.h>
 #include <KoFilterManager.h>
+#include <KoID.h>
 #include <KoMainWindow.h>
+#include <KoOasisStore.h>
 #include <KoQueryTrader.h>
 #include <KoStore.h>
 #include <KoStoreDevice.h>
-#include <KoApplication.h>
+#include <KoXmlWriter.h>
 
 // Local
-#include <kis_clipboard.h>
-#include <kis_meta_registry.h>
 #include "kis_annotation.h"
-#include "kis_types.h"
+#include "kis_clipboard.h"
 #include "kis_config.h"
+#include "kis_custom_image_widget.h"
 #include "kis_debug_areas.h"
-#include "kis_doc.h"
 #include "kis_factory.h"
+#include "kis_fill_painter.h"
 #include "kis_image.h"
 #include "kis_layer.h"
-#include "kis_paint_layer.h"
+#include "kis_load_visitor.h"
+#include "kis_meta_registry.h"
 #include "kis_nameserver.h"
+#include "kis_oasis_save_visitor.h"
+#include "kis_paint_device_action.h"
+#include "kis_paint_layer.h"
 #include "kis_painter.h"
-#include "kis_selection.h"
-#include "kis_fill_painter.h"
-#include "kis_command.h"
-#include "kis_view.h"
-#include "KoColorSpace.h"
-#include "KoColorSpaceRegistry.h"
-#include "KoColorProfile.h"
-#include "KoID.h"
 #include "kis_part_layer.h"
-#include "kis_paint_device_action.h"
-#include "kis_custom_image_widget.h"
-#include "kis_load_visitor.h"
 #include "kis_save_visitor.h"
 #include "kis_savexml_visitor.h"
+#include "kis_selection.h"
+#include "kis_types.h"
+#include "kis_command.h"
+#include "kis_view.h"
 
 static const char *CURRENT_DTD_VERSION = "1.3";
 
 /**
  * Mime type for this app - not same as file type, but file types
  * can be associated with a mime type and are opened with applications
  * associated with the same mime type
  */
 #define APP_MIMETYPE "application/x-krita"
 
 /**
  * Mime type for native file format
  */
 #define NATIVE_MIMETYPE "application/x-kra"
 
 namespace {
     class KisCommandImageMv : public KisCommand {
         typedef KisCommand super;
 
     public:
         KisCommandImageMv(KisDoc *doc,
                   KisUndoAdapter *adapter,
                   const QString& name,
                   const QString& oldName) : super(i18n("Rename Image"), adapter)
             {
                 m_doc = doc;
                 m_name = name;
                 m_oldName = oldName;
             }
 
@@ -205,68 +209,81 @@ bool KisDoc::init()
     m_nserver = new KisNameServer(i18n("Image %1"), 1);
     Q_CHECK_PTR(m_nserver);
 
     if (!KisMetaRegistry::instance()->csRegistry()->exists(KoID("RGBA",""))) {
         KMessageBox::sorry(0, i18n("No colorspace modules loaded: cannot run Krita"));
         return false;
     }
 
     m_undoListeners.setAutoDelete(false);
 
     return true;
 }
 
 QDomDocument KisDoc::saveXML()
 {
     QDomDocument doc = createDomDocument("DOC", CURRENT_DTD_VERSION);
     QDomElement root = doc.documentElement();
 
     root.setAttribute("editor", "Krita");
     root.setAttribute("depth", (uint)sizeof(quint8));
     root.setAttribute("syntaxVersion", "1");
 
     root.appendChild(saveImage(doc, m_currentImage));
 
     return doc;
 }
 
 bool KisDoc::loadOasis( const QDomDocument&, KoOasisStyles&, const QDomDocument&, KoStore* )
 {
     //XXX: todo (and that includes defining an OASIS format for layered 2D raster data!)
-    return false;
+    kDebug() << "loading with OpenRaster" << endl;
+    return true;
 }
 
 
-bool KisDoc::saveOasis( KoStore*, KoXmlWriter* )
+bool KisDoc::saveOasis( KoStore* store, KoXmlWriter* manifestWriter)
 {
     //XXX: todo (and that includes defining an OASIS format for layered 2D raster data!)
-    return false;
+    kDebug() << "saving with OpenRaster" << endl;
+    manifestWriter->addManifestEntry( "content.xml", "text/xml" );
+    KoOasisStore* oasisStore =  new KoOasisStore( store );
+    KoXmlWriter* contentWriter = oasisStore->contentWriter();
+    if ( !contentWriter )
+        return false;
+    
+    KoXmlWriter* bodyWriter = oasisStore->bodyWriter();
+    KisOasisSaveVisitor osv(oasisStore);
+    m_currentImage->rootLayer()->accept(osv);
+    oasisStore->closeContentWriter();
+    delete oasisStore;
+    return true;
 }
 
 bool KisDoc::loadXML(QIODevice *, const QDomDocument& doc)
 {
     QDomElement root;
     QString attr;
     QDomNode node;
     KisImageSP img;
 
     if (!init())
         return false;
     if (doc.doctype().name() != "DOC")
         return false;
     root = doc.documentElement();
     attr = root.attribute("syntaxVersion");
      if (attr.toInt() > 1)
          return false;
     if ((attr = root.attribute("depth")).isNull())
         return false;
     m_conversionDepth = attr.toInt();
 
     if (!root.hasChildNodes()) {
         return false; // XXX used to be: return slotNewImage();
     }
 
     setUndo(false);
 
     for (node = root.firstChild(); !node.isNull(); node = node.nextSibling()) {
         if (node.isElement()) {
             if (node.nodeName() == "IMAGE") {


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 *  Copyright (c) 2002, 2003 Patrick Julien <freak@codepimps.org>
 *
 *  This program is free software; you can redistribute it and/or modify
 *  it under the terms of the GNU General Public License as published by
 *  the Free Software Foundation; either version 2 of the License, or
 *  (at your option) any later version.
 *
 *  This program is distributed in the hope that it will be useful,
 *  but WITHOUT ANY WARRANTY; without even the implied warranty of
 *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 *  GNU General Public License for more details.
 *
 *  You should have received a copy of the GNU General Public License
 *  along with this program; if not, write to the Free Software
 *  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
 */

#include "kis_doc.h"

// Qt
#include <QApplication>
#include <qdom.h>
#include <QImage>
#include <QPainter>
#include <q3tl.h>
#include <QStringList>
#include <QWidget>
#include <q3paintdevicemetrics.h>

// KDE
#include <kapplication.h>
#include <kcommand.h>
#include <kdebug.h>
#include <kimageio.h>
#include <kfiledialog.h>
#include <kglobal.h>
#include <kmimetype.h>
#include <knotifyclient.h>
#include <klocale.h>
#include <kmessagebox.h>

// KOffice
#include <KoApplication.h>
#include <KoColorSpace.h>
#include <KoColorSpaceRegistry.h>
#include <KoColorProfile.h>
#include <KoFilterManager.h>
#include <KoID.h>
#include <KoMainWindow.h>
#include <KoOasisStore.h>
#include <KoQueryTrader.h>
#include <KoStore.h>
#include <KoStoreDevice.h>
#include <KoXmlWriter.h>

// Local
#include "kis_annotation.h"
#include "kis_clipboard.h"
#include "kis_config.h"
#include "kis_custom_image_widget.h"
#include "kis_debug_areas.h"
#include "kis_factory.h"
#include "kis_fill_painter.h"
#include "kis_image.h"
#include "kis_layer.h"
#include "kis_load_visitor.h"
#include "kis_meta_registry.h"
#include "kis_nameserver.h"
#include "kis_oasis_save_visitor.h"
#include "kis_paint_device_action.h"
#include "kis_paint_layer.h"
#include "kis_painter.h"
#include "kis_part_layer.h"
#include "kis_save_visitor.h"
#include "kis_savexml_visitor.h"
#include "kis_selection.h"
#include "kis_types.h"
#include "kis_command.h"
#include "kis_view.h"

static const char *CURRENT_DTD_VERSION = "1.3";

/**
 * Mime type for this app - not same as file type, but file types
 * can be associated with a mime type and are opened with applications
 * associated with the same mime type
 */
#define APP_MIMETYPE "application/x-krita"

/**
 * Mime type for native file format
 */
#define NATIVE_MIMETYPE "application/x-kra"

namespace {
    class KisCommandImageMv : public KisCommand {
        typedef KisCommand super;

    public:
        KisCommandImageMv(KisDoc *doc,
                  KisUndoAdapter *adapter,
                  const QString& name,
                  const QString& oldName) : super(i18n("Rename Image"), adapter)
            {
                m_doc = doc;
                m_name = name;
                m_oldName = oldName;
            }

        virtual ~KisCommandImageMv()
            {
            }

        virtual void execute()
            {
                adapter()->setUndo(false);
                m_doc->renameImage(m_oldName, m_name);
                adapter()->setUndo(true);
            }

        virtual void unexecute()
            {
                adapter()->setUndo(false);
                m_doc->renameImage(m_name, m_oldName);
                adapter()->setUndo(true);
            }

    private:
        KisDoc *m_doc;
        QString m_name;
        QString m_oldName;
    };

}

    KisOasisSaveVisitor osv(oasisStore);
    m_currentImage->rootLayer()->accept(osv);
    oasisStore->closeContentWriter();
    delete oasisStore;
    return true;
}

bool KisDoc::loadXML(QIODevice *, const QDomDocument& doc)
{
    QDomElement root;
    QString attr;
    QDomNode node;
    KisImageSP img;

    if (!init())
        return false;
    if (doc.doctype().name() != "DOC")
        return false;
    root = doc.documentElement();
    attr = root.attribute("syntaxVersion");
     if (attr.toInt() > 1)
         return false;
    if ((attr = root.attribute("depth")).isNull())
        return false;
    m_conversionDepth = attr.toInt();

    if (!root.hasChildNodes()) {
        return false; // XXX used to be: return slotNewImage();
    }

```

### The later fix (e73783a05dc065dbc43e7baac9bc53ffaf83620c, 4 days later): fix memory leak (CID 3015)
```
e73783a05dc065dbc43e7baac9bc53ffaf83620c
2006-10-03
fix memory leak (CID 3015)

svn path=/trunk/koffice/; revision=591867


diff --git a/krita/ui/kis_doc.cc b/krita/ui/kis_doc.cc
index 5ec3fb2fd1..429ebb939c 100644
--- a/krita/ui/kis_doc.cc
+++ b/krita/ui/kis_doc.cc
@@ -247,12 +247,14 @@ bool KisDoc::saveOasis( KoStore* store, KoXmlWriter* manifestWriter)
     //XXX: todo (and that includes defining an OASIS format for layered 2D raster data!)
     kDebug() << "saving with OpenRaster" << endl;
     manifestWriter->addManifestEntry( "content.xml", "text/xml" );
     KoOasisStore* oasisStore =  new KoOasisStore( store );
     KoXmlWriter* contentWriter = oasisStore->contentWriter();
-    if ( !contentWriter )
+    if ( !contentWriter ) {
+        delete oasisStore;
         return false;
+    }
     
     manifestWriter->addManifestEntry( "data/", "" );
 //     KoXmlWriter* bodyWriter = oasisStore->bodyWriter();
     KisOasisSaveVisitor osv(oasisStore);
     m_currentImage->rootLayer()->accept(osv);

```


## base: b405a26:kis_fill_painter.cc

commit b405a261b3db2c97214c1e684476ecf2f9ec0a1f (2020-06-22): Add 'selection as a border' option to Fill Tool
file: libs/image/kis_fill_painter.cc

### The change
```
diff --git a/libs/image/kis_fill_painter.cc b/libs/image/kis_fill_painter.cc
index 7c461a97af..55a38ccbd6 100644
--- a/libs/image/kis_fill_painter.cc
+++ b/libs/image/kis_fill_painter.cc
@@ -55,60 +55,61 @@
 #include <floodfill/kis_scanline_fill.h>
 #include "kis_selection_filters.h"
 #include <kis_perspectivetransform_worker.h>
 
 KisFillPainter::KisFillPainter()
         : KisPainter()
 {
     initFillPainter();
 }
 
 KisFillPainter::KisFillPainter(KisPaintDeviceSP device)
         : KisPainter(device)
 {
     initFillPainter();
 }
 
 KisFillPainter::KisFillPainter(KisPaintDeviceSP device, KisSelectionSP selection)
         : KisPainter(device, selection)
 {
     initFillPainter();
 }
 
 void KisFillPainter::initFillPainter()
 {
     m_width = m_height = -1;
     m_careForSelection = false;
     m_sizemod = 0;
     m_feather = 0;
     m_useCompositioning = false;
     m_threshold = 0;
+    m_useSelectionAsBoundary = false;
 }
 
 void KisFillPainter::fillSelection(const QRect &rc, const KoColor &color)
 {
     KisPaintDeviceSP fillDevice = new KisPaintDevice(device()->colorSpace());
     fillDevice->setDefaultPixel(color);
 
     bitBlt(rc.topLeft(), fillDevice, rc);
 }
 
 // 'regular' filling
 // XXX: This also needs renaming, since filling ought to keep the opacity and the composite op in mind,
 //      this is more eraseToColor.
 void KisFillPainter::fillRect(qint32 x1, qint32 y1, qint32 w, qint32 h, const KoColor& kc, quint8 opacity)
 {
     if (w > 0 && h > 0) {
         // Make sure we're in the right colorspace
 
         KoColor kc2(kc); // get rid of const
         kc2.convertTo(device()->colorSpace());
         quint8 * data = kc2.data();
         device()->colorSpace()->setOpacity(data, opacity, 1);
 
         device()->fill(x1, y1, w, h, data);
 
         addDirtyRect(QRect(x1, y1, w, h));
     }
 }
 
 void KisFillPainter::fillRect(const QRect &rc, const KoPatternSP pattern, const QPoint &offset)
@@ -245,114 +246,120 @@ void KisFillPainter::fillColor(int startX, int startY, KisPaintDeviceSP sourceDe
         Q_CHECK_PTR(filled);
         KisFillPainter painter(filled);
         painter.fillRect(0, 0, m_width, m_height, paintColor());
         painter.end();
 
         genericFillEnd(filled);
     }
 }
 
 void KisFillPainter::fillPattern(int startX, int startY, KisPaintDeviceSP sourceDevice, QTransform patternTransform)
 {
     genericFillStart(startX, startY, sourceDevice);
 
     // Now create a layer and fill it
     KisPaintDeviceSP filled = device()->createCompositionSourceDevice();
     Q_CHECK_PTR(filled);
     KisFillPainter painter(filled);
     painter.fillRect(QRect(0, 0, m_width, m_height), pattern(), patternTransform);
     painter.end();
 
     genericFillEnd(filled);
 }
 
 void KisFillPainter::genericFillStart(int startX, int startY, KisPaintDeviceSP sourceDevice)
 {
     Q_ASSERT(m_width > 0);
     Q_ASSERT(m_height > 0);
 
     // Create a selection from the surrounding area
 
-    KisPixelSelectionSP pixelSelection = createFloodSelection(startX, startY, sourceDevice);
+    KisPixelSelectionSP pixelSelection = createFloodSelection(startX, startY, sourceDevice, selection()->pixelSelection());
     KisSelectionSP newSelection = new KisSelection(pixelSelection->defaultBounds());
     newSelection->pixelSelection()->applySelection(pixelSelection, SELECTION_REPLACE);
     m_fillSelection = newSelection;
 }
 
 void KisFillPainter::genericFillEnd(KisPaintDeviceSP filled)
 {
     if (progressUpdater() && progressUpdater()->interrupted()) {
         m_width = m_height = -1;
         return;
     }
 
 //  TODO: filling using the correct bound of the selection would be better, *but*
 //  the selection is limited to the exact bound of a layer, while in reality, we don't
 //  want that, since we want a transparent layer to be completely filled
 //     QRect rc = m_fillSelection->selectedExactRect();
 
 
     /**
      * Apply the real selection to a filled one
      */
     KisSelectionSP realSelection = selection();
 
     if (realSelection) {
         m_fillSelection->pixelSelection()->applySelection(
             realSelection->projection(), SELECTION_INTERSECT);
     }
 
     setSelection(m_fillSelection);
     bitBlt(0, 0, filled, 0, 0, m_width, m_height);
     setSelection(realSelection);
 
     if (progressUpdater()) progressUpdater()->setProgress(100);
 
     m_width = m_height = -1;
 }
 
-KisPixelSelectionSP KisFillPainter::createFloodSelection(int startX, int startY, KisPaintDeviceSP sourceDevice)
+KisPixelSelectionSP KisFillPainter::createFloodSelection(int startX, int startY, KisPaintDeviceSP sourceDevice,
+                                                         KisPaintDeviceSP existingSelection)
 {
     KisPixelSelectionSP newSelection = new KisPixelSelection(new KisSelectionDefaultBounds(device()));
-    return createFloodSelection(newSelection, startX, startY, sourceDevice);
+    return createFloodSelection(newSelection, startX, startY, sourceDevice, existingSelection);
 }
 
-KisPixelSelectionSP KisFillPainter::createFloodSelection(KisPixelSelectionSP pixelSelection, int startX, int startY, KisPaintDeviceSP sourceDevice)
+KisPixelSelectionSP KisFillPainter::createFloodSelection(KisPixelSelectionSP pixelSelection, int startX, int startY,
+                                                         KisPaintDeviceSP sourceDevice, KisPaintDeviceSP existingSelection)
 {
 
     if (m_width < 0 || m_height < 0) {
         if (selection() && m_careForSelection) {
             QRect rc = selection()->selectedExactRect();
             m_width = rc.width() - (startX - rc.x());
             m_height = rc.height() - (startY - rc.y());
         }
     }
     dbgImage << "Width: " << m_width << " Height: " << m_height;
     // Otherwise the width and height should have been set
     Q_ASSERT(m_width > 0 && m_height > 0);
 
     QRect fillBoundsRect(0, 0, m_width, m_height);
     QPoint startPoint(startX, startY);
 
     if (!fillBoundsRect.contains(startPoint)) {
         return pixelSelection;
     }
 
     KisScanlineFill gc(sourceDevice, startPoint, fillBoundsRect);
     gc.setThreshold(m_threshold);
-    gc.fillSelection(pixelSelection);
+    if (m_useSelectionAsBoundary) {
+        gc.fillSelectionWithBoundary(pixelSelection, existingSelection);
+    } else {
+        gc.fillSelection(pixelSelection);
+    }
 
     if (m_sizemod > 0) {
         KisGrowSelectionFilter biggy(m_sizemod, m_sizemod);
         biggy.process(pixelSelection, pixelSelection->selectedRect().adjusted(-m_sizemod, -m_sizemod, m_sizemod, m_sizemod));
     }
     else if (m_sizemod < 0) {
         KisShrinkSelectionFilter tiny(-m_sizemod, -m_sizemod, false);
         tiny.process(pixelSelection, pixelSelection->selectedRect());
     }
     if (m_feather > 0) {
         KisFeatherSelectionFilter feathery(m_feather);
         feathery.process(pixelSelection, pixelSelection->selectedRect().adjusted(-m_feather, -m_feather, m_feather, m_feather));
     }
 
     return pixelSelection;
 }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        : KisPainter(device, selection)
{
    initFillPainter();
}

    KisFillPainter painter(filled);
    painter.fillRect(QRect(0, 0, m_width, m_height), pattern(), patternTransform);
    painter.end();

    genericFillEnd(filled);
}

void KisFillPainter::genericFillStart(int startX, int startY, KisPaintDeviceSP sourceDevice)
{
    Q_ASSERT(m_width > 0);
    Q_ASSERT(m_height > 0);

    // Create a selection from the surrounding area

    KisPixelSelectionSP pixelSelection = createFloodSelection(startX, startY, sourceDevice, selection()->pixelSelection());
    KisSelectionSP newSelection = new KisSelection(pixelSelection->defaultBounds());
    newSelection->pixelSelection()->applySelection(pixelSelection, SELECTION_REPLACE);
    m_fillSelection = newSelection;
}

void KisFillPainter::genericFillEnd(KisPaintDeviceSP filled)
{
    if (progressUpdater() && progressUpdater()->interrupted()) {
        m_width = m_height = -1;
        return;
    }

    return createFloodSelection(newSelection, startX, startY, sourceDevice, existingSelection);
}

KisPixelSelectionSP KisFillPainter::createFloodSelection(KisPixelSelectionSP pixelSelection, int startX, int startY,
                                                         KisPaintDeviceSP sourceDevice, KisPaintDeviceSP existingSelection)
{

    if (m_width < 0 || m_height < 0) {
        if (selection() && m_careForSelection) {
            QRect rc = selection()->selectedExactRect();
            m_width = rc.width() - (startX - rc.x());
            m_height = rc.height() - (startY - rc.y());
        }
    }

    KisScanlineFill gc(sourceDevice, startPoint, fillBoundsRect);
    gc.setThreshold(m_threshold);
    if (m_useSelectionAsBoundary) {
        gc.fillSelectionWithBoundary(pixelSelection, existingSelection);
    } else {
        gc.fillSelection(pixelSelection);
    }

```

### The later fix (2b431a1e1b3d7f2347a60501a2f7ee05cb9225a8, 7 days later): Fix crash when using Fill Tool without a selection
```
2b431a1e1b3d7f2347a60501a2f7ee05cb9225a8
2020-06-29
Fix crash when using Fill Tool without a selection

Before this commit, if a user was using a Fill Tool
on an image without a selection, it would cause a crash.
This commit prevents the crash.
BUG:423470


diff --git a/libs/image/kis_fill_painter.cc b/libs/image/kis_fill_painter.cc
index b28557962b..c5f623bcbf 100644
--- a/libs/image/kis_fill_painter.cc
+++ b/libs/image/kis_fill_painter.cc
@@ -273,11 +273,12 @@ void KisFillPainter::genericFillStart(int startX, int startY, KisPaintDeviceSP s
     Q_ASSERT(m_width > 0);
     Q_ASSERT(m_height > 0);
 
     // Create a selection from the surrounding area
 
-    KisPixelSelectionSP pixelSelection = createFloodSelection(startX, startY, sourceDevice, selection()->pixelSelection());
+    KisPixelSelectionSP pixelSelection = createFloodSelection(startX, startY, sourceDevice,
+                                                              (selection().isNull() ? 0 : selection()->pixelSelection()));
     KisSelectionSP newSelection = new KisSelection(pixelSelection->defaultBounds());
     newSelection->pixelSelection()->applySelection(pixelSelection, SELECTION_REPLACE);
     m_fillSelection = newSelection;
 }
 
@@ -342,11 +343,11 @@ KisPixelSelectionSP KisFillPainter::createFloodSelection(KisPixelSelectionSP pix
         return pixelSelection;
     }
 
     KisScanlineFill gc(sourceDevice, startPoint, fillBoundsRect);
     gc.setThreshold(m_threshold);
-    if (m_useSelectionAsBoundary) {
+    if (m_useSelectionAsBoundary && !pixelSelection.isNull()) {
         gc.fillSelectionWithBoundary(pixelSelection, existingSelection);
     } else {
         gc.fillSelection(pixelSelection);
     }
 

```


## base: ca1ec45:kis_paintop_box.cc

commit ca1ec45db9cc3a898498152158e9663f3aabb28f (2008-07-17): Show the default preset
file: krita/ui/kis_paintop_box.cc

### The change
```
diff --git a/krita/ui/kis_paintop_box.cc b/krita/ui/kis_paintop_box.cc
index 2b7ba37b58..d705b17866 100644
--- a/krita/ui/kis_paintop_box.cc
+++ b/krita/ui/kis_paintop_box.cc
@@ -109,69 +109,69 @@ KisPaintopBox::KisPaintopBox (KisView2 * view, QWidget *parent, const char * nam
     connect(view->nodeManager(), SIGNAL(sigNodeActivated(KisNodeSP)),
                                  SLOT(slotCurrentNodeChanged(KisNodeSP)));
 
     connect(KoToolManager::instance(), SIGNAL(inputDeviceChanged(const KoInputDevice &)),
                                        SLOT(slotInputDeviceChanged(const KoInputDevice &)));
 
 
 
 }
 
 KisPaintopBox::~KisPaintopBox()
 {
 }
 
 void KisPaintopBox::addItem(const KoID & paintop, const QString & /*category*/)
 {
     m_paintops.append(paintop);
 }
 
 void KisPaintopBox::slotItemSelected(int index)
 {
     if (index < m_displayedOps.count()) {
         KoID paintop = m_displayedOps.at(index);
 
         setCurrentPaintop(paintop);
         KisPaintOpSettingsSP settings =
             activeSetting(currentPaintop(), KoToolManager::instance()->currentInputDevice());
         if(settings) settings->activate();
 
 
-        QList<KisPaintOpPreset*> presets;
-        presets.insert(0, activePreset(currentPaintop(), KoToolManager::instance()->currentInputDevice()).data());
+        KisPaintOpPresetSP preset =
+            activePreset(currentPaintop(), KoToolManager::instance()->currentInputDevice() );
+        m_cmbPaintopPresets->addItem(preset->name(), QVariant(preset));
 
         foreach( KisPaintOpPreset* preset,
                  KisResourceServerProvider::instance()->paintOpPresetServer()->resources() )
         {
             if (preset->paintOp() == paintop) {
-                QVariant v(preset);
-                m_cmbPaintopPresets->addItem(preset->name(), v);
+                m_cmbPaintopPresets->addItem(preset->name(), QVariant(preset));
             }
         }
     }
 }
 
 void KisPaintopBox::colorSpaceChanged(const KoColorSpace *cs)
 {
     m_displayedOps.clear();
     m_cmbPaintops->clear();
 
     foreach (KoID paintopId, m_paintops) {
         if (KisPaintOpRegistry::instance()->userVisible(paintopId, cs)) {
             QPixmap pm = paintopPixmap(paintopId);
 
             if (pm.isNull()) {
                 pm = QPixmap(16, 16);
                 pm.fill();
             }
 
             m_cmbPaintops->addItem(QIcon(pm), paintopId.name());
             m_displayedOps.append(paintopId);
         }
     }
 
     int index = m_displayedOps.indexOf(currentPaintop());
 
     if (index == -1) {
         // Must change the paintop as the current one is not supported
         // by the new colorspace.
         index = 0;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    : QWidget(parent),
      m_resourceProvider(view->resourceProvider()), m_view(view)
{
    Q_ASSERT(view != 0);

    setObjectName(name);

    KAcceleratorManager::setNoAccel(this);

    setWindowTitle(i18n("Painter's Toolchest"));
    m_optionWidget = 0;

    m_cmbPaintops = new KComboBox(this);
    m_cmbPaintops->setObjectName("KisPaintopBox::m_cmbPaintops");
    m_cmbPaintops->setMinimumWidth(150);
    m_cmbPaintops->setToolTip(i18n("Artist's materials"));

    m_cmbPaintopPresets = new KComboBox(this);
    m_cmbPaintopPresets->setObjectName("KisPaintopBox::m_cmbPaintopPresets");
    m_cmbPaintopPresets->setMinimumWidth(150);
    m_cmbPaintopPresets->setToolTip(i18n("Brush presets"));

    m_layout = new QHBoxLayout(this);
    m_layout->setMargin(1);
    m_layout->setSpacing(1);
    m_layout->addWidget(m_cmbPaintops);
    m_layout->addWidget(m_cmbPaintopPresets);

    KisPresetWidget * m_presetWidget = new KisPresetWidget(this, "presetwidget");
    m_presetWidget->setToolTip(i18n("Edit brush preset"));
    m_presetWidget->setFixedSize( 130, 26 );
    m_layout->addWidget(m_presetWidget);

    m_presetsPopup = new KisPaintOpPresetsWidget(m_presetWidget);
    m_presetWidget->setPopupWidget(m_presetsPopup);

    // XXX: Let's see... Are all paintops loaded and ready?
    QList<KoID> keys = KisPaintOpRegistry::instance()->listKeys();
    for ( QList<KoID>::Iterator it = keys.begin(); it != keys.end(); ++it ) {
        // add all paintops, and show/hide them afterwards
        addItem(*it);
    }

    setCurrentPaintop(defaultPaintop(KoToolManager::instance()->currentInputDevice()));

    connect(m_cmbPaintops, SIGNAL(activated(int)), this, SLOT(slotItemSelected(int)));

    connect(view->layerManager(), SIGNAL(currentColorSpaceChanged(const KoColorSpace*)),
            this, SLOT(colorSpaceChanged(const KoColorSpace*)));

    connect(view->nodeManager(), SIGNAL(sigNodeActivated(KisNodeSP)),
                                 SLOT(slotCurrentNodeChanged(KisNodeSP)));

    connect(KoToolManager::instance(), SIGNAL(inputDeviceChanged(const KoInputDevice &)),
                                       SLOT(slotInputDeviceChanged(const KoInputDevice &)));



}

```

### The later fix (c670b1dc883a871499317cb6c7d33d1db38c6a44, 176 days later): fixed QVariant usage
```
c670b1dc883a871499317cb6c7d33d1db38c6a44
2009-01-09
fixed QVariant usage

svn path=/trunk/koffice/; revision=908428


diff --git a/krita/ui/kis_paintop_box.cc b/krita/ui/kis_paintop_box.cc
index 86846603b5..e363381fca 100644
--- a/krita/ui/kis_paintop_box.cc
+++ b/krita/ui/kis_paintop_box.cc
@@ -140,11 +140,11 @@ void KisPaintopBox::slotItemSelected(int index)
         setCurrentPaintop(paintop);
 
         m_cmbPaintopPresets->clear();
         KisPaintOpPresetSP preset =
             activePreset(currentPaintop(), KoToolManager::instance()->currentInputDevice());
-        m_cmbPaintopPresets->addItem(preset->name(), QVariant(preset));
+        m_cmbPaintopPresets->addItem(preset->name(), QVariant::fromValue<KisPaintOpPresetSP>(preset));
 
         foreach(KisPaintOpPreset* preset,
                 KisResourceServerProvider::instance()->paintOpPresetServer()->resources()) {
             dbgUI << "\t\t " << preset << ", " << preset->paintOp();
             if (preset->paintOp() == paintop) {

```


## base: b8811e9:kis_smudgeop.cpp

commit b8811e9f3507c193b2dff05352721a242e90e0aa (2010-08-03): Fixed a bug where the smudge op didn't respect selections when blitting (it still doesn't respect them to extract colors). Also removed unnecesary checks, and completely redundant variables that only helped to confuse (sw2 and sh2) as well as others that weren't as useful (dstRect, dabRect), including one that was misused (dstRect.width() for the final blitting cut the corners of a tilted, square maskDab). \n Added comments where relevant to make the code clearer and renamed dab to maskDab. \n The bugfix to respect selections (ported from the Hatching Brush) made this brush 20% slower, better solutions are appreciated.
file: krita/plugins/paintops/defaultpaintops/smudge/kis_smudgeop.cpp

### The change
```
diff --git a/krita/plugins/paintops/defaultpaintops/smudge/kis_smudgeop.cpp b/krita/plugins/paintops/defaultpaintops/smudge/kis_smudgeop.cpp
index bf5074569b..7c55c43188 100644
--- a/krita/plugins/paintops/defaultpaintops/smudge/kis_smudgeop.cpp
+++ b/krita/plugins/paintops/defaultpaintops/smudge/kis_smudgeop.cpp
@@ -1,36 +1,37 @@
 /*
  *  Copyright (c) 2002 Patrick Julien <freak@codepimps.org>
  *  Copyright (c) 2004-2008 Boudewijn Rempt <boud@valdyas.org>
  *  Copyright (c) 2004 Clarence Dang <dang@kde.org>
  *  Copyright (c) 2004 Adrian Page <adrian@pagenet.plus.com>
  *  Copyright (c) 2004 Cyrille Berger <cberger@cberger.net>
+ *  Copyright (c) 2010 José Luis Vergara Toloza <pentalis@gmail.com>
  *
  *  This program is free software; you can redistribute it and/or modify
  *  it under the terms of the GNU General Public License as published by
  *  the Free Software Foundation; either version 2 of the License, or
  *  (at your option) any later version.
  *
  *  This program is distributed in the hope that it will be useful,
  *  but WITHOUT ANY WARRANTY; without even the implied warranty of
  *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
  *  GNU General Public License for more details.
  *
  *  You should have received a copy of the GNU General Public License
  *  along with this program; if not, write to the Free Software
  *  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
  */
 
 #include "kis_smudgeop.h"
 
 #include <QRect>
 
 #include <kis_debug.h>
 
 #include <KoColorSpaceRegistry.h>
 #include <KoColorTransformation.h>
 #include <KoColor.h>
 #include <KoCompositeOp.h>
 
 #include <kis_brush.h>
 #include <kis_global.h>
 #include <kis_paint_device.h>
@@ -62,91 +63,89 @@ KisSmudgeOp::~KisSmudgeOp()
 
 double KisSmudgeOp::paintAt(const KisPaintInformation& info)
 {
     if (!painter()->device()) return 1.0;
 
     KisBrushSP brush = m_brush;
     if (!brush)
         return 1.0;
 
     if (! brush->canPaintFor(info))
         return 1.0;
 
     double scale = KisPaintOp::scaleForPressure(m_sizeOption.apply(info));
     if ((scale * brush->width()) <= 0.01 || (scale * brush->height()) <= 0.01) return 1.0;
 
     KisPaintDeviceSP device = painter()->device();
     QPointF hotSpot = brush->hotSpot(scale, scale);
     QPointF pt = info.pos() - hotSpot;
 
     // Split the coordinates into integer plus fractional parts. The integer
     // is where the dab will be positioned and the fractional part determines
     // the sub-pixel positioning.
     qint32 x;
     double xFraction;
     qint32 y;
     double yFraction;
 
     splitCoordinate(pt.x(), &x, &xFraction);
     splitCoordinate(pt.y(), &y, &yFraction);
 
-    KisFixedPaintDeviceSP dab = 0;
-
-    QRect dabRect = QRect(0, 0, brush->maskWidth(scale, 0.0), brush->maskHeight(scale, 0.0));
-    QRect dstRect = QRect(x, y, dabRect.width(), dabRect.height());
-    if (dstRect.isNull() || dstRect.isEmpty() || !dstRect.isValid()) return 1.0;
+    KisFixedPaintDeviceSP maskDab = 0;
 
     if (brush->brushType() == IMAGE || brush->brushType() == PIPE_IMAGE) {
-        dab = brush->paintDevice(device->colorSpace(), scale, 0.0, info, xFraction, yFraction);
-        dab->convertTo(KoColorSpaceRegistry::instance()->alpha8());
+        maskDab = brush->paintDevice(device->colorSpace(), scale, 0.0, info, xFraction, yFraction);
+        maskDab->convertTo(KoColorSpaceRegistry::instance()->alpha8());
     } else {
-        dab = cachedDab();
+        maskDab = cachedDab();
         KoColor color = painter()->paintColor();
-        color.convertTo(dab->colorSpace());
-        brush->mask(dab, color, scale, scale, 0.0, info, xFraction, yFraction);
-        dab->convertTo(KoColorSpaceRegistry::instance()->alpha8());
+        color.convertTo(maskDab->colorSpace());
+        brush->mask(maskDab, color, scale, scale, 0.0, info, xFraction, yFraction);
+        maskDab->convertTo(KoColorSpaceRegistry::instance()->alpha8());
     }
 
-    qint32 sw = dab->bounds().width();
-    qint32 sh = dab->bounds().height();
-
-
+    /*-----Convenient renaming for the limits of the maskDab------*/
+    qint32 sw = maskDab->bounds().width();
+    qint32 sh = maskDab->bounds().height();
+    
     /* To smudge, one does the following:
          * at first, initialize a temporary paint device with a copy of the original (dab-sized piece, really).
          * all other times:
              reduce the transparency of the temporary paint device so as to let it mix gradually
          * combine the temp device with the piece the brush currently is 'painting', according to a mix (opacity)
              note that in the first step, this does the actual copying of the data
          * this combination is then composited upon the actual image
        TODO: what happened exactly in 1.6 (and should happen now) when the dab resizes halfway due to pressure?
     */
     int opacity = OPACITY_OPAQUE_U8;
-    int sw2 = sw / 2;
-    int sh2 = sh / 2;
     if (!m_firstRun) {
         opacity = m_rateOption.apply(opacity, info);
 
-        KisRectIterator it = m_srcdev->createRectIterator(sw2, sh2, sw, sh);
+        KisRectIterator it = m_srcdev->createRectIterator(0, 0, sw, sh);
         KoColorSpace* cs = m_srcdev->colorSpace();
         while (!it.isDone()) {
             cs->setOpacity(it.rawData(), quint8(cs->opacityF(it.rawData()) * opacity), 1);
             ++it;
         }
         opacity = OPACITY_OPAQUE_U8 - opacity;
-
-    } else {
+    }
+    else {
         m_firstRun = false;
     }
 
+    // This extracts the piece of image to be duplicated to generate the smudge effect
     KisPainter copyPainter(m_srcdev);
     copyPainter.setOpacity(opacity);
-    copyPainter.bitBlt(sw2, sh2, device, pt.x(), pt.y(), sw, sh);
+    copyPainter.bitBlt(0, 0, device, pt.x(), pt.y(), sw, sh);
     copyPainter.end();
-
-    qint32 sx = dstRect.x() - x + sw2;
-    qint32 sy = dstRect.y() - y + sh2;
-    sw = dstRect.width();
-    sh = dstRect.height();
-
-    painter()->bitBltFixedSelection(dstRect.x(), dstRect.y(), m_srcdev, dab, sx, sy, sw, sh);
+    
+    /* Porting the hatching brush selection bugfix. This made this brush 20% slower.
+    XXX: Better solutions appreciated.
+    This applies the maskDab to m_srcdev which contains the colors to be smudged */
+    KisPaintDeviceSP blitDab = new KisPaintDevice(painter()->device()->colorSpace());
+    KisPainter smallpainter(blitDab);
+    smallpainter.bitBltFixedSelection(0, 0, m_srcdev, maskDab, 0, 0, sw, sh);
+    
+    // Blit the results to the screen.
+    painter()->bitBlt(x, y, blitDab, 0, 0, sw, sh);
     return spacing(scale);
 }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 *  Copyright (c) 2010 José Luis Vergara Toloza <pentalis@gmail.com>
 *
 *  This program is free software; you can redistribute it and/or modify
 *  it under the terms of the GNU General Public License as published by
 *  the Free Software Foundation; either version 2 of the License, or
 *  (at your option) any later version.
 *
 *  This program is distributed in the hope that it will be useful,
 *  but WITHOUT ANY WARRANTY; without even the implied warranty of
 *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 *  GNU General Public License for more details.
 *
 *  You should have received a copy of the GNU General Public License
 *  along with this program; if not, write to the Free Software
 *  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
 */

#include "kis_smudgeop.h"

#include <QRect>

#include <kis_debug.h>

#include <KoColorSpaceRegistry.h>
#include <KoColorTransformation.h>
#include <KoColor.h>
#include <KoCompositeOp.h>

#include <kis_brush.h>
#include <kis_global.h>
#include <kis_paint_device.h>
#include <kis_painter.h>
#include <kis_selection.h>
#include <kis_brush_based_paintop_settings.h>

KisSmudgeOp::KisSmudgeOp(const KisBrushBasedPaintOpSettings *settings, KisPainter *painter, KisImageWSP image)
        : KisBrushBasedPaintOp(settings, painter)
        , m_firstRun(true)
        , m_srcdev(0)
{
    Q_UNUSED(image);
    Q_ASSERT(settings);
    Q_ASSERT(painter);
    m_sizeOption.readOptionSetting(settings);
    m_opacityOption.readOptionSetting(settings);
    m_rateOption.readOptionSetting(settings);
    m_sizeOption.sensor()->reset();
    m_opacityOption.sensor()->reset();
    m_rateOption.sensor()->reset();

    m_srcdev = new KisPaintDevice(painter->device()->colorSpace());
}

        : KisBrushBasedPaintOp(settings, painter)
        , m_firstRun(true)
        , m_srcdev(0)
{
    Q_UNUSED(image);
    Q_ASSERT(settings);
    Q_ASSERT(painter);
    m_sizeOption.readOptionSetting(settings);
    m_opacityOption.readOptionSetting(settings);
    m_rateOption.readOptionSetting(settings);
    m_sizeOption.sensor()->reset();
    m_opacityOption.sensor()->reset();
    m_rateOption.sensor()->reset();

    m_srcdev = new KisPaintDevice(painter->device()->colorSpace());
}

    KisPainter copyPainter(m_srcdev);
    copyPainter.setOpacity(opacity);
    copyPainter.bitBlt(0, 0, device, pt.x(), pt.y(), sw, sh);
    copyPainter.end();
    
    /* Porting the hatching brush selection bugfix. This made this brush 20% slower.
    XXX: Better solutions appreciated.
    This applies the maskDab to m_srcdev which contains the colors to be smudged */
    KisPaintDeviceSP blitDab = new KisPaintDevice(painter()->device()->colorSpace());
    KisPainter smallpainter(blitDab);
    smallpainter.bitBltFixedSelection(0, 0, m_srcdev, maskDab, 0, 0, sw, sh);
    
    // Blit the results to the screen.
    painter()->bitBlt(x, y, blitDab, 0, 0, sw, sh);
    return spacing(scale);
}

    KisPainter smallpainter(blitDab);
    smallpainter.bitBltFixedSelection(0, 0, m_srcdev, maskDab, 0, 0, sw, sh);
    
    // Blit the results to the screen.
    painter()->bitBlt(x, y, blitDab, 0, 0, sw, sh);
    return spacing(scale);
}

```

### The later fix (f190158ecf5787b08a0406d1744c884ed1815ab3, 36 days later): Erase selection bug workaround from the source, it is no longer needed after svn commit 1173130
```
f190158ecf5787b08a0406d1744c884ed1815ab3
2010-09-08
Erase selection bug workaround from the source, it is no longer needed after svn commit 1173130

svn path=/trunk/koffice/; revision=1173136


diff --git a/krita/plugins/paintops/defaultpaintops/smudge/kis_smudgeop.cpp b/krita/plugins/paintops/defaultpaintops/smudge/kis_smudgeop.cpp
index ccef84f121..0bcf0f343c 100644
--- a/krita/plugins/paintops/defaultpaintops/smudge/kis_smudgeop.cpp
+++ b/krita/plugins/paintops/defaultpaintops/smudge/kis_smudgeop.cpp
@@ -138,16 +138,10 @@ double KisSmudgeOp::paintAt(const KisPaintInformation& info)
     KisPainter copyPainter(m_srcdev);
     copyPainter.setOpacity(opacity);
     copyPainter.bitBlt(0, 0, device, pt.x(), pt.y(), sw, sh);
     copyPainter.end();
     
-    /* Porting the hatching brush selection bugfix. This made this brush 20% slower.
-    XXX: Better solutions appreciated.
-    This applies the maskDab to m_srcdev which contains the colors to be smudged */
-    KisPaintDeviceSP blitDab = new KisPaintDevice(painter()->device()->colorSpace());
-    KisPainter smallpainter(blitDab);
-    smallpainter.bitBltFixedSelection(0, 0, m_srcdev, maskDab, 0, 0, sw, sh);
-    
     // Blit the results to the screen.
-    painter()->bitBlt(x, y, blitDab, 0, 0, sw, sh);
+    painter()->bitBltFixedSelection(x, y, m_srcdev, maskDab, 0, 0, sw, sh);
+    
     return spacing(scale);
 }

```


## base: dbaf28b:kis_import_catcher.cc

commit dbaf28b004e40ef5d685225af1e739d106d382af (2022-12-15): Fix multilayer image import
file: libs/ui/kis_import_catcher.cc

### The change
```
diff --git a/libs/ui/kis_import_catcher.cc b/libs/ui/kis_import_catcher.cc
index 2498bcb507..f1af245031 100644
--- a/libs/ui/kis_import_catcher.cc
+++ b/libs/ui/kis_import_catcher.cc
@@ -8,121 +8,128 @@
 #include <kis_debug.h>
 
 #include <klocalizedstring.h>
 #include <QFileInfo>
 
 #include <KisImportExportManager.h>
 
 #include "kis_node_manager.h"
 #include "kis_count_visitor.h"
 #include "KisViewManager.h"
 #include "KisDocument.h"
 #include "kis_image.h"
 #include "kis_layer.h"
 #include "kis_painter.h"
 #include "kis_selection.h"
 #include "kis_node_commands_adapter.h"
 #include "kis_group_layer.h"
 #include "kis_progress_widget.h"
 #include "kis_config.h"
 #include "KisPart.h"
 #include "kis_shape_layer.h"
 
 struct KisImportCatcher::Private
 {
 public:
     KisDocument* doc;
     KisViewManager* view;
     QString path;
     QString layerType;
 
-    QString prettyLayerName() const;
-    void importAsPaintLayer(KisPaintDeviceSP device);
+    QString prettyLayerName(QString layerName) const;
+    void importAsPaintLayer(KisPaintDeviceSP device, QString layerName);
     void importAsTransparencyMask(KisPaintDeviceSP device);
 };
 
-QString KisImportCatcher::Private::prettyLayerName() const
+QString KisImportCatcher::Private::prettyLayerName(QString layerName) const
 {
     QString name = QFileInfo(path).fileName();
-    return !name.isEmpty() ? name : path;
+    QString fileName = !name.isEmpty() ? name : path;
+    return layerName=="Background" ? fileName : layerName;
 }
 
-void KisImportCatcher::Private::importAsPaintLayer(KisPaintDeviceSP device)
+void KisImportCatcher::Private::importAsPaintLayer(KisPaintDeviceSP device, QString layerName)
 {
     KisLayerSP newLayer = new KisPaintLayer(view->image(),
-                                            prettyLayerName(),
+                                            layerName,
                                             OPACITY_OPAQUE_U8,
                                             device);
 
     KisNodeSP parent = 0;
     KisLayerSP currentActiveLayer = view->activeLayer();
 
     if (currentActiveLayer) {
         parent = currentActiveLayer->parent();
     }
 
     if (parent.isNull()) {
         parent = view->image()->rootLayer();
     }
 
     KisNodeCommandsAdapter adapter(view);
     adapter.addNode(newLayer, parent, currentActiveLayer);
 }
 
 KisImportCatcher::KisImportCatcher(const QString &path, KisViewManager *view, const QString &layerType)
     : m_d(new Private)
 {
     m_d->doc = KisPart::instance()->createDocument();
     m_d->view = view;
     m_d->path = path;
     m_d->layerType = layerType;
 
     connect(m_d->doc, SIGNAL(sigLoadingFinished()), this, SLOT(slotLoadingFinished()));
     bool result = m_d->doc->openPath(path, KisDocument::DontAddToRecent);
 
     if (!result) {
         deleteMyself();
     }
 }
 
 void KisImportCatcher::slotLoadingFinished()
 {
     KisImageWSP importedImage = m_d->doc->image();
     importedImage->waitForDone();
 
     if (importedImage && importedImage->bounds().isValid()) {
         if (m_d->layerType == "KisPaintLayer") {
-            // we need to pass a copied device to make sure it is not reset
-            // on image's destruction
-            KisPaintDeviceSP dev = new KisPaintDevice(*importedImage->projection());
-            adaptClipToImageColorSpace(dev, m_d->view->image());
-            m_d->importAsPaintLayer(dev);
+            QStringList list;
+            list << "KisLayer";
+            KoProperties *props = new KoProperties();
+
+            Q_FOREACH(KisNodeSP node, importedImage->rootLayer()->childNodes(list, *props)) {
+                // we need to pass a copied device to make sure it is not reset
+                // on image's destruction
+                KisPaintDeviceSP dev = new KisPaintDevice(*node->projection());
+                adaptClipToImageColorSpace(dev, m_d->view->image());
+                m_d->importAsPaintLayer(dev, m_d->prettyLayerName(node->name()));
+            }
         }
         else if (m_d->layerType == "KisShapeLayer") {
             KisShapeLayerSP shapeLayer = dynamic_cast<KisShapeLayer*>(m_d->view->nodeManager()->createNode(m_d->layerType, false, importedImage->projection()).data());
             KisShapeLayerSP imported = dynamic_cast<KisShapeLayer*>(importedImage->rootLayer()->firstChild().data());
 
             const QTransform thisInvertedTransform = shapeLayer->absoluteTransformation().inverted();
 
             Q_FOREACH (KoShape *shape, imported->shapes()) {
                 KoShape *clonedShape = shape->cloneShape();
                 clonedShape->setTransformation(shape->absoluteTransformation() * thisInvertedTransform);
                 shapeLayer->addShape(clonedShape);
             }
         }
         else {
             KisPaintDeviceSP dev = new KisPaintDevice(*importedImage->projection());
             m_d->view->nodeManager()->createNode(m_d->layerType, false, dev);
         }
     }
 
     deleteMyself();
 }
 
 void KisImportCatcher::deleteMyself()
 {
     m_d->doc->deleteLater();
     deleteLater();
 }
 
 KisImportCatcher::~KisImportCatcher()
 {


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    QString prettyLayerName(QString layerName) const;
    void importAsPaintLayer(KisPaintDeviceSP device, QString layerName);
    void importAsTransparencyMask(KisPaintDeviceSP device);
};

QString KisImportCatcher::Private::prettyLayerName(QString layerName) const
{
    QString name = QFileInfo(path).fileName();
    QString fileName = !name.isEmpty() ? name : path;
    return layerName=="Background" ? fileName : layerName;
}

void KisImportCatcher::Private::importAsPaintLayer(KisPaintDeviceSP device, QString layerName)
{
    KisLayerSP newLayer = new KisPaintLayer(view->image(),
                                            layerName,
                                            OPACITY_OPAQUE_U8,
                                            device);

    KisNodeSP parent = 0;
    KisLayerSP currentActiveLayer = view->activeLayer();

    if (currentActiveLayer) {
        parent = currentActiveLayer->parent();
    }

    void importAsPaintLayer(KisPaintDeviceSP device, QString layerName);
    void importAsTransparencyMask(KisPaintDeviceSP device);
};

QString KisImportCatcher::Private::prettyLayerName(QString layerName) const
{
    QString name = QFileInfo(path).fileName();
    QString fileName = !name.isEmpty() ? name : path;
    return layerName=="Background" ? fileName : layerName;
}

void KisImportCatcher::Private::importAsPaintLayer(KisPaintDeviceSP device, QString layerName)
{
    KisLayerSP newLayer = new KisPaintLayer(view->image(),
                                            layerName,
                                            OPACITY_OPAQUE_U8,
                                            device);

    KisNodeSP parent = 0;
    KisLayerSP currentActiveLayer = view->activeLayer();

    if (currentActiveLayer) {
        parent = currentActiveLayer->parent();
    }

    void importAsTransparencyMask(KisPaintDeviceSP device);
};

QString KisImportCatcher::Private::prettyLayerName(QString layerName) const
{
    QString name = QFileInfo(path).fileName();
    QString fileName = !name.isEmpty() ? name : path;
    return layerName=="Background" ? fileName : layerName;
}

void KisImportCatcher::Private::importAsPaintLayer(KisPaintDeviceSP device, QString layerName)
{
    KisLayerSP newLayer = new KisPaintLayer(view->image(),
                                            layerName,
                                            OPACITY_OPAQUE_U8,
                                            device);

    KisNodeSP parent = 0;
    KisLayerSP currentActiveLayer = view->activeLayer();

    if (currentActiveLayer) {
        parent = currentActiveLayer->parent();
    }

    : m_d(new Private)
{
    m_d->doc = KisPart::instance()->createDocument();
    m_d->view = view;
    m_d->path = path;
    m_d->layerType = layerType;

    connect(m_d->doc, SIGNAL(sigLoadingFinished()), this, SLOT(slotLoadingFinished()));
    bool result = m_d->doc->openPath(path, KisDocument::DontAddToRecent);

    if (!result) {
        deleteMyself();
    }
}

```

### The later fix (e1ae7c0c72407e3ad09bee602da89096e65a4563, 68 days later): KisImportCatcher: fix memory leak
```
e1ae7c0c72407e3ad09bee602da89096e65a4563
2023-02-21
KisImportCatcher: fix memory leak

CID 435610

Part-of: <https://invent.kde.org/graphics/krita/-/merge_requests/1755>


diff --git a/libs/ui/kis_import_catcher.cc b/libs/ui/kis_import_catcher.cc
index da786651be..e23ac2c032 100644
--- a/libs/ui/kis_import_catcher.cc
+++ b/libs/ui/kis_import_catcher.cc
@@ -94,13 +94,13 @@ void KisImportCatcher::slotLoadingFinished()
 
     if (importedImage && importedImage->bounds().isValid()) {
         if (m_d->layerType == "KisPaintLayer") {
             QStringList list;
             list << "KisLayer";
-            KoProperties *props = new KoProperties();
+            KoProperties props;
 
-            Q_FOREACH(KisNodeSP node, importedImage->rootLayer()->childNodes(list, *props)) {
+            Q_FOREACH(KisNodeSP node, importedImage->rootLayer()->childNodes(list, props)) {
                 // we need to pass a copied device to make sure it is not reset
                 // on image's destruction
                 KisPaintDeviceSP dev = new KisPaintDevice(*node->projection());
                 adaptClipToImageColorSpace(dev, m_d->view->image());
                 m_d->importAsPaintLayer(dev, m_d->prettyLayerName(node->name()));

```


## base: 7ce3590:KoSvgTextProperties.cpp

commit 7ce35908890cc5641b1fdb39401209ce35cd258a (2022-05-14): Implement text-decoration color and style.
file: libs/flake/text/KoSvgTextProperties.cpp

### The change
```
diff --git a/libs/flake/text/KoSvgTextProperties.cpp b/libs/flake/text/KoSvgTextProperties.cpp
index 6a3e7b830d..c0cf624f4a 100644
--- a/libs/flake/text/KoSvgTextProperties.cpp
+++ b/libs/flake/text/KoSvgTextProperties.cpp
@@ -64,61 +64,62 @@ QVariant KoSvgTextProperties::property(KoSvgTextProperties::PropertyId id, const
 }
 
 void KoSvgTextProperties::removeProperty(KoSvgTextProperties::PropertyId id)
 {
     m_d->properties.remove(id);
 }
 
 QVariant KoSvgTextProperties::propertyOrDefault(KoSvgTextProperties::PropertyId id) const
 {
     QVariant value = m_d->properties.value(id);
     if (value.isNull()) {
         value = defaultProperties().property(id);
     }
     return value;
 }
 
 QList<KoSvgTextProperties::PropertyId> KoSvgTextProperties::properties() const
 {
     return m_d->properties.keys();
 }
 
 bool KoSvgTextProperties::isEmpty() const
 {
     return m_d->properties.isEmpty();
 }
 
 
 bool KoSvgTextProperties::Private::isInheritable(PropertyId id) {
     return id != UnicodeBidiId && id != AlignmentBaselineId
         && id != BaselineShiftModeId && id != BaselineShiftValueId
-        && id != FontFeatureSettingsId;
+        && id != FontFeatureSettingsId && id != TextDecorationLineId
+        && id != TextDecorationColorId && id != TextDecorationStyleId;
 }
 
 void KoSvgTextProperties::resetNonInheritableToDefault()
 {
     auto it = m_d->properties.begin();
     for (; it != m_d->properties.end(); ++it) {
         if (!m_d->isInheritable(it.key())) {
             it.value() = defaultProperties().property(it.key());
         }
     }
 }
 
 void KoSvgTextProperties::inheritFrom(const KoSvgTextProperties &parentProperties)
 {
     auto it = parentProperties.m_d->properties.constBegin();
     for (; it != parentProperties.m_d->properties.constEnd(); ++it) {
         if (!hasProperty(it.key()) && m_d->isInheritable(it.key())) {
             setProperty(it.key(), it.value());
         }
     }
 }
 
 bool KoSvgTextProperties::inheritsProperty(KoSvgTextProperties::PropertyId id, const KoSvgTextProperties &parentProperties) const
 {
     return !hasProperty(id) || parentProperties.property(id) == property(id);
 }
 
 KoSvgTextProperties KoSvgTextProperties::ownProperties(const KoSvgTextProperties &parentProperties) const
 {
     KoSvgTextProperties result;
@@ -372,75 +373,130 @@ void KoSvgTextProperties::parseSvgTextAttribute(const SvgLoadingContext &context
                                        propertyOrDefault(FontWeightId).toInt());
 
             weight = it != svgFontWeights.end() ? *it : svgFontWeights.back();
         } else if (value == "lighter") {
             auto it = std::upper_bound(svgFontWeights.rbegin(),
                                        svgFontWeights.rend(),
                                        propertyOrDefault(FontWeightId).toInt(),
                                        std::greater<int>());
 
             weight = it != svgFontWeights.rend() ? *it : svgFontWeights.front();
         } else {
             bool ok = false;
 
             // try to read numerical weight value
             int parsed = value.toInt(&ok, 10);
             if (ok) {
                 weight = qBound(0, parsed, 1000);
             }
         }
 
         setProperty(FontWeightId, weight);
 
     } else if (command == "font-size") {
         const qreal pointSize = SvgUtil::parseUnitY(context.currentGC(), value);
         if (pointSize > 0.0) {
             setProperty(FontSizeId, pointSize);
         }
     } else if (command == "font-size-adjust") {
         setProperty(FontSizeAdjustId, KoSvgText::fromAutoValue(KoSvgText::parseAutoValueY(value, context, "none")));
 
-    } else if (command == "text-decoration") {
+    } else if (command == "text-decoration" || command == "text-decoration-line"
+               || command == "text-decoration-style"
+               || command == "text-decoration-color"
+               || command == "text-decoration-position") {
         using namespace KoSvgText;
-        TextDecorations deco = DecorationNone;
+        TextDecorations deco = propertyOrDefault(TextDecorationLineId)
+                                   .value<KoSvgText::TextDecorations>();
+        TextDecorationStyle style = TextDecorationStyle(
+            propertyOrDefault(TextDecorationStyleId).toInt());
+        TextDecorationUnderlinePosition underlinePosH =
+            TextDecorationUnderlinePosition(
+                propertyOrDefault(TextDecorationPositionHorizontalId).toInt());
+        ;
+        TextDecorationUnderlinePosition underlinePosV =
+            TextDecorationUnderlinePosition(
+                propertyOrDefault(TextDecorationPositionVerticalId).toInt());
+        ;
+        QColor textDecorationColor =
+            propertyOrDefault(TextDecorationStyleId).value<QColor>();
+        qDebug() << "default color" << textDecorationColor;
 
         Q_FOREACH (const QString &param, value.split(' ', QString::SkipEmptyParts)) {
             if (param == "line-through") {
                 deco |= DecorationLineThrough;
             } else if (param == "underline") {
                 deco |= DecorationUnderline;
             } else if (param == "overline") {
                 deco |= DecorationOverline;
+            } else if (param == "solid") {
+                style = Solid;
+            } else if (param == "double") {
+                style = Double;
+            } else if (param == "dotted") {
+                style = Dotted;
+            } else if (param == "dashed") {
+                style = Dashed;
+            } else if (param == "wavy") {
+                style = Wavy;
+            } else if (param == "auto") {
+                underlinePosH = UnderlineAuto;
+            } else if (param == "under") {
+                underlinePosH = UnderlineUnder;
+            } else if (param == "left") {
+                underlinePosV = UnderlineLeft;
+            } else if (param == "auto") {
+                underlinePosV = UnderlineRight;
+            } else if (QColor::isValidColor(param)) {
+                qDebug() << "parsed color" << param << QColor(param);
+                // TODO: Convert to KoColor::fromSvg11.
+                textDecorationColor = QColor(param);
             }
         }
 
-        setProperty(TextDecorationId, QVariant::fromValue(deco));
+        if (command == "text-decoration" || command == "text-decoration-line") {
+            setProperty(TextDecorationLineId, QVariant::fromValue(deco));
+        }
+        if (command == "text-decoration"
+            || command == "text-decoration-style") {
+            setProperty(TextDecorationStyleId, style);
+        }
+        if (command == "text-decoration"
+            || command == "text-decoration-color") {
+            setProperty(TextDecorationColorId,
+                        QVariant::fromValue(textDecorationColor));
+        }
+        if (command == "text-decoration"
+            || command == "text-decoration-underline-position") {
+            setProperty(TextDecorationPositionHorizontalId, underlinePosH);
+            setProperty(TextDecorationPositionVerticalId, underlinePosV);
+        }
 
     } else if (command == "xml:lang") {
         setProperty(TextLanguage, value);
     } else {
         qFatal("FATAL: Unknown SVG property: %s = %s", command.toUtf8().data(), value.toUtf8().data());
     }
 }
 
 QMap<QString, QString> KoSvgTextProperties::convertToSvgTextAttributes() const
 {
     using namespace KoSvgText;
 
     QMap<QString, QString> result;
 
     if (hasProperty(WritingModeId)) {
         result.insert("writing-mode", writeWritingMode(WritingMode(property(WritingModeId).toInt())));
     }
 
     if (hasProperty(GlyphOrientationVerticalId)) {
         result.insert("glyph-orientation-vertical", writeAutoValue(property(GlyphOrientationVerticalId).value<AutoValue>()));
     }
 
     if (hasProperty(GlyphOrientationHorizontalId)) {
         result.insert("glyph-orientation-horizontal", writeAutoValue(property(GlyphOrientationHorizontalId).value<AutoValue>()));
     }
 
     if (hasProperty(DirectionId)) {
         result.insert("direction", writeDirection(Direction(property(DirectionId).toInt())));
     }
 
@@ -532,118 +588,172 @@ QMap<QString, QString> KoSvgTextProperties::convertToSvgTextAttributes() const
 
     if (hasProperty(FontStretchId)) {
         const int stretch = property(FontStretchId).toInt();
 
         static const std::vector<int> fontStretches = {50, 62, 75, 87, 100, 112, 125, 150, 200};
         static const std::vector<QString> fontStretchNames =
             {"ultra-condensed","extra-condensed","condensed","semi-condensed",
              "normal",
              "semi-expanded","expanded","extra-expanded","ultra-expanded"};
 
         auto it = std::lower_bound(fontStretches.begin(), fontStretches.end(), stretch);
         if (it != fontStretches.end()) {
             result.insert("font-stretch", fontStretchNames[it - fontStretches.begin()]);
         }
     }
 
     if (hasProperty(FontWeightId)) {
         result.insert("font-weight",
                       KisDomUtils::toString(property(FontWeightId).toInt()));
     }
 
     if (hasProperty(FontSizeId)) {
         const qreal size = property(FontSizeId).toReal();
         result.insert("font-size", KisDomUtils::toString(size));
     }
 
     if (hasProperty(FontSizeAdjustId)) {
         result.insert("font-size-adjust", writeAutoValue(property(FontSizeAdjustId).value<AutoValue>()));
     }
 
-    if (hasProperty(TextDecorationId)) {
-        using namespace KoSvgText;
-        TextDecorations deco = property(TextDecorationId).value<TextDecorations>();
-
-        QStringList decoStrings;
+    QStringList decoStrings;
+    if (hasProperty(TextDecorationLineId)) {
+        TextDecorations deco =
+            property(TextDecorationLineId).value<TextDecorations>();
 
         if (deco & DecorationUnderline) {
             decoStrings.append("underline");
         }
 
         if (deco & DecorationOverline) {
             decoStrings.append("overline");
         }
 
         if (deco & DecorationLineThrough) {
             decoStrings.append("line-through");
         }
-
+    }
+    if (hasProperty(TextDecorationStyleId)) {
+        TextDecorationStyle style =
+            TextDecorationStyle(property(TextDecorationStyleId).toInt());
+
+        if (style == Solid) {
+            decoStrings.append("solid");
+        } else if (style == Double) {
+            decoStrings.append("double");
+        } else if (style == Dotted) {
+            decoStrings.append("dotted");
+        } else if (style == Dashed) {
+            decoStrings.append("dashed");
+        } else if (style == Wavy) {
+            decoStrings.append("wavy");
+        }
+    }
+    if (hasProperty(TextDecorationColorId)) {
+        QColor color = property(TextDecorationColorId).value<QColor>();
+        if (color.isValid()) {
+            decoStrings.append(color.name());
+        }
+    }
+    if (!decoStrings.isEmpty()) {
         result.insert("text-decoration", decoStrings.join(' '));
     }
+
+    QStringList decoPositionStrings;
+    if (hasProperty(TextDecorationPositionHorizontalId)) {
+        TextDecorationUnderlinePosition pos = TextDecorationUnderlinePosition(
+            property(TextDecorationPositionHorizontalId).toInt());
+        if (pos == UnderlineAuto) {
+            decoPositionStrings.append("auto");
+        } else if (pos == UnderlineUnder) {
+            decoPositionStrings.append("under");
+        } else if (pos == UnderlineLeft) {
+            decoPositionStrings.append("left");
+        } else if (pos == UnderlineRight) {
+            decoPositionStrings.append("right");
+        }
+    }
+    if (hasProperty(TextDecorationPositionVerticalId)) {
+        TextDecorationUnderlinePosition pos = TextDecorationUnderlinePosition(
+            property(TextDecorationPositionVerticalId).toInt());
+        if (pos == UnderlineAuto) {
+            decoPositionStrings.append("auto");
+        } else if (pos == UnderlineUnder) {
+            decoPositionStrings.append("under");
+        } else if (pos == UnderlineLeft) {
+            decoPositionStrings.append("left");
+        } else if (pos == UnderlineRight) {
+            decoPositionStrings.append("right");
+        }
+    }
+    if (!decoPositionStrings.isEmpty()) {
+        result.insert("text-decoration-position",
+                      decoPositionStrings.join(' '));
+    }
     if (hasProperty(TextLanguage)) {
         result.insert("xml:lang", property(TextLanguage).toString());
     }
 
     return result;
 }
 
 QFont KoSvgTextProperties::generateFont() const
 {
     QString fontFamily;
 
     QStringList familiesList =
         propertyOrDefault(KoSvgTextProperties::FontFamiliesId).toStringList();
     if (!familiesList.isEmpty()) {
         fontFamily = familiesList.first();
     }
     const QFont::Style style =
         QFont::Style(propertyOrDefault(KoSvgTextProperties::FontStyleId).toInt());
 
     // for rounding see a comment below!
     QFont font(fontFamily
                , qRound(propertyOrDefault(KoSvgTextProperties::FontSizeId).toReal())
                , propertyOrDefault(KoSvgTextProperties::FontWeightId).toInt()
                , style != QFont::StyleNormal);
     font.setStyle(style);
 
     /**
      * The constructor of QFont cannot accept fractional font size, so we pass
      * a rounded one to it and set the correct one later on
      */
     font.setPointSizeF(propertyOrDefault(KoSvgTextProperties::FontSizeId).toReal());
 
     font.setStretch(propertyOrDefault(KoSvgTextProperties::FontStretchId).toInt());
 
     using namespace KoSvgText;
 
     TextDecorations deco =
-        propertyOrDefault(KoSvgTextProperties::TextDecorationId)
+        propertyOrDefault(KoSvgTextProperties::TextDecorationLineId)
             .value<KoSvgText::TextDecorations>();
 
     font.setStrikeOut(deco & DecorationLineThrough);
     font.setUnderline(deco & DecorationUnderline);
     font.setOverline(deco & DecorationOverline);
 
     struct FakePaintDevice : public QPaintDevice
     {
         QPaintEngine *paintEngine() const override {
             return nullptr;
         }
 
         int metric(QPaintDevice::PaintDeviceMetric metric) const override {
 
             if (metric == QPaintDevice::PdmDpiX || metric == QPaintDevice::PdmDpiY) {
                 return 72;
             }
 
 
             return QPaintDevice::metric(metric);
         }
     };
 
     // paint device is used only to initialize DPI, so
     // we can delete it right after creation of the font
     FakePaintDevice fake72DpiPaintDevice;
     return QFont(font, &fake72DpiPaintDevice);
 }
 
 QStringList
@@ -916,36 +1026,45 @@ const KoSvgTextProperties &KoSvgTextProperties::defaultProperties()
         s_defaultProperties->setProperty(GlyphOrientationVerticalId, fromAutoValue(AutoValue()));
         s_defaultProperties->setProperty(GlyphOrientationHorizontalId, fromAutoValue(AutoValue()));
         s_defaultProperties->setProperty(LetterSpacingId, fromAutoValue(AutoValue()));
         s_defaultProperties->setProperty(WordSpacingId, fromAutoValue(AutoValue()));
 
         QFont font;
 
         s_defaultProperties->setProperty(FontFamiliesId, font.family());
         s_defaultProperties->setProperty(FontStyleId, font.style());
         s_defaultProperties->setProperty(FontStretchId, 100);
         s_defaultProperties->setProperty(FontWeightId, 400);
         s_defaultProperties->setProperty(FontSizeId, font.pointSizeF());
         s_defaultProperties->setProperty(FontSizeAdjustId, fromAutoValue(AutoValue()));
 
         {
             using namespace KoSvgText;
             TextDecorations deco = DecorationNone;
 
             if (font.underline()) {
                 deco |= DecorationUnderline;
             }
 
             if (font.strikeOut()) {
                 deco |= DecorationLineThrough;
             }
 
             if (font.overline()) {
                 deco |= DecorationOverline;
             }
 
-            s_defaultProperties->setProperty(TextDecorationId, QVariant::fromValue(deco));
+            s_defaultProperties->setProperty(TextDecorationLineId,
+                                             QVariant::fromValue(deco));
+            s_defaultProperties->setProperty(TextDecorationPositionHorizontalId,
+                                             UnderlineAuto);
+            s_defaultProperties->setProperty(TextDecorationPositionVerticalId,
+                                             UnderlineAuto);
+            s_defaultProperties->setProperty(
+                TextDecorationColorId,
+                QVariant::fromValue(Qt::transparent));
+            s_defaultProperties->setProperty(TextDecorationStyleId, Solid);
         }
     }
     return *s_defaultProperties;
 }
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    : m_d(new Private)
{
    m_d->properties = rhs.m_d->properties;
}

        else if (value == "bolder") {
            auto it = std::upper_bound(svgFontWeights.begin(),
                                       svgFontWeights.end(),
                                       propertyOrDefault(FontWeightId).toInt());

            weight = it != svgFontWeights.end() ? *it : svgFontWeights.back();
        } else if (value == "lighter") {
            auto it = std::upper_bound(svgFontWeights.rbegin(),
                                       svgFontWeights.rend(),
                                       propertyOrDefault(FontWeightId).toInt(),
                                       std::greater<int>());

            weight = it != svgFontWeights.rend() ? *it : svgFontWeights.front();
        } else {
            bool ok = false;

            // try to read numerical weight value
            int parsed = value.toInt(&ok, 10);
            if (ok) {
                weight = qBound(0, parsed, 1000);
            }
        }

    QFont font(fontFamily
               , qRound(propertyOrDefault(KoSvgTextProperties::FontSizeId).toReal())
               , propertyOrDefault(KoSvgTextProperties::FontWeightId).toInt()
               , style != QFont::StyleNormal);
    font.setStyle(style);

    /**
     * The constructor of QFont cannot accept fractional font size, so we pass
     * a rounded one to it and set the correct one later on
     */
    font.setPointSizeF(propertyOrDefault(KoSvgTextProperties::FontSizeId).toReal());

    font.setStretch(propertyOrDefault(KoSvgTextProperties::FontStretchId).toInt());

    using namespace KoSvgText;

    TextDecorations deco =
        propertyOrDefault(KoSvgTextProperties::TextDecorationLineId)
            .value<KoSvgText::TextDecorations>();

    font.setStrikeOut(deco & DecorationLineThrough);
    font.setUnderline(deco & DecorationUnderline);
    font.setOverline(deco & DecorationOverline);

    struct FakePaintDevice : public QPaintDevice
    {
        QPaintEngine *paintEngine() const override {
            return nullptr;
        }

        int metric(QPaintDevice::PaintDeviceMetric metric) const override {

            if (metric == QPaintDevice::PdmDpiX || metric == QPaintDevice::PdmDpiY) {
                return 72;
            }


            return QPaintDevice::metric(metric);
        }
    };

```

### The later fix (b4f22ac5d8f49272a6fda68e1dcfdae6f872165f, 5 days later): Fix css text-decoration typo.
```
b4f22ac5d8f49272a6fda68e1dcfdae6f872165f
2022-05-19
Fix css text-decoration typo.



diff --git a/libs/flake/text/KoSvgTextProperties.cpp b/libs/flake/text/KoSvgTextProperties.cpp
index cb79c5060e..51c1d59cf5 100644
--- a/libs/flake/text/KoSvgTextProperties.cpp
+++ b/libs/flake/text/KoSvgTextProperties.cpp
@@ -464,11 +464,11 @@ void KoSvgTextProperties::parseSvgTextAttribute(const SvgLoadingContext &context
             || command == "text-decoration-color") {
             setProperty(TextDecorationColorId,
                         QVariant::fromValue(textDecorationColor));
         }
         if (command == "text-decoration"
-            || command == "text-decoration-underline-position") {
+            || command == "text-decoration-position") {
             setProperty(TextDecorationPositionHorizontalId, underlinePosH);
             setProperty(TextDecorationPositionVerticalId, underlinePosV);
         }
 
     } else if (command == "xml:lang") {

```


## base: ad0a520:KoParagStyle.cpp

commit ad0a5204b3f34f19310af79500fb41c30727cb33 (2006-04-14): make it compile
file: libs/kotext/KoParagStyle.cpp

### The change
```
diff --git a/libs/kotext/KoParagStyle.cpp b/libs/kotext/KoParagStyle.cpp
index adce569c3d..111c16670b 100644
--- a/libs/kotext/KoParagStyle.cpp
+++ b/libs/kotext/KoParagStyle.cpp
@@ -1,60 +1,59 @@
 /* This file is part of the KDE project
    Copyright (C) 2001-2005 David Faure <faure@kde.org>
 
    This library is free software; you can redistribute it and/or
    modify it under the terms of the GNU Library General Public
    License version 2 as published by the Free Software Foundation.
 
    This library is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
    Library General Public License for more details.
 
    You should have received a copy of the GNU Library General Public License
    along with this library; see the file COPYING.LIB.  If not, write to
    the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor,
    Boston, MA 02110-1301, USA.
 */
 
 #include "KoParagStyle.h"
 #include "KoOasisContext.h"
 #include "KoParagCounter.h"
 
 #include <KoGenStyles.h>
 #include <KoXmlWriter.h>
 #include <KoXmlNS.h>
 
 #include <kdebug.h>
 #include <klocale.h>
 
-#include <qdom.h>
 
 KoCharStyle::KoCharStyle( const QString & name )
     : KoUserStyle( name )
 {
 }
 
 const KoTextFormat & KoCharStyle::format() const
 {
     return m_format;
 }
 
 KoTextFormat & KoCharStyle::format()
 {
     return m_format;
 }
 
 ///////////////////////////
 
 KoParagStyle::KoParagStyle( const QString & name )
     : KoCharStyle( name )
 {
     m_followingStyle = this;
 
     // This way, KoTextParag::setParagLayout also sets the style pointer, to this style
     m_paragLayout.style = this;
     m_parentStyle = 0L;
     m_inheritedParagLayoutFlag = 0;
     m_inheritedFormatFlag = 0;
     m_bOutline = false;
 }
@@ -87,61 +86,61 @@ void KoParagStyle::setFollowingStyle( KoParagStyle *fst )
 }
 
 void KoParagStyle::saveStyle( QDomElement & parentElem )
 {
     m_paragLayout.saveParagLayout( parentElem, m_paragLayout.alignment );
 
     if ( followingStyle() )
     {
         QDomElement element = parentElem.ownerDocument().createElement( "FOLLOWING" );
         parentElem.appendChild( element );
         element.setAttribute( "name", followingStyle()->displayName() );
     }
     // TODO save parent style, and inherited flags.
 
     parentElem.setAttribute( "outline", m_bOutline ? "true" : "false" );
 }
 
 void KoParagStyle::loadStyle( QDomElement & parentElem, int docVersion )
 {
     KoParagLayout layout;
     KoParagLayout::loadParagLayout( layout, parentElem, docVersion );
 
     // This way, KoTextParag::setParagLayout also sets the style pointer, to this style
     layout.style = this;
     m_paragLayout = layout;
 
     // Load name
     QDomElement nameElem = parentElem.namedItem("NAME").toElement();
     if ( !nameElem.isNull() ) {
         m_name = nameElem.attribute("value");
-        m_displayName = i18n( "Style name", m_name.toUtf8() );
+        m_displayName = i18n( "Style name", m_name );
     } else
         kWarning() << "No NAME tag in LAYOUT -> no name for this style!" << endl;
 
     // The followingStyle stuff has to be done after loading all styles.
 
     m_bOutline = parentElem.attribute( "outline" ) == "true";
 }
 
 void KoParagStyle::loadStyle( QDomElement & styleElem, KoOasisContext& context )
 {
     // Load name
     m_name = styleElem.attributeNS( KoXmlNS::style, "name", QString::null );
     m_displayName = styleElem.attributeNS( KoXmlNS::style, "display-name", QString::null );
     if ( m_displayName.isEmpty() )
         m_displayName = m_name;
 
     // OOo hack
     //m_bOutline = m_name.startsWith( "Heading" );
     // real OASIS solution:
     m_bOutline = styleElem.hasAttributeNS( KoXmlNS::style, "default-outline-level" );
 
     context.styleStack().save();
     context.addStyles( &styleElem, "paragraph" ); // Load all parents - only because we don't support inheritance.
     KoParagLayout layout;
     KoParagLayout::loadOasisParagLayout( layout, context );
 
     // loadOasisParagLayout doesn't load the counter. It's modelled differently for parags and for styles.
     int level = 0;
     bool listOK = false;
     const QString listStyleName = styleElem.attributeNS( KoXmlNS::style, "list-style-name", QString::null );
@@ -193,61 +192,61 @@ QString KoParagStyle::saveStyle( KoGenStyles& genStyles, int styleType, const QS
 
     gs.addAttribute( "style:display-name", m_displayName );
     if ( m_paragLayout.counter ) {
         if ( m_bOutline )
             gs.addAttribute( "style:default-outline-level", (int)m_paragLayout.counter->depth() + 1 );
         else if ( m_paragLayout.counter->depth() )
             // ### kword-specific attribute, see loadOasis
             gs.addAttribute( "style:default-level", (int)m_paragLayout.counter->depth() + 1 );
 
         if ( m_paragLayout.counter->numbering() != KoParagCounter::NUM_NONE &&
              m_paragLayout.counter->style() != KoParagCounter::STYLE_NONE )
         {
             KoGenStyle listStyle( KoGenStyle::STYLE_LIST /*, no family*/ );
             m_paragLayout.counter->saveOasis( listStyle, true );
             // This display-name will probably look nicer in OO, but this also means
             // no re-use possible between list styles...
             listStyle.addAttribute( "style:display-name",
                                     i18n( "Numbering Style for %1" ).arg( m_displayName ) );
 
             QString autoListStyleName = genStyles.lookup( listStyle, "L", KoGenStyles::ForceNumbering );
             gs.addAttribute( "style:list-style-name", autoListStyleName );
         }
     }
 
     m_paragLayout.saveOasis( gs, context, true );
 
     m_format.save( gs, context );
 
     // try to preserve existing internal name, if it looks adequate (no spaces)
     // ## TODO: check XML-Schemacs NCName conformity
-    bool nameIsConform = !m_name.isEmpty() && m_name.find( ' ' ) == -1;
+    bool nameIsConform = !m_name.isEmpty() && !m_name.contains( ' ' );
     QString newName;
     if ( nameIsConform )
         newName = genStyles.lookup( gs, m_name, KoGenStyles::DontForceNumbering );
     else
         newName = genStyles.lookup( gs, "U", KoGenStyles::ForceNumbering );
     const_cast<KoParagStyle*>( this )->m_name = newName;
     return m_name;
 }
 
 const KoParagLayout & KoParagStyle::paragLayout() const
 {
     return m_paragLayout;
 }
 
 KoParagLayout & KoParagStyle::paragLayout()
 {
     return m_paragLayout;
 }
 
 void KoParagStyle::propagateChanges( int paragLayoutFlag, int /*formatFlag*/ )
 {
     if ( !m_parentStyle )
         return;
     if ( !(paragLayoutFlag & KoParagLayout::Alignment) )
         m_paragLayout.alignment = m_parentStyle->paragLayout().alignment;
     if ( !(paragLayoutFlag & KoParagLayout::Margins) )
         for ( int i = 0 ; i < 5 ; ++i )
             m_paragLayout.margins[i] = m_parentStyle->paragLayout().margins[i];
     if ( !(paragLayoutFlag & KoParagLayout::LineSpacing) )
     {


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    : KoCharStyle( rhs)
{
    *this = rhs;
}

            KoGenStyle listStyle( KoGenStyle::STYLE_LIST /*, no family*/ );
            m_paragLayout.counter->saveOasis( listStyle, true );
            // This display-name will probably look nicer in OO, but this also means
            // no re-use possible between list styles...
            listStyle.addAttribute( "style:display-name",
                                    i18n( "Numbering Style for %1" ).arg( m_displayName ) );

            QString autoListStyleName = genStyles.lookup( listStyle, "L", KoGenStyles::ForceNumbering );
            gs.addAttribute( "style:list-style-name", autoListStyleName );
        }
    }

    m_paragLayout.saveOasis( gs, context, true );

    m_format.save( gs, context );

    // try to preserve existing internal name, if it looks adequate (no spaces)
    // ## TODO: check XML-Schemacs NCName conformity
    bool nameIsConform = !m_name.isEmpty() && !m_name.contains( ' ' );
    QString newName;
    if ( nameIsConform )
        newName = genStyles.lookup( gs, m_name, KoGenStyles::DontForceNumbering );
    else
        newName = genStyles.lookup( gs, "U", KoGenStyles::ForceNumbering );
    const_cast<KoParagStyle*>( this )->m_name = newName;
    return m_name;
}

const KoParagLayout & KoParagStyle::paragLayout() const
{
    return m_paragLayout;
}

KoParagLayout & KoParagStyle::paragLayout()
{
    return m_paragLayout;
}

void KoParagStyle::propagateChanges( int paragLayoutFlag, int /*formatFlag*/ )
{
    if ( !m_parentStyle )
        return;
    if ( !(paragLayoutFlag & KoParagLayout::Alignment) )
        m_paragLayout.alignment = m_parentStyle->paragLayout().alignment;
    if ( !(paragLayoutFlag & KoParagLayout::Margins) )
        for ( int i = 0 ; i < 5 ; ++i )
            m_paragLayout.margins[i] = m_parentStyle->paragLayout().margins[i];
    if ( !(paragLayoutFlag & KoParagLayout::LineSpacing) )
    {
        m_paragLayout.setLineSpacingValue(m_parentStyle->paragLayout().lineSpacingValue());
        m_paragLayout.lineSpacingType = m_parentStyle->paragLayout().lineSpacingType;
    }
    if ( !(paragLayoutFlag & KoParagLayout::Borders) )
    {
        m_paragLayout.leftBorder = m_parentStyle->paragLayout().leftBorder;
        m_paragLayout.rightBorder = m_parentStyle->paragLayout().rightBorder;
        m_paragLayout.topBorder = m_parentStyle->paragLayout().topBorder;
        m_paragLayout.bottomBorder = m_parentStyle->paragLayout().bottomBorder;
        m_paragLayout.joinBorder = m_parentStyle->paragLayout().joinBorder;
    }
    if ( !(paragLayoutFlag & KoParagLayout::BulletNumber) )
        m_paragLayout.counter = m_parentStyle->paragLayout().counter;
    if ( !(paragLayoutFlag & KoParagLayout::Tabulator) )
        m_paragLayout.setTabList(m_parentStyle->paragLayout().tabList());
#if 0
    if ( paragLayoutFlag == KoParagLayout::All )
    {
        setDirection( static_cast<QChar::Direction>(layout.direction) );
        // Don't call applyStyle from here, it would overwrite any paragraph-specific settings
        setStyle( layout.style );
    }
#endif
    // TODO a flag for the "is outline" bool? Otherwise we have no way to inherit
    // that property (and possibly reset it).
}

void KoParagStyle::setOutline( bool b )
{
    m_bOutline = b;
}

```

### The later fix (34e316ba2e815cc93708075a04259f9d94fad23d, 42 days later): Ported KoUserStyle to qtestlib - and caught a regression due to i18n vs i18nc. Cool ;)
```
34e316ba2e815cc93708075a04259f9d94fad23d
2006-05-26
Ported KoUserStyle to qtestlib - and caught a regression due to i18n vs i18nc. Cool ;)

svn path=/trunk/koffice/; revision=545023


diff --git a/libs/kotext/KoParagStyle.cpp b/libs/kotext/KoParagStyle.cpp
index c7394db35c..bf8d997488 100644
--- a/libs/kotext/KoParagStyle.cpp
+++ b/libs/kotext/KoParagStyle.cpp
@@ -111,11 +111,11 @@ void KoParagStyle::loadStyle( QDomElement & parentElem, int docVersion )
 
     // Load name
     QDomElement nameElem = parentElem.namedItem("NAME").toElement();
     if ( !nameElem.isNull() ) {
         m_name = nameElem.attribute("value");
-        m_displayName = i18n( "Style name", m_name );
+        m_displayName = i18nc( "Style name", m_name.toUtf8() );
     } else
         kWarning() << "No NAME tag in LAYOUT -> no name for this style!" << endl;
 
     // The followingStyle stuff has to be done after loading all styles.
 

```


## base: 8db97e0:kis_tile_hash_table2.h

commit 8db97e0ab86bfa1d77822f0a64be68fbbee88590 (2018-06-14): Minor changed.
file: libs/image/tiles3/kis_tile_hash_table2.h

### The change
```
diff --git a/libs/image/tiles3/kis_tile_hash_table2.h b/libs/image/tiles3/kis_tile_hash_table2.h
index 557622e670..c97a426813 100644
--- a/libs/image/tiles3/kis_tile_hash_table2.h
+++ b/libs/image/tiles3/kis_tile_hash_table2.h
@@ -11,116 +11,125 @@
 
 template <class T>
 class KisTileHashTableTraits2
 {
     static constexpr bool isInherited = std::is_convertible<T*, KisShared*>::value;
     Q_STATIC_ASSERT_X(isInherited, "Template must inherit KisShared");
 
 public:
     typedef T TileType;
     typedef KisSharedPtr<T> TileTypeSP;
     typedef KisWeakSharedPtr<T> TileTypeWSP;
 
     KisTileHashTableTraits2();
     KisTileHashTableTraits2(KisMementoManager *mm);
     KisTileHashTableTraits2(const KisTileHashTableTraits2<T> &ht, KisMementoManager *mm);
     ~KisTileHashTableTraits2();
 
     TileTypeSP insert(quint32 key, TileTypeSP value)
     {
         m_rawPointerUsers.fetchAndAddRelaxed(1);
         TileTypeSP::ref(&value, value.data());
         TileType *result = m_map.assign(key, value.data());
 
         if (result) {
             MemoryReclaimer *tmp = new MemoryReclaimer(result);
             m_map.getGC().enqueue(&MemoryReclaimer::destroy, tmp);
         } else {
             m_numTiles.fetchAndAddRelaxed(1);
         }
 
-        TileTypeSP ptr(result);
         m_rawPointerUsers.fetchAndSubRelaxed(1);
-        return ptr;
+        return TileTypeSP(result);
     }
 
     TileTypeSP erase(quint32 key)
     {
         m_rawPointerUsers.fetchAndAddRelaxed(1);
         TileType *result = m_map.erase(key);
         TileTypeSP ptr(result);
 
         if (result) {
             m_numTiles.fetchAndSubRelaxed(1);
             MemoryReclaimer *tmp = new MemoryReclaimer(result);
             m_map.getGC().enqueue(&MemoryReclaimer::destroy, tmp);
         }
 
-//        if (m_rawPointerUsers == 1) {
-//            m_map.getGC().update(m_context);
-//        }
+        if (m_rawPointerUsers == 1) {
+            m_map.getGC().update(m_context);
+        }
 
         m_rawPointerUsers.fetchAndSubRelaxed(1);
         return ptr;
     }
 
     TileTypeSP get(quint32 key)
     {
         m_rawPointerUsers.fetchAndAddRelaxed(1);
         TileTypeSP result(m_map.get(key));
+
+        if (m_rawPointerUsers == 1) {
+            m_map.getGC().update(m_context);
+        }
+
         m_rawPointerUsers.fetchAndSubRelaxed(1);
         return result;
     }
 
     TileTypeSP getLazy(quint32 key, TileTypeSP value, bool &newTile)
     {
         m_rawPointerUsers.fetchAndAddRelaxed(1);
         newTile = false;
         TileType *tile;
         typename ConcurrentMap<quint32, TileType*>::Mutator mutator = m_map.insertOrFind(key);
 
         if (!mutator.getValue()) {
             TileTypeSP::ref(&value, value.data());
             TileType *result = mutator.exchangeValue(value.data());
 
             if (result) {
                 MemoryReclaimer *tmp = new MemoryReclaimer(result);
                 m_map.getGC().enqueue(&MemoryReclaimer::destroy, tmp);
             } else {
                 m_numTiles.fetchAndAddRelaxed(1);
             }
 
+            newTile = true;
             tile = m_map.get(key);
         } else {
             tile = mutator.getValue();
         }
 
+        if (m_rawPointerUsers == 1) {
+            m_map.getGC().update(m_context);
+        }
+
         m_rawPointerUsers.fetchAndSubRelaxed(1);
         return TileTypeSP(tile);
     }
 
     bool isEmpty()
     {
         return !m_numTiles;
     }
 
     bool tileExists(qint32 col, qint32 row);
 
     /**
      * Returns a tile in position (col,row). If no tile exists,
      * returns null.
      * \param col column of the tile
      * \param row row of the tile
      */
     TileTypeSP getExistingTile(qint32 col, qint32 row);
 
     /**
      * Returns a tile in position (col,row). If no tile exists,
      * creates a new one, attaches it to the list and returns.
      * \param col column of the tile
      * \param row row of the tile
      * \param newTile out-parameter, returns true if a new tile
      *                was created
      */
     TileTypeSP getTileLazy(qint32 col, qint32 row, bool& newTile);
 
     /**


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        return TileTypeSP(result);
    }

    TileTypeSP erase(quint32 key)
    {
        m_rawPointerUsers.fetchAndAddRelaxed(1);
        TileType *result = m_map.erase(key);
        TileTypeSP ptr(result);

        if (result) {
            m_numTiles.fetchAndSubRelaxed(1);
            MemoryReclaimer *tmp = new MemoryReclaimer(result);
            m_map.getGC().enqueue(&MemoryReclaimer::destroy, tmp);
        }

        TileTypeSP ptr(result);

        if (result) {
            m_numTiles.fetchAndSubRelaxed(1);
            MemoryReclaimer *tmp = new MemoryReclaimer(result);
            m_map.getGC().enqueue(&MemoryReclaimer::destroy, tmp);
        }

        TileTypeSP result(m_map.get(key));

        if (m_rawPointerUsers == 1) {
            m_map.getGC().update(m_context);
        }

    TileTypeSP getLazy(quint32 key, TileTypeSP value, bool &newTile)
    {
        m_rawPointerUsers.fetchAndAddRelaxed(1);
        newTile = false;
        TileType *tile;
        typename ConcurrentMap<quint32, TileType*>::Mutator mutator = m_map.insertOrFind(key);

        if (!mutator.getValue()) {
            TileTypeSP::ref(&value, value.data());
            TileType *result = mutator.exchangeValue(value.data());

            if (result) {
                MemoryReclaimer *tmp = new MemoryReclaimer(result);
                m_map.getGC().enqueue(&MemoryReclaimer::destroy, tmp);
            } else {
                m_numTiles.fetchAndAddRelaxed(1);
            }

            newTile = true;
            tile = m_map.get(key);
        } else {
            tile = mutator.getValue();
        }

        if (m_rawPointerUsers == 1) {
            m_map.getGC().update(m_context);
        }

        m_rawPointerUsers.fetchAndSubRelaxed(1);
        return TileTypeSP(tile);
    }

```

### The later fix (9ba577afd2401235f9870afcbd0fb1f99f3af0ce, 5 days later): Fixed errors with zero KisChunk && KisTileData.
```
9ba577afd2401235f9870afcbd0fb1f99f3af0ce
2018-06-19
Fixed errors with zero KisChunk && KisTileData.

Implemented simple version of garbage collector.

Ref T8874


diff --git a/libs/image/tiles3/kis_tile_hash_table2.h b/libs/image/tiles3/kis_tile_hash_table2.h
index c97a426813..2c745dcf4e 100644
--- a/libs/image/tiles3/kis_tile_hash_table2.h
+++ b/libs/image/tiles3/kis_tile_hash_table2.h
@@ -3,12 +3,12 @@
 
 #include "kis_shared.h"
 #include "kis_shared_ptr.h"
 #include "3rdparty/lock_free_map/concurrent_map.h"
 
+#include "kis_lockless_stack.h"
 #include "kis_tile.h"
-
 #include <boost/functional/hash.hpp>
 
 template <class T>
 class KisTileHashTableTraits2
 {
@@ -25,93 +25,47 @@ public:
     KisTileHashTableTraits2(const KisTileHashTableTraits2<T> &ht, KisMementoManager *mm);
     ~KisTileHashTableTraits2();
 
     TileTypeSP insert(quint32 key, TileTypeSP value)
     {
-        m_rawPointerUsers.fetchAndAddRelaxed(1);
         TileTypeSP::ref(&value, value.data());
         TileType *result = m_map.assign(key, value.data());
 
         if (result) {
-            MemoryReclaimer *tmp = new MemoryReclaimer(result);
-            m_map.getGC().enqueue(&MemoryReclaimer::destroy, tmp);
+            m_map.getGC().enqueue(new MemoryReclaimer(result));
         } else {
             m_numTiles.fetchAndAddRelaxed(1);
         }
 
-        m_rawPointerUsers.fetchAndSubRelaxed(1);
+//        m_map.getGC().update();
         return TileTypeSP(result);
     }
 
     TileTypeSP erase(quint32 key)
     {
-        m_rawPointerUsers.fetchAndAddRelaxed(1);
         TileType *result = m_map.erase(key);
         TileTypeSP ptr(result);
 
         if (result) {
             m_numTiles.fetchAndSubRelaxed(1);
-            MemoryReclaimer *tmp = new MemoryReclaimer(result);
-            m_map.getGC().enqueue(&MemoryReclaimer::destroy, tmp);
-        }
-
-        if (m_rawPointerUsers == 1) {
-            m_map.getGC().update(m_context);
+            m_map.getGC().enqueue(new MemoryReclaimer(result));
         }
 
-        m_rawPointerUsers.fetchAndSubRelaxed(1);
+//        m_map.getGC().update();
         return ptr;
     }
 
     TileTypeSP get(quint32 key)
     {
-        m_rawPointerUsers.fetchAndAddRelaxed(1);
         TileTypeSP result(m_map.get(key));
-
-        if (m_rawPointerUsers == 1) {
-            m_map.getGC().update(m_context);
-        }
-
-        m_rawPointerUsers.fetchAndSubRelaxed(1);
+//        m_map.getGC().update();
         return result;
     }
 
-    TileTypeSP getLazy(quint32 key, TileTypeSP value, bool &newTile)
-    {
-        m_rawPointerUsers.fetchAndAddRelaxed(1);
-        newTile = false;
-        TileType *tile;
-        typename ConcurrentMap<quint32, TileType*>::Mutator mutator = m_map.insertOrFind(key);
-
-        if (!mutator.getValue()) {
-            TileTypeSP::ref(&value, value.data());
-            TileType *result = mutator.exchangeValue(value.data());
-
-            if (result) {
-                MemoryReclaimer *tmp = new MemoryReclaimer(result);
-                m_map.getGC().enqueue(&MemoryReclaimer::destroy, tmp);
-            } else {
-                m_numTiles.fetchAndAddRelaxed(1);
-            }
-
-            newTile = true;
-            tile = m_map.get(key);
-        } else {
-            tile = mutator.getValue();
-        }
-
-        if (m_rawPointerUsers == 1) {
-            m_map.getGC().update(m_context);
-        }
-
-        m_rawPointerUsers.fetchAndSubRelaxed(1);
-        return TileTypeSP(tile);
-    }
-
     bool isEmpty()
     {
-        return !m_numTiles;
+        return !m_numTiles.load();
     }
 
     bool tileExists(qint32 col, qint32 row);
 
     /**
@@ -148,15 +102,15 @@ public:
     bool deleteTile(qint32 col, qint32 row);
 
     void clear();
 
     void setDefaultTileData(KisTileData *defaultTileData);
-    KisTileData* defaultTileData() const;
+    KisTileData* defaultTileData();
 
     qint32 numTiles()
     {
-        return m_numTiles;
+        return m_numTiles.load();
     }
 
     void debugPrintInfo();
     void debugMaxListLength(qint32 &min, qint32 &max);
 
@@ -166,31 +120,26 @@ public:
     }
 
 private:
     static inline quint32 calculateHash(qint32 col, qint32 row);
 
-    struct MemoryReclaimer {
+    struct MemoryReclaimer : public Property {
         MemoryReclaimer(TileType *data) : d(data) {}
-        ~MemoryReclaimer() = default;
-
-        void destroy()
+        ~MemoryReclaimer()
         {
             TileTypeSP::deref(reinterpret_cast<TileTypeSP *>(this), d);
-            this->MemoryReclaimer::~MemoryReclaimer();
-            delete this;
         }
 
     private:
         TileType *d;
     };
 
 private:
     ConcurrentMap<quint32, TileType*> m_map;
-    QSBR::Context m_context;
-    QAtomicInt m_rawPointerUsers;
     QAtomicInt m_numTiles;
     QReadWriteLock m_rwLock;
+    KisLocklessStack<TileType*> m_stack;
 
     KisTileData *m_defaultTileData;
     KisMementoManager *m_mementoManager;
 };
 
@@ -212,11 +161,11 @@ public:
         m_iter.next();
     }
 
     TileTypeSP tile() const
     {
-        return m_iter.getValue();
+        return TileTypeSP(m_iter.getValue());
     }
 
     bool isDone() const
     {
         return !m_iter.isValid();
@@ -241,14 +190,12 @@ private:
     typename ConcurrentMap<quint32, TileType*>::Iterator m_iter;
 };
 
 template <class T>
 KisTileHashTableTraits2<T>::KisTileHashTableTraits2()
-    : m_rawPointerUsers(0), m_numTiles(0),
-      m_defaultTileData(0), m_mementoManager(0)
+    : m_numTiles(0), m_rwLock(QReadWriteLock::NonRecursive), m_defaultTileData(0), m_mementoManager(0)
 {
-    m_context = m_map.getGC().createContext();
 }
 
 template <class T>
 KisTileHashTableTraits2<T>::KisTileHashTableTraits2(KisMementoManager *mm)
     : KisTileHashTableTraits2()
@@ -269,12 +216,11 @@ KisTileHashTableTraits2<T>::KisTileHashTableTraits2(const KisTileHashTableTraits
 }
 
 template <class T>
 KisTileHashTableTraits2<T>::~KisTileHashTableTraits2()
 {
-    clear();
-    m_map.getGC().destroyContext(m_context);
+//    clear();
 }
 
 template<class T>
 bool KisTileHashTableTraits2<T>::tileExists(qint32 col, qint32 row)
 {
@@ -289,33 +235,52 @@ typename KisTileHashTableTraits2<T>::TileTypeSP KisTileHashTableTraits2<T>::getE
 }
 
 template <class T>
 typename KisTileHashTableTraits2<T>::TileTypeSP KisTileHashTableTraits2<T>::getTileLazy(qint32 col, qint32 row, bool &newTile)
 {
+    newTile = false;
     TileTypeSP tile;
-    {
-        QReadLocker guard(&m_rwLock);
-        tile = new TileType(col, row, m_defaultTileData, m_mementoManager);
-    }
     quint32 idx = calculateHash(col, row);
-    return getLazy(idx, tile, newTile);
+    typename ConcurrentMap<quint32, TileType*>::Mutator mutator = m_map.insertOrFind(idx);
+
+    if (!mutator.getValue()) {
+        {
+            QReadLocker guard(&m_rwLock);
+            tile = new TileType(col, row, m_defaultTileData, m_mementoManager);
+        }
+        TileTypeSP::ref(&tile, tile.data());
+        TileType *result = mutator.exchangeValue(tile.data());
+
+        if (result) {
+            m_map.getGC().enqueue(new MemoryReclaimer(result));
+        } else {
+            m_numTiles.fetchAndAddRelaxed(1);
+        }
+
+        newTile = true;
+        tile = m_map.get(idx);
+    } else {
+        tile = mutator.getValue();
+    }
+
+//    m_map.getGC().update();
+    return tile;
 }
 
 template <class T>
 typename KisTileHashTableTraits2<T>::TileTypeSP KisTileHashTableTraits2<T>::getReadOnlyTileLazy(qint32 col, qint32 row, bool &existingTile)
 {
-    m_rawPointerUsers.fetchAndAddRelaxed(1);
     quint32 idx = calculateHash(col, row);
     TileTypeSP tile(m_map.get(idx));
     existingTile = tile;
 
     if (!existingTile) {
         QReadLocker guard(&m_rwLock);
         tile = new TileType(col, row, m_defaultTileData, 0);
     }
 
-    m_rawPointerUsers.fetchAndSubRelaxed(1);
+//    m_map.getGC().update();
     return tile;
 }
 
 template <class T>
 void KisTileHashTableTraits2<T>::
[... fix diff cut ...]
```


## base: 205731b:kis_generator_layer.cpp

commit 205731b2aa5ab530cbd145cb32dac4796bac23a3 (2023-06-16): Fix loading PSD files with Input-class ICC profiles
file: libs/image/generator/kis_generator_layer.cpp

### The change
```
diff --git a/libs/image/generator/kis_generator_layer.cpp b/libs/image/generator/kis_generator_layer.cpp
index 9a894d07fe..0203f9126a 100644
--- a/libs/image/generator/kis_generator_layer.cpp
+++ b/libs/image/generator/kis_generator_layer.cpp
@@ -58,60 +58,70 @@ KisGeneratorLayer::KisGeneratorLayer(KisImageWSP image,
 KisGeneratorLayer::KisGeneratorLayer(const KisGeneratorLayer& rhs)
     : KisSelectionBasedLayer(rhs),
       m_d(new Private)
 {
     connect(&m_d->updateSignalCompressor, SIGNAL(timeout()), SLOT(slotDelayedStaticUpdate()));
 }
 
 KisGeneratorLayer::~KisGeneratorLayer()
 {
 }
 
 void KisGeneratorLayer::setFilter(KisFilterConfigurationSP filterConfig, bool checkCompareConfig)
 {
     setFilterWithoutUpdate(filterConfig, checkCompareConfig);
     m_d->updateSignalCompressor.start();
 }
 
 void KisGeneratorLayer::setFilterWithoutUpdate(KisFilterConfigurationSP filterConfig, bool checkCompareConfig)
 {
     if (filter().isNull() || (!checkCompareConfig || !filter()->compareTo(filterConfig.constData()))) {
         KisSelectionBasedLayer::setFilter(filterConfig);
         {
             QMutexLocker locker(&m_d->mutex);
             m_d->preparedRect = QRect();
         }
     }
 }
 
 void KisGeneratorLayer::slotDelayedStaticUpdate()
 {
+    /**
+     * Don't try to start a regeneration stroke while image
+     * is locked. It may happen on loading, when all necessary
+     * conversions are not yet finished.
+     */
+    if (image()->locked()) {
+        m_d->updateSignalCompressor.start();
+        return;
+    }
+
     /**
      * The mask might have been deleted from the layers stack in the
      * meanwhile. Just ignore the updates in the case.
      */
 
     KisLayerSP parentLayer(qobject_cast<KisLayer*>(parent().data()));
     if (!parentLayer) return;
 
     KisImageSP image = parentLayer->image();
 
     if (image) {
         if (!m_d->updateCookie) {
             this->update();
         } else {
             m_d->updateSignalCompressor.start();
         }
     }
 }
 
 void KisGeneratorLayer::requestUpdateJobsWithStroke(KisStrokeId strokeId, KisFilterConfigurationSP filterConfig)
 {
     QMutexLocker locker(&m_d->mutex);
     
     KisImageSP image = this->image().toStrongRef();
     const QRect updateRect = extent() | image->bounds();
 
     if (filterConfig != m_d->preparedForFilter) {
         locker.unlock();
         resetCacheWithoutUpdate();
         locker.relock();


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

            QMutexLocker locker(&m_d->mutex);
            m_d->preparedRect = QRect();
        }
    }
}

void KisGeneratorLayer::slotDelayedStaticUpdate()
{
    /**
     * Don't try to start a regeneration stroke while image
     * is locked. It may happen on loading, when all necessary
     * conversions are not yet finished.
     */
    if (image()->locked()) {
        m_d->updateSignalCompressor.start();
        return;
    }

    /**
     * The mask might have been deleted from the layers stack in the
     * meanwhile. Just ignore the updates in the case.
     */

    KisLayerSP parentLayer(qobject_cast<KisLayer*>(parent().data()));
    if (!parentLayer) return;

    KisImageSP image = parentLayer->image();

    if (image) {
        if (!m_d->updateCookie) {
            this->update();
        } else {
            m_d->updateSignalCompressor.start();
        }
    }
}

void KisGeneratorLayer::requestUpdateJobsWithStroke(KisStrokeId strokeId, KisFilterConfigurationSP filterConfig)
{
    QMutexLocker locker(&m_d->mutex);
    
    KisImageSP image = this->image().toStrongRef();
    const QRect updateRect = extent() | image->bounds();

    if (filterConfig != m_d->preparedForFilter) {
        locker.unlock();
        resetCacheWithoutUpdate();
        locker.relock();
    }

    if (m_d->preparedImageBounds != image->bounds()) {
        m_d->preparedRect = QRect();
    }

    const QRegion processRegion(QRegion(updateRect) - m_d->preparedRect);
    if (processRegion.isEmpty())
        return;

    KisGeneratorSP f = KisGeneratorRegistry::instance()->value(filterConfig->name());
    KIS_SAFE_ASSERT_RECOVER_RETURN(f);

    KisPaintDeviceSP originalDevice = original();

    QSharedPointer<boost::none_t> cookie(new boost::none_t(boost::none));

    auto jobs = KisGeneratorStrokeStrategy::createJobsData(this, cookie, f, originalDevice, processRegion, filterConfig);

    Q_FOREACH (auto job, jobs) {
        image->addJob(strokeId, job);
    }

    m_d->updateCookie = cookie;
    m_d->preparedRect = updateRect;
    m_d->preparedImageBounds = image->bounds();
    m_d->preparedForFilter = filterConfig;
}

QWeakPointer<boost::none_t> KisGeneratorLayer::previewWithStroke(const KisStrokeId strokeId)
{
    KisFilterConfigurationSP filterConfig = filter();
    KIS_SAFE_ASSERT_RECOVER_RETURN_VALUE(filterConfig, QWeakPointer<boost::none_t>());

    requestUpdateJobsWithStroke(strokeId, filterConfig);
    return m_d->updateCookie;
}

void KisGeneratorLayer::update()
{
    KisImageSP image = this->image().toStrongRef();

    KisFilterConfigurationSP filterConfig = filter();
    KIS_SAFE_ASSERT_RECOVER_RETURN(filterConfig);

    KisGeneratorStrokeStrategy *stroke = new KisGeneratorStrokeStrategy();

    KisStrokeId strokeId = image->startStroke(stroke);

    requestUpdateJobsWithStroke(strokeId, filterConfig);

    image->endStroke(strokeId);
}

bool KisGeneratorLayer::accept(KisNodeVisitor & v)
{
    return v.visit(this);
}

void KisGeneratorLayer::accept(KisProcessingVisitor &visitor, KisUndoAdapter *undoAdapter)
{
    return visitor.visit(this, undoAdapter);
}

QIcon KisGeneratorLayer::icon() const
{
    return KisIconUtils::loadIcon("fillLayer");
}

KisBaseNode::PropertyList KisGeneratorLayer::sectionModelProperties() const
{
    KisFilterConfigurationSP filterConfig = filter();

    KisBaseNode::PropertyList l = KisLayer::sectionModelProperties();
    l << KisBaseNode::Property(KoID("generator", i18n("Generator")),
                               KisGeneratorRegistry::instance()->value(filterConfig->name())->name());

    return l;
}

void KisGeneratorLayer::setX(qint32 x)
{
    KisSelectionBasedLayer::setX(x);
    {
        QMutexLocker locker(&m_d->mutex);
        m_d->preparedRect = QRect();
    }
    m_d->updateSignalCompressor.start();
}

void KisGeneratorLayer::setY(qint32 y)
{
    KisSelectionBasedLayer::setY(y);
    {
        QMutexLocker locker(&m_d->mutex);
        m_d->preparedRect = QRect();
    }
    m_d->updateSignalCompressor.start();
}

void KisGeneratorLayer::resetCache()
{
    resetCacheWithoutUpdate();
    m_d->updateSignalCompressor.start();
}

void KisGeneratorLayer::forceUpdateTimedNode()
{
    if (hasPendingTimedUpdates()) {
        m_d->updateSignalCompressor.stop();
        m_d->updateCookie.clear();

        slotDelayedStaticUpdate();
    }
}

bool KisGeneratorLayer::hasPendingTimedUpdates() const
{
    return m_d->updateSignalCompressor.isActive();
}

void KisGeneratorLayer::resetCacheWithoutUpdate()
{
    KisSelectionBasedLayer::resetCache();
    {
        QMutexLocker locker(&m_d->mutex);
        m_d->preparedRect = QRect();
    }
}

void KisGeneratorLayer::setDirty(const QVector<QRect> &rects)
{
    setDirtyWithoutUpdate(rects);
    m_d->updateSignalCompressor.start();
}

void KisGeneratorLayer::setDirtyWithoutUpdate(const QVector<QRect> &rects)
{
    KisSelectionBasedLayer::setDirty(rects);
}

```

### The later fix (f56ac428f86b28919f338e4dde2594056ce6a681, 11 days later): Fix weak shared ptr deref for some layer updates
```
f56ac428f86b28919f338e4dde2594056ce6a681
2023-06-27
Fix weak shared ptr deref for some layer updates

Convert ithe image weak shared ptr to strong reference and properly
check for null before accessing its members.

Fixes regression from 205731b2aa5ab530cbd145cb32dac4796bac23a3.

BUG:471391


diff --git a/libs/image/generator/kis_generator_layer.cpp b/libs/image/generator/kis_generator_layer.cpp
index 0203f9126a..ff1da82b95 100644
--- a/libs/image/generator/kis_generator_layer.cpp
+++ b/libs/image/generator/kis_generator_layer.cpp
@@ -88,11 +88,11 @@ void KisGeneratorLayer::slotDelayedStaticUpdate()
     /**
      * Don't try to start a regeneration stroke while image
      * is locked. It may happen on loading, when all necessary
      * conversions are not yet finished.
      */
-    if (image()->locked()) {
+    if (KisImageSP image = this->image(); image && image->locked()) {
         m_d->updateSignalCompressor.start();
         return;
     }
 
     /**

```


## base: dd206f2:kis_tool_freehand.cc

commit dd206f21f0d7b0cb05a1da74ffec7cf249a25504 (2017-06-04): More work on making airbrushing work better with angle-dependent brush settings
file: libs/ui/tool/kis_tool_freehand.cc

### The change
```
diff --git a/libs/ui/tool/kis_tool_freehand.cc b/libs/ui/tool/kis_tool_freehand.cc
index 8a6832b8ae..5cc43d1092 100644
--- a/libs/ui/tool/kis_tool_freehand.cc
+++ b/libs/ui/tool/kis_tool_freehand.cc
@@ -66,61 +66,61 @@ using namespace std::placeholders; // For _1 placeholder
 KisToolFreehand::KisToolFreehand(KoCanvasBase * canvas, const QCursor & cursor, const KUndo2MagicString &transactionText)
     : KisToolPaint(canvas, cursor),
       m_paintopBasedPickingInAction(false),
       m_brushResizeCompressor(200, std::bind(&KisToolFreehand::slotDoResizeBrush, this, _1))
 {
     m_assistant = false;
     m_magnetism = 1.0;
     m_only_one_assistant = true;
 
     setSupportOutline(true);
     setMaskSyntheticEvents(true); // Disallow mouse events from finger presses.
 
     m_infoBuilder = new KisToolFreehandPaintingInformationBuilder(this);
     m_recordingAdapter = new KisRecordingAdapter();
     m_helper = new KisToolFreehandHelper(m_infoBuilder, transactionText, m_recordingAdapter);
 
     connect(m_helper, SIGNAL(requestExplicitUpdateOutline()),
             SLOT(explicitUpdateOutline()));
 }
 
 KisToolFreehand::~KisToolFreehand()
 {
     delete m_helper;
     delete m_recordingAdapter;
     delete m_infoBuilder;
 }
 
 void KisToolFreehand::mouseMoveEvent(KoPointerEvent *event)
 {
     KisToolPaint::mouseMoveEvent(event);
-    m_helper->cursorMoved(event->point);
+    m_helper->cursorMoved(currentImage()->documentToPixel(event->point));
 }
 
 KisSmoothingOptionsSP KisToolFreehand::smoothingOptions() const
 {
     return m_helper->smoothingOptions();
 }
 
 void KisToolFreehand::resetCursorStyle()
 {
     KisConfig cfg;
 
     switch (cfg.newCursorStyle()) {
     case CURSOR_STYLE_NO_CURSOR:
         useCursor(KisCursor::blankCursor());
         break;
     case CURSOR_STYLE_POINTER:
         useCursor(KisCursor::arrowCursor());
         break;
     case CURSOR_STYLE_SMALL_ROUND:
         useCursor(KisCursor::roundCursor());
         break;
     case CURSOR_STYLE_CROSSHAIR:
         useCursor(KisCursor::crossCursor());
         break;
     case CURSOR_STYLE_TRIANGLE_RIGHTHANDED:
         useCursor(KisCursor::triangleRightHandedCursor());
         break;
     case CURSOR_STYLE_TRIANGLE_LEFTHANDED:
         useCursor(KisCursor::triangleLeftHandedCursor());
         break;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    : KisToolPaint(canvas, cursor),
      m_paintopBasedPickingInAction(false),
      m_brushResizeCompressor(200, std::bind(&KisToolFreehand::slotDoResizeBrush, this, _1))
{
    m_assistant = false;
    m_magnetism = 1.0;
    m_only_one_assistant = true;

    setSupportOutline(true);
    setMaskSyntheticEvents(true); // Disallow mouse events from finger presses.

    m_infoBuilder = new KisToolFreehandPaintingInformationBuilder(this);
    m_recordingAdapter = new KisRecordingAdapter();
    m_helper = new KisToolFreehandHelper(m_infoBuilder, transactionText, m_recordingAdapter);

    connect(m_helper, SIGNAL(requestExplicitUpdateOutline()),
            SLOT(explicitUpdateOutline()));
}

```

### The later fix (fb389928c2096597a2fbd022ef9faec9309dbfd3, 5 days later): Fixed segfault caused by assuming a non-null KisImageWSP in KisToolFreehandHelper::initPaint
```
fb389928c2096597a2fbd022ef9faec9309dbfd3
2017-06-09
Fixed segfault caused by assuming a non-null KisImageWSP in KisToolFreehandHelper::initPaint



diff --git a/libs/ui/tool/kis_tool_freehand.cc b/libs/ui/tool/kis_tool_freehand.cc
index c4dfaaf8d8..179da1ad20 100644
--- a/libs/ui/tool/kis_tool_freehand.cc
+++ b/libs/ui/tool/kis_tool_freehand.cc
@@ -91,11 +91,11 @@ KisToolFreehand::~KisToolFreehand()
 }
 
 void KisToolFreehand::mouseMoveEvent(KoPointerEvent *event)
 {
     KisToolPaint::mouseMoveEvent(event);
-    m_helper->cursorMoved(currentImage()->documentToPixel(event->point));
+    m_helper->cursorMoved(convertToPixelCoord(event));
 }
 
 KisSmoothingOptionsSP KisToolFreehand::smoothingOptions() const
 {
     return m_helper->smoothingOptions();
@@ -173,11 +173,13 @@ void KisToolFreehand::deactivate()
     KisToolPaint::deactivate();
 }
 
 void KisToolFreehand::initStroke(KoPointerEvent *event)
 {
-    m_helper->initPaint(event, canvas()->resourceManager(),
+    m_helper->initPaint(event,
+                        convertToPixelCoord(event),
+                        canvas()->resourceManager(),
                         image(),
                         currentNode(),
                         image().data());
 }
 
@@ -448,11 +450,11 @@ void KisToolFreehand::explicitUpdateOutline()
 
 QPainterPath KisToolFreehand::getOutlinePath(const QPointF &documentPos,
                                              const KoPointerEvent *event,
                                              KisPaintOpSettings::OutlineMode outlineMode)
 {
-    QPointF imagePos = currentImage()->documentToPixel(documentPos);
+    QPointF imagePos = convertToPixelCoord(documentPos);
 
     if (currentPaintOpPreset())
         return m_helper->paintOpOutline(imagePos,
                                         event,
                                         currentPaintOpPreset()->settings(),

```


## base: 2734ca1:kis_jpeg_converter.cc

commit 2734ca15c1700a78af15cb7f82de3089e8f3d825 (2009-11-08): Fix loading and saving in various formats on Windows:
file: krita/plugins/formats/jpeg/kis_jpeg_converter.cc

### The change
```
diff --git a/krita/plugins/formats/jpeg/kis_jpeg_converter.cc b/krita/plugins/formats/jpeg/kis_jpeg_converter.cc
index beb03205ef..c4f9ddcdf0 100644
--- a/krita/plugins/formats/jpeg/kis_jpeg_converter.cc
+++ b/krita/plugins/formats/jpeg/kis_jpeg_converter.cc
@@ -32,60 +32,62 @@ extern "C" {
 }
 
 #include <exiv2/jpgimage.hpp>
 
 #include <QFile>
 #include <QBuffer>
 
 #include <kapplication.h>
 #include <kmessagebox.h>
 #include <klocale.h>
 #include <kde_file.h>
 
 #include <kio/netaccess.h>
 #include <kio/deletejob.h>
 
 #include <KoDocumentInfo.h>
 #include <KoColorSpace.h>
 #include <KoColorSpaceRegistry.h>
 
 #include <kis_doc2.h>
 #include <kis_image.h>
 #include <kis_iterators_pixel.h>
 #include <kis_paint_layer.h>
 #include <kis_group_layer.h>
 #include <kis_meta_data_entry.h>
 #include <kis_meta_data_value.h>
 #include <kis_meta_data_store.h>
 #include <kis_meta_data_io_backend.h>
 #include <kis_paint_device.h>
 #include <kis_transform_worker.h>
+#include <kis_jpeg_source.h>
+#include <kis_jpeg_destination.h>
 
 #include <colorprofiles/KoIccColorProfile.h>
 
 #define ICC_MARKER  (JPEG_APP0 + 2) /* JPEG marker code for ICC */
 #define ICC_OVERHEAD_LEN  14    /* size of non-profile data in APP2 */
 #define MAX_BYTES_IN_MARKER  65533  /* maximum data len of a JPEG marker */
 #define MAX_DATA_BYTES_IN_MARKER  (MAX_BYTES_IN_MARKER - ICC_OVERHEAD_LEN)
 
 const char photoshopMarker[] = "Photoshop 3.0\0";
 const char photoshopBimId_[] = "8BIM";
 const uint16_t photoshopIptc = 0x0404;
 const char xmpMarker[] = "http://ns.adobe.com/xap/1.0/\0";
 const QByteArray photoshopIptc_((char*)&photoshopIptc, 2);
 
 namespace
 {
 
 J_COLOR_SPACE getColorTypeforColorSpace(const KoColorSpace * cs)
 {
     if (KoID(cs->id()) == KoID("GRAYA") || KoID(cs->id()) == KoID("GRAYA16")) {
         return JCS_GRAYSCALE;
     }
     if (KoID(cs->id()) == KoID("RGBA") || KoID(cs->id()) == KoID("RGBA16")) {
         return JCS_RGB;
     }
     if (KoID(cs->id()) == KoID("CMYK") || KoID(cs->id()) == KoID("CMYK16")) {
         return JCS_CMYK;
     }
     KMessageBox::error(0, i18n("Cannot export images in %1.\n", cs->name())) ;
     return JCS_UNKNOWN;
@@ -99,119 +101,123 @@ QString getColorSpaceForColorType(J_COLOR_SPACE color_type)
     } else if (color_type == JCS_RGB) {
         return "RGBA";
     } else if (color_type == JCS_CMYK) {
         return "CMYK";
     }
     return "";
 }
 
 }
 
 KisJPEGConverter::KisJPEGConverter(KisDoc2 *doc, KisUndoAdapter *adapter)
 {
     m_doc = doc;
     m_adapter = adapter;
     m_job = 0;
     m_stop = false;
 }
 
 KisJPEGConverter::~KisJPEGConverter()
 {
 }
 
 KisImageBuilder_Result KisJPEGConverter::decode(const KUrl& uri)
 {
     struct jpeg_decompress_struct cinfo;
     struct jpeg_error_mgr jerr;
 
     cinfo.err = jpeg_std_error(&jerr);
     jpeg_create_decompress(&cinfo);
 
+    Q_ASSERT(uri.isLocalFile());
+
     // open the file
-    FILE *fp = KDE_fopen(QFile::encodeName(uri.path()), "rb");
-    if (!fp) {
+    QFile file(QFile::encodeName(uri.toLocalFile()));
+    if (!file.exists()) {
         return (KisImageBuilder_RESULT_NOT_EXIST);
     }
-    jpeg_stdio_src(&cinfo, fp);
+    if (!file.open(QIODevice::ReadOnly)) {
+        return (KisImageBuilder_RESULT_BAD_FETCH);
+    }
+    
+    KisJPEGSource::setSource(&cinfo, &file);
 
     jpeg_save_markers(&cinfo, JPEG_COM, 0xFFFF);
     /* Save APP0..APP15 markers */
     for (int m = 0; m < 16; m++)
         jpeg_save_markers(&cinfo, JPEG_APP0 + m, 0xFFFF);
 
 
 //     setup_read_icc_profile(&cinfo);
     // read header
     jpeg_read_header(&cinfo, true);
 
     // start reading
     jpeg_start_decompress(&cinfo);
 
     // Get the colorspace
     QString csName = getColorSpaceForColorType(cinfo.out_color_space);
     if (csName.isEmpty()) {
         dbgFile << "unsupported colorspace :" << cinfo.out_color_space;
         jpeg_destroy_decompress(&cinfo);
-        fclose(fp);
         return KisImageBuilder_RESULT_UNSUPPORTED_COLORSPACE;
     }
     uchar* profile_data;
     uint profile_len;
     KoColorProfile* profile = 0;
     QByteArray profile_rawdata;
     if (read_icc_profile(&cinfo, &profile_data, &profile_len)) {
         profile_rawdata.resize(profile_len);
         memcpy(profile_rawdata.data(), profile_data, profile_len);
         cmsHPROFILE hProfile = cmsOpenProfileFromMem(profile_data, (DWORD)profile_len);
 
         if (hProfile != (cmsHPROFILE) NULL) {
             profile = new KoIccColorProfile(profile_rawdata);
             Q_CHECK_PTR(profile);
 //             dbgFile <<"profile name:" << profile->productName() <<" profile description:" << profile->productDescription() <<" information sur le produit:" << profile->productInfo();
             if (!profile->isSuitableForOutput()) {
                 dbgFile << "the profile is not suitable for output and therefore cannot be used in krita, we need to convert the image to a standard profile"; // TODO: in ko2 popup a selection menu to inform the user
             }
         }
     }
 
     // Retrieve a pointer to the colorspace
     const KoColorSpace* cs;
     if (profile && profile->isSuitableForOutput()) {
         dbgFile << "image has embedded profile:" << profile -> name() << "";
         cs = KoColorSpaceRegistry::instance()->colorSpace(csName, profile);
     } else
         cs = KoColorSpaceRegistry::instance()->colorSpace(KoID(csName, ""), "");
 
     if (cs == 0) {
         dbgFile << "unknown colorspace";
         jpeg_destroy_decompress(&cinfo);
-        fclose(fp);
         return KisImageBuilder_RESULT_UNSUPPORTED_COLORSPACE;
     }
     // TODO fixit
     // Create the cmsTransform if needed
 
     KoColorTransformation* transform = 0;
     if (profile && !profile->isSuitableForOutput()) {
         transform = KoColorSpaceRegistry::instance()->colorSpace(csName, profile)->createColorConverter(cs);
     }
 
     // Creating the KisImageWSP
     if (! m_img) {
         m_img = new KisImage(m_doc->undoAdapter(),  cinfo.image_width,  cinfo.image_height, cs, "built image");
         Q_CHECK_PTR(m_img);
         if (profile && !profile->isSuitableForOutput()) {
             m_img -> addAnnotation(KisAnnotationSP(new KisAnnotation(profile->name(), "", profile_rawdata)));
         }
     }
 
     // Set resolution
     double xres, yres;
     if (cinfo.density_unit == 0)
     {
         xres = 72;
         yres = 72;
     }
     else if ( cinfo.density_unit == 1 )
     {
         xres = cinfo.X_density;
         yres = cinfo.Y_density;
@@ -368,135 +374,136 @@ KisImageBuilder_Result KisJPEGConverter::decode(const KUrl& uri)
             }
         }
         break;
     }
 
     dbgFile << "Looking for XMP information";
 
     for (jpeg_saved_marker_ptr marker = cinfo.marker_list; marker != NULL; marker = marker->next) {
         dbgFile << "Marker is" << marker->marker;
         if (marker->marker != (JOCTET)(JPEG_APP0 + 1) || marker->data_length < 31) {
             continue; /* XMP data is in an APP1 marker of at least 31 octets */
         }
         if (memcmp(marker->data, xmpMarker, 29) != 0) {
             dbgFile << "Not XMP marker";
             continue; /* No xmp Header */
         }
         dbgFile << "Found XMP Marker of length " << marker->data_length;
         QByteArray byteArray((const char*)marker->data + 29, marker->data_length - 29);
         KisMetaData::IOBackend* xmpIO = KisMetaData::IOBackendRegistry::instance()->value("xmp");
         Q_ASSERT(xmpIO);
         xmpIO->loadFrom(layer->metaData(), new QBuffer(&byteArray));
         break;
     }
 
     // Dump loaded metadata
     layer->metaData()->debugDump();
 
     // Finish decompression
     jpeg_finish_decompress(&cinfo);
     jpeg_destroy_decompress(&cinfo);
-    fclose(fp);
     delete [] row_pointer;
     return KisImageBuilder_RESULT_OK;
 }
 
 
 
 KisImageBuilder_Result KisJPEGConverter::buildImage(const KUrl& uri)
 {
     if (uri.isEmpty())
         return KisImageBuilder_RESULT_NO_URI;
 
     if (!KIO::NetAccess::exists(uri, false, qApp -> mainWidget())) {
         return KisImageBuilder_RESULT_NOT_EXIST;
     }
 
     // We're not set up to handle asynchronous loading at the moment.
     KisImageBuilder_Result result = KisImageBuilder_RESULT_FAILURE;
     QString tmpFile;
 
     if (KIO::NetAccess::download(uri, tmpFile, qApp -> mainWidget())) {
         KUrl uriTF;
         uriTF.setPath(tmpFile);
         result = decode(uriTF);
         KIO::NetAccess::removeTempFile(tmpFile);
     }
 
     return result;
 }
 
 
 KisImageWSP KisJPEGConverter::image()
 {
     return m_img;
 }
 
 
 KisImageBuilder_Result KisJPEGConverter::buildFile(const KUrl& uri, KisPaintLayerSP layer, vKisAnnotationSP_it annotationsStart, vKisAnnotationSP_it annotationsEnd, KisJPEGOptions options, KisMetaData::Store* metaData)
 {
     if (!layer)
         return KisImageBuilder_RESULT_INVALID_ARG;
 
     KisImageWSP img = KisImageWSP(layer -> image());
     if (!img)
         return KisImageBuilder_RESULT_EMPTY;
 
     if (uri.isEmpty())
         return KisImageBuilder_RESULT_NO_URI;
 
     if (!uri.isLocalFile())
         return KisImageBuilder_RESULT_NOT_LOCAL;
+
     // Open file for writing
-    FILE *fp = KDE_fopen(QFile::encodeName(uri.path()), "wb");
-    if (!fp) {
+    QFile file(QFile::encodeName(uri.toLocalFile()));
+    if (!file.open(QIODevice::WriteOnly)) {
         return (KisImageBuilder_RESULT_FAILURE);
     }
+
     uint height = img->height();
     uint width = img->width();
     // Initialize structure
     struct jpeg_compress_struct cinfo;
     jpeg_create_compress(&cinfo);
     // Initialize error output
     struct jpeg_error_mgr jerr;
     cinfo.err = jpeg_std_error(&jerr);
     // Initialize output stream
-    jpeg_stdio_dest(&cinfo, fp);
+    KisJPEGDestination::setDestination(&cinfo, &file);
 
     const KoColorSpace * cs = img->colorSpace();
 
     cinfo.image_width = width;  // image width and height, in pixels
     cinfo.image_height = height;
     cinfo.input_components = cs->colorChannelCount(); // number of color channels per pixel */
     J_COLOR_SPACE color_type = getColorTypeforColorSpace(cs);
     if (color_type == JCS_UNKNOWN) {
-        KIO::del(uri); // async, but I guess that's ok
+        (void)file.remove();
         return KisImageBuilder_RESULT_UNSUPPORTED_COLORSPACE;
     }
     cinfo.in_color_space = color_type;   // colorspace of input image
 
     // Set default compression parameters
     jpeg_set_defaults(&cinfo);
     // Customize them
     jpeg_set_quality(&cinfo, options.quality, options.baseLineJPEG);
 
     if (options.progressive) {
         jpeg_simple_progression(&cinfo);
     }
     // Optimize ?
     cinfo.optimize_coding = options.optimize;
 
     // Smoothing
     cinfo.smoothing_factor = options.smooth;
 
     // Subsampling
     switch (options.subsampling) {
     default:
     case 0: {
         cinfo.comp_info[0].h_samp_factor = 2;
         cinfo.comp_info[0].v_samp_factor = 2;
         cinfo.comp_info[1].h_samp_factor = 1;
         cinfo.comp_info[1].v_samp_factor = 1;
         cinfo.comp_info[2].h_samp_factor = 1;
         cinfo.comp_info[2].v_samp_factor = 1;
 
     }
@@ -669,47 +676,47 @@ KisImageBuilder_Result KisJPEGConverter::buildFile(const KUrl& uri, KisPaintLaye
                     const quint8 *d = it.rawData();
                     *(dst++) = cs->scaleToU8(d, 0);//quint8_MAX - d[0] / quint8_MAX;
                     *(dst++) = cs->scaleToU8(d, 1);//quint8_MAX - d[1] / quint8_MAX;
                     *(dst++) = cs->scaleToU8(d, 2);//quint8_MAX - d[2] / quint8_MAX;
                     *(dst++) = cs->scaleToU8(d, 3);//quint8_MAX - d[3] / quint8_MAX;
                     ++it;
                 }
             } else {
                 while (!it.isDone()) {
                     const quint8 *d = it.rawData();
                     *(dst++) = quint8_MAX - d[0];
                     *(dst++) = quint8_MAX - d[1];
                     *(dst++) = quint8_MAX - d[2];
                     *(dst++) = quint8_MAX - d[3];
                     ++it;
                 }
             }
             break;
         default:
             KIO::del(uri); // asynchronous, but I guess that's ok
             delete [] row_pointer;
             jpeg_destroy_compress(&cinfo);
             return KisImageBuilder_RESULT_UNSUPPORTED;
         }
         jpeg_write_scanlines(&cinfo, &row_pointer, 1);
     }
 
 
     // Writing is over
     jpeg_finish_compress(&cinfo);
-    fclose(fp);
+    file.close();
 
     delete [] row_pointer;
     // Free memory
     jpeg_destroy_compress(&cinfo);
 
     return KisImageBuilder_RESULT_OK;
 }
 
 
 void KisJPEGConverter::cancel()
 {
     m_stop = true;
 }
 
 #include "kis_jpeg_converter.moc"
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 *  Copyright (c) 2005 Cyrille Berger <cberger@cberger.net>
 *
 *  This program is free software; you can redistribute it and/or modify
 *  it under the terms of the GNU General Public License as published by
 *  the Free Software Foundation; either version 2 of the License, or
 *  (at your option) any later version.
 *
 *  This program is distributed in the hope that it will be useful,
 *  but WITHOUT ANY WARRANTY; without even the implied warranty of
 *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 *  GNU General Public License for more details.
 *
 *  You should have received a copy of the GNU General Public License
 *  along with this program; if not, write to the Free Software
 *  Foundation, Inc., 51 Franklin Street, Fifth Floor,
 * Boston, MA 02110-1301, USA.
 */


#ifdef _MSC_VER // this removes KDEWIN extensions to stdint.h: required by exiv2
#define KDEWIN_STDINT_H
#endif

#include "kis_jpeg_converter.h"

#include <stdio.h>
#include <stdint.h>

extern "C" {
#include <iccjpeg.h>
}

QString getColorSpaceForColorType(J_COLOR_SPACE color_type)
{
    dbgFile << "color_type =" << color_type;
    if (color_type == JCS_GRAYSCALE) {
        return "GRAYA";
    } else if (color_type == JCS_RGB) {
        return "RGBA";
    } else if (color_type == JCS_CMYK) {
        return "CMYK";
    }
    return "";
}

    QFile file(QFile::encodeName(uri.toLocalFile()));
    if (!file.exists()) {
        return (KisImageBuilder_RESULT_NOT_EXIST);
    }

        QByteArray byteArray((const char*)marker->data + 29, marker->data_length - 29);
        KisMetaData::IOBackend* xmpIO = KisMetaData::IOBackendRegistry::instance()->value("xmp");
        Q_ASSERT(xmpIO);
        xmpIO->loadFrom(layer->metaData(), new QBuffer(&byteArray));
        break;
    }

    // Dump loaded metadata
    layer->metaData()->debugDump();

    // Finish decompression
    jpeg_finish_decompress(&cinfo);
    jpeg_destroy_decompress(&cinfo);
    delete [] row_pointer;
    return KisImageBuilder_RESULT_OK;
}



KisImageBuilder_Result KisJPEGConverter::buildImage(const KUrl& uri)
{
    if (uri.isEmpty())
        return KisImageBuilder_RESULT_NO_URI;

    if (!KIO::NetAccess::exists(uri, false, qApp -> mainWidget())) {
        return KisImageBuilder_RESULT_NOT_EXIST;
    }

    // We're not set up to handle asynchronous loading at the moment.
    KisImageBuilder_Result result = KisImageBuilder_RESULT_FAILURE;
    QString tmpFile;

    if (KIO::NetAccess::download(uri, tmpFile, qApp -> mainWidget())) {
        KUrl uriTF;
        uriTF.setPath(tmpFile);
        result = decode(uriTF);
        KIO::NetAccess::removeTempFile(tmpFile);
    }

    return result;
}


KisImageWSP KisJPEGConverter::image()
{
    return m_img;
}


KisImageBuilder_Result KisJPEGConverter::buildFile(const KUrl& uri, KisPaintLayerSP layer, vKisAnnotationSP_it annotationsStart, vKisAnnotationSP_it annotationsEnd, KisJPEGOptions options, KisMetaData::Store* metaData)
{
    if (!layer)
        return KisImageBuilder_RESULT_INVALID_ARG;

    KisImageWSP img = KisImageWSP(layer -> image());
    if (!img)
        return KisImageBuilder_RESULT_EMPTY;

    if (uri.isEmpty())
        return KisImageBuilder_RESULT_NO_URI;

    if (!uri.isLocalFile())
        return KisImageBuilder_RESULT_NOT_LOCAL;

    // Open file for writing
    QFile file(QFile::encodeName(uri.toLocalFile()));
    if (!file.open(QIODevice::WriteOnly)) {
        return (KisImageBuilder_RESULT_FAILURE);
    }

    uint height = img->height();
    uint width = img->width();
    // Initialize structure
    struct jpeg_compress_struct cinfo;
    jpeg_create_compress(&cinfo);
    // Initialize error output
    struct jpeg_error_mgr jerr;
    cinfo.err = jpeg_std_error(&jerr);
    // Initialize output stream
    KisJPEGDestination::setDestination(&cinfo, &file);

    const KoColorSpace * cs = img->colorSpace();

    cinfo.image_width = width;  // image width and height, in pixels
    cinfo.image_height = height;
    cinfo.input_components = cs->colorChannelCount(); // number of color channels per pixel */
    J_COLOR_SPACE color_type = getColorTypeforColorSpace(cs);
    if (color_type == JCS_UNKNOWN) {
        (void)file.remove();
        return KisImageBuilder_RESULT_UNSUPPORTED_COLORSPACE;
    }
    cinfo.in_color_space = color_type;   // colorspace of input image

    // Set default compression parameters
    jpeg_set_defaults(&cinfo);
    // Customize them
    jpeg_set_quality(&cinfo, options.quality, options.baseLineJPEG);

    if (options.progressive) {
        jpeg_simple_progression(&cinfo);
    }
    // Optimize ?
    cinfo.optimize_coding = options.optimize;

    // Smoothing
    cinfo.smoothing_factor = options.smooth;

    // Subsampling
    switch (options.subsampling) {
    default:
    case 0: {
        cinfo.comp_info[0].h_samp_factor = 2;
        cinfo.comp_info[0].v_samp_factor = 2;
        cinfo.comp_info[1].h_samp_factor = 1;
        cinfo.comp_info[1].v_samp_factor = 1;
        cinfo.comp_info[2].h_samp_factor = 1;
        cinfo.comp_info[2].v_samp_factor = 1;

    }

    QFile file(QFile::encodeName(uri.toLocalFile()));
    if (!file.open(QIODevice::WriteOnly)) {
        return (KisImageBuilder_RESULT_FAILURE);
    }

```

### The later fix (7bca96676a9870674d98083a2e81c769c7fc9ef6, 111 days later): bug: 228813 "Fail to load jpg files where its path contains unicode chars"
```
7bca96676a9870674d98083a2e81c769c7fc9ef6
2010-02-27
bug: 228813 "Fail to load jpg files where its path contains unicode chars"

BUG:228813

svn path=/trunk/koffice/; revision=1096896


diff --git a/krita/plugins/formats/jpeg/kis_jpeg_converter.cc b/krita/plugins/formats/jpeg/kis_jpeg_converter.cc
index c32f431435..8a49a482af 100644
--- a/krita/plugins/formats/jpeg/kis_jpeg_converter.cc
+++ b/krita/plugins/formats/jpeg/kis_jpeg_converter.cc
@@ -134,11 +134,11 @@ KisImageBuilder_Result KisJPEGConverter::decode(const KUrl& uri)
     jpeg_create_decompress(&cinfo);
 
     Q_ASSERT(uri.isLocalFile());
 
     // open the file
-    QFile file(QFile::encodeName(uri.toLocalFile()));
+    QFile file(uri.toLocalFile());
     if (!file.exists()) {
         return (KisImageBuilder_RESULT_NOT_EXIST);
     }
     if (!file.open(QIODevice::ReadOnly)) {
         return (KisImageBuilder_RESULT_BAD_FETCH);
@@ -191,11 +191,11 @@ KisImageBuilder_Result KisJPEGConverter::decode(const KUrl& uri)
       modelId, Integer8BitsColorDepthID.id()))->profileIsCompatible(profile)) {
         warnFile << "The profile " << profile->name() << " is not compatible with the color space model " << modelId;
         delete profile;
         profile = 0;
     }
-    
+
     // Retrieve a pointer to the colorspace
     const KoColorSpace* cs;
     if (profile && profile->isSuitableForOutput()) {
         dbgFile << "image has embedded profile:" << profile -> name() << "";
         cs = KoColorSpaceRegistry::instance()->colorSpace(modelId, Integer8BitsColorDepthID.id(), profile);

```


## base: d3f2c8f:KisLayerStyleKnockoutBlower.h

commit d3f2c8f26517d0d08cd10c2c9e939cc0a7a0a553 (2019-10-03): Fix Stroke layer style to be applies directly onto backround
file: libs/image/layerstyles/KisLayerStyleKnockoutBlower.h

### The change
```
diff --git a/libs/image/layerstyles/KisLayerStyleKnockoutBlower.h b/libs/image/layerstyles/KisLayerStyleKnockoutBlower.h
new file mode 100644
index 0000000000..b12cca6644
--- /dev/null
+++ b/libs/image/layerstyles/KisLayerStyleKnockoutBlower.h
@@ -0,0 +1,40 @@
+/*
+ *  Copyright (c) 2019 Dmitry Kazakov <dimula73@gmail.com>
+ *
+ *  This program is free software; you can redistribute it and/or modify
+ *  it under the terms of the GNU General Public License as published by
+ *  the Free Software Foundation; either version 2 of the License, or
+ *  (at your option) any later version.
+ *
+ *  This program is distributed in the hope that it will be useful,
+ *  but WITHOUT ANY WARRANTY; without even the implied warranty of
+ *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+ *  GNU General Public License for more details.
+ *
+ *  You should have received a copy of the GNU General Public License
+ *  along with this program; if not, write to the Free Software
+ *  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
+ */
+#ifndef KISLAYERSTYLEKNOCKOUTBLOWER_H
+#define KISLAYERSTYLEKNOCKOUTBLOWER_H
+
+#include "kis_selection.h"
+
+class KisPainter;
+
+
+class KisLayerStyleKnockoutBlower
+{
+public:
+    KisSelectionSP knockoutSelection() const;
+    void setKnockoutSelection(KisSelectionSP selection);
+
+
+    void apply(KisPainter *painter, KisPaintDeviceSP mergedStyle, const QRect &rect) const;
+    bool isEmpty() const;
+
+private:
+    KisSelectionSP m_knockoutSelection;
+};
+
+#endif // KISLAYERSTYLEKNOCKOUTBLOWER_H


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 *  Copyright (c) 2019 Dmitry Kazakov <dimula73@gmail.com>
 *
 *  This program is free software; you can redistribute it and/or modify
 *  it under the terms of the GNU General Public License as published by
 *  the Free Software Foundation; either version 2 of the License, or
 *  (at your option) any later version.
 *
 *  This program is distributed in the hope that it will be useful,
 *  but WITHOUT ANY WARRANTY; without even the implied warranty of
 *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 *  GNU General Public License for more details.
 *
 *  You should have received a copy of the GNU General Public License
 *  along with this program; if not, write to the Free Software
 *  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
 */
#ifndef KISLAYERSTYLEKNOCKOUTBLOWER_H
#define KISLAYERSTYLEKNOCKOUTBLOWER_H

#include "kis_selection.h"

class KisPainter;


class KisLayerStyleKnockoutBlower
{
public:
    KisSelectionSP knockoutSelection() const;
    void setKnockoutSelection(KisSelectionSP selection);


    void apply(KisPainter *painter, KisPaintDeviceSP mergedStyle, const QRect &rect) const;
    bool isEmpty() const;

private:
    KisSelectionSP m_knockoutSelection;
};

    KisSelectionSP knockoutSelection() const;
    void setKnockoutSelection(KisSelectionSP selection);


    void apply(KisPainter *painter, KisPaintDeviceSP mergedStyle, const QRect &rect) const;
    bool isEmpty() const;

private:
    KisSelectionSP m_knockoutSelection;
};

#endif // KISLAYERSTYLEKNOCKOUTBLOWER_H

    void setKnockoutSelection(KisSelectionSP selection);


    void apply(KisPainter *painter, KisPaintDeviceSP mergedStyle, const QRect &rect) const;
    bool isEmpty() const;

private:
    KisSelectionSP m_knockoutSelection;
};

#endif // KISLAYERSTYLEKNOCKOUTBLOWER_H

    void apply(KisPainter *painter, KisPaintDeviceSP mergedStyle, const QRect &rect) const;
    bool isEmpty() const;

private:
    KisSelectionSP m_knockoutSelection;
};

#endif // KISLAYERSTYLEKNOCKOUTBLOWER_H

    bool isEmpty() const;

private:
    KisSelectionSP m_knockoutSelection;
};

#endif // KISLAYERSTYLEKNOCKOUTBLOWER_H

```

### The later fix (076656e2dd6343f8ad4ea78aedd3fd8231cb3bcc, 5 days later): Fix compilation of Unittests
```
076656e2dd6343f8ad4ea78aedd3fd8231cb3bcc
2019-10-08
Fix compilation of Unittests



diff --git a/libs/image/layerstyles/KisLayerStyleKnockoutBlower.h b/libs/image/layerstyles/KisLayerStyleKnockoutBlower.h
index 3d6a1c8d6f..50188eff42 100644
--- a/libs/image/layerstyles/KisLayerStyleKnockoutBlower.h
+++ b/libs/image/layerstyles/KisLayerStyleKnockoutBlower.h
@@ -22,11 +22,11 @@
 #include <QReadWriteLock>
 
 class KisPainter;
 
 
-class KisLayerStyleKnockoutBlower
+class KRITAIMAGE_EXPORT KisLayerStyleKnockoutBlower
 {
 public:
     KisSelectionSP knockoutSelectionLazy();
 
     void setKnockoutSelection(KisSelectionSP selection);

```


## base: bf2796e:KisTagResourceModel.cpp

commit bf2796edcb4f91a1ffb98afdf412c059e2f39af7 (2020-08-17): Move all model providers to one class
file: libs/resources/KisTagResourceModel.cpp

### The change
```
diff --git a/libs/resources/KisTagResourceModel.cpp b/libs/resources/KisTagResourceModel.cpp
index 831183d466..0b12f9ee5e 100644
--- a/libs/resources/KisTagResourceModel.cpp
+++ b/libs/resources/KisTagResourceModel.cpp
@@ -1,81 +1,94 @@
 /*
  * Copyright (C) 2020 Boudewijn Rempt <boud@valdyas.org>
  *
  * This library is free software; you can redistribute it and/or
  * modify it under the terms of the GNU Library General Public
  * License as published by the Free Software Foundation; either
  * version 2 of the License, or (at your option) any later version.
  *
  * This library is distributed in the hope that it will be useful,
  * but WITHOUT ANY WARRANTY; without even the implied warranty of
  * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
  * Library General Public License for more details.
  *
  * You should have received a copy of the GNU Library General Public License
  * along with this library; see the file COPYING.LIB.  If not, write to
  * the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor,
  * Boston, MA 02110-1301, USA.
  */
 #include "KisTagResourceModel.h"
 
 #include <QtSql>
 #include <KisResourceLocator.h>
 
 struct KisAllTagResourceModel::Private {
+    QString resourceType;
     QSqlQuery query;
     int columnCount {7};
     int cachedRowCount {-1};
 };
 
 
-KisAllTagResourceModel::KisAllTagResourceModel(QObject *parent)
+KisAllTagResourceModel::KisAllTagResourceModel(const QString &resourceType, QObject *parent)
     : QAbstractTableModel(parent)
     , d(new Private())
 {
+    d->resourceType = resourceType;
     resetQuery();
 }
 
 KisAllTagResourceModel::~KisAllTagResourceModel()
 {
     delete d;
 }
 
 int KisAllTagResourceModel::rowCount(const QModelIndex &/*parent*/) const
 {
     if (d->cachedRowCount < 0) {
         QSqlQuery q;
         q.prepare("SELECT count(*)\n"
-                  "FROM   resource_tags");
+                  "FROM   resource_tags\n"
+                  ",      resources\n"
+                  ",      resource_types\n"
+                  "WHERE  resource_tags.resource_id = resources.id\n"
+                  "AND    resources.resource_type_id = resource_types.id\n"
+                  "AND    resource_types.name = :resource_type");
+
+        q.bindValue(":resource_type", d->resourceType);
+
         if (!q.exec()) {
             qWarning() << "Could not execute tags rowcount query" << q.lastError();
         }
+
+
+
         q.first();
 
         const_cast<KisAllTagResourceModel*>(this)->d->cachedRowCount = q.value(0).toInt();
     }
     return d->cachedRowCount;
 }
 
 int KisAllTagResourceModel::columnCount(const QModelIndex &/*parent*/) const
 {
     return d->columnCount;
 }
 
 QVariant KisAllTagResourceModel::data(const QModelIndex &index, int role) const
 {
     QVariant v;
     if (!index.isValid()) {return v; }
     if (index.row() > rowCount()) {return v; }
     if (index.column() > d->columnCount) {return v;}
 
     bool pos = const_cast<KisAllTagResourceModel*>(this)->d->query.seek(index.row());
     if (!pos) {return v;}
 
     switch (role) {
     case Qt::UserRole + TagId:
     {
         v = d->query.value("tag_id");
         break;
     }
     case Qt::UserRole + ResourceId:
     {
@@ -181,101 +194,117 @@ bool KisAllTagResourceModel::untagResource(const KisTagSP tag, const KoResourceS
             endRemoveRows();
             return false;
         }
 
         q.bindValue(":tag_id", tag->id());
         q.bindValue(":resource_id", resource->resourceId());
 
         if (!q.exec()) {
             qWarning() << "Could not execute untagResource query" << q.lastError() << q.boundValues();
             endRemoveRows();
             return false;
         }
 
         resetQuery();
     }
     endRemoveRows();
 
     return true;
 }
 
 bool KisAllTagResourceModel::resetQuery()
 {
     bool r = d->query.prepare("SELECT tags.id                as tag_id\n"
                               ",      tags.url               as tag_url\n"
                               ",      tags.name              as tag_name\n"
                               ",      tags.comment           as tag_comment\n"
                               ",      tags.active            as tag_active\n"
                               ",      resources.id           as resource_id\n"
                               ",      resources.status       as resource_active\n"
                               ",      storages.active        as resource_storage_active\n"
+                              ",      resources.id           as resource_id\n"
+                              ",      resources.storage_id   as storage_id\n"
+                              ",      resources.name         as resource_name\n"
+                              ",      resources.filename     as resource_filename\n"
+                              ",      resources.tooltip      as resource_tooltip\n"
+                              ",      resources.thumbnail    as resource_thumbnail\n"
+                              ",      resources.status       as resource_location\n"
+                              ",      storages.location      as storage_location\n"
+                              ",      resources.version      as resource_version\n"
+                              ",      resource_types.name    as resource_type\n"
+                              ",      resources.status       as resource_active\n"
+                              ",      storages.active        as storage_active\n"
                               "FROM   resources\n"
                               ",      resource_types\n"
                               ",      storages\n"
                               ",      tags\n"
                               ",      resource_tags\n"
                               "WHERE  tags.id = resource_tags.tag_id\n"
                               "AND    resources.id = resource_tags.resource_id\n"
                               "AND    resources.resource_type_id = resource_types.id\n"
-                              "AND    resources.storage_id = storages.id\n");
+                              "AND    resources.storage_id = storages.id\n"
+                              "AND    resource_types.id = resources.resource_type_id\n"
+                              "AND    resource_types.name = :resource_type\n");
 
     if (!r) {
         qWarning() << "Could not prepare KisAllTagResourcesModel query" << d->query.lastError();
     }
 
+    d->query.bindValue(":resource_type", d->resourceType);
+
     r = d->query.exec();
 
     if (!r) {
         qWarning() << "Could not execute KisAllTagResourcesModel query" << d->query.lastError();
     }
 
     d->cachedRowCount = -1;
 
     return r;
 }
 
 
 struct KisTagResourceModel::Private {
     KisAllTagResourceModel *sourceModel {0};
     QVector<int> tagIds;
     QVector<int> resourceIds;
     TagFilter tagFilter {ShowActiveTags};
     StorageFilter storageFilter {ShowActiveStorages};
     ResourceFilter resourceFilter {ShowActiveResources};
 };
 
 
-KisTagResourceModel::KisTagResourceModel(QObject *parent)
+KisTagResourceModel::KisTagResourceModel(const QString &resourceType, QObject *parent)
     : QSortFilterProxyModel(parent)
     , d(new Private())
 {
-    d->sourceModel = new KisAllTagResourceModel(parent);
+    d->sourceModel = new KisAllTagResourceModel(resourceType, parent);
     setSourceModel(d->sourceModel);
 }
 
 KisTagResourceModel::~KisTagResourceModel()
 {
     delete d;
 }
 
 void KisTagResourceModel::setTagFilter(KisTagResourceModel::TagFilter filter)
 {
     d->tagFilter = filter;
     invalidateFilter();
 }
 
 void KisTagResourceModel::setResourceFilter(KisTagResourceModel::ResourceFilter filter)
 {
     d->resourceFilter = filter;
     invalidateFilter();
 }
 
 void KisTagResourceModel::setStorageFilter(KisTagResourceModel::StorageFilter filter)
 {
     d->storageFilter = filter;
     invalidateFilter();
 }
 
 bool KisTagResourceModel::tagResource(const KisTagSP tag, const KoResourceSP resource)
 {
     bool r = d->sourceModel->tagResource(tag, resource);
     return r;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 * Copyright (C) 2020 Boudewijn Rempt <boud@valdyas.org>
 *
 * This library is free software; you can redistribute it and/or
 * modify it under the terms of the GNU Library General Public
 * License as published by the Free Software Foundation; either
 * version 2 of the License, or (at your option) any later version.
 *
 * This library is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
 * Library General Public License for more details.
 *
 * You should have received a copy of the GNU Library General Public License
 * along with this library; see the file COPYING.LIB.  If not, write to
 * the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor,
 * Boston, MA 02110-1301, USA.
 */
#include "KisTagResourceModel.h"

#include <QtSql>
#include <KisResourceLocator.h>

struct KisAllTagResourceModel::Private {
    QString resourceType;
    QSqlQuery query;
    int columnCount {7};
    int cachedRowCount {-1};
};

    : QAbstractTableModel(parent)
    , d(new Private())
{
    d->resourceType = resourceType;
    resetQuery();
}

    : QSortFilterProxyModel(parent)
    , d(new Private())
{
    d->sourceModel = new KisAllTagResourceModel(resourceType, parent);
    setSourceModel(d->sourceModel);
}

```

### The later fix (39ed4635a32567653ca2d4ec2f09ebeb8f77e01d, 175 days later): Fix KisTagModel and KisTagResourceModel construction
```
39ed4635a32567653ca2d4ec2f09ebeb8f77e01d
2021-02-08
Fix KisTagModel and KisTagResourceModel construction

These models should not create new "all" models but use the singleton
that does the database I/O.


diff --git a/libs/resources/KisTagResourceModel.cpp b/libs/resources/KisTagResourceModel.cpp
index e92c21b82f..77c42ad5c4 100644
--- a/libs/resources/KisTagResourceModel.cpp
+++ b/libs/resources/KisTagResourceModel.cpp
@@ -6,10 +6,11 @@
 #include "KisTagResourceModel.h"
 
 #include <QtSql>
 #include <KisResourceLocator.h>
 #include <KisResourceModel.h>
+#include <KisResourceModelProvider.h>
 #include <KisResourceQueryMapper.h>
 
 struct KisAllTagResourceModel::Private {
     QString resourceType;
     QSqlQuery query;
@@ -271,11 +272,11 @@ struct KisTagResourceModel::Private {
 KisTagResourceModel::KisTagResourceModel(const QString &resourceType, QObject *parent)
     : QSortFilterProxyModel(parent)
     , d(new Private())
 {
     d->resourceType = resourceType;
-    d->sourceModel = new KisAllTagResourceModel(resourceType, parent);
+    d->sourceModel = KisResourceModelProvider::tagResourceModel(resourceType);
     setSourceModel(d->sourceModel);
 }
 
 KisTagResourceModel::~KisTagResourceModel()
 {

```


## base: a257a20:kis_paint_device.cc

commit a257a20f81ae4cd760e50d8e30a62595a0495bdb (2002-04-09): Fixed resize paint device.  Make merge layers.  Fixed bug where tile data would not be initialised.  Fixed bug where I null KCommand would be inserted into KCommandHistory list.
file: krita/core/kis_paint_device.cc

### The change
```
diff --git a/krita/core/kis_paint_device.cc b/krita/core/kis_paint_device.cc
index d2eb41046a..aa69491089 100644
--- a/krita/core/kis_paint_device.cc
+++ b/krita/core/kis_paint_device.cc
@@ -3,69 +3,72 @@
  *
  *  Copyright (c) 2002 Patrick Julien <freak@codepimps.org>
  *
  *  This program is free software; you can redistribute it and/or modify
  *  it under the terms of the GNU General Public License as published by
  *  the Free Software Foundation; either version 2 of the License, or
  *  (at your option) any later version.
  *
  *  This program is distributed in the hope that it will be useful,
  *  but WITHOUT ANY WARRANTY; without even the implied warranty of
  *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
  *  GNU General Public License for more details.
  *
  *  You should have received a copy of the GNU General Public License
  *  along with this program; if not, write to the Free Software
  *  Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.
  */
 
 #include <string.h>
 
 #include <qcstring.h>
 #include <qdatastream.h>
 
 #include <kdebug.h>
 
 #include <koStore.h>
 
 #include "kis_global.h"
 #include "kis_image_cmd.h"
 #include "kis_paint_device.h"
+#include "kis_util.h"
 #include "kis_tile.h"
 
 const int TILE_BYTES = TILE_SIZE * TILE_SIZE * sizeof(unsigned int);
     
 KisPaintDevice::KisPaintDevice(const QString& name, uint width, uint height, uchar bpp, const QRgb& defaultColor) :
 	m_tiles(width / TILE_SIZE, height / TILE_SIZE, bpp, defaultColor)
 {
 	m_name = name;
-	m_imgRect = m_tileRect = QRect(0, 0, width, height);
+	m_imgRect = QRect(0, 0, width, height);
+	m_tileRect = KisUtil::findTileExtents(m_imgRect);
+	resize(m_tileRect.width(), m_tileRect.height(), bpp);
 	m_visible = true;
 	m_opacity = 255;
 }
 
 KisPaintDevice::~KisPaintDevice()
 {
 }
 
 void KisPaintDevice::setPixel(uint x, uint y, const uchar *src, KisImageCmd *cmd)
 {
 	int tileNoY = y / TILE_SIZE;
 	int tileNoX = x / TILE_SIZE;
 	KisTileSP tile = m_tiles.getTile(tileNoX, tileNoY);
 
 	if (cmd) {
 		if (tile && !cmd -> hasTile(tile)) {
 			if (tile -> cow()) {
 				KisTileSP tileCopy = new KisTile(*tile);
 
 				tile -> setCow(false);	
 				swapTile(tileCopy);
 				tile = tileCopy;
 			}
 
 			cmd -> addTile(tile);
 		}
 	}
 
 	uchar *dst = 0;
 
@@ -88,62 +91,64 @@ bool KisPaintDevice::pixel(uint x, uint y, uchar **val)
 	int tileNoY = y / TILE_SIZE;
 	int tileNoX = x / TILE_SIZE;
 	KisTileSP tile = m_tiles.getTile(tileNoX, tileNoY);
 
 	if (!tile)
 		return false;
 
 	*val = tile -> data(x % TILE_SIZE, y % TILE_SIZE);
 	return true;
 }
 
 void KisPaintDevice::setPixel(uint x, uint y, const QRgb& rgb, KisImageCmd *cmd)
 {
 	// TODO
 }
 
 bool KisPaintDevice::pixel(uint x, uint y, QRgb *rgb)
 {
 	// TODO
 	return false;
 }
 
 QRgb KisPaintDevice::rgb(uint x, uint y)
 {
 	// TODO
 	return 0;
 }
 
 void KisPaintDevice::resize(uint width, uint height, uchar bpp)
 {
-	kdDebug() << "width = " << width << endl;
-	kdDebug() << "height = " << height << endl;
+	m_imgRect.setWidth(width);
+      	m_imgRect.setHeight(height);
+	m_tileRect = KisUtil::findTileExtents(m_imgRect);
+	m_tiles.resize(m_tileRect.width() / TILE_SIZE, m_tileRect.height() / TILE_SIZE, bpp);
 	m_tiles.resize(width / TILE_SIZE, height / TILE_SIZE, bpp);
 }
 
 void KisPaintDevice::findTileNumberAndOffset(QPoint pt, int *tileNo, int *offset) const
 {
 	pt = pt - tileExtents().topLeft();
 	*tileNo = (pt.y() / TILE_SIZE) * xTiles() + pt.x() / TILE_SIZE;
 	*offset = (pt.y() % TILE_SIZE) * TILE_SIZE + pt.x() % TILE_SIZE;
 }
 
 void KisPaintDevice::findTileNumberAndPos(QPoint pt, int *tileNo, int *x, int *y) const
 {
 	pt = pt - tileExtents().topLeft();
 	*tileNo = (pt.y() / TILE_SIZE) * xTiles() + pt.x() / TILE_SIZE;
 	*y = pt.y() % TILE_SIZE;
 	*x = pt.x() % TILE_SIZE;
 }
 
 QRect KisPaintDevice::tileExtents() const
 {
 	return m_tileRect;
 }
 
 KisTileSP KisPaintDevice::swapTile(KisTileSP tile)
 {
 	return m_tiles.setTile(tile -> tileCoords(), tile);
 }
 
 bool KisPaintDevice::writeToStore(KoStore *store)
 {
@@ -173,34 +178,34 @@ bool KisPaintDevice::loadFromStore(KoStore *store)
 			if (nread != TILE_BYTES)
 				return false;
 		}
 	}
 
 	return true;
 }
 
 QRect KisPaintDevice::imageExtents() const
 {
 	return m_imgRect;
 }
 
 void KisPaintDevice::moveBy(int dx, int dy)
 {
 	m_imgRect.moveBy(dx, dy);
 	m_tileRect.moveBy(dx, dy);
 }
 
 void KisPaintDevice::moveTo(int x, int y)
 {
 	int dx = x - m_imgRect.x();
 	int dy = y - m_imgRect.y();
 
 	m_imgRect.moveTopLeft(QPoint(x, y));
 	m_tileRect.moveBy(dx,dy);
 }
 
 void KisPaintDevice::allocateRect(const QRect& rc, uchar bpp)
 {
-	m_imgRect = m_tileRect = rc;
-	resize(rc.width(), rc.height(), bpp);
+	resize(m_tileRect.width(), m_tileRect.height(), bpp);
+	m_imgRect = rc;
 }
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 *  Copyright (c) 2002 Patrick Julien <freak@codepimps.org>
 *
 *  This program is free software; you can redistribute it and/or modify
 *  it under the terms of the GNU General Public License as published by
 *  the Free Software Foundation; either version 2 of the License, or
 *  (at your option) any later version.
 *
 *  This program is distributed in the hope that it will be useful,
 *  but WITHOUT ANY WARRANTY; without even the implied warranty of
 *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 *  GNU General Public License for more details.
 *
 *  You should have received a copy of the GNU General Public License
 *  along with this program; if not, write to the Free Software
 *  Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.
 */

#include <string.h>

#include <qcstring.h>
#include <qdatastream.h>

#include <kdebug.h>

#include <koStore.h>

#include "kis_global.h"
#include "kis_image_cmd.h"
#include "kis_paint_device.h"
#include "kis_util.h"
#include "kis_tile.h"

const int TILE_BYTES = TILE_SIZE * TILE_SIZE * sizeof(unsigned int);
    
KisPaintDevice::KisPaintDevice(const QString& name, uint width, uint height, uchar bpp, const QRgb& defaultColor) :
	m_tiles(width / TILE_SIZE, height / TILE_SIZE, bpp, defaultColor)
{
	m_name = name;
	m_imgRect = QRect(0, 0, width, height);
	m_tileRect = KisUtil::findTileExtents(m_imgRect);
	resize(m_tileRect.width(), m_tileRect.height(), bpp);
	m_visible = true;
	m_opacity = 255;
}

```

### The later fix (cc845780f0368e58c96b114ca8fd6acb90e1483a, 0 days later): Fixed a few bugs in the resizing of a paint device.  Make importing work again.
```
cc845780f0368e58c96b114ca8fd6acb90e1483a
2002-04-09
Fixed a few bugs in the resizing of a paint device.  Make importing work again.

svn path=/trunk/koffice/; revision=148134


diff --git a/krita/core/kis_paint_device.cc b/krita/core/kis_paint_device.cc
index aa69491089..af15002d70 100644
--- a/krita/core/kis_paint_device.cc
+++ b/krita/core/kis_paint_device.cc
@@ -38,12 +38,11 @@ const int TILE_BYTES = TILE_SIZE * TILE_SIZE * sizeof(unsigned int);
 KisPaintDevice::KisPaintDevice(const QString& name, uint width, uint height, uchar bpp, const QRgb& defaultColor) :
 	m_tiles(width / TILE_SIZE, height / TILE_SIZE, bpp, defaultColor)
 {
 	m_name = name;
 	m_imgRect = QRect(0, 0, width, height);
-	m_tileRect = KisUtil::findTileExtents(m_imgRect);
-	resize(m_tileRect.width(), m_tileRect.height(), bpp);
+	resize(m_imgRect.width(), m_imgRect.height(), bpp);
 	m_visible = true;
 	m_opacity = 255;
 }
 
 KisPaintDevice::~KisPaintDevice()
@@ -110,21 +109,22 @@ bool KisPaintDevice::pixel(uint x, uint y, QRgb *rgb)
 	return false;
 }
 
 QRgb KisPaintDevice::rgb(uint x, uint y)
 {
-	// TODO
-	return 0;
+	QRgb rgb;
+
+	pixel(x, y, &rgb);
+	return true;
 }
 
 void KisPaintDevice::resize(uint width, uint height, uchar bpp)
 {
 	m_imgRect.setWidth(width);
       	m_imgRect.setHeight(height);
 	m_tileRect = KisUtil::findTileExtents(m_imgRect);
 	m_tiles.resize(m_tileRect.width() / TILE_SIZE, m_tileRect.height() / TILE_SIZE, bpp);
-	m_tiles.resize(width / TILE_SIZE, height / TILE_SIZE, bpp);
 }
 
 void KisPaintDevice::findTileNumberAndOffset(QPoint pt, int *tileNo, int *offset) const
 {
 	pt = pt - tileExtents().topLeft();

```


## base: c17ed27:kis_shade_selector_line.cpp

commit c17ed27409710a87cea1e7f74015873967095baf (2016-03-14): Patch for the Bug 352869 shade selector indicator
file: plugins/extensions/dockers/advancedcolorselector/kis_shade_selector_line.cpp

### The change
```
diff --git a/plugins/extensions/dockers/advancedcolorselector/kis_shade_selector_line.cpp b/plugins/extensions/dockers/advancedcolorselector/kis_shade_selector_line.cpp
index dbe8b0890a..f62ed89752 100644
--- a/plugins/extensions/dockers/advancedcolorselector/kis_shade_selector_line.cpp
+++ b/plugins/extensions/dockers/advancedcolorselector/kis_shade_selector_line.cpp
@@ -17,212 +17,245 @@
 
 #include "kis_shade_selector_line.h"
 
 #include <QPainter>
 #include <QColor>
 #include <QMouseEvent>
 
 #include <ksharedconfig.h>
 #include <kconfig.h>
 #include <kconfiggroup.h>
 #include <klocalizedstring.h>
 #include <KoColorSpaceRegistry.h>
 
 #include "kis_canvas2.h"
 
 #include "kis_color_selector_base_proxy.h"
 #include "kis_display_color_converter.h"
 #include "kis_paint_device.h"
 
 
 KisShadeSelectorLine::KisShadeSelectorLine(KisColorSelectorBaseProxy *parentProxy,
                                            QWidget *parent)
     : KisShadeSelectorLineBase(parent),
       m_cachedColorSpace(0),
       m_displayHelpText(false),
       m_parentProxy(parentProxy)
 {
     setParam(0, 0, 0, 0, 0, 0);
     updateSettings();
     setMouseTracking(true);
+    m_mouseX=width()/2;
+    m_ev.setX(0);
+    m_ev.setY(5);
 }
 
 KisShadeSelectorLine::KisShadeSelectorLine(qreal hueDelta, qreal satDelta, qreal valDelta,
                                            KisColorSelectorBaseProxy *parentProxy, QWidget *parent, qreal hueShift, qreal satShift, qreal valShift) :
     KisShadeSelectorLineBase(parent),
     m_cachedColorSpace(0),
     m_displayHelpText(false),
     m_parentProxy(parentProxy)
 {
     setParam(hueDelta, satDelta, valDelta, hueShift, satShift, valShift);
     updateSettings();
+    m_mouseX=width()/2;
+    m_ev.setX(0);
+    m_ev.setY(5);
 }
 
 KisShadeSelectorLine::~KisShadeSelectorLine()
 {
 }
 
 void KisShadeSelectorLine::setParam(qreal hueDelta, qreal satDelta, qreal valDelta, qreal hueShift, qreal satShift, qreal valShift)
 {
     m_hueDelta = hueDelta;
     m_saturationDelta = satDelta;
     m_valueDelta = valDelta;
 
     m_hueShift = hueShift;
     m_saturationShift = satShift;
     m_valueShift = valShift;
 }
 
 void KisShadeSelectorLine::setColor(const KoColor &color)
 {
     m_realColor = color;
     m_realColor.convertTo(m_parentProxy->colorSpace());
+    m_mouseX=width()/2;
 
     update();
 }
 
 void KisShadeSelectorLine::updateSettings()
 {
     KConfigGroup cfg =  KSharedConfig::openConfig()->group("advancedColorSelector");
 
     m_gradient = cfg.readEntry("minimalShadeSelectorAsGradient", false);
     m_patchCount = cfg.readEntry("minimalShadeSelectorPatchCount", 10);
     m_lineHeight = cfg.readEntry("minimalShadeSelectorLineHeight", 20);
 
     setMaximumHeight(m_lineHeight);
     setMinimumHeight(m_lineHeight);
 }
 
 QString KisShadeSelectorLine::toString() const
 {
     return QString("%1|%2|%3|%4|%5|%6|%7").arg(m_lineNumber).arg(m_hueDelta).arg(m_saturationDelta).arg(m_valueDelta).arg(m_hueShift).arg(m_saturationShift).arg(m_valueShift);
 }
 
 void KisShadeSelectorLine::fromString(const QString& string)
 {
     QStringList strili = string.split('|');
     m_lineNumber = strili.at(0).toInt();
     m_hueDelta = strili.at(1).toDouble();
     m_saturationDelta = strili.at(2).toDouble();
     m_valueDelta = strili.at(3).toDouble();
     if(strili.size()==4) return;            // don't crash, if reading old config files.
     m_hueShift = strili.at(4).toDouble();
     m_saturationShift = strili.at(5).toDouble();
     m_valueShift = strili.at(6).toDouble();
 }
 
 void KisShadeSelectorLine::paintEvent(QPaintEvent *)
 {
 
     if (m_cachedColorSpace != m_parentProxy->colorSpace()) {
         m_realPixelCache = new KisPaintDevice(m_parentProxy->colorSpace());
         m_cachedColorSpace = m_parentProxy->colorSpace();
     }
     else {
         m_realPixelCache->clear();
     }
 
     int patchCount;
     int patchSpacing;
 
     if(m_gradient) {
         patchCount = width();
         patchSpacing = 0;
     }
     else {
         patchCount = m_patchCount;
         patchSpacing = 3;
     }
     qreal patchWidth = (width()-patchSpacing*patchCount)/qreal(patchCount);
 
-    qreal hueStep=m_hueDelta/qreal(patchCount);
-    qreal saturationStep=m_saturationDelta/qreal(patchCount);
-    qreal valueStep=m_valueDelta/qreal(patchCount);
+    qreal hueStep=m_hueDelta/qreal(patchCount-10);
+    qreal saturationStep=m_saturationDelta/qreal(patchCount-10);
+    qreal valueStep=m_valueDelta/qreal(patchCount-10);
 
     qreal baseHue;
     qreal baseSaturation;
     qreal baseValue;
     m_parentProxy->converter()->
         getHsvF(m_realColor, &baseHue, &baseSaturation, &baseValue);
 
     int z=0;
     for(int i=-patchCount/2; i<=patchCount/2; i++) {
         if(i==0 && patchCount%2==0) continue;
-
         qreal hue = baseHue + (i * hueStep) + m_hueShift;
         while (hue < 0.0) hue += 1.0;
         while (hue > 1.0) hue -= 1.0;
 
         qreal saturation = qBound<qreal>(0., baseSaturation + (i * saturationStep) + m_saturationShift, 1.);
         qreal value = qBound<qreal>(0., baseValue + (i * valueStep) + m_valueShift, 1.);
 
+        if (qAbs(i) <= 5) {
+            hue = baseHue;
+            saturation=baseSaturation;
+            value=baseValue;
+        }
+
         QRect patchRect(z * (patchWidth + patchSpacing), 0, patchWidth, m_lineHeight);
         KoColor patchColor = m_parentProxy->converter()->fromHsvF(hue, saturation, value);
 
         patchColor.convertTo(m_realPixelCache->colorSpace());
         m_realPixelCache->fill(patchRect, patchColor);
 
         z++;
     }
 
     QPainter wpainter(this);
     QImage renderedImage = m_parentProxy->converter()->toQImage(m_realPixelCache);
     wpainter.drawImage(0, 0, renderedImage);
+    wpainter.setPen(QColor(175,175,175));
+    wpainter.drawRect(renderedImage.width()/2-5,0,10,renderedImage.height()-1);
+    wpainter.setPen(QColor(75,75,75));
+    wpainter.drawRect(renderedImage.width()/2-4,0,8,renderedImage.height()-1);
+    wpainter.setPen(QColor(175,175,175));
+    m_ev.setX(qBound(5.0,m_mouseX,m_width-5));
+    wpainter.drawRect(m_ev.x()-5,0,10,renderedImage.height()-1);
+    emit update();
+    m_width=width();
 
     if(m_displayHelpText) {
         QString helpText(i18n("delta h=%1 s=%2 v=%3 shift h=%4 s=%5 v=%6",
                          m_hueDelta,
                          m_saturationDelta,
                          m_valueDelta,
                          m_hueShift,
                          m_saturationShift,
                          m_valueShift));
         wpainter.setPen(QColor(255,255,255));
         wpainter.drawText(rect(), helpText);
     }
 }
 
+void KisShadeSelectorLine::resizeEvent(QResizeEvent *e)
+{
+    QSize m_old = e->oldSize();
+    QSize m_new = e->size();
+    int m_nWidth = m_new.width();
+    int m_oWidth = m_old.width();
+    m_width = width();
+    m_mouseX = m_mouseX * m_nWidth / m_oWidth;
+}
 void KisShadeSelectorLine::mousePressEvent(QMouseEvent* e)
 {
     if(e->button()!=Qt::LeftButton && e->button()!=Qt::RightButton) {
         e->setAccepted(false);
         return;
     }
 
     m_parentProxy->showColorPreview();
     e->accept();
+    m_mouseX = e->x();
 }
 
 void KisShadeSelectorLine::mouseMoveEvent(QMouseEvent *e)
 {
-    KoColor color(Acs::pickColor(m_realPixelCache, e->pos()));
-    m_parentProxy->updateColorPreview(color);
+    if (e->buttons() & Qt::LeftButton){
+        m_mouseX=e->x();
+        m_ev.setX(qBound(5.0,m_mouseX,m_width-5));
+        m_ev.setY(5);
+        KoColor color(Acs::pickColor(m_realPixelCache, m_ev));
+        m_parentProxy->updateColorPreview(color);
+    }
 }
 
 void KisShadeSelectorLine::mouseReleaseEvent(QMouseEvent * e)
 {
     if (e->button() != Qt::LeftButton && e->button() != Qt::RightButton) {
         e->ignore();
         return;
     }
-
-    if (!rect().contains(e->pos())) {
-        e->accept();
-        return;
-    }
-
-    KoColor color(Acs::pickColor(m_realPixelCache, e->pos()));
-
+    m_mouseX=e->x();
+    m_ev.setX(qBound(5.0,m_mouseX,m_width-5));
+    m_ev.setY(5);
+    KoColor color(Acs::pickColor(m_realPixelCache, m_ev));
+    m_parentProxy->updateColorPreview(color);
     Acs::ColorRole role = Acs::buttonToRole(e->button());
 
     KConfigGroup cfg =  KSharedConfig::openConfig()->group("advancedColorSelector");
 
     bool onRightClick = cfg.readEntry("shadeSelectorUpdateOnRightClick", false);
     bool onLeftClick = cfg.readEntry("shadeSelectorUpdateOnLeftClick", false);
 
     bool explicitColorReset =
         (e->button() == Qt::LeftButton && onLeftClick) ||
         (e->button() == Qt::RightButton && onRightClick);
 
     m_parentProxy->updateColor(color, role, explicitColorReset);
     e->accept();
 }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    : KisShadeSelectorLineBase(parent),
      m_cachedColorSpace(0),
      m_displayHelpText(false),
      m_parentProxy(parentProxy)
{
    setParam(0, 0, 0, 0, 0, 0);
    updateSettings();
    setMouseTracking(true);
    m_mouseX=width()/2;
    m_ev.setX(0);
    m_ev.setY(5);
}

    return QString("%1|%2|%3|%4|%5|%6|%7").arg(m_lineNumber).arg(m_hueDelta).arg(m_saturationDelta).arg(m_valueDelta).arg(m_hueShift).arg(m_saturationShift).arg(m_valueShift);
}

void KisShadeSelectorLine::fromString(const QString& string)
{
    QStringList strili = string.split('|');
    m_lineNumber = strili.at(0).toInt();
    m_hueDelta = strili.at(1).toDouble();
    m_saturationDelta = strili.at(2).toDouble();
    m_valueDelta = strili.at(3).toDouble();
    if(strili.size()==4) return;            // don't crash, if reading old config files.
    m_hueShift = strili.at(4).toDouble();
    m_saturationShift = strili.at(5).toDouble();
    m_valueShift = strili.at(6).toDouble();
}

void KisShadeSelectorLine::paintEvent(QPaintEvent *)
{

    if (m_cachedColorSpace != m_parentProxy->colorSpace()) {
        m_realPixelCache = new KisPaintDevice(m_parentProxy->colorSpace());
        m_cachedColorSpace = m_parentProxy->colorSpace();
    }

    QPainter wpainter(this);
    QImage renderedImage = m_parentProxy->converter()->toQImage(m_realPixelCache);
    wpainter.drawImage(0, 0, renderedImage);
    wpainter.setPen(QColor(175,175,175));
    wpainter.drawRect(renderedImage.width()/2-5,0,10,renderedImage.height()-1);
    wpainter.setPen(QColor(75,75,75));
    wpainter.drawRect(renderedImage.width()/2-4,0,8,renderedImage.height()-1);
    wpainter.setPen(QColor(175,175,175));
    m_ev.setX(qBound(5.0,m_mouseX,m_width-5));
    wpainter.drawRect(m_ev.x()-5,0,10,renderedImage.height()-1);
    emit update();
    m_width=width();

    if(m_displayHelpText) {
        QString helpText(i18n("delta h=%1 s=%2 v=%3 shift h=%4 s=%5 v=%6",
                         m_hueDelta,
                         m_saturationDelta,
                         m_valueDelta,
                         m_hueShift,
                         m_saturationShift,
                         m_valueShift));
        wpainter.setPen(QColor(255,255,255));
        wpainter.drawText(rect(), helpText);
    }

    emit update();
    m_width=width();

    if(m_displayHelpText) {
        QString helpText(i18n("delta h=%1 s=%2 v=%3 shift h=%4 s=%5 v=%6",
                         m_hueDelta,
                         m_saturationDelta,
                         m_valueDelta,
                         m_hueShift,
                         m_saturationShift,
                         m_valueShift));
        wpainter.setPen(QColor(255,255,255));
        wpainter.drawText(rect(), helpText);
    }

        QString helpText(i18n("delta h=%1 s=%2 v=%3 shift h=%4 s=%5 v=%6",
                         m_hueDelta,
                         m_saturationDelta,
                         m_valueDelta,
                         m_hueShift,
                         m_saturationShift,
                         m_valueShift));
        wpainter.setPen(QColor(255,255,255));
        wpainter.drawText(rect(), helpText);
    }
}

void KisShadeSelectorLine::resizeEvent(QResizeEvent *e)
{
    QSize m_old = e->oldSize();
    QSize m_new = e->size();
    int m_nWidth = m_new.width();
    int m_oWidth = m_old.width();
    m_width = width();
    m_mouseX = m_mouseX * m_nWidth / m_oWidth;
}
void KisShadeSelectorLine::mousePressEvent(QMouseEvent* e)
{
    if(e->button()!=Qt::LeftButton && e->button()!=Qt::RightButton) {
        e->setAccepted(false);
        return;
    }

    m_parentProxy->showColorPreview();
    e->accept();
    m_mouseX = e->x();
}

void KisShadeSelectorLine::mouseMoveEvent(QMouseEvent *e)
{
    if (e->buttons() & Qt::LeftButton){
        m_mouseX=e->x();
        m_ev.setX(qBound(5.0,m_mouseX,m_width-5));
        m_ev.setY(5);
        KoColor color(Acs::pickColor(m_realPixelCache, m_ev));
        m_parentProxy->updateColorPreview(color);
    }
}

void KisShadeSelectorLine::mouseReleaseEvent(QMouseEvent * e)
{
    if (e->button() != Qt::LeftButton && e->button() != Qt::RightButton) {
        e->ignore();
        return;
    }
    m_mouseX=e->x();
    m_ev.setX(qBound(5.0,m_mouseX,m_width-5));
    m_ev.setY(5);
    KoColor color(Acs::pickColor(m_realPixelCache, m_ev));
    m_parentProxy->updateColorPreview(color);
    Acs::ColorRole role = Acs::buttonToRole(e->button());

    KConfigGroup cfg =  KSharedConfig::openConfig()->group("advancedColorSelector");

    bool onRightClick = cfg.readEntry("shadeSelectorUpdateOnRightClick", false);
    bool onLeftClick = cfg.readEntry("shadeSelectorUpdateOnLeftClick", false);

    bool explicitColorReset =
        (e->button() == Qt::LeftButton && onLeftClick) ||
        (e->button() == Qt::RightButton && onRightClick);

    m_parentProxy->updateColor(color, role, explicitColorReset);
    e->accept();
}

        KoColor color(Acs::pickColor(m_realPixelCache, m_ev));
        m_parentProxy->updateColorPreview(color);
    }
}

void KisShadeSelectorLine::mouseReleaseEvent(QMouseEvent * e)
{
    if (e->button() != Qt::LeftButton && e->button() != Qt::RightButton) {
        e->ignore();
        return;
    }
    m_mouseX=e->x();
    m_ev.setX(qBound(5.0,m_mouseX,m_width-5));
    m_ev.setY(5);
    KoColor color(Acs::pickColor(m_realPixelCache, m_ev));
    m_parentProxy->updateColorPreview(color);
    Acs::ColorRole role = Acs::buttonToRole(e->button());

    KConfigGroup cfg =  KSharedConfig::openConfig()->group("advancedColorSelector");

    bool onRightClick = cfg.readEntry("shadeSelectorUpdateOnRightClick", false);
    bool onLeftClick = cfg.readEntry("shadeSelectorUpdateOnLeftClick", false);

    bool explicitColorReset =
        (e->button() == Qt::LeftButton && onLeftClick) ||
        (e->button() == Qt::RightButton && onRightClick);

    m_parentProxy->updateColor(color, role, explicitColorReset);
    e->accept();
}

    KoColor color(Acs::pickColor(m_realPixelCache, m_ev));
    m_parentProxy->updateColorPreview(color);
    Acs::ColorRole role = Acs::buttonToRole(e->button());

    KConfigGroup cfg =  KSharedConfig::openConfig()->group("advancedColorSelector");

    bool onRightClick = cfg.readEntry("shadeSelectorUpdateOnRightClick", false);
    bool onLeftClick = cfg.readEntry("shadeSelectorUpdateOnLeftClick", false);

    bool explicitColorReset =
        (e->button() == Qt::LeftButton && onLeftClick) ||
        (e->button() == Qt::RightButton && onRightClick);

    m_parentProxy->updateColor(color, role, explicitColorReset);
    e->accept();
}

```

### The later fix (a01eb494663b3ee76dddfb10446911cc573465bf, 3 days later): Fix small issues in Minimal Shade Selector
```
a01eb494663b3ee76dddfb10446911cc573465bf
2016-03-17
Fix small issues in Minimal Shade Selector

1) Use 'Gradient' switch. It restores the 'color patches' to work
   correctly.

2) Save the presence of the mouse click to not let hover over all
   the sliders.


diff --git a/plugins/extensions/dockers/advancedcolorselector/kis_shade_selector_line.cpp b/plugins/extensions/dockers/advancedcolorselector/kis_shade_selector_line.cpp
index c7381d84f5..fa743d6bfd 100644
--- a/plugins/extensions/dockers/advancedcolorselector/kis_shade_selector_line.cpp
+++ b/plugins/extensions/dockers/advancedcolorselector/kis_shade_selector_line.cpp
@@ -43,12 +43,11 @@ KisShadeSelectorLine::KisShadeSelectorLine(KisColorSelectorBaseProxy *parentProx
 {
     setParam(0, 0, 0, 0, 0, 0);
     updateSettings();
     setMouseTracking(true);
     m_mouseX=width()/2;
-    m_ev.setX(0);
-    m_ev.setY(5);
+    m_isDown=false;
 }
 
 KisShadeSelectorLine::KisShadeSelectorLine(qreal hueDelta, qreal satDelta, qreal valDelta,
                                            KisColorSelectorBaseProxy *parentProxy, QWidget *parent, qreal hueShift, qreal satShift, qreal valShift) :
     KisShadeSelectorLineBase(parent),
@@ -57,12 +56,11 @@ KisShadeSelectorLine::KisShadeSelectorLine(qreal hueDelta, qreal satDelta, qreal
     m_parentProxy(parentProxy)
 {
     setParam(hueDelta, satDelta, valDelta, hueShift, satShift, valShift);
     updateSettings();
     m_mouseX=width()/2;
-    m_ev.setX(0);
-    m_ev.setY(5);
+    m_isDown=false;
 }
 
 KisShadeSelectorLine::~KisShadeSelectorLine()
 {
 }
@@ -138,14 +136,24 @@ void KisShadeSelectorLine::paintEvent(QPaintEvent *)
     else {
         patchCount = m_patchCount;
         patchSpacing = 3;
     }
     qreal patchWidth = (width()-patchSpacing*patchCount)/qreal(patchCount);
-
-    qreal hueStep=m_hueDelta/qreal(patchCount-10);
-    qreal saturationStep=m_saturationDelta/qreal(patchCount-10);
-    qreal valueStep=m_valueDelta/qreal(patchCount-10);
+    qreal hueStep;
+    qreal saturationStep;
+    qreal valueStep;
+
+    if(m_gradient){
+       hueStep=m_hueDelta/qreal(patchCount-10);
+       saturationStep=m_saturationDelta/qreal(patchCount-10);
+       valueStep=m_valueDelta/qreal(patchCount-10);
+    }
+    else{
+       hueStep=m_hueDelta/qreal(patchCount);
+       saturationStep=m_saturationDelta/qreal(patchCount);
+       valueStep=m_valueDelta/qreal(patchCount);
+    }
 
     qreal baseHue;
     qreal baseSaturation;
     qreal baseValue;
     m_parentProxy->converter()->
@@ -159,11 +167,11 @@ void KisShadeSelectorLine::paintEvent(QPaintEvent *)
         while (hue > 1.0) hue -= 1.0;
 
         qreal saturation = qBound<qreal>(0., baseSaturation + (i * saturationStep) + m_saturationShift, 1.);
         qreal value = qBound<qreal>(0., baseValue + (i * valueStep) + m_valueShift, 1.);
 
-        if (qAbs(i) <= 5) {
+        if (qAbs(i) <= 5 && m_gradient) {
             hue = baseHue;
             saturation=baseSaturation;
             value=baseValue;
         }
 
@@ -177,17 +185,21 @@ void KisShadeSelectorLine::paintEvent(QPaintEvent *)
     }
 
     QPainter wpainter(this);
     QImage renderedImage = m_parentProxy->converter()->toQImage(m_realPixelCache);
     wpainter.drawImage(0, 0, renderedImage);
-    wpainter.setPen(QColor(175,175,175));
-    wpainter.drawRect(renderedImage.width()/2-5,0,10,renderedImage.height()-1);
-    wpainter.setPen(QColor(75,75,75));
-    wpainter.drawRect(renderedImage.width()/2-4,0,8,renderedImage.height()-1);
-    wpainter.setPen(QColor(175,175,175));
-    m_ev.setX(qBound(5.0,m_mouseX,m_width-5));
-    wpainter.drawRect(m_ev.x()-5,0,10,renderedImage.height()-1);
+    if (m_gradient) {
+        wpainter.setPen(QColor(175,175,175));
+        wpainter.drawRect(renderedImage.width()/2-5,0,10,renderedImage.height()-1);
+        wpainter.setPen(QColor(75,75,75));
+        wpainter.drawRect(renderedImage.width()/2-4,0,8,renderedImage.height()-1);
+        wpainter.setPen(QColor(175,175,175));
+        qreal mouseX = (qBound(5.0,m_mouseX,m_width-5));
+        wpainter.drawRect(mouseX-5,0,10,renderedImage.height()-1);
+        wpainter.setPen(QColor(75,75,75));
+        wpainter.drawRect(mouseX-4,0,8,renderedImage.height()-1);
+    }
     m_width=width();
 
     if(m_displayHelpText) {
         QString helpText(i18n("delta h=%1 s=%2 v=%3 shift h=%4 s=%5 v=%6",
                          m_hueDelta,
@@ -214,23 +226,25 @@ void KisShadeSelectorLine::mousePressEvent(QMouseEvent* e)
 {
     if(e->button()!=Qt::LeftButton && e->button()!=Qt::RightButton) {
         e->setAccepted(false);
         return;
     }
-
-    m_parentProxy->showColorPreview();
-    e->accept();
-    m_mouseX = e->x();
+    if (e->y() > 0 && e->y() < height()) {
+        m_parentProxy->showColorPreview();
+        e->accept();
+        m_mouseX = e->x();
+        m_isDown=true;
+        update();
+     }
 }
 
 void KisShadeSelectorLine::mouseMoveEvent(QMouseEvent *e)
 {
-    if (e->buttons() & Qt::LeftButton){
+    if ((m_isDown) && (e->buttons() & Qt::LeftButton)) {
         m_mouseX=e->x();
-        m_ev.setX(qBound(5.0,m_mouseX,m_width-5));
-        m_ev.setY(5);
-        KoColor color(Acs::pickColor(m_realPixelCache, m_ev));
+        const QPoint mouseEv ((qBound(5.0,m_mouseX,m_width-5)),5);
+        KoColor color(Acs::pickColor(m_realPixelCache, mouseEv));
         m_parentProxy->updateColorPreview(color);
         update();
     }
 }
 
@@ -239,13 +253,12 @@ void KisShadeSelectorLine::mouseReleaseEvent(QMouseEvent * e)
     if (e->button() != Qt::LeftButton && e->button() != Qt::RightButton) {
         e->ignore();
         return;
     }
     m_mouseX=e->x();
-    m_ev.setX(qBound(5.0,m_mouseX,m_width-5));
-    m_ev.setY(5);
-    KoColor color(Acs::pickColor(m_realPixelCache, m_ev));
+    const QPoint mouseEv ((qBound(5.0,m_mouseX,m_width-5)),5);
+    KoColor color(Acs::pickColor(m_realPixelCache, mouseEv));
     m_parentProxy->updateColorPreview(color);
     Acs::ColorRole role = Acs::buttonToRole(e->button());
 
     KConfigGroup cfg =  KSharedConfig::openConfig()->group("advancedColorSelector");
 
@@ -256,6 +269,7 @@ void KisShadeSelectorLine::mouseReleaseEvent(QMouseEvent * e)
         (e->button() == Qt::LeftButton && onLeftClick) ||
         (e->button() == Qt::RightButton && onRightClick);
 
     m_parentProxy->updateColor(color, role, explicitColorReset);
     e->accept();
+    m_isDown=false;
 }

```


## base: fb2c372:KoConfigAuthorPage.cpp

commit fb2c372e058f0ead03108ddf58b5311d3182a112 (2017-12-30): Make the list of author position suggestions easier to translate.
file: libs/widgets/KoConfigAuthorPage.cpp

### The change
```
diff --git a/libs/widgets/KoConfigAuthorPage.cpp b/libs/widgets/KoConfigAuthorPage.cpp
index ffbd673650..97d19dbd6a 100644
--- a/libs/widgets/KoConfigAuthorPage.cpp
+++ b/libs/widgets/KoConfigAuthorPage.cpp
@@ -63,70 +63,66 @@ public:
     QStringList positions;
     QStringList contactModes;
     QStringList contactKeys;
     QString defaultAuthor;
 };
 
 
 KoConfigAuthorPage::KoConfigAuthorPage()
         : d(new Private)
 {
     QGridLayout *layout = new QGridLayout;
 
     d->combo = new QComboBox();
     layout->addWidget(d->combo, 0, 0);
     QToolButton *newUser = new QToolButton();
     newUser->setIcon(koIcon("list-add"));
     newUser->setToolTip(i18n("Add new author profile (starts out as a copy of current)"));
     layout->addWidget(newUser, 0, 1);
     d->deleteUser = new QToolButton();
     d->deleteUser->setIcon(koIcon("trash-empty"));
     d->deleteUser->setToolTip(i18n("Delete the author profile"));
     layout->addWidget(d->deleteUser, 0, 2);
     QFrame *f = new QFrame();
     f->setFrameStyle(QFrame::HLine | QFrame::Sunken);
     layout->addWidget(f, 1, 0);
     d->stack = new QStackedWidget();
     layout->addWidget(d->stack, 2, 0, 1, 3);
     setLayout(layout);
 
     //list of positions that we can use to provide useful autocompletion.
-    d->positions << i18n("Adapter") << i18n("Animator") << i18n("Artist")
-                 << i18n("Art Director") << i18n("Author") << i18n("Assistant Editor")
-                 << i18n("Background Artist") << i18n("Cartoonist") << i18n("Colorist")
-                 << i18n("Concept Artist") << i18n("Corrector") << i18n("Cover Artist")
-                 << i18n("Creator") << i18n("Designer") << i18n("Editor")
-                 << i18n("Inker") << i18n("Letterer") << i18n("Matte Painter")
-                 << i18n("Painter") << i18n("Penciller") << i18n("Proofreader")
-                 << i18n("Pixel Artist") << i18n("Redliner") << i18n("Sprite Artist")
-                 << i18n("Typographer") << i18n("Texture Artist") << i18n("Translator")
-                 << i18n("Writer") << i18n("Other");
+    d->positions << QString(i18nc("This is a list of suggestions for positions an artist can take, seperated by comma","Adapter,Animator,Artist,Art Director,Author,Assistant,"
+                                 "Editor,Background,Artist,Cartoonist,Colorist,Concept Artist,"
+                                 "Corrector,Cover Artist,Creator,Designer,Editor,Inker,"
+                                 "Letterer,Matte Painter,Painter,Penciller,Proofreader,"
+                                 "Pixel Artist,Redliner,Sprite Artist,Typographer,Texture Artist,"
+                                 "Translator,Writer,Other")).split(",");
 
     //Keep these two in sync!
     d->contactModes << i18n("Homepage") << i18n("Email") << i18n("Post Address") << i18n("Telephone") << i18n("Fax");
     d->contactKeys << "homepage" << "email" << "address" << "telephone" << "fax";
     QStringList headerlabels;
     headerlabels<< i18n("Type") << i18n("Entry");
 
     Ui::KoConfigAuthorPage *aUi = new Ui::KoConfigAuthorPage();
     QWidget *w = new QWidget;
     d->defaultAuthor = i18n("Anonymous");
 
     QStringList profilesNew;
     QString authorInfo = QStandardPaths::writableLocation(QStandardPaths::AppDataLocation) + "/authorinfo/";
     QDir dir(authorInfo);
     QStringList filters = QStringList() << "*.authorinfo";
     Q_FOREACH(const QString &entry, dir.entryList(filters)) {
         QFile file(dir.absoluteFilePath(entry));
         if (file.exists()) {
             file.open(QFile::ReadOnly);
             QByteArray ba = file.readAll();
             file.close();
             QDomDocument doc = QDomDocument();
             doc.setContent(ba);
             QDomElement root = doc.firstChildElement();
             aUi = new Ui::KoConfigAuthorPage();
             w = new QWidget;
             aUi->setupUi(w);
             QString profile = root.attribute("name");
 
             QDomElement el = root.firstChildElement("nickname");
@@ -144,60 +140,63 @@ KoConfigAuthorPage::KoConfigAuthorPage()
             el = root.firstChildElement("familyname");
             if (!el.isNull()) {
                 aUi->leLastName->setText(el.text());
             }
             el = root.firstChildElement("title");
             if (!el.isNull()) {
                 aUi->leTitle->setText(el.text());
             }
             el = root.firstChildElement("position");
             if (!el.isNull()) {
                 aUi->lePosition->setText(el.text());
             }
             el = root.firstChildElement("company");
             if (!el.isNull()) {
                 aUi->leCompany->setText(el.text());
             }
 
             aUi->tblContactInfo->setItemDelegate(new KoContactInfoDelegate(this, d->contactModes));
             QStandardItemModel *modes = new QStandardItemModel();
             aUi->tblContactInfo->setModel(modes);
             el = root.firstChildElement("contact");
             while (!el.isNull()) {
                 QList<QStandardItem *> list;
                 QString type = d->contactModes.at(d->contactKeys.indexOf(el.attribute("type")));
                 list.append(new QStandardItem(type));
                 list.append(new QStandardItem(el.text()));
                 modes->appendRow(list);
                 el = el.nextSiblingElement("contact");
             }
             modes->setHorizontalHeaderLabels(headerlabels);
+            QCompleter *positionSuggestions = new QCompleter(d->positions);
+            positionSuggestions->setCaseSensitivity(Qt::CaseInsensitive);
+            aUi->lePosition->setCompleter(positionSuggestions);
 
             connect(aUi->btnAdd, SIGNAL(clicked()), this, SLOT(addContactEntry()));
             connect(aUi->btnRemove, SIGNAL(clicked()), this, SLOT(removeContactEntry()));
 
             d->combo->addItem(profile);
             profilesNew.append(profile);
             d->profileUiList.append(aUi);
             d->stack->addWidget(w);
         }
     }
 
     // Add all the user defined profiles (old type)
     KConfig *config = KoGlobal::calligraConfig();
     KConfigGroup authorGroup(config, "Author");
     QStringList profiles = authorGroup.readEntry("profile-names", QStringList());
 
 
     // Add a default profile
     aUi = new Ui::KoConfigAuthorPage();
     w = new QWidget;
     if (profiles.contains(d->defaultAuthor)==false || profilesNew.contains(d->defaultAuthor)) {
         //w->setEnabled(false);
         aUi->setupUi(w);
         w->setEnabled(false);
         d->combo->addItem(d->defaultAuthor);
         d->stack->addWidget(w);
         //KUser user(KUser::UseRealUserID);
         //aUi->leFullName->setText(user.property(KUser::FullName).toString());
         //aUi->lePhoneWork->setText(user.property(KUser::WorkPhone).toString());
         //aUi->lePhoneHome->setText(user.property(KUser::HomePhone).toString());


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        : d(new Private)
{
    QGridLayout *layout = new QGridLayout;

    d->combo = new QComboBox();
    layout->addWidget(d->combo, 0, 0);
    QToolButton *newUser = new QToolButton();
    newUser->setIcon(koIcon("list-add"));
    newUser->setToolTip(i18n("Add new author profile (starts out as a copy of current)"));
    layout->addWidget(newUser, 0, 1);
    d->deleteUser = new QToolButton();
    d->deleteUser->setIcon(koIcon("trash-empty"));
    d->deleteUser->setToolTip(i18n("Delete the author profile"));
    layout->addWidget(d->deleteUser, 0, 2);
    QFrame *f = new QFrame();
    f->setFrameStyle(QFrame::HLine | QFrame::Sunken);
    layout->addWidget(f, 1, 0);
    d->stack = new QStackedWidget();
    layout->addWidget(d->stack, 2, 0, 1, 3);
    setLayout(layout);

    //list of positions that we can use to provide useful autocompletion.
    d->positions << QString(i18nc("This is a list of suggestions for positions an artist can take, seperated by comma","Adapter,Animator,Artist,Art Director,Author,Assistant,"
                                 "Editor,Background,Artist,Cartoonist,Colorist,Concept Artist,"
                                 "Corrector,Cover Artist,Creator,Designer,Editor,Inker,"
                                 "Letterer,Matte Painter,Painter,Penciller,Proofreader,"
                                 "Pixel Artist,Redliner,Sprite Artist,Typographer,Texture Artist,"
                                 "Translator,Writer,Other")).split(",");

    //Keep these two in sync!
    d->contactModes << i18n("Homepage") << i18n("Email") << i18n("Post Address") << i18n("Telephone") << i18n("Fax");
    d->contactKeys << "homepage" << "email" << "address" << "telephone" << "fax";
    QStringList headerlabels;
    headerlabels<< i18n("Type") << i18n("Entry");

    Ui::KoConfigAuthorPage *aUi = new Ui::KoConfigAuthorPage();
    QWidget *w = new QWidget;
    d->defaultAuthor = i18n("Anonymous");

    QStringList profilesNew;
    QString authorInfo = QStandardPaths::writableLocation(QStandardPaths::AppDataLocation) + "/authorinfo/";
    QDir dir(authorInfo);
    QStringList filters = QStringList() << "*.authorinfo";
    Q_FOREACH(const QString &entry, dir.entryList(filters)) {
        QFile file(dir.absoluteFilePath(entry));
        if (file.exists()) {
            file.open(QFile::ReadOnly);
            QByteArray ba = file.readAll();
            file.close();
            QDomDocument doc = QDomDocument();
            doc.setContent(ba);
            QDomElement root = doc.firstChildElement();
            aUi = new Ui::KoConfigAuthorPage();
            w = new QWidget;
            aUi->setupUi(w);
            QString profile = root.attribute("name");

            QDomElement el = root.firstChildElement("nickname");
            if (!el.isNull()) {
                aUi->leNickName->setText(el.text());
            }
            el = root.firstChildElement("givenname");
            if (!el.isNull()) {
                aUi->leFirstName->setText(el.text());
            }
            el = root.firstChildElement("middlename");
            if (!el.isNull()) {
                aUi->leInitials->setText(el.text());
            }
            el = root.firstChildElement("familyname");
            if (!el.isNull()) {
                aUi->leLastName->setText(el.text());
            }
            el = root.firstChildElement("title");
            if (!el.isNull()) {
                aUi->leTitle->setText(el.text());
            }
            el = root.firstChildElement("position");
            if (!el.isNull()) {
                aUi->lePosition->setText(el.text());
            }
            el = root.firstChildElement("company");
            if (!el.isNull()) {
                aUi->leCompany->setText(el.text());
            }

            aUi->tblContactInfo->setItemDelegate(new KoContactInfoDelegate(this, d->contactModes));
            QStandardItemModel *modes = new QStandardItemModel();
            aUi->tblContactInfo->setModel(modes);
            el = root.firstChildElement("contact");
            while (!el.isNull()) {
                QList<QStandardItem *> list;
                QString type = d->contactModes.at(d->contactKeys.indexOf(el.attribute("type")));
                list.append(new QStandardItem(type));
                list.append(new QStandardItem(el.text()));
                modes->appendRow(list);
                el = el.nextSiblingElement("contact");
            }
            modes->setHorizontalHeaderLabels(headerlabels);
            QCompleter *positionSuggestions = new QCompleter(d->positions);
            positionSuggestions->setCaseSensitivity(Qt::CaseInsensitive);
            aUi->lePosition->setCompleter(positionSuggestions);

            connect(aUi->btnAdd, SIGNAL(clicked()), this, SLOT(addContactEntry()));
            connect(aUi->btnRemove, SIGNAL(clicked()), this, SLOT(removeContactEntry()));

            d->combo->addItem(profile);
            profilesNew.append(profile);
            d->profileUiList.append(aUi);
            d->stack->addWidget(w);
        }
    }

    // Add all the user defined profiles (old type)
    KConfig *config = KoGlobal::calligraConfig();
    KConfigGroup authorGroup(config, "Author");
    QStringList profiles = authorGroup.readEntry("profile-names", QStringList());


    // Add a default profile
    aUi = new Ui::KoConfigAuthorPage();
    w = new QWidget;
    if (profiles.contains(d->defaultAuthor)==false || profilesNew.contains(d->defaultAuthor)) {
        //w->setEnabled(false);
        aUi->setupUi(w);
        w->setEnabled(false);
        d->combo->addItem(d->defaultAuthor);
        d->stack->addWidget(w);
        //KUser user(KUser::UseRealUserID);
        //aUi->leFullName->setText(user.property(KUser::FullName).toString());
        //aUi->lePhoneWork->setText(user.property(KUser::WorkPhone).toString());
        //aUi->lePhoneHome->setText(user.property(KUser::HomePhone).toString());
        //KEMailSettings eMailSettings;
        //aUi->leEmail->setText(eMailSettings.getSetting(KEMailSettings::EmailAddress));
        d->profileUiList.append(aUi);
    }

    foreach (const QString &profile , profiles) {
        if (profilesNew.contains(profile)==false) {
            KConfigGroup cgs(&authorGroup, "Author-" + profile);
            aUi = new Ui::KoConfigAuthorPage();
            w = new QWidget;
            aUi->setupUi(w);
            aUi->leNickName->setText(cgs.readEntry("creator"));
            aUi->leFirstName->setText(cgs.readEntry("creator-first-name"));
            aUi->leLastName->setText(cgs.readEntry("creator-last-name"));
            aUi->leInitials->setText(cgs.readEntry("initial"));
            aUi->leTitle->setText(cgs.readEntry("author-title"));
            aUi->lePosition->setText(cgs.readEntry("position"));
            QCompleter *positionSuggestions = new QCompleter(d->positions);
            positionSuggestions->setCaseSensitivity(Qt::CaseInsensitive);
            aUi->lePosition->setCompleter(positionSuggestions);
            aUi->leCompany->setText(cgs.readEntry("company"));

            aUi->tblContactInfo->setItemDelegate(new KoContactInfoDelegate(this, d->contactModes));
            QStandardItemModel *modes = new QStandardItemModel();
            aUi->tblContactInfo->setModel(modes);
            if (cgs.hasKey("email")) {
                QList<QStandardItem *> list;
                QString email = d->contactModes.at(d->contactKeys.indexOf("email"));
                list.append(new QStandardItem(email));
                list.append(new QStandardItem(cgs.readEntry("email")));
                modes->appendRow(list);
            }
            if (cgs.hasKey("telephone-work")) {
                QList<QStandardItem *> list;
                QString tel = d->contactModes.at(d->contactKeys.indexOf("telephone"));
                list.append(new QStandardItem(tel));
                list.append(new QStandardItem(cgs.readEntry("telephone-work")));
                modes->appendRow(list);
            }
            if (cgs.hasKey("fax")) {
                QList<QStandardItem *> list;
                QString fax = d->contactModes.at(d->contactKeys.indexOf("fax"));
                list.append(new QStandardItem(fax));
                list.append(new QStandardItem(cgs.readEntry("fax")));
                modes->appendRow(list);
            }
            QStringList postal;
            postal << cgs.readEntry("street") << cgs.readEntry("postal-code") << cgs.readEntry("city") << cgs.readEntry("country");
            QString address;
            Q_FOREACH(QString part, postal) {
                if (!part.isEmpty()) {
                    address+= part + "\n";
                }
            }
            if (!address.isEmpty()) {
                QList<QStandardItem *> list;
                QString add = d->contactModes.at(d->contactKeys.indexOf("address"));
                list.append(new QStandardItem(add));
                list.append(new QStandardItem(address));
                modes->appendRow(list);
            }
            modes->setHorizontalHeaderLabels(headerlabels);
            connect(aUi->btnAdd, SIGNAL(clicked()), this, SLOT(addContactEntry()));
            connect(aUi->btnRemove, SIGNAL(clicked()), this, SLOT(removeContactEntry()));

            d->combo->addItem(profile);
            d->profileUiList.append(aUi);
            d->stack->addWidget(w);
        }
    }

    // Connect slots
    connect(d->combo, SIGNAL(currentIndexChanged(int)), this, SLOT(profileChanged(int)));
    connect(newUser, SIGNAL(clicked(bool)), this, SLOT(addUser()));
    connect(d->deleteUser, SIGNAL(clicked(bool)), this, SLOT(deleteUser()));
    profileChanged(0);
}

        QFile file(dir.absoluteFilePath(entry));
        if (file.exists()) {
            file.open(QFile::ReadOnly);
            QByteArray ba = file.readAll();
            file.close();
            QDomDocument doc = QDomDocument();
            doc.setContent(ba);
            QDomElement root = doc.firstChildElement();
            aUi = new Ui::KoConfigAuthorPage();
            w = new QWidget;
            aUi->setupUi(w);
            QString profile = root.attribute("name");

            QDomElement el = root.firstChildElement("nickname");
            if (!el.isNull()) {
                aUi->leNickName->setText(el.text());
            }
            el = root.firstChildElement("givenname");
            if (!el.isNull()) {
                aUi->leFirstName->setText(el.text());
            }
            el = root.firstChildElement("middlename");
            if (!el.isNull()) {
                aUi->leInitials->setText(el.text());
            }
            el = root.firstChildElement("familyname");
            if (!el.isNull()) {
                aUi->leLastName->setText(el.text());
            }
            el = root.firstChildElement("title");
            if (!el.isNull()) {
                aUi->leTitle->setText(el.text());
            }
            el = root.firstChildElement("position");
            if (!el.isNull()) {
                aUi->lePosition->setText(el.text());
            }
            el = root.firstChildElement("company");
            if (!el.isNull()) {
                aUi->leCompany->setText(el.text());
            }

            aUi->tblContactInfo->setItemDelegate(new KoContactInfoDelegate(this, d->contactModes));
            QStandardItemModel *modes = new QStandardItemModel();
            aUi->tblContactInfo->setModel(modes);
            el = root.firstChildElement("contact");
            while (!el.isNull()) {
                QList<QStandardItem *> list;
                QString type = d->contactModes.at(d->contactKeys.indexOf(el.attribute("type")));
                list.append(new QStandardItem(type));
                list.append(new QStandardItem(el.text()));
                modes->appendRow(list);
                el = el.nextSiblingElement("contact");
            }
            modes->setHorizontalHeaderLabels(headerlabels);
            QCompleter *positionSuggestions = new QCompleter(d->positions);
            positionSuggestions->setCaseSensitivity(Qt::CaseInsensitive);
            aUi->lePosition->setCompleter(positionSuggestions);

            connect(aUi->btnAdd, SIGNAL(clicked()), this, SLOT(addContactEntry()));
            connect(aUi->btnRemove, SIGNAL(clicked()), this, SLOT(removeContactEntry()));

            d->combo->addItem(profile);
            profilesNew.append(profile);
            d->profileUiList.append(aUi);
            d->stack->addWidget(w);
        }

```

### The later fix (3e7ce45e794ba78a1bdf904d7cc16dedaeebf31e, 1 days later): Fix minor typos
```
3e7ce45e794ba78a1bdf904d7cc16dedaeebf31e
2017-12-31
Fix minor typos



diff --git a/libs/widgets/KoConfigAuthorPage.cpp b/libs/widgets/KoConfigAuthorPage.cpp
index 97d19dbd6a..b581bfb555 100644
--- a/libs/widgets/KoConfigAuthorPage.cpp
+++ b/libs/widgets/KoConfigAuthorPage.cpp
@@ -89,12 +89,12 @@ KoConfigAuthorPage::KoConfigAuthorPage()
     layout->addWidget(d->stack, 2, 0, 1, 3);
     setLayout(layout);
 
     //list of positions that we can use to provide useful autocompletion.
     d->positions << QString(i18nc("This is a list of suggestions for positions an artist can take, seperated by comma","Adapter,Animator,Artist,Art Director,Author,Assistant,"
-                                 "Editor,Background,Artist,Cartoonist,Colorist,Concept Artist,"
-                                 "Corrector,Cover Artist,Creator,Designer,Editor,Inker,"
+                                 "Editor,Background,Cartoonist,Colorist,Concept Artist,"
+                                 "Corrector,Cover Artist,Creator,Designer,Inker,"
                                  "Letterer,Matte Painter,Painter,Penciller,Proofreader,"
                                  "Pixel Artist,Redliner,Sprite Artist,Typographer,Texture Artist,"
                                  "Translator,Writer,Other")).split(",");
 
     //Keep these two in sync!

```


## base: 4d522e1:KisHsvColorSlider.cpp

commit 4d522e19b3966bae98ec0913d408fd71d0ebf59c (2022-04-27): Adds HSV a color picker to the Specific Color Selector
file: libs/widgets/KisHsvColorSlider.cpp

### The change
```
diff --git a/libs/widgets/KisHsvColorSlider.cpp b/libs/widgets/KisHsvColorSlider.cpp
new file mode 100644
index 0000000000..414073d07d
--- /dev/null
+++ b/libs/widgets/KisHsvColorSlider.cpp
@@ -0,0 +1,235 @@
+/*
+ *  SPDX-FileCopyrightText: 2022 Sam Linnfer <littlelightlittlefire@gmail.com>
+ *
+ *  SPDX-License-Identifier: LGPL-2.0-or-later
+ */
+#include "KisHsvColorSlider.h"
+
+#include "KoColorSpace.h"
+#include <KoColor.h>
+
+#include <QPainter>
+#include <QTimer>
+#include <QStyleOption>
+#include <QPointer>
+#include "KoColorDisplayRendererInterface.h"
+
+namespace {
+    const qreal EPSILON = 1e6;
+    const int ARROW_SIZE = 8;
+}
+
+struct Q_DECL_HIDDEN KisHsvColorSlider::Private
+{
+    Private()
+        : minColor()
+        , maxColor()
+        , pixmap()
+        , upToDate(false)
+        , displayRenderer(nullptr)
+        , circularHue(false)
+    {
+
+    }
+
+    KoColor minColor;
+    KoColor maxColor;
+    QPixmap pixmap;
+    bool upToDate;
+    QPointer<KoColorDisplayRendererInterface> displayRenderer;
+
+    // If the min and max color has the same hue, should the widget display the entire gamut of hues.
+    bool circularHue;
+};
+
+KisHsvColorSlider::KisHsvColorSlider(QWidget *parent, KoColorDisplayRendererInterface *displayRenderer)
+    : KSelector(parent)
+    , d(new Private)
+{
+    setMaximum(255);
+    d->displayRenderer = displayRenderer;
+    connect(d->displayRenderer, SIGNAL(displayConfigurationChanged()), SLOT(update()), Qt::UniqueConnection);
+}
+
+KisHsvColorSlider::KisHsvColorSlider(Qt::Orientation orientation, QWidget *parent, KoColorDisplayRendererInterface *displayRenderer)
+    : KSelector(orientation, parent)
+    , d(new Private)
+{
+    setMaximum(255);
+    d->displayRenderer = displayRenderer;
+    connect(d->displayRenderer, SIGNAL(displayConfigurationChanged()), SLOT(update()), Qt::UniqueConnection);
+}
+
+KisHsvColorSlider::~KisHsvColorSlider()
+{
+    delete d;
+}
+
+void KisHsvColorSlider::setColors(const KoColor& mincolor, const KoColor& maxcolor)
+{
+    d->minColor = mincolor;
+    d->maxColor = maxcolor;
+    d->upToDate = false;
+    QTimer::singleShot(1, this, SLOT(update()));
+}
+
+void KisHsvColorSlider::setCircularHue(bool value) {
+    d->circularHue = value;
+}
+
+void KisHsvColorSlider::baseRange(qreal &minH, qreal &minS, qreal &minV, qreal &dH, qreal &dS, qreal &dV) const {
+    QColor minColor = d->minColor.toQColor();
+    QColor maxColor = d->maxColor.toQColor();
+
+    minColor.getHsvF(&minH, &minS, &minV);
+
+    qreal maxH, maxS, maxV;
+    maxColor.getHsvF(&maxH, &maxS, &maxV);
+
+    // getHsvF can return -1 values for hue
+    // this happens when the color whites out and the hue informaiton is destroyed
+    // e.g. for all x, hsv(x, 0, 1) is always rgb(255, 255, 255) white
+    if (minH < 0 && maxH < 0) {
+        minH = 0;
+        maxH = 0;
+    } else if (minH < 0 && maxH > 0) {
+        minH = maxH;
+    } else if (minH > 0 && maxH < 0) {
+        maxH = minH;
+    }
+
+    dH = maxH - minH;
+    if (d->circularHue) {
+        if (dH < EPSILON) {
+            dH += 1;
+        }
+    } else {
+        dH = 0;
+    }
+
+    dS = maxS - minS;
+    dV = maxV - minV;
+}
+
+KoColor KisHsvColorSlider::currentColor() const
+{
+    qreal minH, minS, minV;
+    qreal dH, dS, dV;
+
+    baseRange(minH, minS, minV, dH, dS, dV);
+
+    const qreal t = (value() - minimum()) / qreal(maximum() - minimum()) * 255;
+
+    const qreal h = fmod(minH + t * dH, 1);
+    const qreal s = minS + t * dS;
+    const qreal v = minV + t * dV;
+
+    QColor color;
+    color.setHsvF(h, s, v);
+
+    KoColor c(d->minColor.colorSpace());
+    c.fromQColor(color);
+    return c;
+}
+
+void KisHsvColorSlider::drawContents(QPainter *painter)
+{
+    QPixmap checker(8, 8);
+    QPainter p(&checker);
+    p.fillRect(0, 0, 4, 4, Qt::lightGray);
+    p.fillRect(4, 0, 4, 4, Qt::darkGray);
+    p.fillRect(0, 4, 4, 4, Qt::darkGray);
+    p.fillRect(4, 4, 4, 4, Qt::lightGray);
+    p.end();
+    QRect contentsRect_(contentsRect());
+    painter->fillRect(contentsRect_, QBrush(checker));
+
+    if (!d->upToDate || d->pixmap.isNull() || d->pixmap.width() != contentsRect_.width()
+        || d->pixmap.height() != contentsRect_.height())
+    {
+        qreal minH, minS, minV;
+        qreal dH, dS, dV;
+
+        baseRange(minH, minS, minV, dH, dS, dV);
+
+        QImage image(contentsRect_.width(), contentsRect_.height(), QImage::Format_ARGB32);
+
+        if (orientation() == Qt::Horizontal) {
+            if (contentsRect_.width() > 0) {
+                for (int x = 0; x < contentsRect_.width(); x++) {
+                    const qreal t = static_cast<qreal>(x) / (contentsRect_.width());
+
+                    const qreal h = fmod(minH + t * dH, 1);
+                    const qreal s = minS + t * dS;
+                    const qreal v = minV + t * dV;
+
+                    QColor color;
+                    color.setHsvF(h, s, v);
+
+                    for (int y = 0; y < contentsRect_.height(); y++) {
+                        image.setPixel(x, y, color.rgba());
+                    }
+                }
+            }
+        } else {
+            if (contentsRect_.height() > 0) {
+                for (int y = 0; y < contentsRect_.height(); y++) {
+                    const qreal t = static_cast<qreal>(y) / (contentsRect_.height());
+
+                    const qreal h = fmod(minH + t * dH, 1);
+                    const qreal s = minS + t * dS;
+                    const qreal v = minV + t * dV;
+
+                    QColor color;
+                    color.setHsvF(h, s, v);
+
+                    for (int x = 0; x < contentsRect_.width(); x++) {
+                        image.setPixel(x, y, color.rgba());
+                    }
+                }
+            }
+        }
+        d->pixmap = QPixmap::fromImage(image);
+        d->upToDate = true;
+    }
+
+    painter->drawPixmap(contentsRect_, d->pixmap, QRect(0, 0, d->pixmap.width(), d->pixmap.height()));
+}
+
+void KisHsvColorSlider::drawArrow(QPainter *painter, const QPoint &pos)
+{
+    painter->setPen(QPen(palette().text().color(), 0));
+    painter->setBrush(palette().text());
+
+    QStyleOption o;
+    o.initFrom(this);
+    o.state &= ~QStyle::State_MouseOver;
+
+    if (orientation() == Qt::Vertical) {
+        o.rect = QRect(pos.x(), pos.y() - ARROW_SIZE / 2, ARROW_SIZE, ARROW_SIZE);
+    } else {
+        o.rect = QRect(pos.x() - ARROW_SIZE / 2, pos.y(), ARROW_SIZE, ARROW_SIZE);
+    }
+
+    QStyle::PrimitiveElement arrowPE;
+    switch (arrowDirection()) {
+    case Qt::UpArrow:
+        arrowPE = QStyle::PE_IndicatorArrowUp;
+        break;
+    case Qt::DownArrow:
+        arrowPE = QStyle::PE_IndicatorArrowDown;
+        break;
+    case Qt::RightArrow:
+        arrowPE = QStyle::PE_IndicatorArrowRight;
+        break;
+    case Qt::LeftArrow:
+        arrowPE = QStyle::PE_IndicatorArrowLeft;
+        break;
+    default:
+        arrowPE = QStyle::PE_IndicatorArrowLeft;
+        break;
+    }
+
+    style()->drawPrimitive(arrowPE, &o, painter, this);
+
+}


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        : minColor()
        , maxColor()
        , pixmap()
        , upToDate(false)
        , displayRenderer(nullptr)
        , circularHue(false)
    {

    }

    : KSelector(parent)
    , d(new Private)
{
    setMaximum(255);
    d->displayRenderer = displayRenderer;
    connect(d->displayRenderer, SIGNAL(displayConfigurationChanged()), SLOT(update()), Qt::UniqueConnection);
}

    : KSelector(orientation, parent)
    , d(new Private)
{
    setMaximum(255);
    d->displayRenderer = displayRenderer;
    connect(d->displayRenderer, SIGNAL(displayConfigurationChanged()), SLOT(update()), Qt::UniqueConnection);
}

    KoColor c(d->minColor.colorSpace());
    c.fromQColor(color);
    return c;
}

void KisHsvColorSlider::drawContents(QPainter *painter)
{
    QPixmap checker(8, 8);
    QPainter p(&checker);
    p.fillRect(0, 0, 4, 4, Qt::lightGray);
    p.fillRect(4, 0, 4, 4, Qt::darkGray);
    p.fillRect(0, 4, 4, 4, Qt::darkGray);
    p.fillRect(4, 4, 4, 4, Qt::lightGray);
    p.end();
    QRect contentsRect_(contentsRect());
    painter->fillRect(contentsRect_, QBrush(checker));

    if (!d->upToDate || d->pixmap.isNull() || d->pixmap.width() != contentsRect_.width()
        || d->pixmap.height() != contentsRect_.height())
    {
        qreal minH, minS, minV;
        qreal dH, dS, dV;

        baseRange(minH, minS, minV, dH, dS, dV);

        QImage image(contentsRect_.width(), contentsRect_.height(), QImage::Format_ARGB32);

        if (orientation() == Qt::Horizontal) {
            if (contentsRect_.width() > 0) {
                for (int x = 0; x < contentsRect_.width(); x++) {
                    const qreal t = static_cast<qreal>(x) / (contentsRect_.width());

                    const qreal h = fmod(minH + t * dH, 1);
                    const qreal s = minS + t * dS;
                    const qreal v = minV + t * dV;

                    QColor color;
                    color.setHsvF(h, s, v);

                    for (int y = 0; y < contentsRect_.height(); y++) {
                        image.setPixel(x, y, color.rgba());
                    }
                }
            }
        } else {
            if (contentsRect_.height() > 0) {
                for (int y = 0; y < contentsRect_.height(); y++) {
                    const qreal t = static_cast<qreal>(y) / (contentsRect_.height());

                    const qreal h = fmod(minH + t * dH, 1);
                    const qreal s = minS + t * dS;
                    const qreal v = minV + t * dV;

                    QColor color;
                    color.setHsvF(h, s, v);

                    for (int x = 0; x < contentsRect_.width(); x++) {
                        image.setPixel(x, y, color.rgba());
                    }
                }
            }
        }
        d->pixmap = QPixmap::fromImage(image);
        d->upToDate = true;
    }

    QPixmap checker(8, 8);
    QPainter p(&checker);
    p.fillRect(0, 0, 4, 4, Qt::lightGray);
    p.fillRect(4, 0, 4, 4, Qt::darkGray);
    p.fillRect(0, 4, 4, 4, Qt::darkGray);
    p.fillRect(4, 4, 4, 4, Qt::lightGray);
    p.end();
    QRect contentsRect_(contentsRect());
    painter->fillRect(contentsRect_, QBrush(checker));

    if (!d->upToDate || d->pixmap.isNull() || d->pixmap.width() != contentsRect_.width()
        || d->pixmap.height() != contentsRect_.height())
    {
        qreal minH, minS, minV;
        qreal dH, dS, dV;

        baseRange(minH, minS, minV, dH, dS, dV);

        QImage image(contentsRect_.width(), contentsRect_.height(), QImage::Format_ARGB32);

        if (orientation() == Qt::Horizontal) {
            if (contentsRect_.width() > 0) {
                for (int x = 0; x < contentsRect_.width(); x++) {
                    const qreal t = static_cast<qreal>(x) / (contentsRect_.width());

                    const qreal h = fmod(minH + t * dH, 1);
                    const qreal s = minS + t * dS;
                    const qreal v = minV + t * dV;

                    QColor color;
                    color.setHsvF(h, s, v);

                    for (int y = 0; y < contentsRect_.height(); y++) {
                        image.setPixel(x, y, color.rgba());
                    }
                }
            }
        } else {
            if (contentsRect_.height() > 0) {
                for (int y = 0; y < contentsRect_.height(); y++) {
                    const qreal t = static_cast<qreal>(y) / (contentsRect_.height());

                    const qreal h = fmod(minH + t * dH, 1);
                    const qreal s = minS + t * dS;
                    const qreal v = minV + t * dV;

                    QColor color;
                    color.setHsvF(h, s, v);

                    for (int x = 0; x < contentsRect_.width(); x++) {
                        image.setPixel(x, y, color.rgba());
                    }
                }
            }
        }
        d->pixmap = QPixmap::fromImage(image);
        d->upToDate = true;
    }

    QPainter p(&checker);
    p.fillRect(0, 0, 4, 4, Qt::lightGray);
    p.fillRect(4, 0, 4, 4, Qt::darkGray);
    p.fillRect(0, 4, 4, 4, Qt::darkGray);
    p.fillRect(4, 4, 4, 4, Qt::lightGray);
    p.end();
    QRect contentsRect_(contentsRect());
    painter->fillRect(contentsRect_, QBrush(checker));

    if (!d->upToDate || d->pixmap.isNull() || d->pixmap.width() != contentsRect_.width()
        || d->pixmap.height() != contentsRect_.height())
    {
        qreal minH, minS, minV;
        qreal dH, dS, dV;

        baseRange(minH, minS, minV, dH, dS, dV);

        QImage image(contentsRect_.width(), contentsRect_.height(), QImage::Format_ARGB32);

        if (orientation() == Qt::Horizontal) {
            if (contentsRect_.width() > 0) {
                for (int x = 0; x < contentsRect_.width(); x++) {
                    const qreal t = static_cast<qreal>(x) / (contentsRect_.width());

                    const qreal h = fmod(minH + t * dH, 1);
                    const qreal s = minS + t * dS;
                    const qreal v = minV + t * dV;

                    QColor color;
                    color.setHsvF(h, s, v);

                    for (int y = 0; y < contentsRect_.height(); y++) {
                        image.setPixel(x, y, color.rgba());
                    }
                }
            }
        } else {
            if (contentsRect_.height() > 0) {
                for (int y = 0; y < contentsRect_.height(); y++) {
                    const qreal t = static_cast<qreal>(y) / (contentsRect_.height());

                    const qreal h = fmod(minH + t * dH, 1);
                    const qreal s = minS + t * dS;
                    const qreal v = minV + t * dV;

                    QColor color;
                    color.setHsvF(h, s, v);

                    for (int x = 0; x < contentsRect_.width(); x++) {
                        image.setPixel(x, y, color.rgba());
                    }
                }
            }
        }
        d->pixmap = QPixmap::fromImage(image);
        d->upToDate = true;
    }

    QRect contentsRect_(contentsRect());
    painter->fillRect(contentsRect_, QBrush(checker));

    if (!d->upToDate || d->pixmap.isNull() || d->pixmap.width() != contentsRect_.width()
        || d->pixmap.height() != contentsRect_.height())
    {
        qreal minH, minS, minV;
        qreal dH, dS, dV;

        baseRange(minH, minS, minV, dH, dS, dV);

        QImage image(contentsRect_.width(), contentsRect_.height(), QImage::Format_ARGB32);

        if (orientation() == Qt::Horizontal) {
            if (contentsRect_.width() > 0) {
                for (int x = 0; x < contentsRect_.width(); x++) {
                    const qreal t = static_cast<qreal>(x) / (contentsRect_.width());

                    const qreal h = fmod(minH + t * dH, 1);
                    const qreal s = minS + t * dS;
                    const qreal v = minV + t * dV;

                    QColor color;
                    color.setHsvF(h, s, v);

                    for (int y = 0; y < contentsRect_.height(); y++) {
                        image.setPixel(x, y, color.rgba());
                    }
                }
            }
        } else {
            if (contentsRect_.height() > 0) {
                for (int y = 0; y < contentsRect_.height(); y++) {
                    const qreal t = static_cast<qreal>(y) / (contentsRect_.height());

                    const qreal h = fmod(minH + t * dH, 1);
                    const qreal s = minS + t * dS;
                    const qreal v = minV + t * dV;

                    QColor color;
                    color.setHsvF(h, s, v);

                    for (int x = 0; x < contentsRect_.width(); x++) {
                        image.setPixel(x, y, color.rgba());
                    }
                }
            }
        }
        d->pixmap = QPixmap::fromImage(image);
        d->upToDate = true;
    }

        QImage image(contentsRect_.width(), contentsRect_.height(), QImage::Format_ARGB32);

        if (orientation() == Qt::Horizontal) {
            if (contentsRect_.width() > 0) {
                for (int x = 0; x < contentsRect_.width(); x++) {
                    const qreal t = static_cast<qreal>(x) / (contentsRect_.width());

                    const qreal h = fmod(minH + t * dH, 1);
                    const qreal s = minS + t * dS;
                    const qreal v = minV + t * dV;

                    QColor color;
                    color.setHsvF(h, s, v);

                    for (int y = 0; y < contentsRect_.height(); y++) {
                        image.setPixel(x, y, color.rgba());
                    }
                }
            }
        } else {
            if (contentsRect_.height() > 0) {
                for (int y = 0; y < contentsRect_.height(); y++) {
                    const qreal t = static_cast<qreal>(y) / (contentsRect_.height());

                    const qreal h = fmod(minH + t * dH, 1);
                    const qreal s = minS + t * dS;
                    const qreal v = minV + t * dV;

                    QColor color;
                    color.setHsvF(h, s, v);

                    for (int x = 0; x < contentsRect_.width(); x++) {
                        image.setPixel(x, y, color.rgba());
                    }
                }
            }
        }

```

### The later fix (094b2405bc93472f821c2c8719350d44df7009c0, 5 days later): Fixes V slider's saturation value
```
094b2405bc93472f821c2c8719350d44df7009c0
2022-05-02
Fixes V slider's saturation value

The saturation on the V slider was scaling from
HSV(h, 0, 0) -> HSV(h, s, 1) instead of from
HSV(h, s, 0) -> HSV(h, s, 1)


diff --git a/libs/widgets/KisHsvColorSlider.cpp b/libs/widgets/KisHsvColorSlider.cpp
index 414073d07d..045816b657 100644
--- a/libs/widgets/KisHsvColorSlider.cpp
+++ b/libs/widgets/KisHsvColorSlider.cpp
@@ -13,12 +13,61 @@
 #include <QStyleOption>
 #include <QPointer>
 #include "KoColorDisplayRendererInterface.h"
 
 namespace {
-    const qreal EPSILON = 1e6;
-    const int ARROW_SIZE = 8;
+
+const qreal EPSILON = 1e-6;
+const int ARROW_SIZE = 8;
+
+// Internal color representation used by the slider.
+// h, s, v are values between 0 and 1
+struct HSVColor {
+    explicit HSVColor()
+        : h(0), s(0), v(0)
+    {
+    }
+
+    explicit HSVColor(qreal hh, qreal ss, qreal vv)
+        : h(hh), s(ss), v(vv)
+    {
+    }
+
+    qreal h, s, v;
+};
+
+void fromQColor(const QColor minC, const QColor maxC, HSVColor &min, HSVColor &max) {
+    minC.getHsvF(&min.h, &min.s, &min.v);
+    maxC.getHsvF(&max.h, &max.s, &max.v);
+
+    // getHsvF can return -1 values for hue
+    // this happens when the color whites out and the hue information is destroyed
+    // e.g. for all x, hsv(x, 0, 1) is always rgb(255, 255, 255) white
+    if (min.h < EPSILON && max.h < EPSILON) {
+        min.h = 0;
+        max.h = 0;
+    } else if (min.h < EPSILON && max.h > EPSILON) {
+        min.h = max.h;
+    } else if (min.h > EPSILON && max.h < EPSILON) {
+        max.h = min.h;
+    }
+}
+
+void baseRange(HSVColor min, HSVColor max, bool circularHue, qreal &dH, qreal &dS, qreal &dV) {
+    dH = max.h - min.h;
+    if (circularHue) {
+        if (dH < EPSILON) {
+            dH += 1;
+        }
+    } else {
+        dH = 0;
+    }
+
+    dS = max.s - min.s;
+    dV = max.v - min.v;
+}
+
 }
 
 struct Q_DECL_HIDDEN KisHsvColorSlider::Private
 {
     Private()
@@ -30,12 +79,12 @@ struct Q_DECL_HIDDEN KisHsvColorSlider::Private
         , circularHue(false)
     {
 
     }
 
-    KoColor minColor;
-    KoColor maxColor;
+    HSVColor minColor;
+    HSVColor maxColor;
     QPixmap pixmap;
     bool upToDate;
     QPointer<KoColorDisplayRendererInterface> displayRenderer;
 
     // If the min and max color has the same hue, should the widget display the entire gamut of hues.
@@ -63,75 +112,26 @@ KisHsvColorSlider::KisHsvColorSlider(Qt::Orientation orientation, QWidget *paren
 KisHsvColorSlider::~KisHsvColorSlider()
 {
     delete d;
 }
 
-void KisHsvColorSlider::setColors(const KoColor& mincolor, const KoColor& maxcolor)
+void KisHsvColorSlider::setColors(const KoColor min, const KoColor max)
 {
-    d->minColor = mincolor;
-    d->maxColor = maxcolor;
+    fromQColor(min.toQColor(), max.toQColor(), d->minColor, d->maxColor);
     d->upToDate = false;
     QTimer::singleShot(1, this, SLOT(update()));
 }
 
-void KisHsvColorSlider::setCircularHue(bool value) {
-    d->circularHue = value;
-}
-
-void KisHsvColorSlider::baseRange(qreal &minH, qreal &minS, qreal &minV, qreal &dH, qreal &dS, qreal &dV) const {
-    QColor minColor = d->minColor.toQColor();
-    QColor maxColor = d->maxColor.toQColor();
-
-    minColor.getHsvF(&minH, &minS, &minV);
-
-    qreal maxH, maxS, maxV;
-    maxColor.getHsvF(&maxH, &maxS, &maxV);
-
-    // getHsvF can return -1 values for hue
-    // this happens when the color whites out and the hue informaiton is destroyed
-    // e.g. for all x, hsv(x, 0, 1) is always rgb(255, 255, 255) white
-    if (minH < 0 && maxH < 0) {
-        minH = 0;
-        maxH = 0;
-    } else if (minH < 0 && maxH > 0) {
-        minH = maxH;
-    } else if (minH > 0 && maxH < 0) {
-        maxH = minH;
-    }
-
-    dH = maxH - minH;
-    if (d->circularHue) {
-        if (dH < EPSILON) {
-            dH += 1;
-        }
-    } else {
-        dH = 0;
-    }
-
-    dS = maxS - minS;
-    dV = maxV - minV;
-}
-
-KoColor KisHsvColorSlider::currentColor() const
+void KisHsvColorSlider::setColors(const QColor min, const QColor max)
 {
-    qreal minH, minS, minV;
-    qreal dH, dS, dV;
-
-    baseRange(minH, minS, minV, dH, dS, dV);
-
-    const qreal t = (value() - minimum()) / qreal(maximum() - minimum()) * 255;
-
-    const qreal h = fmod(minH + t * dH, 1);
-    const qreal s = minS + t * dS;
-    const qreal v = minV + t * dV;
-
-    QColor color;
-    color.setHsvF(h, s, v);
+    fromQColor(min, max, d->minColor, d->maxColor);
+    d->upToDate = false;
+    QTimer::singleShot(1, this, SLOT(update()));
+}
 
-    KoColor c(d->minColor.colorSpace());
-    c.fromQColor(color);
-    return c;
+void KisHsvColorSlider::setCircularHue(bool value) {
+    d->circularHue = value;
 }
 
 void KisHsvColorSlider::drawContents(QPainter *painter)
 {
     QPixmap checker(8, 8);
@@ -145,25 +145,24 @@ void KisHsvColorSlider::drawContents(QPainter *painter)
     painter->fillRect(contentsRect_, QBrush(checker));
 
     if (!d->upToDate || d->pixmap.isNull() || d->pixmap.width() != contentsRect_.width()
         || d->pixmap.height() != contentsRect_.height())
     {
-        qreal minH, minS, minV;
         qreal dH, dS, dV;
-
-        baseRange(minH, minS, minV, dH, dS, dV);
+        HSVColor min = d->minColor;
+        baseRange(d->minColor, d->maxColor, d->circularHue, dH, dS, dV);
 
         QImage image(contentsRect_.width(), contentsRect_.height(), QImage::Format_ARGB32);
 
         if (orientation() == Qt::Horizontal) {
             if (contentsRect_.width() > 0) {
                 for (int x = 0; x < contentsRect_.width(); x++) {
                     const qreal t = static_cast<qreal>(x) / (contentsRect_.width());
 
-                    const qreal h = fmod(minH + t * dH, 1);
-                    const qreal s = minS + t * dS;
-                    const qreal v = minV + t * dV;
+                    const qreal h = fmod(min.h + t * dH, 1);
+                    const qreal s = min.s + t * dS;
+                    const qreal v = min.v + t * dV;
 
                     QColor color;
                     color.setHsvF(h, s, v);
 
                     for (int y = 0; y < contentsRect_.height(); y++) {
@@ -174,13 +173,13 @@ void KisHsvColorSlider::drawContents(QPainter *painter)
         } else {
             if (contentsRect_.height() > 0) {
                 for (int y = 0; y < contentsRect_.height(); y++) {
                     const qreal t = static_cast<qreal>(y) / (contentsRect_.height());
 
-                    const qreal h = fmod(minH + t * dH, 1);
-                    const qreal s = minS + t * dS;
-                    const qreal v = minV + t * dV;
+                    const qreal h = fmod(min.h + t * dH, 1);
+                    const qreal s = min.s + t * dS;
+                    const qreal v = min.v + t * dV;
 
                     QColor color;
                     color.setHsvF(h, s, v);
 
                     for (int x = 0; x < contentsRect_.width(); x++) {

```


## base: 225ca0f:TextDocumentStructureModel.h

commit 225ca0f26694ed3fc990a43e940aca7fab670030 (2013-01-17): primitive first version of a QTextDocument inspector docker
file: plugins/textshape/TextDocumentStructureModel.h

### The change
```
diff --git a/plugins/textshape/TextDocumentStructureModel.h b/plugins/textshape/TextDocumentStructureModel.h
new file mode 100644
index 0000000000..9e694a87a5
--- /dev/null
+++ b/plugins/textshape/TextDocumentStructureModel.h
@@ -0,0 +1,86 @@
+/* This file is part of the Calligra project, made within the KDE community.
+ *
+ * Copyright (C) 2013 Friedrich W. H. Kossebau <friedrich@kogmbh.com>
+ *
+ * This library is free software; you can redistribute it and/or
+ * modify it under the terms of the GNU Library General Public
+ * License as published by the Free Software Foundation; either
+ * version 2 of the License, or (at your option) any later version.
+ *
+ * This library is distributed in the hope that it will be useful,
+ * but WITHOUT ANY WARRANTY; without even the implied warranty of
+ * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
+ * Library General Public License for more details.
+ *
+ * You should have received a copy of the GNU Library General Public License
+ * along with this library; see the file COPYING.LIB.  If not, write to
+ * the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor,
+ * Boston, MA 02110-1301, USA.
+ */
+
+#ifndef TEXTDOCUMENTSTRUCTUREMODEL_H
+#define TEXTDOCUMENTSTRUCTUREMODEL_H
+
+#include <QAbstractItemModel>
+#include <QVector>
+#include <QHash>
+
+class QTextDocument;
+class QTextFrame;
+class QTextBlock;
+
+struct NodeData
+{
+    enum Type {Frame, Block};
+
+    Type type;
+    union {
+        QTextFrame *frame;
+        int blockNumber;
+    };
+    static NodeData fromFrame(QTextFrame *frame);
+    static NodeData fromBlock(int blockNumber);
+};
+
+
+class TextDocumentStructureModel : public QAbstractItemModel
+{
+    Q_OBJECT
+
+    enum Columns {
+        nameColumn = 0,
+        endColumn
+    };
+
+public:
+    explicit TextDocumentStructureModel(QObject *parent = 0);
+    virtual ~TextDocumentStructureModel();
+
+public: // QAbstractItemModel API
+    virtual QModelIndex index(int row, int column, const QModelIndex &parentIndex) const;
+    virtual QModelIndex parent(const QModelIndex &index) const;
+    virtual int rowCount(const QModelIndex &index) const;
+    virtual int columnCount(const QModelIndex &index) const;
+    virtual QVariant data(const QModelIndex &index, int role) const;
+    virtual bool hasChildren(const QModelIndex &parent) const;
+
+public:
+    void setTextDocument(QTextDocument *textDocument);
+
+private Q_SLOTS:
+    void onContentsChanged();
+    void onModelReset();
+
+private:
+    int blockIndex(const QTextBlock &block) const;
+    int frameIndex(QTextFrame *frame) const;
+
+private:
+    QTextDocument *m_textDocument;
+
+    mutable QVector<NodeData> m_nodeDataTable;
+    mutable QHash<int, int> m_blockNumberTable;
+    mutable QHash<QTextFrame*, int> m_frameTable;
+};
+
+#endif // TEXTDOCUMENTSTRUCTUREMODEL_H


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 * Copyright (C) 2013 Friedrich W. H. Kossebau <friedrich@kogmbh.com>
 *
 * This library is free software; you can redistribute it and/or
 * modify it under the terms of the GNU Library General Public
 * License as published by the Free Software Foundation; either
 * version 2 of the License, or (at your option) any later version.
 *
 * This library is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
 * Library General Public License for more details.
 *
 * You should have received a copy of the GNU Library General Public License
 * along with this library; see the file COPYING.LIB.  If not, write to
 * the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor,
 * Boston, MA 02110-1301, USA.
 */

#ifndef TEXTDOCUMENTSTRUCTUREMODEL_H
#define TEXTDOCUMENTSTRUCTUREMODEL_H

#include <QAbstractItemModel>
#include <QVector>
#include <QHash>

class QTextDocument;
class QTextFrame;
class QTextBlock;

struct NodeData
{
    enum Type {Frame, Block};

    Type type;
    union {
        QTextFrame *frame;
        int blockNumber;
    };
    static NodeData fromFrame(QTextFrame *frame);
    static NodeData fromBlock(int blockNumber);
};

    explicit TextDocumentStructureModel(QObject *parent = 0);
    virtual ~TextDocumentStructureModel();

public: // QAbstractItemModel API
    virtual QModelIndex index(int row, int column, const QModelIndex &parentIndex) const;
    virtual QModelIndex parent(const QModelIndex &index) const;
    virtual int rowCount(const QModelIndex &index) const;
    virtual int columnCount(const QModelIndex &index) const;
    virtual QVariant data(const QModelIndex &index, int role) const;
    virtual bool hasChildren(const QModelIndex &parent) const;

public:
    void setTextDocument(QTextDocument *textDocument);

private Q_SLOTS:
    void onContentsChanged();
    void onModelReset();

private:
    int blockIndex(const QTextBlock &block) const;
    int frameIndex(QTextFrame *frame) const;

private:
    QTextDocument *m_textDocument;

    mutable QVector<NodeData> m_nodeDataTable;
    mutable QHash<int, int> m_blockNumberTable;
    mutable QHash<QTextFrame*, int> m_frameTable;
};

#endif // TEXTDOCUMENTSTRUCTUREMODEL_H

    void setTextDocument(QTextDocument *textDocument);

private Q_SLOTS:
    void onContentsChanged();
    void onModelReset();

private:
    int blockIndex(const QTextBlock &block) const;
    int frameIndex(QTextFrame *frame) const;

private:
    QTextDocument *m_textDocument;

    mutable QVector<NodeData> m_nodeDataTable;
    mutable QHash<int, int> m_blockNumberTable;
    mutable QHash<QTextFrame*, int> m_frameTable;
};

#endif // TEXTDOCUMENTSTRUCTUREMODEL_H

    void onContentsChanged();
    void onModelReset();

private:
    int blockIndex(const QTextBlock &block) const;
    int frameIndex(QTextFrame *frame) const;

private:
    QTextDocument *m_textDocument;

    mutable QVector<NodeData> m_nodeDataTable;
    mutable QHash<int, int> m_blockNumberTable;
    mutable QHash<QTextFrame*, int> m_frameTable;
};

#endif // TEXTDOCUMENTSTRUCTUREMODEL_H

    void onModelReset();

private:
    int blockIndex(const QTextBlock &block) const;
    int frameIndex(QTextFrame *frame) const;

private:
    QTextDocument *m_textDocument;

    mutable QVector<NodeData> m_nodeDataTable;
    mutable QHash<int, int> m_blockNumberTable;
    mutable QHash<QTextFrame*, int> m_frameTable;
};

#endif // TEXTDOCUMENTSTRUCTUREMODEL_H

    int blockIndex(const QTextBlock &block) const;
    int frameIndex(QTextFrame *frame) const;

private:
    QTextDocument *m_textDocument;

    mutable QVector<NodeData> m_nodeDataTable;
    mutable QHash<int, int> m_blockNumberTable;
    mutable QHash<QTextFrame*, int> m_frameTable;
};

#endif // TEXTDOCUMENTSTRUCTUREMODEL_H

    int frameIndex(QTextFrame *frame) const;

private:
    QTextDocument *m_textDocument;

    mutable QVector<NodeData> m_nodeDataTable;
    mutable QHash<int, int> m_blockNumberTable;
    mutable QHash<QTextFrame*, int> m_frameTable;
};

#endif // TEXTDOCUMENTSTRUCTUREMODEL_H

```

### The later fix (55d9a9d755810eb87ce020d7cc07e3112db1f2c9, 3 days later): Prevent crash in TextDocumentStructureModel by guarding the textDocument with a QPointer
```
55d9a9d755810eb87ce020d7cc07e3112db1f2c9
2013-01-20
Prevent crash in TextDocumentStructureModel by guarding the textDocument with a QPointer



diff --git a/plugins/textshape/TextDocumentStructureModel.h b/plugins/textshape/TextDocumentStructureModel.h
index 9e694a87a5..262a3cbfb4 100644
--- a/plugins/textshape/TextDocumentStructureModel.h
+++ b/plugins/textshape/TextDocumentStructureModel.h
@@ -22,10 +22,11 @@
 #define TEXTDOCUMENTSTRUCTUREMODEL_H
 
 #include <QAbstractItemModel>
 #include <QVector>
 #include <QHash>
+#include <QPointer>
 
 class QTextDocument;
 class QTextFrame;
 class QTextBlock;
 
@@ -74,11 +75,11 @@ private Q_SLOTS:
 private:
     int blockIndex(const QTextBlock &block) const;
     int frameIndex(QTextFrame *frame) const;
 
 private:
-    QTextDocument *m_textDocument;
+    QPointer<QTextDocument> m_textDocument;
 
     mutable QVector<NodeData> m_nodeDataTable;
     mutable QHash<int, int> m_blockNumberTable;
     mutable QHash<QTextFrame*, int> m_frameTable;
 };

```


## base: b789ed1:kis_animation_frame.cpp

commit b789ed1475c1cefa3488db738af4338556022c44 (2014-08-10): Implement some sort of frame dragging in the UI.
file: krita/plugins/extensions/dockers/animator/kis_animation_frame.cpp

### The change
```
diff --git a/krita/plugins/extensions/dockers/animator/kis_animation_frame.cpp b/krita/plugins/extensions/dockers/animator/kis_animation_frame.cpp
index 5280e51a99..37207f8682 100644
--- a/krita/plugins/extensions/dockers/animator/kis_animation_frame.cpp
+++ b/krita/plugins/extensions/dockers/animator/kis_animation_frame.cpp
@@ -26,60 +26,94 @@ KisAnimationFrame::KisAnimationFrame(KisLayerContents *parent, int type, int wid
     this->m_type = type;
     this->m_width = width;
     this->setParent(parent);
     this->m_parent = parent;
 }
 
 void KisAnimationFrame::paintEvent(QPaintEvent *event)
 {
 
     QPainter painter(this);
 
     if(this->m_type == KisAnimationFrame::FRAME) {
         painter.setPen(Qt::black);
         painter.setBrush(Qt::white);
         painter.drawRect(0, 0, this->m_width, 20);
         painter.drawEllipse(QPointF(5, 10), 3, 3);
 
         if(this->m_width > 10) {
             painter.drawRect(this->m_width - 8, 3, 6, 14);
         }
     }
 
     if(this->m_type == KisAnimationFrame::SELECTION) {
         painter.setPen(Qt::blue);
         painter.setBrush(Qt::blue);
         painter.setOpacity(0.5);
         painter.drawRect(0, 0, this->m_width - 1, 19);
     }
 }
 
+void KisAnimationFrame::mouseMoveEvent(QMouseEvent *event)
+{
+    if(m_mousePressed) {
+
+        if(this->m_type == KisAnimationFrame::SELECTION) {
+            return;
+        }
+
+        int x = event->globalX();
+
+        int displacement = x - m_mousePressStartPoint;
+        this->setGeometry(m_startPoint + displacement, this->y(), this->width(), this->height());
+    }
+}
+
+void KisAnimationFrame::mousePressEvent(QMouseEvent *event)
+{
+    m_mousePressed = true;
+    m_mousePressStartPoint = event->globalX();
+    m_startPoint = this->geometry().x();
+}
+
+void KisAnimationFrame::mouseReleaseEvent(QMouseEvent *event)
+{
+    m_mousePressed = false;
+    m_mousePressEndPoint = event->globalX();
+
+    int x = (this->geometry().x() / 10);
+    x *= 10;
+
+    m_startPoint = x;
+    this->setGeometry(x, this->y(), this->width(), this->height());
+}
+
 int KisAnimationFrame::getWidth()
 {
     return m_width;
 }
 
 void KisAnimationFrame::setWidth(int width)
 {
     this->m_width = width;
     this->repaint();
 }
 
 KisLayerContents* KisAnimationFrame::getParent()
 {
     return this->m_parent;
 }
 
 int KisAnimationFrame::getType()
 {
     return this->m_type;
 }
 
 void KisAnimationFrame::setType(int type)
 {
     this->m_type = type;
     this->repaint();
 }
 
 int KisAnimationFrame::getIndex()
 {
     int index = (int)this->geometry().x() / 10;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    QPainter painter(this);

    if(this->m_type == KisAnimationFrame::FRAME) {
        painter.setPen(Qt::black);
        painter.setBrush(Qt::white);
        painter.drawRect(0, 0, this->m_width, 20);
        painter.drawEllipse(QPointF(5, 10), 3, 3);

        if(this->m_width > 10) {
            painter.drawRect(this->m_width - 8, 3, 6, 14);
        }
    }

```

### The later fix (119ede41f2d37e7be13322bfb8d33e95f3007c1f, 0 days later): Fix frame selection broken due to frame dragging.
```
119ede41f2d37e7be13322bfb8d33e95f3007c1f
2014-08-10
Fix frame selection broken due to frame dragging.



diff --git a/krita/plugins/extensions/dockers/animator/kis_animation_frame.cpp b/krita/plugins/extensions/dockers/animator/kis_animation_frame.cpp
index 37207f8682..3720d1d9d2 100644
--- a/krita/plugins/extensions/dockers/animator/kis_animation_frame.cpp
+++ b/krita/plugins/extensions/dockers/animator/kis_animation_frame.cpp
@@ -25,10 +25,11 @@ KisAnimationFrame::KisAnimationFrame(KisLayerContents *parent, int type, int wid
 {
     this->m_type = type;
     this->m_width = width;
     this->setParent(parent);
     this->m_parent = parent;
+    m_dragging = false;
 }
 
 void KisAnimationFrame::paintEvent(QPaintEvent *event)
 {
 
@@ -55,13 +56,11 @@ void KisAnimationFrame::paintEvent(QPaintEvent *event)
 
 void KisAnimationFrame::mouseMoveEvent(QMouseEvent *event)
 {
     if(m_mousePressed) {
 
-        if(this->m_type == KisAnimationFrame::SELECTION) {
-            return;
-        }
+        m_dragging = true;
 
         int x = event->globalX();
 
         int displacement = x - m_mousePressStartPoint;
         this->setGeometry(m_startPoint + displacement, this->y(), this->width(), this->height());
@@ -76,17 +75,25 @@ void KisAnimationFrame::mousePressEvent(QMouseEvent *event)
 }
 
 void KisAnimationFrame::mouseReleaseEvent(QMouseEvent *event)
 {
     m_mousePressed = false;
-    m_mousePressEndPoint = event->globalX();
 
-    int x = (this->geometry().x() / 10);
-    x *= 10;
+    if(m_dragging) {
+
+        m_dragging = false;
+
+        m_mousePressEndPoint = event->globalX();
+
+        int x = (this->geometry().x() / 10);
+        x *= 10;
+
+        m_startPoint = x;
+        this->setGeometry(x, this->y(), this->width(), this->height());
+    }
 
-    m_startPoint = x;
-    this->setGeometry(x, this->y(), this->width(), this->height());
+    m_parent->mouseReleased(this->x() + event->x());
 }
 
 int KisAnimationFrame::getWidth()
 {
     return m_width;

```

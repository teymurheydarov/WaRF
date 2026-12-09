# Batch krita_change: 34 changes

## base: 3671787:kis_stroke_strategy.cpp

commit 367178742af9c7535a335c4950a2b32764c6f3de (2020-11-26): Implement force-lod options for Transform and Move Tools and Filters
file: libs/image/kis_stroke_strategy.cpp

### The change
```
diff --git a/libs/image/kis_stroke_strategy.cpp b/libs/image/kis_stroke_strategy.cpp
index 59a21c340d..8f98428d06 100644
--- a/libs/image/kis_stroke_strategy.cpp
+++ b/libs/image/kis_stroke_strategy.cpp
@@ -1,72 +1,84 @@
 /*
  *  SPDX-FileCopyrightText: 2011 Dmitry Kazakov <dimula73@gmail.com>
  *
  *  SPDX-License-Identifier: GPL-2.0-or-later
  */
 
 #include "kis_stroke_strategy.h"
 #include <KoCompositeOpRegistry.h>
 #include "kis_stroke_job_strategy.h"
 #include "KisStrokesQueueMutatedJobInterface.h"
 
 
 KisStrokeStrategy::KisStrokeStrategy(const QLatin1String &id, const KUndo2MagicString &name)
     : m_exclusive(false),
       m_supportsWrapAroundMode(false),
       m_clearsRedoOnStart(true),
       m_requestsOtherStrokesToEnd(true),
       m_canForgetAboutMe(false),
       m_needsExplicitCancel(false),
+      m_forceLodModeIfPossible(false),
       m_balancingRatioOverride(-1.0),
       m_id(id),
       m_name(name),
       m_mutatedJobsInterface(0)
 {
 }
 
 KisStrokeStrategy::KisStrokeStrategy(const KisStrokeStrategy &rhs)
     : m_exclusive(rhs.m_exclusive),
       m_supportsWrapAroundMode(rhs.m_supportsWrapAroundMode),
       m_clearsRedoOnStart(rhs.m_clearsRedoOnStart),
       m_requestsOtherStrokesToEnd(rhs.m_requestsOtherStrokesToEnd),
       m_canForgetAboutMe(rhs.m_canForgetAboutMe),
       m_needsExplicitCancel(rhs.m_needsExplicitCancel),
+      m_forceLodModeIfPossible(rhs.m_forceLodModeIfPossible),
       m_balancingRatioOverride(rhs.m_balancingRatioOverride),
       m_id(rhs.m_id),
       m_name(rhs.m_name),
       m_mutatedJobsInterface(0)
 {
     KIS_ASSERT_RECOVER_NOOP(!rhs.m_strokeId && !m_mutatedJobsInterface &&
                             "After the stroke has been started, no copying must happen");
 }
 
+bool KisStrokeStrategy::forceLodModeIfPossible() const
+{
+    return m_forceLodModeIfPossible;
+}
+
+void KisStrokeStrategy::setForceLodModeIfPossible(bool value)
+{
+    m_forceLodModeIfPossible = value;
+}
+
 KisStrokeStrategy::~KisStrokeStrategy()
 {
 }
 
 void KisStrokeStrategy::notifyUserStartedStroke()
 {
 }
 
 void KisStrokeStrategy::notifyUserEndedStroke()
 {
 }
 
 KisStrokeJobStrategy* KisStrokeStrategy::createInitStrategy()
 {
     return 0;
 }
 
 KisStrokeJobStrategy* KisStrokeStrategy::createFinishStrategy()
 {
     return 0;
 }
 
 KisStrokeJobStrategy* KisStrokeStrategy::createCancelStrategy()
 {
     return 0;
 }
 
 KisStrokeJobStrategy* KisStrokeStrategy::createDabStrategy()
 {
     return 0;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    : m_exclusive(false),
      m_supportsWrapAroundMode(false),
      m_clearsRedoOnStart(true),
      m_requestsOtherStrokesToEnd(true),
      m_canForgetAboutMe(false),
      m_needsExplicitCancel(false),
      m_forceLodModeIfPossible(false),
      m_balancingRatioOverride(-1.0),
      m_id(id),
      m_name(name),
      m_mutatedJobsInterface(0)
{
}

    : m_exclusive(rhs.m_exclusive),
      m_supportsWrapAroundMode(rhs.m_supportsWrapAroundMode),
      m_clearsRedoOnStart(rhs.m_clearsRedoOnStart),
      m_requestsOtherStrokesToEnd(rhs.m_requestsOtherStrokesToEnd),
      m_canForgetAboutMe(rhs.m_canForgetAboutMe),
      m_needsExplicitCancel(rhs.m_needsExplicitCancel),
      m_forceLodModeIfPossible(rhs.m_forceLodModeIfPossible),
      m_balancingRatioOverride(rhs.m_balancingRatioOverride),
      m_id(rhs.m_id),
      m_name(rhs.m_name),
      m_mutatedJobsInterface(0)
{
    KIS_ASSERT_RECOVER_NOOP(!rhs.m_strokeId && !m_mutatedJobsInterface &&
                            "After the stroke has been started, no copying must happen");
}

```


## base: eeec7a9:colorsfilters.cpp

commit eeec7a970f885f361e209523a210f86ba04172de (2018-07-27): Add an assert to KisAutoContrast
file: plugins/filters/colorsfilters/colorsfilters.cpp

### The change
```
diff --git a/plugins/filters/colorsfilters/colorsfilters.cpp b/plugins/filters/colorsfilters/colorsfilters.cpp
index d45ac29bf4..15bbb8ab1f 100644
--- a/plugins/filters/colorsfilters/colorsfilters.cpp
+++ b/plugins/filters/colorsfilters/colorsfilters.cpp
@@ -110,67 +110,65 @@ void KisAutoContrast::processImpl(KisPaintDeviceSP device,
 
     if (maxvalue > 255)
         maxvalue = 255;
 
     histogram.setChannel(0);
     int twoPercent = int(0.005 * histogram.calculations().getCount());
     int pixCount = 0;
     int binnum = 0;
 
     while (binnum < histogram.producer()->numberOfBins()) {
         pixCount += histogram.getValue(binnum);
         if (pixCount > twoPercent) {
             minvalue = binnum;
             break;
         }
         binnum++;
     }
     pixCount = 0;
     binnum = histogram.producer()->numberOfBins() - 1;
     while (binnum > 0) {
         pixCount += histogram.getValue(binnum);
         if (pixCount > twoPercent) {
             maxvalue = binnum;
             break;
         }
         binnum--;
     }
     // build the transferfunction
     int diff = maxvalue - minvalue;
 
-    quint16* transfer = new quint16[256];
+    QScopedArrayPointer<quint16> transfer(new quint16[256]);
     for (int i = 0; i < 255; i++)
         transfer[i] = 0xFFFF;
 
     if (diff != 0) {
         for (int i = 0; i < minvalue; i++)
             transfer[i] = 0x0;
         for (int i = minvalue; i < maxvalue; i++) {
             qint32 val = int((0xFFFF * (i - minvalue)) / diff);
             if (val > 0xFFFF)
                 val = 0xFFFF;
             if (val < 0)
                 val = 0;
 
             transfer[i] = val;
         }
         for (int i = maxvalue; i < 256; i++)
             transfer[i] = 0xFFFF;
     }
     // apply
-    KoColorTransformation *adj = device->colorSpace()->createBrightnessContrastAdjustment(transfer);
+    QScopedPointer<KoColorTransformation> adj(device->colorSpace()->createBrightnessContrastAdjustment(transfer.data()));
+    KIS_SAFE_ASSERT_RECOVER_RETURN(adj);
 
     KisSequentialIteratorProgress it(device, applyRect, progressUpdater);
 
     quint32 npix = it.nConseqPixels();
     while(it.nextPixels(npix)) {
 
         // adjust
         npix = it.nConseqPixels();
         adj->transform(it.oldRawData(), it.rawData(), npix);
     }
-
-    delete[] transfer;
-    delete adj;
 }
 
 #include "colorsfilters.moc"


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    QScopedArrayPointer<quint16> transfer(new quint16[256]);
    for (int i = 0; i < 255; i++)
        transfer[i] = 0xFFFF;

    if (diff != 0) {
        for (int i = 0; i < minvalue; i++)
            transfer[i] = 0x0;
        for (int i = minvalue; i < maxvalue; i++) {
            qint32 val = int((0xFFFF * (i - minvalue)) / diff);
            if (val > 0xFFFF)
                val = 0xFFFF;
            if (val < 0)
                val = 0;

            transfer[i] = val;
        }
        for (int i = maxvalue; i < 256; i++)
            transfer[i] = 0xFFFF;
    }

    QScopedPointer<KoColorTransformation> adj(device->colorSpace()->createBrightnessContrastAdjustment(transfer.data()));
    KIS_SAFE_ASSERT_RECOVER_RETURN(adj);

    KisSequentialIteratorProgress it(device, applyRect, progressUpdater);

    quint32 npix = it.nConseqPixels();
    while(it.nextPixels(npix)) {

        // adjust
        npix = it.nConseqPixels();
        adj->transform(it.oldRawData(), it.rawData(), npix);
    }

```


## base: 75fc88e:KoColorSet.cpp

commit 75fc88e8cccc828610731f7b2231d5024ed6b326 (2022-11-23): Implement the global row to group row in KoColorSet
file: libs/pigment/resources/KoColorSet.cpp

### The change
```
diff --git a/libs/pigment/resources/KoColorSet.cpp b/libs/pigment/resources/KoColorSet.cpp
index 69b79e27ed..f161343d4d 100644
--- a/libs/pigment/resources/KoColorSet.cpp
+++ b/libs/pigment/resources/KoColorSet.cpp
@@ -618,115 +618,134 @@ void KoColorSet::addSwatch(const KisSwatch &swatch, const QString &groupName, in
 
 void KoColorSet::removeSwatch(int column, int row, KisSwatchGroupSP group)
 {
     if (d->isLocked) return;
     RemoveSwatchCommand *cmd = new RemoveSwatchCommand(this, column, row, group);
 
     d->undoStack.push(cmd);
 }
 
 void KoColorSet::clear()
 {
     if (d->isLocked) return;
 
     ClearCommand *cmd = new ClearCommand(this);
 
     d->undoStack.push(cmd);
 }
 
 KisSwatch KoColorSet::getColorGlobal(quint32 column, quint32 row) const
 {
     for (const KisSwatchGroupSP &group : d->swatchGroups) {
         if ((int)row < group->rowCount()) {
             return group->getSwatch(column, row);
         } else {
             row -= group->rowCount();
         }
     }
     return KisSwatch();
 }
 
-KisSwatch KoColorSet::getSwatchFromGroup(quint32 column, quint32 row, QString groupName)
+KisSwatch KoColorSet::getSwatchFromGroup(quint32 column, quint32 row, QString groupName) const
 {
     KisSwatch swatch;
     for (const KisSwatchGroupSP &group: d->swatchGroups) {
         if (group->name() == groupName) {
             if (group->checkSwatchExists(column, row)) {
                 swatch = group->getSwatch(column, row);
             }
             break;
         }
     }
     return swatch;
 }
 
 QStringList KoColorSet::swatchGroupNames() const
 {
     QStringList groupNames;
     for (const KisSwatchGroupSP &group : d->swatchGroups) {
         groupNames << group->name();
     }
     return groupNames;
 }
 
 bool KoColorSet::isGroupTitleRow(int row) const
 {
     int idx = 0;
     for (const KisSwatchGroupSP &group : d->swatchGroups) {
         idx += group->rowCount();
         if (group->name() != KoColorSet::GLOBAL_GROUP_NAME) {
             idx++;
         }
         if (idx == row) {
             return true;
         }
     }
     return false;
 }
 
 int KoColorSet::startRowForGroup(const QString &groupName) const
 {
     if (groupName.isEmpty()) return 0;
 
     int row = 0;
     for (const KisSwatchGroupSP &group : d->swatchGroups) {
         if (group->name() == groupName) {
             return row;
         }
         row += group->rowCount();
         if (group->name() != KoColorSet::GLOBAL_GROUP_NAME) {
             row++;
         }
     }
     return row;
 }
 
+int KoColorSet::rowNumberInGroup(int rowNumber) const
+{
+    if (isGroupTitleRow(rowNumber)) {
+        return -1;
+    }
+
+    int rowInGroup = -1;
+    for (int i = rowNumber; i > -1; i--) {
+        if (isGroupTitleRow(i)) {
+            return rowInGroup;
+        }
+        else {
+            rowInGroup++;
+        }
+    }
+
+    return rowInGroup;
+}
+
 void KoColorSet::setModified(bool _modified)
 {
     setDirty(_modified);
     if (_modified) {
         emit modified();
     }
 }
 
 
 void KoColorSet::canUndoChanged(bool canUndo)
 {
     if (canUndo) {
         setModified(true);
     }
     else {
         setModified(false);
     }
 }
 
 void KoColorSet::canRedoChanged(bool /*canRedo*/)
 {
     if (d->undoStack.canUndo()) {
         setModified(true);
     }
     else {
         setModified(false);
     }
 }
 
 void KoColorSet::changeGroupName(const QString &oldGroupName, const QString &newGroupName)
@@ -815,116 +834,116 @@ void KoColorSet::setLocked(bool lock)
 }
 
 bool KoColorSet::isLocked() const
 {
     return d->isLocked;
 }
 
 int KoColorSet::rowCount() const
 {
     int res = 0;
     for (const KisSwatchGroupSP &group : d->swatchGroups) {
         res += group->rowCount();
     }
     return res;
 }
 
 int KoColorSet::rowCountWithTitles() const
 {
     return rowCount() + d->swatchGroups.size() - 1;
 }
 
 quint32 KoColorSet::colorCount() const
 {
     int colorCount = 0;
     for (const KisSwatchGroupSP &group : d->swatchGroups) {
         colorCount += group->colorCount();
     }
     return colorCount;
 }
 
-KisSwatchGroupSP KoColorSet::getGroup(const QString &name)
+KisSwatchGroupSP KoColorSet::getGroup(const QString &name) const
 {
     for (KisSwatchGroupSP &group : d->swatchGroups) {
         if (group->name() == name) {
             return group;
         }
     }
     return 0;
 }
 
-KisSwatchGroupSP KoColorSet::getGroup(int row)
+KisSwatchGroupSP KoColorSet::getGroup(int row) const
 {
 //    qDebug() << "------------";
 
     if (row >= rowCountWithTitles()) return nullptr;
 
     int currentRow = 0;
 
     for (KisSwatchGroupSP &group : d->swatchGroups) {
 
         int groupRowCount = group->rowCount();
         if (group->name() != KoColorSet::GLOBAL_GROUP_NAME) {
             groupRowCount++;
         }
 
 //        qDebug() << group->name()
 //                 << "row" << row << "currentRow" << currentRow << "group rowcount" << groupRowCount
 //                 << "hit" << (currentRow <= row && row < currentRow + groupRowCount);
 
         bool hit = (currentRow <= row && row < currentRow + groupRowCount);
 
         if  (hit) {
             return group;
         }
 
         currentRow += group->rowCount();
 
         if (group->name() != KoColorSet::GLOBAL_GROUP_NAME) {
              currentRow += 1;
         }
 
         if (currentRow >= rowCountWithTitles()) return nullptr;
     }
 
     return nullptr;
 
 }
 
-KisSwatchGroupSP KoColorSet::getGlobalGroup()
+KisSwatchGroupSP KoColorSet::getGlobalGroup() const
 {
     Q_ASSERT(d->swatchGroups.size() > 0);
     Q_ASSERT(d->swatchGroups.first()->name() == GLOBAL_GROUP_NAME);
     return d->swatchGroups.first();
 }
 
-KisSwatchGroup::SwatchInfo KoColorSet::getClosestSwatchInfo(KoColor compare, bool useGivenColorSpace)
+KisSwatchGroup::SwatchInfo KoColorSet::getClosestSwatchInfo(KoColor compare, bool useGivenColorSpace) const
 {
     KisSwatchGroup::SwatchInfo closestSwatch;
 
     quint8 highestPercentage = 0;
     quint8 testPercentage = 0;
 
     for (const KisSwatchGroupSP &group : d->swatchGroups) {
         for (const KisSwatchGroup::SwatchInfo &currInfo : group->infoList()) {
             KoColor color = currInfo.swatch.color();
             if (useGivenColorSpace == true && compare.colorSpace() != color.colorSpace()) {
                 color.convertTo(compare.colorSpace());
 
             } else if (compare.colorSpace() != color.colorSpace()) {
                 compare.convertTo(color.colorSpace());
             }
             testPercentage = (255 - compare.colorSpace()->difference(compare.data(), color.data()));
             if (testPercentage > highestPercentage)
             {
                 highestPercentage = testPercentage;
                 closestSwatch = currInfo;
             }
         }
     }
     return closestSwatch;
 }
 
 void KoColorSet::updateThumbnail()
 {
     int rows = 0;
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return KisSwatch();
}

KisSwatch KoColorSet::getSwatchFromGroup(quint32 column, quint32 row, QString groupName) const
{
    KisSwatch swatch;
    for (const KisSwatchGroupSP &group: d->swatchGroups) {
        if (group->name() == groupName) {
            if (group->checkSwatchExists(column, row)) {
                swatch = group->getSwatch(column, row);
            }
            break;
        }
    }

    return rowCount() + d->swatchGroups.size() - 1;
}

quint32 KoColorSet::colorCount() const
{
    int colorCount = 0;
    for (const KisSwatchGroupSP &group : d->swatchGroups) {
        colorCount += group->colorCount();
    }

```


## base: f22f695:KoFillConfigWidget.cpp

commit f22f695634c932466c5ba8e6c44cb45ad8d48d65 (2019-10-31): Update duplicate resource name behaviour for all instances of using QInputMethod
file: libs/ui/widgets/KoFillConfigWidget.cpp

### The change
```
diff --git a/libs/ui/widgets/KoFillConfigWidget.cpp b/libs/ui/widgets/KoFillConfigWidget.cpp
index b08fad6e31..d1f87e4c72 100644
--- a/libs/ui/widgets/KoFillConfigWidget.cpp
+++ b/libs/ui/widgets/KoFillConfigWidget.cpp
@@ -2,60 +2,61 @@
  * Made by Tomislav Lukman (tomislav.lukman@ck.tel.hr)
  * Copyright (C) 2012 Jean-Nicolas Artaud <jeannicolasartaud@gmail.com>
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
 
 #include "KoFillConfigWidget.h"
 
 #include <QToolButton>
 #include <QHBoxLayout>
 #include <QVBoxLayout>
 #include <QButtonGroup>
 #include <QLabel>
 #include <QSizePolicy>
 #include <QBitmap>
 #include <QAction>
 #include <QSharedPointer>
+#include <QMessageBox>
 
 #include <klocalizedstring.h>
 
 #include <KoIcon.h>
 #include <KoColor.h>
 #include <KoColorPopupAction.h>
 #include "KoResourceServerProvider.h"
 #include <KoSelection.h>
 #include <KoCanvasBase.h>
 #include <KoCanvasResourceProvider.h>
 #include <KoDocumentResourceManager.h>
 #include <KoShape.h>
 #include <KoShapeController.h>
 #include <KoShapeBackground.h>
 #include <KoShapeBackgroundCommand.h>
 #include <KoShapeStrokeCommand.h>
 #include <KoShapeStroke.h>
 #include <KoSelectedShapesProxy.h>
 #include <KoColorBackground.h>
 #include <KoGradientBackground.h>
 #include <KoPatternBackground.h>
 #include <KoImageCollection.h>
 #include <KoResourcePopupAction.h>
 #include "KoZoomHandler.h"
 #include "KoColorPopupButton.h"
 #include "ui_KoFillConfigWidget.h"
 #include <kis_signals_blocker.h>
 #include <kis_signal_compressor.h>
 #include <kis_acyclic_signal_connector.h>
 #include <kis_assert.h>
@@ -583,79 +584,85 @@ void KoFillConfigWidget::slotProposeCurrentColorToResourceManager()
          * NOTE: theoretically, we could guarantee it on a level of the
          * resource manager itself,
          */
         color.setOpacity(OPACITY_OPAQUE_U8);
         d->canvas->resourceManager()->setResource(colorSlot, QVariant::fromValue(color));
     }
 }
 
 void KoFillConfigWidget::slotRecoverColorInResourceManager()
 {
     if (d->overriddenColorFromProvider) {
         KoCanvasResourceProvider::CanvasResource colorSlot = KoCanvasResourceProvider::ForegroundColor;
         if (d->fillVariant == KoFlake::StrokeFill) {
             colorSlot = KoCanvasResourceProvider::BackgroundColor;
         }
 
         d->canvas->resourceManager()->setResource(colorSlot, QVariant::fromValue(*d->overriddenColorFromProvider));
         d->overriddenColorFromProvider = boost::none;
     }
 }
 
 void KoFillConfigWidget::slotSavePredefinedGradientClicked()
 {
     KoResourceServerProvider *serverProvider = KoResourceServerProvider::instance();
     auto server = serverProvider->gradientServer();
 
     const QString defaultGradientNamePrefix = i18nc("default prefix for the saved gradient", "gradient");
     const QString saveLocation = server->saveLocation();
 
     QString name = d->activeGradient->name().isEmpty() ? defaultGradientNamePrefix : d->activeGradient->name();
-    name = QInputDialog::getText(this, i18nc("@title:window", "Save Gradient"), i18n("Enter gradient name:"), QLineEdit::Normal, name);
-    if (name.isNull() || name.isEmpty()) return;
+    QFileInfo fileInfo(saveLocation + name.split(" ").join("_") + d->activeGradient->defaultFileExtension());
+    bool fileOverWriteAccepted = false;
 
-    QFileInfo fileInfo(saveLocation + "/" + name.split(" ").join("_") + d->activeGradient->defaultFileExtension());
-
-    while(fileInfo.exists()) {
+    while(!fileOverWriteAccepted) {
         name = QInputDialog::getText(this,
                                      i18nc("@title:window", "Save Gradient"),
-                                     i18n("The name '%1' is already in use, please choose a new gradient name:", name),
+                                     i18n("Enter gradient name:"),
                                      QLineEdit::Normal, name);
         if (name.isNull() || name.isEmpty()) {
             return;
         } else {
-            fileInfo = QFileInfo(saveLocation + "/" + name.split(" ").join("_") + d->activeGradient->defaultFileExtension());
+            fileInfo = QFileInfo(saveLocation + name.split(" ").join("_") + d->activeGradient->defaultFileExtension());
+            if (fileInfo.exists()) {
+                int res = QMessageBox::warning(this, i18nc("@title:window", "Name Already Exists")
+                                                            , i18n("The name '%1' already exists, do you wish to overwrite it?", name)
+                                                            , QMessageBox::Yes | QMessageBox::No);
+                if (res == QMessageBox::Yes) fileOverWriteAccepted = true;
+            } else {
+                fileOverWriteAccepted = true;
+            }
         }
     }
 
     d->activeGradient->setName(name);
-    d->activeGradient->setFilename(d->activeGradient->name() + d->activeGradient->defaultFileExtension());
+    d->activeGradient->setFilename(name.split(" ").join("_") + d->activeGradient->defaultFileExtension());
 
     KoAbstractGradientSP newGradient = d->activeGradient->clone();
     server->addResource(newGradient);
 
     d->gradientAction->setCurrentResource(newGradient);
 }
 
 void KoFillConfigWidget::activeGradientChanged()
 {
     setNewGradientBackgroundToShape();
     updateGradientSaveButtonAvailability();
 
     emit sigInternalRequestColorToResourceManager();
 }
 
 void KoFillConfigWidget::gradientResourceChanged()
 {
     QSharedPointer<KoGradientBackground> bg =
         qSharedPointerDynamicCast<KoGradientBackground>(
             d->gradientAction->currentBackground());
 
     uploadNewGradientBackground(bg->gradient());
 
     setNewGradientBackgroundToShape();
     updateGradientSaveButtonAvailability();
 }
 
 void KoFillConfigWidget::slotGradientTypeChanged()
 {
     QGradient::Type type =


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 * Copyright (C) 2012 Jean-Nicolas Artaud <jeannicolasartaud@gmail.com>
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

#include "KoFillConfigWidget.h"

#include <QToolButton>
#include <QHBoxLayout>
#include <QVBoxLayout>
#include <QButtonGroup>
#include <QLabel>
#include <QSizePolicy>
#include <QBitmap>
#include <QAction>
#include <QSharedPointer>
#include <QMessageBox>

#include <klocalizedstring.h>

#include <KoIcon.h>
#include <KoColor.h>
#include <KoColorPopupAction.h>
#include "KoResourceServerProvider.h"
#include <KoSelection.h>
#include <KoCanvasBase.h>
#include <KoCanvasResourceProvider.h>
#include <KoDocumentResourceManager.h>
#include <KoShape.h>
#include <KoShapeController.h>
#include <KoShapeBackground.h>
#include <KoShapeBackgroundCommand.h>
#include <KoShapeStrokeCommand.h>
#include <KoShapeStroke.h>
#include <KoSelectedShapesProxy.h>
#include <KoColorBackground.h>
#include <KoGradientBackground.h>
#include <KoPatternBackground.h>
#include <KoImageCollection.h>
#include <KoResourcePopupAction.h>
#include "KoZoomHandler.h"
#include "KoColorPopupButton.h"
#include "ui_KoFillConfigWidget.h"
#include <kis_signals_blocker.h>
#include <kis_signal_compressor.h>
#include <kis_acyclic_signal_connector.h>
#include <kis_assert.h>
#include "kis_canvas_resource_provider.h"
#include <KoStopGradient.h>
#include <QInputDialog>
#include <KoShapeFillWrapper.h>

#include "kis_global.h"
#include "kis_debug.h"

static const char* const buttonnone[]={
    "16 16 3 1",
    "# c #000000",
    "e c #ff0000",
    "- c #ffffff",
    "################",
    "#--------------#",
    "#-e----------e-#",
    "#--e--------e--#",
    "#---e------e---#",
    "#----e----e----#",
    "#-----e--e-----#",
    "#------ee------#",
    "#------ee------#",
    "#-----e--e-----#",
    "#----e----e----#",
    "#---e------e---#",
    "#--e--------e--#",
    "#-e----------e-#",
    "#--------------#",
    "################"};

    QFileInfo fileInfo(saveLocation + name.split(" ").join("_") + d->activeGradient->defaultFileExtension());
    bool fileOverWriteAccepted = false;

    while(!fileOverWriteAccepted) {
        name = QInputDialog::getText(this,
                                     i18nc("@title:window", "Save Gradient"),
                                     i18n("Enter gradient name:"),
                                     QLineEdit::Normal, name);
        if (name.isNull() || name.isEmpty()) {
            return;
        } else {
            fileInfo = QFileInfo(saveLocation + name.split(" ").join("_") + d->activeGradient->defaultFileExtension());
            if (fileInfo.exists()) {
                int res = QMessageBox::warning(this, i18nc("@title:window", "Name Already Exists")
                                                            , i18n("The name '%1' already exists, do you wish to overwrite it?", name)
                                                            , QMessageBox::Yes | QMessageBox::No);
                if (res == QMessageBox::Yes) fileOverWriteAccepted = true;
            } else {
                fileOverWriteAccepted = true;
            }
        }
    }

```


## base: b726f2d:kis_color_input.cpp

commit b726f2d8b767a7032041fda76ab779eb857d72ba (2024-09-02): Specific Color Selector: Update labels fox HSX
file: libs/widgets/kis_color_input.cpp

### The change
```
diff --git a/libs/widgets/kis_color_input.cpp b/libs/widgets/kis_color_input.cpp
index 5ccc75d591..6603365e34 100644
--- a/libs/widgets/kis_color_input.cpp
+++ b/libs/widgets/kis_color_input.cpp
@@ -426,151 +426,155 @@ void KisHexColorInput::update()
 }
 
 QWidget* KisHexColorInput::createInput()
 {
     m_hexInput = new QLineEdit(this);
     m_hexInput->setAlignment(Qt::AlignRight);
 
     int digits = 2*m_color->colorSpace()->colorChannelCount();
     QString pattern = QString("#?[a-fA-F0-9]{%1,%2}").arg(digits).arg(digits);
     m_hexInput->setValidator(new QRegExpValidator(QRegExp(pattern), this));
     connect(m_hexInput, SIGNAL(editingFinished()), this, SLOT(setValue()));
     return m_hexInput;
 }
 
 
 KisHsvColorInput::KisHsvColorInput(QWidget *parent, KoColor *color)
     : QWidget(parent)
     , m_color(color)
     , m_hSlider(nullptr)
     , m_sSlider(nullptr)
     , m_xSlider(nullptr)
     , m_hInput(nullptr)
     , m_sInput(nullptr)
     , m_xInput(nullptr)
     , m_h(0)
     , m_s(0)
     , m_x(0)
     , m_mixMode(KisHsvColorSlider::MIX_MODE::HSV)
 {
 
-    QLabel *labels[3];
-    KisHsvColorSlider *sliders[3];
-    KisDoubleParseSpinBox *inputs[3];
-    const char *labelNames[3] = { "H:", "S:", "V:" };
+    const QStringList labelNames = QStringList({
+        i18nc("@label:slider Abbreviation for 'Hue'", "H:"),
+        i18nc("@label:slider Abbreviation for 'Saturation'", "S:"),
+        QString(/* x will get initialized later in setMixMode */) });
     qreal maxValues[3] = { 360, 100, 100 };
-    int labelWidth = 0;
 
-    QVBoxLayout *mainLayout = new QVBoxLayout(this);
-    mainLayout->setContentsMargins(0,0,0,0);
+    QGridLayout *slidersLayout = new QGridLayout(this);
+    slidersLayout->setContentsMargins(0,0,0,0);
+    slidersLayout->setHorizontalSpacing(1); // less space around the sliders
 
     for (int i = 0; i < 3; i++) {
-        // Slider layout
-        QHBoxLayout *sliderLayout = new QHBoxLayout();
-        sliderLayout->setContentsMargins(0,0,0,0);
-        sliderLayout->setSpacing(1);
-
         // Label
-        QLabel *label = new QLabel(i18n(labelNames[i]), this);
-        sliderLayout->addWidget(label);
+        QLabel *label = new QLabel(labelNames[i], this);
+        slidersLayout->addWidget(label, i, 0);
 
         // Slider itself
         KisHsvColorSlider *slider = new KisHsvColorSlider(Qt::Horizontal, this);
         slider->setMixMode(m_mixMode);
         slider->setMinimum(0);
         slider->setMaximum(maxValues[i]);
         slider->setSizePolicy(QSizePolicy::Expanding, QSizePolicy::Fixed);
-        sliderLayout->addWidget(slider);
+        slidersLayout->addWidget(slider, i, 1);
 
         // Input box
         KisDoubleParseSpinBox *input = new KisDoubleParseSpinBox(this);
         input->setMinimum(0);
         input->setMaximum(maxValues[i]);
 
         input->setSizePolicy(QSizePolicy::Minimum, QSizePolicy::Preferred);
         input->setMinimumWidth(60);
         input->setMaximumWidth(60);
 
         slider->setSizePolicy(QSizePolicy::Expanding, QSizePolicy::Expanding);
-        sliderLayout->addWidget(input);
-
-        mainLayout->addLayout(sliderLayout);
-
-        // Record max label width
-        labelWidth = qMax(labelWidth, label->sizeHint().width());
-
-        sliders[i] = slider;
-        inputs[i] = input;
-        labels[i] = label;
-    }
-
-    // Align the labels
-    for (int i = 0; i < 3; i++) {
-        labels[i]->setMinimumWidth(labelWidth);
+        slidersLayout->addWidget(input, i, 2);
+
+        switch (i) {
+        case 0:
+            m_hSlider = slider;
+            m_hInput = input;
+        case 1:
+            m_sSlider = slider;
+            m_sInput = input;
+        case 2:
+            m_xLabel = label; // Save the HSX label so we can update it
+            m_xSlider = slider;
+            m_xInput = input;
+        }
     }
 
     // Connect slots
-    connect(sliders[0], SIGNAL(valueChanged(int)), this, SLOT(hueSliderChanged(int)));
-    connect(inputs[0], SIGNAL(valueChanged(double)), this, SLOT(setHue(double)));
-    connect(sliders[1], SIGNAL(valueChanged(int)), this, SLOT(saturationSliderChanged(int)));
-    connect(inputs[1], SIGNAL(valueChanged(double)), this, SLOT(setSaturation(double)));
-    connect(sliders[2], SIGNAL(valueChanged(int)), this, SLOT(valueSliderChanged(int)));
-    connect(inputs[2], SIGNAL(valueChanged(double)), this, SLOT(setValue(double)));
-
-    m_hSlider = sliders[0];
-    m_hSlider->setMixMode(KisHsvColorSlider::MIX_MODE::HSV);
-    m_sSlider = sliders[1];
-    m_xSlider = sliders[2];
-
-    m_hInput = inputs[0];
-    m_sInput = inputs[1];
-    m_xInput = inputs[2];
+    connect(m_hSlider, SIGNAL(valueChanged(int)), this, SLOT(hueSliderChanged(int)));
+    connect(m_hInput, SIGNAL(valueChanged(double)), this, SLOT(setHue(double)));
+    connect(m_sSlider, SIGNAL(valueChanged(int)), this, SLOT(saturationSliderChanged(int)));
+    connect(m_sInput, SIGNAL(valueChanged(double)), this, SLOT(setSaturation(double)));
+    connect(m_xSlider, SIGNAL(valueChanged(int)), this, SLOT(valueSliderChanged(int)));
+    connect(m_xInput, SIGNAL(valueChanged(double)), this, SLOT(setValue(double)));
+
+    setMixMode(KisHsvColorSlider::MIX_MODE::HSV);
 
     // Set initial values
     QColor c = m_color->toQColor();
     getHsxF(c, &m_h, &m_s, &m_x);
 
     m_hInput->setValue(m_h);
     m_sInput->setValue(m_s);
     m_xInput->setValue(m_x);
 
     // Update sliders
     QColor minC, maxC;
     minC.setHsvF(0, 1, 1);
     maxC.setHsvF(1, 1, 1);
     m_hSlider->setColors(minC, maxC);
     m_hSlider->setCircularHue(true);
 
     recolorSliders();
 }
 
 void KisHsvColorInput::setMixMode(KisHsvColorSlider::MIX_MODE mixMode) {
+
+    switch (mixMode) {
+	case KisHsvColorSlider::MIX_MODE::HSL:
+        m_xLabel->setText(i18nc("@label:slider Abbreviation for 'Lightness' of HSL color model", "L:"));
+		break;
+	case KisHsvColorSlider::MIX_MODE::HSY:
+        m_xLabel->setText(i18nc("@label:slider Abbreviation for 'Luma' of HSY color model", "Y:"));
+		break;
+	case KisHsvColorSlider::MIX_MODE::HSI:
+        m_xLabel->setText(i18nc("@label:slider Abbreviation for 'Intensity' of HSI color model", "I:"));
+		break;
+	default: // fallthrough
+	case KisHsvColorSlider::MIX_MODE::HSV:
+        m_xLabel->setText(i18nc("@label:slider Abbreviation for 'Value' of HSV color model", "V:"));
+		break;
+	}
+
 	QColor c = m_color->toQColor();
 	m_mixMode = mixMode;
 	getHsxF(c, &m_h, &m_s, &m_x);
 
 	m_sSlider->setMixMode(m_mixMode);
 	m_xSlider->setMixMode(m_mixMode);
 
     sendUpdate();
 }
 
 void KisHsvColorInput::sendUpdate()
 {
     {
         KisSignalsBlocker blocker(
             m_hSlider, m_sSlider, m_xSlider,
             m_hInput, m_sInput, m_xInput
         );
         m_hSlider->setValue(m_h * 360);
         m_sSlider->setValue(m_s * 100);
         m_xSlider->setValue(m_x * 100);
 
 		m_hInput->setValue(m_h * 360);
 		m_sInput->setValue(m_s * 100);
 		m_xInput->setValue(m_x * 100);
     }
 
     recolorSliders();
 
 	QColor c;
     fillColor(c);


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    : QWidget(parent)
    , m_color(color)
    , m_hSlider(nullptr)
    , m_sSlider(nullptr)
    , m_xSlider(nullptr)
    , m_hInput(nullptr)
    , m_sInput(nullptr)
    , m_xInput(nullptr)
    , m_h(0)
    , m_s(0)
    , m_x(0)
    , m_mixMode(KisHsvColorSlider::MIX_MODE::HSV)
{

    const QStringList labelNames = QStringList({
        i18nc("@label:slider Abbreviation for 'Hue'", "H:"),
        i18nc("@label:slider Abbreviation for 'Saturation'", "S:"),
        QString(/* x will get initialized later in setMixMode */) });
    qreal maxValues[3] = { 360, 100, 100 };

    QGridLayout *slidersLayout = new QGridLayout(this);
    slidersLayout->setContentsMargins(0,0,0,0);
    slidersLayout->setHorizontalSpacing(1); // less space around the sliders

    for (int i = 0; i < 3; i++) {
        // Label
        QLabel *label = new QLabel(labelNames[i], this);
        slidersLayout->addWidget(label, i, 0);

        // Slider itself
        KisHsvColorSlider *slider = new KisHsvColorSlider(Qt::Horizontal, this);
        slider->setMixMode(m_mixMode);
        slider->setMinimum(0);
        slider->setMaximum(maxValues[i]);
        slider->setSizePolicy(QSizePolicy::Expanding, QSizePolicy::Fixed);
        slidersLayout->addWidget(slider, i, 1);

        // Input box
        KisDoubleParseSpinBox *input = new KisDoubleParseSpinBox(this);
        input->setMinimum(0);
        input->setMaximum(maxValues[i]);

        input->setSizePolicy(QSizePolicy::Minimum, QSizePolicy::Preferred);
        input->setMinimumWidth(60);
        input->setMaximumWidth(60);

        slider->setSizePolicy(QSizePolicy::Expanding, QSizePolicy::Expanding);
        slidersLayout->addWidget(input, i, 2);

        switch (i) {
        case 0:
            m_hSlider = slider;
            m_hInput = input;
        case 1:
            m_sSlider = slider;
            m_sInput = input;
        case 2:
            m_xLabel = label; // Save the HSX label so we can update it
            m_xSlider = slider;
            m_xInput = input;
        }
    }

    // Connect slots
    connect(m_hSlider, SIGNAL(valueChanged(int)), this, SLOT(hueSliderChanged(int)));
    connect(m_hInput, SIGNAL(valueChanged(double)), this, SLOT(setHue(double)));
    connect(m_sSlider, SIGNAL(valueChanged(int)), this, SLOT(saturationSliderChanged(int)));
    connect(m_sInput, SIGNAL(valueChanged(double)), this, SLOT(setSaturation(double)));
    connect(m_xSlider, SIGNAL(valueChanged(int)), this, SLOT(valueSliderChanged(int)));
    connect(m_xInput, SIGNAL(valueChanged(double)), this, SLOT(setValue(double)));

    setMixMode(KisHsvColorSlider::MIX_MODE::HSV);

    // Set initial values
    QColor c = m_color->toQColor();
    getHsxF(c, &m_h, &m_s, &m_x);

    m_hInput->setValue(m_h);
    m_sInput->setValue(m_s);
    m_xInput->setValue(m_x);

    // Update sliders
    QColor minC, maxC;
    minC.setHsvF(0, 1, 1);
    maxC.setHsvF(1, 1, 1);
    m_hSlider->setColors(minC, maxC);
    m_hSlider->setCircularHue(true);

    recolorSliders();
}

```


## base: fdd8eff:presethistory_dock.cpp

commit fdd8eff13ac48f0b145a974ab1e1563e34b9a9ff (2021-12-15): Port preset history to use the resource model more.
file: plugins/dockers/presethistory/presethistory_dock.cpp

### The change
```
diff --git a/plugins/dockers/presethistory/presethistory_dock.cpp b/plugins/dockers/presethistory/presethistory_dock.cpp
index 6f9aff213b..e30da50a3a 100644
--- a/plugins/dockers/presethistory/presethistory_dock.cpp
+++ b/plugins/dockers/presethistory/presethistory_dock.cpp
@@ -42,150 +42,159 @@ void PresetHistoryList::mouseReleaseEvent(QMouseEvent *e)
         emit mouseReleased(currentItem());
     }
     QListWidget::mouseReleaseEvent(e); // forward the event to the QListWidget
 }
 
 PresetHistoryDock::PresetHistoryDock( )
     : QDockWidget(i18n("Brush Preset History"))
 {
     m_presetHistory = new PresetHistoryList(this);
     m_presetHistory->setIconSize(QSize(ICON_SIZE, ICON_SIZE));
     m_presetHistory->setDragEnabled(false);
     m_presetHistory->setSelectionBehavior(QAbstractItemView::SelectRows);
     m_presetHistory->setSelectionMode(QAbstractItemView::SingleSelection);
     m_presetHistory->setSizePolicy(QSizePolicy::Preferred, QSizePolicy::Preferred);
     m_presetHistory->setContextMenuPolicy(Qt::CustomContextMenu);
     setWidget(m_presetHistory);
 
     m_sortingModes = new QActionGroup(this);
     m_actionSortStatic = new QAction(i18n("Static Positions"), m_sortingModes);
     m_actionSortStatic->setCheckable(true);
     m_actionSortMostRecent = new QAction(i18n("Move to Top on Use"), m_sortingModes);
     m_actionSortMostRecent->setCheckable(true);
     m_actionSortBubble = new QAction(i18n("Bubble Up on Repeated Use"), m_sortingModes);
     m_actionSortBubble->setCheckable(true);
 
     QScroller* scroller = KisKineticScroller::createPreconfiguredScroller(m_presetHistory);
     if( scroller ) {
         connect(scroller, SIGNAL(stateChanged(QScroller::State)), this, SLOT(slotScrollerStateChanged(QScroller::State)));
     }
 
+    m_resourceModel = KisResourceServerProvider::instance()->paintOpPresetServer()->resourceModel();
+
+    connect(m_resourceModel, SIGNAL(modelReset()), this, SLOT(updatePresets()));
+    connect(m_resourceModel, SIGNAL(rowsRemoved(const QModelIndex, int, int)), this, SLOT(updatePresets()));
+    connect(m_resourceModel, SIGNAL(dataChanged(const QModelIndex, const QModelIndex, const QVector<int>)), this, SLOT(updatePresets()));
+
     connect(m_presetHistory, SIGNAL(mouseReleased(QListWidgetItem*)), SLOT(presetSelected(QListWidgetItem*)));
     connect(m_sortingModes, SIGNAL(triggered(QAction*)), SLOT(slotSortingModeChanged(QAction*)));
     connect(m_presetHistory, SIGNAL(customContextMenuRequested(QPoint)), SLOT(slotContextMenuRequest(QPoint)));
 }
 
 void PresetHistoryDock::setCanvas(KoCanvasBase * canvas)
 {
     setEnabled(canvas != 0);
 
     if (m_canvas) {
         m_canvas->disconnectCanvasObserver(this);
         disconnect(m_canvas->resourceManager());
     }
 
     m_canvas = dynamic_cast<KisCanvas2*>(canvas);
 
     if (!m_canvas || !m_canvas->viewManager() || !m_canvas->resourceManager()) return;
 
     connect(m_canvas->resourceManager(), SIGNAL(canvasResourceChanged(int,QVariant)), SLOT(canvasResourceChanged(int,QVariant)));
 
     if (!m_initialized) {
         KisConfig cfg(true);
         QStringList presetHistory = cfg.readEntry<QString>("presethistory", "").split(",", QString::SkipEmptyParts);
-        KisPaintOpPresetResourceServer * rserver = KisResourceServerProvider::instance()->paintOpPresetServer();
+
+
         Q_FOREACH (const QString &p, presetHistory) {
-            KisPaintOpPresetSP preset = rserver->resource("", "", p);
-            addPreset(preset);
+            if (m_resourceModel->resourcesForName(p).count()>0) {
+                KoResourceSP resource = m_resourceModel->resourcesForName(p).first();
+                if (resource) {
+                    addPreset(p, QPixmap::fromImage(resource->image()), resource->resourceId());
+                }
+            }
         }
         int ordering = cfg.readEntry("presethistorySorting", int(DisplayOrder::Static));
         m_sorting = qBound(DisplayOrder::Static, static_cast<DisplayOrder>(ordering), DisplayOrder::Bubbling);
 
         switch (m_sorting) {
         case DisplayOrder::Static:
             m_actionSortStatic->setChecked(true);
             break;
         case DisplayOrder::MostRecent:
             m_actionSortMostRecent->setChecked(true);
             break;
         case DisplayOrder::Bubbling:
             m_actionSortBubble->setChecked(true);
         }
 
         QVariant currentPreset = m_canvas->resourceManager()->resource(KoCanvasResource::CurrentPaintOpPreset);
         canvasResourceChanged(KoCanvasResource::CurrentPaintOpPreset, currentPreset);
         m_initialized = true;
     }
 }
 
 void PresetHistoryDock::unsetCanvas()
 {
     m_canvas = 0;
     setEnabled(false);
     QStringList presetHistory;
-    for(int i = m_presetHistory->count() -1; i >=0; --i) {
+    for(int i = 0; i < m_presetHistory->count(); i++) {
         QListWidgetItem *item = m_presetHistory->item(i);
-        QVariant v = item->data(BrushPresetRole);
-        KisPaintOpPresetSP preset = v.value<KisPaintOpPresetSP>();
-        presetHistory << preset->name();
+        presetHistory.insert(0, item->text());
     }
     KisConfig cfg(false);
     cfg.writeEntry("presethistory", presetHistory.join(","));
 }
 
 void PresetHistoryDock::presetSelected(QListWidgetItem *item)
 {
     if (item) {
         int oldPosition = m_presetHistory->currentRow();
         updatePresetState(oldPosition);
-        QVariant v = item->data(BrushPresetRole);
-        KisPaintOpPresetSP preset = v.value<KisPaintOpPresetSP>();
+        int id = item->data(ResourceID).toInt();
+        KisPaintOpPresetSP preset = m_resourceModel->resourceForId(id).dynamicCast<KisPaintOpPreset>();
         m_block = true;
         m_canvas->viewManager()->paintOpBox()->resourceSelected(preset);
         m_block = false;
     }
 }
 
 void PresetHistoryDock::canvasResourceChanged(int key, const QVariant& v)
 {
     if (m_block) return;
 
     if (m_canvas && key == KoCanvasResource::CurrentPaintOpPreset) {
         KisPaintOpPresetSP preset = v.value<KisPaintOpPresetSP>();
         if (preset) {
             for (int i = 0; i < m_presetHistory->count(); ++i) {
                 if (preset->name() == m_presetHistory->item(i)->text()) {
                     updatePresetState(i);
                     return;
                 }
             }
-            addPreset(preset);
+            addPreset(preset->name(), QPixmap::fromImage(preset->image()), preset->resourceId());
         }
     }
 }
 
 void PresetHistoryDock::slotSortingModeChanged(QAction *action)
 {
     if (action == m_actionSortStatic) {
         m_sorting = DisplayOrder::Static;
     } else if (action == m_actionSortMostRecent) {
         m_sorting = DisplayOrder::MostRecent;
     } else if (action == m_actionSortBubble) {
         m_sorting = DisplayOrder::Bubbling;
     }
     KisConfig cfg(false);
     cfg.writeEntry("presethistorySorting", int(m_sorting));
 }
 
 void PresetHistoryDock::updatePresetState(int position)
 {
     switch (m_sorting) {
     case Static:
         m_presetHistory->setCurrentRow(position);
         break;
     case MostRecent:
         m_presetHistory->insertItem(0, m_presetHistory->takeItem(position));
         m_presetHistory->setCurrentRow(0);
         break;
     case Bubbling:
         position = bubblePreset(position);
         m_presetHistory->setCurrentRow(position);
@@ -206,68 +215,82 @@ int PresetHistoryDock::bubblePreset(int position)
         // first activation effectively makes the entry rival the list position above
         // (unless that one is already marked to bubble too) but it won't raise in position
         // until it gets activated again so its position is clearly defined as above
         item->setData(BubbleMarkerRole, QVariant(true));
         return position;
     }
     else {
         item->setData(BubbleMarkerRole, QVariant(false));
         int topPosition = position - 1;
         for (; topPosition >= 0; --topPosition) {
             QListWidgetItem *topItem = m_presetHistory->item(topPosition);
             if (topItem->data(BubbleMarkerRole).toBool()) {
                 topItem->setData(BubbleMarkerRole, QVariant(false));
             }
             else {
                 break;
             }
         }
         // if all above items want to bubble too, nothing happens besides resetting bubble state
         if (topPosition >= 0) {
             // since a group of items may bubble together, the net effect is
             // that the item above this range moves below that group
             QListWidgetItem *topItem = m_presetHistory->takeItem(topPosition);
             m_presetHistory->insertItem(position, topItem);
             return position - 1;
         }
     }
     return position;
 }
 
-void PresetHistoryDock::addPreset(KisPaintOpPresetSP preset)
+void PresetHistoryDock::addPreset(QString name, QIcon icon, int resourceId)
 {
-    if (preset) {
-        QListWidgetItem *item = new QListWidgetItem(QPixmap::fromImage(preset->image()), preset->name());
-        QVariant v = QVariant::fromValue<KisPaintOpPresetSP>(preset);
-        item->setData(BrushPresetRole, v);
+    if (resourceId >= 0) {
+        QListWidgetItem *item = new QListWidgetItem(icon, name);
         item->setData(BubbleMarkerRole, QVariant(false));
+        item->setData(ResourceID, resourceId);
         m_presetHistory->insertItem(0, item);
         m_presetHistory->setCurrentRow(0);
         if (m_presetHistory->count() > 10) {
             delete m_presetHistory->takeItem(10);
         }
     }
 
 }
 
+void PresetHistoryDock::updatePresets()
+{
+    for (int i = 0; i < m_presetHistory->count(); ++i) {
+        QListWidgetItem *item = m_presetHistory->item(i);
+        int id = item->data(ResourceID).toInt();
+        QModelIndex index = m_resourceModel->indexForResourceId(id);
+        if (index.isValid()) {
+            item->setIcon(QPixmap::fromImage(index.data(Qt::UserRole + KisAbstractResourceModel::Thumbnail).value<QImage>()));
+            item->setText(index.data(Qt::UserRole + KisAbstractResourceModel::Name).toString());
+        } else {
+            delete m_presetHistory->takeItem(i);
+        }
+    }
+}
+
 void PresetHistoryDock::slotContextMenuRequest(const QPoint &pos)
 {
     QMenu contextMenu;
     QListWidgetItem *presetItem = m_presetHistory->itemAt(pos);
     QAction *actionForget = 0;
     if (presetItem) {
         actionForget = new QAction(i18n("Forget \"%1\"", presetItem->text()), &contextMenu);
         contextMenu.addAction(actionForget);
     }
     contextMenu.addAction(i18n("Clear History"), m_presetHistory, SLOT(clear()));
     contextMenu.addSeparator();
     contextMenu.addSection(i18n("History Behavior:"));
     contextMenu.addAction(m_actionSortStatic);
     contextMenu.addAction(m_actionSortMostRecent);
     contextMenu.addAction(m_actionSortBubble);
     QAction *triggered = contextMenu.exec(m_presetHistory->mapToGlobal(pos));
 
     if (presetItem && triggered == actionForget) {
         // deleting a QListWidgetItem removes it from the QListWidget automatically
         delete presetItem;
     }
 }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    : QDockWidget(i18n("Brush Preset History"))
{
    m_presetHistory = new PresetHistoryList(this);
    m_presetHistory->setIconSize(QSize(ICON_SIZE, ICON_SIZE));
    m_presetHistory->setDragEnabled(false);
    m_presetHistory->setSelectionBehavior(QAbstractItemView::SelectRows);
    m_presetHistory->setSelectionMode(QAbstractItemView::SingleSelection);
    m_presetHistory->setSizePolicy(QSizePolicy::Preferred, QSizePolicy::Preferred);
    m_presetHistory->setContextMenuPolicy(Qt::CustomContextMenu);
    setWidget(m_presetHistory);

    m_sortingModes = new QActionGroup(this);
    m_actionSortStatic = new QAction(i18n("Static Positions"), m_sortingModes);
    m_actionSortStatic->setCheckable(true);
    m_actionSortMostRecent = new QAction(i18n("Move to Top on Use"), m_sortingModes);
    m_actionSortMostRecent->setCheckable(true);
    m_actionSortBubble = new QAction(i18n("Bubble Up on Repeated Use"), m_sortingModes);
    m_actionSortBubble->setCheckable(true);

    QScroller* scroller = KisKineticScroller::createPreconfiguredScroller(m_presetHistory);
    if( scroller ) {
        connect(scroller, SIGNAL(stateChanged(QScroller::State)), this, SLOT(slotScrollerStateChanged(QScroller::State)));
    }

    m_resourceModel = KisResourceServerProvider::instance()->paintOpPresetServer()->resourceModel();

    connect(m_resourceModel, SIGNAL(modelReset()), this, SLOT(updatePresets()));
    connect(m_resourceModel, SIGNAL(rowsRemoved(const QModelIndex, int, int)), this, SLOT(updatePresets()));
    connect(m_resourceModel, SIGNAL(dataChanged(const QModelIndex, const QModelIndex, const QVector<int>)), this, SLOT(updatePresets()));

    connect(m_presetHistory, SIGNAL(mouseReleased(QListWidgetItem*)), SLOT(presetSelected(QListWidgetItem*)));
    connect(m_sortingModes, SIGNAL(triggered(QAction*)), SLOT(slotSortingModeChanged(QAction*)));
    connect(m_presetHistory, SIGNAL(customContextMenuRequested(QPoint)), SLOT(slotContextMenuRequest(QPoint)));
}

        KisConfig cfg(true);
        QStringList presetHistory = cfg.readEntry<QString>("presethistory", "").split(",", QString::SkipEmptyParts);


        Q_FOREACH (const QString &p, presetHistory) {
            if (m_resourceModel->resourcesForName(p).count()>0) {
                KoResourceSP resource = m_resourceModel->resourcesForName(p).first();
                if (resource) {
                    addPreset(p, QPixmap::fromImage(resource->image()), resource->resourceId());
                }
            }
        }

    KisConfig cfg(false);
    cfg.writeEntry("presethistory", presetHistory.join(","));
}

void PresetHistoryDock::presetSelected(QListWidgetItem *item)
{
    if (item) {
        int oldPosition = m_presetHistory->currentRow();
        updatePresetState(oldPosition);
        int id = item->data(ResourceID).toInt();
        KisPaintOpPresetSP preset = m_resourceModel->resourceForId(id).dynamicCast<KisPaintOpPreset>();
        m_block = true;
        m_canvas->viewManager()->paintOpBox()->resourceSelected(preset);
        m_block = false;
    }

    KisConfig cfg(false);
    cfg.writeEntry("presethistorySorting", int(m_sorting));
}

void PresetHistoryDock::updatePresetState(int position)
{
    switch (m_sorting) {
    case Static:
        m_presetHistory->setCurrentRow(position);
        break;
    case MostRecent:
        m_presetHistory->insertItem(0, m_presetHistory->takeItem(position));
        m_presetHistory->setCurrentRow(0);
        break;
    case Bubbling:
        position = bubblePreset(position);
        m_presetHistory->setCurrentRow(position);
    };

```


## base: 1a5a68a:View.cpp

commit 1a5a68a0b437e250d47308e887342ea93543649d (2018-02-21): Scripting: add View::selectedNodes
file: libs/libkis/View.cpp

### The change
```
diff --git a/libs/libkis/View.cpp b/libs/libkis/View.cpp
index b2557a15a8..c22122668f 100644
--- a/libs/libkis/View.cpp
+++ b/libs/libkis/View.cpp
@@ -1,68 +1,71 @@
 /*
  *  Copyright (c) 2016 Boudewijn Rempt <boud@valdyas.org>
  *
  *  This program is free software; you can redistribute it and/or modify
  *  it under the terms of the GNU Lesser General Public License as published by
  *  the Free Software Foundation; either version 2 of the License, or
  *  (at your option) any later version.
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
 #include "View.h"
 #include <QPointer>
 
 #include <KoPattern.h>
 #include <KoAbstractGradient.h>
 #include <kis_paintop_preset.h>
 #include <KisView.h>
 #include <KisViewManager.h>
+#include <kis_node_manager.h>
 #include <kis_selection_manager.h>
 #include <kis_canvas_resource_provider.h>
 #include <kis_paintop_box.h>
-#include <KisViewManager.h>
 #include <KisMainWindow.h>
 #include <KoCanvasBase.h>
 #include <kis_canvas2.h>
+
 #include "Document.h"
 #include "Canvas.h"
 #include "Window.h"
 #include "Resource.h"
 #include "ManagedColor.h"
 
+#include "LibKisUtils.h"
+
 struct View::Private {
     Private() {}
     QPointer<KisView> view;
 };
 
 View::View(KisView* view, QObject *parent)
     : QObject(parent)
     , d(new Private)
 {
     d->view = view;
 }
 
 View::~View()
 {
     delete d;
 }
 
 bool View::operator==(const View &other) const
 {
     return (d->view == other.d->view);
 }
 
 bool View::operator!=(const View &other) const
 {
     return !(operator==(other));
 }
 
 Window* View::window() const
 {
     if (!d->view) return 0;
@@ -231,30 +234,40 @@ qreal View::paintingOpacity() const
 void View::setPaintingOpacity(qreal opacity)
 {
     if (!d->view) return;
     d->view->resourceProvider()->setOpacity(opacity);
 }
 
 qreal View::brushSize() const
 {
     if (!d->view) return 0.0;
     return d->view->resourceProvider()->size();
 }
 
 void View::setBrushSize(qreal brushSize)
 {
     if (!d->view) return;
     d->view->resourceProvider()->setSize(brushSize);
 }
 
 qreal View::paintingFlow() const
 {
     if (!d->view) return 0.0;
     return d->view->resourceProvider()->flow();
 }
 
 void View::setPaintingFlow(qreal flow)
 {
     if (!d->view) return;
     d->view->resourceProvider()->setFlow(flow);
 }
 
+QList<Node *> View::selectedNodes() const
+{
+    if (!d->view) return QList<Node *>();
+    if (!d->view->viewManager()) return QList<Node *>();
+    if (!d->view->viewManager()->nodeManager()) return QList<Node *>();
+
+    KisNodeList selectedNodes = d->view->viewManager()->nodeManager()->selectedNodes();
+    return LibKisUtils::createNodeList(selectedNodes, d->view->image());
+}
+


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 *  Copyright (c) 2016 Boudewijn Rempt <boud@valdyas.org>
 *
 *  This program is free software; you can redistribute it and/or modify
 *  it under the terms of the GNU Lesser General Public License as published by
 *  the Free Software Foundation; either version 2 of the License, or
 *  (at your option) any later version.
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
#include "View.h"
#include <QPointer>

#include <KoPattern.h>
#include <KoAbstractGradient.h>
#include <kis_paintop_preset.h>
#include <KisView.h>
#include <KisViewManager.h>
#include <kis_node_manager.h>
#include <kis_selection_manager.h>
#include <kis_canvas_resource_provider.h>
#include <kis_paintop_box.h>
#include <KisMainWindow.h>
#include <KoCanvasBase.h>
#include <kis_canvas2.h>

#include "Document.h"
#include "Canvas.h"
#include "Window.h"
#include "Resource.h"
#include "ManagedColor.h"

#include "LibKisUtils.h"

struct View::Private {
    Private() {}
    QPointer<KisView> view;
};

```


## base: 6f759d7:kis_input_configuration_page.cpp

commit 6f759d7107ed6ede14793eb006b0f51423206a84 (2023-02-25): Canvas Input Settinsg: Add more info to the tooltip for conflicts
file: libs/ui/input/config/kis_input_configuration_page.cpp

### The change
```
diff --git a/libs/ui/input/config/kis_input_configuration_page.cpp b/libs/ui/input/config/kis_input_configuration_page.cpp
index 6bc819b4e0..b17dd0d430 100644
--- a/libs/ui/input/config/kis_input_configuration_page.cpp
+++ b/libs/ui/input/config/kis_input_configuration_page.cpp
@@ -68,74 +68,106 @@ KisInputConfigurationPage::KisInputConfigurationPage(QWidget *parent, Qt::Window
         connect(scroller, SIGNAL(stateChanged(QScroller::State)),
                 this, SLOT(slotScrollerStateChanged(QScroller::State)));
     }
 }
 
 KisInputConfigurationPage::~KisInputConfigurationPage() = default;
 
 void KisInputConfigurationPage::saveChanges()
 {
     KisInputProfileManager::instance()->saveProfiles();
 }
 
 void KisInputConfigurationPage::revertChanges()
 {
     KisInputProfileManager::instance()->loadProfiles();
 }
 
 void KisInputConfigurationPage::checkForConflicts()
 {
     // reset all of them first.
     Q_FOREACH (KisInputConfigurationPageItem *pageItem, m_d->actionInputConfigurationMap.values()) {
         pageItem->setWarningEnabled(false);
     }
     const QList<KisShortcutConfiguration *> conflictingShortcuts =
         KisInputProfileManager::instance()->getConflictingShortcuts(
             KisInputProfileManager::instance()->currentProfile());
 
     if (conflictingShortcuts.isEmpty()) {
         return;
     }
+
+    struct ShortcutInfo {
+        QVector<KisShortcutConfiguration *> shortcutObjects;
+        QStringList actionTexts;
+    };
+    QMap<QString, ShortcutInfo> conflictingShortcutsMap;
+
     Q_FOREACH (KisShortcutConfiguration *shortcut, conflictingShortcuts) {
         if (shortcut->action()) {
             if (m_d->actionInputConfigurationMap.contains(shortcut->action())) {
-                m_d->actionInputConfigurationMap[shortcut->action()]->setWarningEnabled(
-                    true,
-                    shortcut->getInputText());
+                ShortcutInfo &shortcutInfo = conflictingShortcutsMap[shortcut->getInputText()];
+                shortcutInfo.shortcutObjects.append(shortcut);
+                const QString subActionName = shortcut->action()->shortcutIndexes().key(shortcut->mode());
+                shortcutInfo.actionTexts.append(shortcut->action()->name() + " → " + subActionName);
             } else {
                 qWarning() << "KisInputConfigurationPageItem does not exist for the specified action:"
                            << shortcut->action()->name();
             }
         } else {
             qWarning() << "Action not set for the given shortcut.";
         }
     }
+
+    QMap<KisAbstractInputAction *, QSet<QString>> infoTexts;
+    Q_FOREACH (const ShortcutInfo &shortcutInfo, conflictingShortcutsMap) {
+        const QString text = "<b>" + shortcutInfo.shortcutObjects.first()->getInputText() + "</b>" + "<br>&nbsp;&nbsp;"
+            + shortcutInfo.actionTexts.join("<br>&nbsp;&nbsp;");
+        Q_FOREACH (KisShortcutConfiguration *shortcut, shortcutInfo.shortcutObjects) {
+            infoTexts[shortcut->action()] << text;
+        }
+    }
+
+    QMapIterator<KisAbstractInputAction *, QSet<QString>> it(infoTexts);
+    while (it.hasNext()) {
+        it.next();
+        QSetIterator<QString> it2(it.value());
+        if (!it2.hasNext()) {
+            continue;
+        }
+        QString text = "<ul> <li>" + it2.next() + "</li>";
+        while (it2.hasNext()) {
+            text += "<li>" + it2.next() + "</li>";
+        }
+        text += "</ul>";
+        m_d->actionInputConfigurationMap[it.key()]->setWarningEnabled(true, text);
+    }
 }
 
 void KisInputConfigurationPage::setDefaults()
 {
     QDir profileDir(KoResourcePaths::saveLocation("data", "input/", false));
 
     if (profileDir.exists()) {
         QStringList entries = profileDir.entryList(QStringList() << "*.profile", QDir::Files | QDir::NoDotAndDotDot);
         Q_FOREACH(const QString & file, entries) {
             profileDir.remove(file);
         }
 
         KisInputProfileManager::instance()->loadProfiles();
     }
 }
 
 void KisInputConfigurationPage::editProfilesButtonClicked()
 {
     KisEditProfilesDialog dialog;
     dialog.exec();
 }
 
 void KisInputConfigurationPage::updateSelectedProfile()
 {
     if (KisInputProfileManager::instance()->currentProfile()) {
         ui->profileComboBox->setCurrentItem(KisInputProfileManager::instance()->currentProfile()->name());
     }
 }
 
 void KisInputConfigurationPage::changeCurrentProfile(const QString &newProfile)


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    : QWidget(parent, f)
    , m_d(new Private)
{
    ui = new Ui::KisInputConfigurationPage;
    ui->setupUi(this);

    ui->profileComboBox->setModel(new KisInputProfileModel(ui->profileComboBox));
    updateSelectedProfile();
    connect(ui->profileComboBox, SIGNAL(currentIndexChanged(QString)), SLOT(changeCurrentProfile(QString)));

    ui->editProfilesButton->setIcon(KisIconUtils::loadIcon("document-edit"));

    connect(ui->editProfilesButton, SIGNAL(clicked(bool)), SLOT(editProfilesButtonClicked()));
    connect(KisInputProfileManager::instance(), SIGNAL(profilesChanged()), SLOT(updateSelectedProfile()));
    connect(KisInputProfileManager::instance(),
            &KisInputProfileManager::currentProfileChanged,
            this,
            &KisInputConfigurationPage::checkForConflicts);

    QList<KisAbstractInputAction *> actions = KisInputProfileManager::instance()->actions();
    Q_FOREACH(KisAbstractInputAction * action, actions) {
        KisInputConfigurationPageItem *item = new KisInputConfigurationPageItem(this);
        item->setAction(action);
        ui->configurationItemsArea->addWidget(item);
        m_d->actionInputConfigurationMap.insert(action, item);
        connect(item,
                &KisInputConfigurationPageItem::inputConfigurationChanged,
                this,
                &KisInputConfigurationPage::checkForConflicts,
                Qt::UniqueConnection);
    }
    checkForConflicts();
    ui->configurationItemsArea->addStretch(20); // ensures listed input are on top

    QScroller *scroller = KisKineticScroller::createPreconfiguredScroller(ui->scrollArea);
    if (scroller) {
        connect(scroller, SIGNAL(stateChanged(QScroller::State)),
                this, SLOT(slotScrollerStateChanged(QScroller::State)));
    }
}

        QSetIterator<QString> it2(it.value());
        if (!it2.hasNext()) {
            continue;
        }

```


## base: c1fb131:kis_operation_ui_widget.h

commit c1fb1319f385a902bb545372f44b4ad47e684bea (2016-06-20): Make all KisSerializeConfiguration objects shared pointers
file: libs/ui/operations/kis_operation_ui_widget.h

### The change
```
diff --git a/libs/ui/operations/kis_operation_ui_widget.h b/libs/ui/operations/kis_operation_ui_widget.h
index b8a083d65a..d2dafd3775 100644
--- a/libs/ui/operations/kis_operation_ui_widget.h
+++ b/libs/ui/operations/kis_operation_ui_widget.h
@@ -1,54 +1,53 @@
 /*
  *  Copyright (c) 2013 Sven Langkamp <sven.langkamp@gmail.com>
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
 
 
 #ifndef KIS_OPERATION_UI_WIDGET_H
 #define KIS_OPERATION_UI_WIDGET_H
 
 #include <QWidget>
 #include <kritaui_export.h>
-
-class KisOperationConfiguration;
+#include "operations/kis_operation_configuration.h"
 
 /**
 *  Base class for the QWidget based operation config widgets
 */
 class KRITAUI_EXPORT KisOperationUIWidget : public QWidget
 {
 
 public:
     explicit KisOperationUIWidget(const QString& caption, QWidget* parent = 0);
     virtual ~KisOperationUIWidget();
 
    /**
-    * Caption of the operation widget, used in dialog caption 
+    * Caption of the operation widget, used in dialog caption
     */
     QString caption() const;
 
    /**
     * Fetch the setting from the config widet
     * @param config configuration to which the setting will be written
     */
-    virtual void getConfiguration(KisOperationConfiguration* config) = 0;
+    virtual void getConfiguration(KisOperationConfigurationSP config) = 0;
 
 private:
     class Private;
     Private* const d;
 };
 
 #endif // KIS_OPERATION_UI_WIDGET_H


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 *  Copyright (c) 2013 Sven Langkamp <sven.langkamp@gmail.com>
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


#ifndef KIS_OPERATION_UI_WIDGET_H
#define KIS_OPERATION_UI_WIDGET_H

#include <QWidget>
#include <kritaui_export.h>
#include "operations/kis_operation_configuration.h"

/**
*  Base class for the QWidget based operation config widgets
*/
class KRITAUI_EXPORT KisOperationUIWidget : public QWidget
{

public:
    explicit KisOperationUIWidget(const QString& caption, QWidget* parent = 0);
    virtual ~KisOperationUIWidget();

   /**
    * Caption of the operation widget, used in dialog caption
    */
    QString caption() const;

   /**
    * Fetch the setting from the config widet
    * @param config configuration to which the setting will be written
    */
    virtual void getConfiguration(KisOperationConfigurationSP config) = 0;

private:
    class Private;
    Private* const d;
};

    explicit KisOperationUIWidget(const QString& caption, QWidget* parent = 0);
    virtual ~KisOperationUIWidget();

   /**
    * Caption of the operation widget, used in dialog caption
    */
    QString caption() const;

   /**
    * Fetch the setting from the config widet
    * @param config configuration to which the setting will be written
    */
    virtual void getConfiguration(KisOperationConfigurationSP config) = 0;

private:
    class Private;
    Private* const d;
};

#endif // KIS_OPERATION_UI_WIDGET_H

    QString caption() const;

   /**
    * Fetch the setting from the config widet
    * @param config configuration to which the setting will be written
    */
    virtual void getConfiguration(KisOperationConfigurationSP config) = 0;

private:
    class Private;
    Private* const d;
};

#endif // KIS_OPERATION_UI_WIDGET_H

```


## base: 7261dda:CommentModel.cpp

commit 7261ddad8eec707b9573c0a68e9c10a295f16370 (2021-10-14): StoryboardDocker: Added more protection from duplicate names in storyboard docker.
file: plugins/dockers/storyboarddocker/CommentModel.cpp

### The change
```
diff --git a/plugins/dockers/storyboarddocker/CommentModel.cpp b/plugins/dockers/storyboarddocker/CommentModel.cpp
index fe0e5c3836..0d5d98637b 100644
--- a/plugins/dockers/storyboarddocker/CommentModel.cpp
+++ b/plugins/dockers/storyboarddocker/CommentModel.cpp
@@ -1,113 +1,137 @@
 /*
  *  SPDX-FileCopyrightText: 2020 Saurabh Kumar <saurabhk660@gmail.com>
  *
  *  SPDX-License-Identifier: GPL-2.0-or-later
  */
 
 #include "CommentModel.h"
 
 #include <QDebug>
 #include <QMimeData>
+#include <QRegularExpression>
 
 #include <kis_icon.h>
 
 StoryboardCommentModel::StoryboardCommentModel(QObject *parent)
         : QAbstractListModel(parent) 
 {
     //initialize variables
 }
 
 int StoryboardCommentModel::rowCount(const QModelIndex &parent) const
 {
     if (parent.isValid()) return 0;
    return m_commentList.count();
 }
 
 QVariant StoryboardCommentModel::data(const QModelIndex &index, int role) const
 {
     
     if (!index.isValid()) {
         return QVariant();
     }
     if (index.row() >= m_commentList.size()) {
         return QVariant();
     }
     if (role == Qt::DisplayRole || role == Qt::EditRole) {
         return m_commentList.at(index.row()).name;
     }
     if (role == Qt::DecorationRole) {
         if (m_commentList.at(index.row()).visibility) {
             return KisIconUtils::loadIcon("visible");
         }
         else {
             return KisIconUtils::loadIcon("novisible");
         }
     }
     return QVariant();
     
 }
 
 bool StoryboardCommentModel::setData(const QModelIndex & index, const QVariant & value, int role)
 {
     if (index.isValid() && (role == Qt::EditRole || role == Qt::DisplayRole)) {
-        m_commentList[index.row()].name = value.toString();
+        // POST KRITA/5.0 TODO -- we should be storing this as a map, not an array!
+        // We only want 1 comment field per comment track title. A data change would
+        // be appropriate here.
+        QStringList nameList;
+        Q_FOREACH(const StoryboardComment& comment, m_commentList) {
+            nameList << comment.name;
+        }
+
+
+        QString desiredName = value.toString();
+        int splitPoint = desiredName.length();
+        while (desiredName.at(splitPoint - 1).isDigit()) {
+            splitPoint--;
+        }
+
+        const QString prefix = desiredName.left(splitPoint);
+        int existingNames = prefix.mid(splitPoint).toInt();
+
+        while(nameList.contains(desiredName)) {
+            existingNames++;
+            desiredName = prefix + QString::number(existingNames);
+        }
+
+        m_commentList[index.row()].name = desiredName;
         emit dataChanged(index, index);
         emit sigCommentListChanged();
         return true;
     }
     
     if (index.isValid() && role == Qt::DecorationRole) {
         m_commentList[index.row()].visibility = !m_commentList[index.row()].visibility;
         emit dataChanged(index, index);
         emit sigCommentListChanged();
         return true;
     }
     return false;
 }
 
 Qt::ItemFlags StoryboardCommentModel::flags(const QModelIndex & index) const
 {
     if (!index.isValid()) {
         return Qt::ItemIsDropEnabled;
     }
     return Qt::ItemIsDragEnabled | Qt::ItemIsSelectable |
            Qt::ItemIsEditable | Qt::ItemIsEnabled ;
 }
 
 bool StoryboardCommentModel::insertRows(int position, int rows, const QModelIndex &/*parent*/)
 {
     beginInsertRows(QModelIndex(), position, position+rows-1);
 
     for (int row = 0; row < rows; ++row) {
-        StoryboardComment newcomment;                       //maybe set a default name like comment 1
-        newcomment.name = "";
+        StoryboardComment newcomment;
+        newcomment.name = "Comment";
         newcomment.visibility = true;
 
         if (position < 0 || position > m_commentList.size()) {
             return false;
         }
         m_commentList.insert(position, newcomment);
     }
 
     endInsertRows();
     emit sigCommentListChanged();
     return true;
 }
 
 bool StoryboardCommentModel::removeRows(int position, int rows, const QModelIndex &/*parent*/)
 {
     beginRemoveRows(QModelIndex(), position, position+rows-1);
 
     for (int row = 0; row < rows; ++row) {
         if (position < 0 || position >= m_commentList.size()) {
             return false;
         }
         m_commentList.removeAt(position);
     }
     endRemoveRows();
     emit sigCommentListChanged();
     return true;
 }
 
 bool StoryboardCommentModel::moveRows(const QModelIndex &sourceParent, int sourceRow, int count,
                             const QModelIndex &destinationParent, int destinationChild)


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return QVariant();
    
}

bool StoryboardCommentModel::setData(const QModelIndex & index, const QVariant & value, int role)
{
    if (index.isValid() && (role == Qt::EditRole || role == Qt::DisplayRole)) {
        // POST KRITA/5.0 TODO -- we should be storing this as a map, not an array!
        // We only want 1 comment field per comment track title. A data change would
        // be appropriate here.
        QStringList nameList;
        Q_FOREACH(const StoryboardComment& comment, m_commentList) {
            nameList << comment.name;
        }


        QString desiredName = value.toString();
        int splitPoint = desiredName.length();
        while (desiredName.at(splitPoint - 1).isDigit()) {
            splitPoint--;
        }

        const QString prefix = desiredName.left(splitPoint);
        int existingNames = prefix.mid(splitPoint).toInt();

        while(nameList.contains(desiredName)) {
            existingNames++;
            desiredName = prefix + QString::number(existingNames);
        }

        m_commentList[index.row()].name = desiredName;
        emit dataChanged(index, index);
        emit sigCommentListChanged();
        return true;
    }

        emit sigCommentListChanged();
        return true;
    }
    return false;
}

Qt::ItemFlags StoryboardCommentModel::flags(const QModelIndex & index) const
{
    if (!index.isValid()) {
        return Qt::ItemIsDropEnabled;
    }
    return Qt::ItemIsDragEnabled | Qt::ItemIsSelectable |
           Qt::ItemIsEditable | Qt::ItemIsEnabled ;
}

bool StoryboardCommentModel::insertRows(int position, int rows, const QModelIndex &/*parent*/)
{
    beginInsertRows(QModelIndex(), position, position+rows-1);

    for (int row = 0; row < rows; ++row) {
        StoryboardComment newcomment;
        newcomment.name = "Comment";
        newcomment.visibility = true;

        if (position < 0 || position > m_commentList.size()) {
            return false;
        }

```


## base: 2e832ad:WGConfig.cpp

commit 2e832ad509bec4678c3ae8e03582ab995c564e6c (2020-10-08): Move some more configuration strings to WGConfig
file: plugins/dockers/widegamutcolorselector/WGConfig.cpp

### The change
```
diff --git a/plugins/dockers/widegamutcolorselector/WGConfig.cpp b/plugins/dockers/widegamutcolorselector/WGConfig.cpp
index 10362cb6c8..b5e39c6a82 100644
--- a/plugins/dockers/widegamutcolorselector/WGConfig.cpp
+++ b/plugins/dockers/widegamutcolorselector/WGConfig.cpp
@@ -23,60 +23,71 @@ WGConfig::WGConfig(bool readOnly)
     }
 }
 
 WGConfig::~WGConfig()
 {
     if (m_readOnly) return;
 
     if (qApp && qApp->thread() != QThread::currentThread()) {
         dbgKrita << "WARNING: WGConfig: requested config synchronization from nonGUI thread! Called from:" << kisBacktrace();
         return;
     }
 
     m_cfg.sync();
 }
 
 QString WGConfig::configGroupName()
 {
     return QString("WideGamutColorSelector");
 }
 
 bool WGConfig::quickSettingsEnabled() const
 {
     return m_cfg.readEntry("quickSettingsMenuEnabled", defaultQuickSettingsEnabled);
 }
 
 void WGConfig::setQuickSettingsEnabled(bool enabled)
 {
     m_cfg.writeEntry("quickSettingsMenuEnabled", enabled);
 }
 
+KisColorSelectorConfiguration WGConfig::colorSelectorConfiguration() const
+{
+    QString config = m_cfg.readEntry("colorSelectorConfiguration", QString());
+    return config.isEmpty() ? defaultColorSelectorConfiguration : KisColorSelectorConfiguration(config);
+}
+
+void WGConfig::setColorSelectorConfiguration(const KisColorSelectorConfiguration &config)
+{
+    m_cfg.writeEntry("colorSelectorConfiguration", config.toString());
+}
+
 QVector<KisColorSelectorConfiguration> WGConfig::favoriteConfigurations() const
 {
     QVector<KisColorSelectorConfiguration> favoriteConfigs;
     QString favorites = m_cfg.readEntry("favoriteSelectorConfigurations", QString());
     if (favorites.isEmpty()) {
         return defaultFavoriteConfigurations();
     }
     QStringList favoriteList(favorites.split(';'));
     for (QString &fav: favoriteList) {
         favoriteConfigs.append(KisColorSelectorConfiguration(fav));
     }
     return favoriteConfigs;
 }
 
 QVector<KisColorSelectorConfiguration> WGConfig::defaultFavoriteConfigurations()
 {
     using KCSC = KisColorSelectorConfiguration;
     QVector<KCSC> defaults;
     defaults.append(KCSC(KCSC::Triangle, KCSC::Ring, KCSC::SV, KCSC::H));
     defaults.append(KCSC(KCSC::Square, KCSC::Ring, KCSC::SV, KCSC::H));
     defaults.append(KCSC(KCSC::Wheel, KCSC::Slider, KCSC::VH, KCSC::hsvS));
     return defaults;
 }
 
 void WGConfig::setFavoriteConfigurations(const QVector<KisColorSelectorConfiguration> &favoriteConfigs)
 {
     QStringList favoriteList;
     for (const KisColorSelectorConfiguration &fav: favoriteConfigs) {
         favoriteList.append(fav.toString());
     }
@@ -140,34 +151,39 @@ void WGConfig::setShadeSelectorLines(const QVector<WGConfig::ShadeLine> &shadeLi
 bool WGConfig::shadeSelectorUpdateOnExternalChanges() const
 {
     return m_cfg.readEntry("shadeSelectorUpdateOnExternalChanges", defaultShadeSelectorUpdateOnExternalChanges);
 }
 
 void WGConfig::setShadeSelectorUpdateOnExternalChanges(bool enabled)
 {
     m_cfg.writeEntry("shadeSelectorUpdateOnExternalChanges", enabled);
 }
 
 bool WGConfig::shadeSelectorUpdateOnInteractionEnd() const
 {
     return m_cfg.readEntry("shadeSelectorUpdateOnInteractionEnd", defaultShadeSelectorUpdateOnInteractionEnd);
 }
 
 void WGConfig::setShadeSelectorUpdateOnInteractionEnd(bool enabled)
 {
     m_cfg.writeEntry("shadeSelectorUpdateOnInteractionEnd", enabled);
 }
 
 bool WGConfig::shadeSelectorUpdateOnRightClick() const
 {
     return m_cfg.readEntry("shadeSelectorUpdateOnRightClick", defaultShadeSelectorUpdateOnRightClick);
 }
 
 void WGConfig::setShadeSelectorUpdateOnRightClick(bool enabled)
 {
     m_cfg.writeEntry("shadeSelectorUpdateOnRightClick", enabled);
 }
 
+const KisColorSelectorConfiguration WGConfig::defaultColorSelectorConfiguration =
+        KisColorSelectorConfiguration(KisColorSelectorConfiguration::Triangle,
+                                      KisColorSelectorConfiguration::Ring,
+                                      KisColorSelectorConfiguration::SV,
+                                      KisColorSelectorConfiguration::H);
 const bool WGConfig::defaultQuickSettingsEnabled = true;
 const bool WGConfig::defaultShadeSelectorUpdateOnExternalChanges = true;
 const bool WGConfig::defaultShadeSelectorUpdateOnInteractionEnd = false;
 const bool WGConfig::defaultShadeSelectorUpdateOnRightClick = true;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return QString("WideGamutColorSelector");
}

bool WGConfig::quickSettingsEnabled() const
{
    return m_cfg.readEntry("quickSettingsMenuEnabled", defaultQuickSettingsEnabled);
}

void WGConfig::setQuickSettingsEnabled(bool enabled)
{
    m_cfg.writeEntry("quickSettingsMenuEnabled", enabled);
}

KisColorSelectorConfiguration WGConfig::colorSelectorConfiguration() const
{
    QString config = m_cfg.readEntry("colorSelectorConfiguration", QString());
    return config.isEmpty() ? defaultColorSelectorConfiguration : KisColorSelectorConfiguration(config);
}

void WGConfig::setColorSelectorConfiguration(const KisColorSelectorConfiguration &config)
{
    m_cfg.writeEntry("colorSelectorConfiguration", config.toString());
}

QVector<KisColorSelectorConfiguration> WGConfig::favoriteConfigurations() const
{
    QVector<KisColorSelectorConfiguration> favoriteConfigs;
    QString favorites = m_cfg.readEntry("favoriteSelectorConfigurations", QString());
    if (favorites.isEmpty()) {
        return defaultFavoriteConfigurations();
    }

        QTextStream stream(&lineString);
        for (int i = 0; i < 4; i++) {
            stream << line.gradient[i] << ';';
        }

```


## base: 61dbcae:KisApplicationArguments.cpp

commit 61dbcaec26e2f7769547de2e531976c716408fa0 (2017-08-30): Make the --workspace commandline option work
file: libs/ui/KisApplicationArguments.cpp

### The change
```
diff --git a/libs/ui/KisApplicationArguments.cpp b/libs/ui/KisApplicationArguments.cpp
index e9e66d0c1a..6648fb2a5d 100644
--- a/libs/ui/KisApplicationArguments.cpp
+++ b/libs/ui/KisApplicationArguments.cpp
@@ -20,117 +20,118 @@
 
 #include <QCommandLineParser>
 #include <QCommandLineOption>
 #include <QApplication>
 #include <QDir>
 #include <QStringList>
 #include <QString>
 #include <QDebug>
 #include <QDataStream>
 #include <QBuffer>
 
 #include <klocalizedstring.h>
 
 struct Q_DECL_HIDDEN KisApplicationArguments::Private
 {
     Private()
     {
     }
 
     QStringList filenames;
     int dpiX {72};
     int dpiY {72};
     bool doTemplate {false};
     bool print {false};
     bool exportAs {false};
     bool exportAsPdf {false};
     QString exportFileName;
     QString workspace;
     bool canvasOnly {false};
     bool noSplash {false};
-
 };
 
 
 KisApplicationArguments::KisApplicationArguments()
     : d(new Private)
 {
 }
 
 
 KisApplicationArguments::KisApplicationArguments(const QApplication &app)
     : d(new Private)
 {
     QCommandLineParser parser;
     parser.addVersionOption();
     parser.addHelpOption();
     parser.addOption(QCommandLineOption(QStringList() << QLatin1String("print"), i18n("Only print and exit")));
     parser.addOption(QCommandLineOption(QStringList() << QLatin1String("template"), i18n("Open a new document with a template")));
+    parser.addOption(QCommandLineOption(QStringList() << QLatin1String("workspace"), i18n("The name of the workspace to open Krita with"), QLatin1String("workspace")));
+    parser.addOption(QCommandLineOption(QStringList() << QLatin1String("canvasonly"), i18n("Start Krita in canvas-only mode")));
+    parser.addOption(QCommandLineOption(QStringList() << QLatin1String("nosplash"), i18n("Do not show the splash screen")));
     parser.addOption(QCommandLineOption(QStringList() << QLatin1String("dpi"), i18n("Override display DPI"), QLatin1String("dpiX,dpiY")));
     parser.addOption(QCommandLineOption(QStringList() << QLatin1String("export-pdf"), i18n("Only export to PDF and exit")));
     parser.addOption(QCommandLineOption(QStringList() << QLatin1String("export"), i18n("Export to the given filename and exit")));
     parser.addOption(QCommandLineOption(QStringList() << QLatin1String("export-filename"), i18n("Filename for export/export-pdf"), QLatin1String("filename")));
-    parser.addOption(QCommandLineOption(QStringList() << QLatin1String("workspace"), i18n("The name of the workspace to open Krita with", QLatin1String("workspace"))));
-    parser.addOption(QCommandLineOption(QStringList() << QLatin1String("canvasonly"), i18n("Start Krita in canvas-only mode")));
-    parser.addOption(QCommandLineOption(QStringList() << QLatin1String("nosplash"), i18n("Do not show the splash screen")));
     parser.addPositionalArgument(QLatin1String("[file(s)]"), i18n("File(s) or URL(s) to open"));
     parser.process(app);
 
-    const QDir currentDir = QDir::current();
-    Q_FOREACH (const QString &filename, parser.positionalArguments()) {
-        d->filenames << currentDir.absoluteFilePath(filename);
-    }
-
     QString dpiValues = parser.value("dpi");
     if (!dpiValues.isEmpty()) {
         int sep = dpiValues.indexOf(QRegExp("[x, ]"));
         bool ok = true;
         if (sep != -1) {
             d->dpiY = dpiValues.mid(sep + 1).toInt(&ok);
             dpiValues.truncate(sep);
         }
         if (ok) {
             d->dpiX = dpiValues.toInt(&ok);
             if (ok) {
                 if (!d->dpiY)
                     d->dpiY = d->dpiX;
             }
         }
     }
+
+    d->exportFileName = parser.value("export-filename");
+    d->workspace = parser.value("workspace");
+
     d->doTemplate = parser.isSet("template");
     d->print = parser.isSet("print");
     d->exportAs = parser.isSet("export");
     d->exportAsPdf = parser.isSet("export-pdf");
-    d->exportFileName = parser.value("export-filename");
-    d->workspace = parser.value("workspace");
     d->canvasOnly = parser.isSet("canvasonly");
     d->noSplash = parser.isSet("nosplash");
+
+    const QDir currentDir = QDir::current();
+    Q_FOREACH (const QString &filename, parser.positionalArguments()) {
+        d->filenames << currentDir.absoluteFilePath(filename);
+    }
 }
 
 KisApplicationArguments::KisApplicationArguments(const KisApplicationArguments &rhs)
     : d(new Private)
 {
     d->filenames = rhs.filenames();
     d->dpiX = rhs.dpiX();
     d->dpiY = rhs.dpiY();
     d->doTemplate = rhs.doTemplate();
     d->print = rhs.print();
     d->exportAs = rhs.exportAs();
     d->exportAsPdf = rhs.exportAsPdf();
     d->exportFileName = rhs.exportFileName();
     d->canvasOnly = rhs.canvasOnly();
     d->workspace = rhs.workspace();
     d->noSplash = rhs.noSplash();
 }
 
 KisApplicationArguments::~KisApplicationArguments()
 {
 }
 
 void KisApplicationArguments::operator=(const KisApplicationArguments &rhs)
 {
     d->filenames = rhs.filenames();
     d->dpiX = rhs.dpiX();
     d->dpiY = rhs.dpiY();
     d->doTemplate = rhs.doTemplate();
     d->print = rhs.print();
     d->exportAs = rhs.exportAs();


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    : d(new Private)
{
    QCommandLineParser parser;
    parser.addVersionOption();
    parser.addHelpOption();
    parser.addOption(QCommandLineOption(QStringList() << QLatin1String("print"), i18n("Only print and exit")));
    parser.addOption(QCommandLineOption(QStringList() << QLatin1String("template"), i18n("Open a new document with a template")));
    parser.addOption(QCommandLineOption(QStringList() << QLatin1String("workspace"), i18n("The name of the workspace to open Krita with"), QLatin1String("workspace")));
    parser.addOption(QCommandLineOption(QStringList() << QLatin1String("canvasonly"), i18n("Start Krita in canvas-only mode")));
    parser.addOption(QCommandLineOption(QStringList() << QLatin1String("nosplash"), i18n("Do not show the splash screen")));
    parser.addOption(QCommandLineOption(QStringList() << QLatin1String("dpi"), i18n("Override display DPI"), QLatin1String("dpiX,dpiY")));
    parser.addOption(QCommandLineOption(QStringList() << QLatin1String("export-pdf"), i18n("Only export to PDF and exit")));
    parser.addOption(QCommandLineOption(QStringList() << QLatin1String("export"), i18n("Export to the given filename and exit")));
    parser.addOption(QCommandLineOption(QStringList() << QLatin1String("export-filename"), i18n("Filename for export/export-pdf"), QLatin1String("filename")));
    parser.addPositionalArgument(QLatin1String("[file(s)]"), i18n("File(s) or URL(s) to open"));
    parser.process(app);

    QString dpiValues = parser.value("dpi");
    if (!dpiValues.isEmpty()) {
        int sep = dpiValues.indexOf(QRegExp("[x, ]"));
        bool ok = true;
        if (sep != -1) {
            d->dpiY = dpiValues.mid(sep + 1).toInt(&ok);
            dpiValues.truncate(sep);
        }
        if (ok) {
            d->dpiX = dpiValues.toInt(&ok);
            if (ok) {
                if (!d->dpiY)
                    d->dpiY = d->dpiX;
            }
        }
    }

    d->exportFileName = parser.value("export-filename");
    d->workspace = parser.value("workspace");

    d->doTemplate = parser.isSet("template");
    d->print = parser.isSet("print");
    d->exportAs = parser.isSet("export");
    d->exportAsPdf = parser.isSet("export-pdf");
    d->canvasOnly = parser.isSet("canvasonly");
    d->noSplash = parser.isSet("nosplash");

    const QDir currentDir = QDir::current();
    Q_FOREACH (const QString &filename, parser.positionalArguments()) {
        d->filenames << currentDir.absoluteFilePath(filename);
    }
}

```


## base: 864df38:LabF32ColorSpace.cpp

commit 864df3896f3869c4f7fab077d600693ecfb8787b (2021-02-05): Add unittests for XML, change LAB handling for XML, handle old palettes.
file: plugins/color/lcms2engine/colorspaces/lab_f32/LabF32ColorSpace.cpp

### The change
```
diff --git a/plugins/color/lcms2engine/colorspaces/lab_f32/LabF32ColorSpace.cpp b/plugins/color/lcms2engine/colorspaces/lab_f32/LabF32ColorSpace.cpp
index 87019f06b0..24b6c992d5 100644
--- a/plugins/color/lcms2engine/colorspaces/lab_f32/LabF32ColorSpace.cpp
+++ b/plugins/color/lcms2engine/colorspaces/lab_f32/LabF32ColorSpace.cpp
@@ -30,75 +30,77 @@ LabF32ColorSpace::LabF32ColorSpace(const QString &name, KoColorProfile *p)
 
     init();
 
     addStandardCompositeOps<KoLabF32Traits>(this);
 
     dbgPlugins << "La*b* (float) channel bounds for: " << icc_p->name();
     dbgPlugins << "L: " << uiRanges[0].minVal << uiRanges[0].maxVal;
     dbgPlugins << "a: " << uiRanges[1].minVal << uiRanges[1].maxVal;
     dbgPlugins << "b: " << uiRanges[2].minVal << uiRanges[2].maxVal;
 }
 
 bool LabF32ColorSpace::willDegrade(ColorSpaceIndependence independence) const
 {
     if (independence == TO_RGBA16) {
         return true;
     } else {
         return false;
     }
 }
 
 KoColorSpace *LabF32ColorSpace::clone() const
 {
     return new LabF32ColorSpace(name(), profile()->clone());
 }
 
 void LabF32ColorSpace::colorToXML(const quint8 *pixel, QDomDocument &doc, QDomElement &colorElt) const
 {
     const KoLabF32Traits::Pixel *p = reinterpret_cast<const KoLabF32Traits::Pixel *>(pixel);
     QDomElement labElt = doc.createElement("Lab");
 
-    // XML expects 0-1, we need 0-100, -128-+127
-    // Get the bounds from the channels and adjust the calculations
-    labElt.setAttribute("L", KisDomUtils::toString(KoColorSpaceMaths< KoLabF32Traits::channels_type, qreal>::scaleToA(1.f / this->channels()[0]->getUIUnitValue() * (p->L - this->channels()[0]->getUIMin()))));
-    labElt.setAttribute("a", KisDomUtils::toString(KoColorSpaceMaths< KoLabF32Traits::channels_type, qreal>::scaleToA(1.f / this->channels()[1]->getUIUnitValue() * (p->a - this->channels()[1]->getUIMin()))));
-    labElt.setAttribute("b", KisDomUtils::toString(KoColorSpaceMaths< KoLabF32Traits::channels_type, qreal>::scaleToA(1.f / this->channels()[2]->getUIUnitValue() * (p->b - this->channels()[2]->getUIMin()))));
+    // we need 0-100, -128-+127
+
+    labElt.setAttribute("L", KisDomUtils::toString(KoColorSpaceMaths< KoLabF32Traits::channels_type, qreal>::scaleToA(p->L)));
+
+    labElt.setAttribute("a", KisDomUtils::toString(KoColorSpaceMaths< KoLabF32Traits::channels_type, qreal>::scaleToA(p->a)));
+
+    labElt.setAttribute("b", KisDomUtils::toString(KoColorSpaceMaths< KoLabF32Traits::channels_type, qreal>::scaleToA(p->b)));
     labElt.setAttribute("space", profile()->name());
     colorElt.appendChild(labElt);
 }
 
 void LabF32ColorSpace::colorFromXML(quint8 *pixel, const QDomElement &elt) const
 {
     KoLabF32Traits::Pixel *p = reinterpret_cast<KoLabF32Traits::Pixel *>(pixel);
-    p->L = this->channels()[0]->getUIMin() + KoColorSpaceMaths< qreal, KoLabF32Traits::channels_type >::scaleToA(KisDomUtils::toDouble(elt.attribute("L"))) * this->channels()[0]->getUIUnitValue();
-    p->a = this->channels()[1]->getUIMin() + KoColorSpaceMaths< qreal, KoLabF32Traits::channels_type >::scaleToA(KisDomUtils::toDouble(elt.attribute("a"))) * this->channels()[1]->getUIUnitValue();
-    p->b = this->channels()[2]->getUIMin() + KoColorSpaceMaths< qreal, KoLabF32Traits::channels_type >::scaleToA(KisDomUtils::toDouble(elt.attribute("b"))) * this->channels()[2]->getUIUnitValue();
+    p->L = KoColorSpaceMaths< qreal, KoLabF32Traits::channels_type >::scaleToA(KisDomUtils::toDouble(elt.attribute("L")));
+    p->a = KoColorSpaceMaths< qreal, KoLabF32Traits::channels_type >::scaleToA(KisDomUtils::toDouble(elt.attribute("a")));
+    p->b = KoColorSpaceMaths< qreal, KoLabF32Traits::channels_type >::scaleToA(KisDomUtils::toDouble(elt.attribute("b")));
     p->alpha = 1.0;
 }
 
 void LabF32ColorSpace::toHSY(const QVector<double> &channelValues, qreal *hue, qreal *sat, qreal *luma) const
 {
     LabToLCH(channelValues[0],channelValues[1],channelValues[2], luma, sat, hue);
 }
 
 QVector <double> LabF32ColorSpace::fromHSY(qreal *hue, qreal *sat, qreal *luma) const
 {
     QVector <double> channelValues(4);
     LCHToLab(*luma, *sat, *hue, &channelValues[0],&channelValues[1],&channelValues[2]);
     channelValues[3]=1.0;
     return channelValues;
 }
 void LabF32ColorSpace::toYUV(const QVector<double> &channelValues, qreal *y, qreal *u, qreal *v) const
 {
     *y =channelValues[0];
     *u=channelValues[1];
     *v=channelValues[2];
 }
 
 QVector <double> LabF32ColorSpace::fromYUV(qreal *y, qreal *u, qreal *v) const
 {
     QVector <double> channelValues(4);
     channelValues[0]=*y;
     channelValues[1]=*u;
     channelValues[2]=*v;
     channelValues[3]=1.0;
     return channelValues;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    QVector<KoChannelInfo::DoubleRange> uiRanges(icc_p->getFloatUIMinMax());
    Q_ASSERT(uiRanges.size() == 3);

    addChannel(new KoChannelInfo(i18nc("Lightness value in Lab color model", "Lightness"), 0 * sizeof(float), 0, KoChannelInfo::COLOR, KoChannelInfo::FLOAT32, sizeof(float), QColor(100, 100, 100), uiRanges[0]));
    addChannel(new KoChannelInfo(i18n("a*"),        1 * sizeof(float), 1, KoChannelInfo::COLOR, KoChannelInfo::FLOAT32, sizeof(float), QColor(150, 150, 150), uiRanges[1]));
    addChannel(new KoChannelInfo(i18n("b*"),        2 * sizeof(float), 2, KoChannelInfo::COLOR, KoChannelInfo::FLOAT32, sizeof(float), QColor(200, 200, 200), uiRanges[2]));
    addChannel(new KoChannelInfo(i18n("Alpha"),     3 * sizeof(float), 3, KoChannelInfo::ALPHA, KoChannelInfo::FLOAT32, sizeof(float)));

    init();

    addStandardCompositeOps<KoLabF32Traits>(this);

    dbgPlugins << "La*b* (float) channel bounds for: " << icc_p->name();
    dbgPlugins << "L: " << uiRanges[0].minVal << uiRanges[0].maxVal;
    dbgPlugins << "a: " << uiRanges[1].minVal << uiRanges[1].maxVal;
    dbgPlugins << "b: " << uiRanges[2].minVal << uiRanges[2].maxVal;
}

bool LabF32ColorSpace::willDegrade(ColorSpaceIndependence independence) const
{
    if (independence == TO_RGBA16) {
        return true;
    } else {
        return false;
    }

```


## base: d2879da:scan.cpp

commit d2879daea6d109ead5bd319cf7ffe76590ac0645 (2001-03-11): Welcome the KOffice-Scanning Plugin
file: plugins/scan/scan.cpp

### The change
```
diff --git a/plugins/scan/scan.cpp b/plugins/scan/scan.cpp
new file mode 100644
index 0000000000..3ca0a69c4d
--- /dev/null
+++ b/plugins/scan/scan.cpp
@@ -0,0 +1,62 @@
+/* This file is part of the KDE project
+   Copyright (C) 2001 Nikolas Zimmermann <wildfox@kde.org>
+
+   This library is free software; you can redistribute it and/or
+   modify it under the terms of the GNU Library General Public
+   License as published by the Free Software Foundation; either
+   version 2 of the License, or (at your option) any later version.
+
+   This library is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
+   Library General Public License for more details.
+
+   You should have received a copy of the GNU Library General Public License
+   along with this library; see the file COPYING.LIB.  If not, write to
+   the Free Software Foundation, Inc., 59 Temple Place - Suite 330,
+   Boston, MA 02111-1307, USA.
+*/
+
+#include <klocale.h>
+#include <kiconloader.h>
+#include <kinstance.h>
+#include <kmessagebox.h>
+#include <kdebug.h>
+#include <kscan.h>
+
+#include "scan_factory.h"
+#include "scan.moc"
+
+Scan::Scan(QObject *parent, const char *name) : KParts::Plugin(parent, name)
+{
+    setInstance(ScanFactory::pluginInstance());
+    
+    (void) new KAction(i18n("&Scan Image"), BarIcon("unknown"), 0, this, SLOT(slotScan()), actionCollection(), "scan_image");
+}
+
+Scan::~Scan()
+{
+}
+
+void Scan::slotScan()
+{
+    KScanDialog *dlg = KScanDialog::getScanDialog();
+    if(!dlg)
+    {
+	KMessageBox::sorry(0L, i18n("No Scan-Service available"), i18n("Scanner Plugin"));
+	kdDebug(31000) << "*** No Scan-service available, aborting!" << endl;
+	return;
+    }
+    
+    connect(dlg, SIGNAL(finalImage(const QString &)), this, SLOT(slotShowImage(const QString &)));
+    
+    dlg->show();
+    
+    kdDebug() << "READY!" << endl;
+}
+
+void Scan::slotShowImage(const QString &file)
+{
+    // Deal with KoDoc..
+    kdDebug() << "LOAD !!!!: " << file << endl;
+}

```


## base: 5c458e1:commandmodel.h

commit 5c458e1250237ee864451ec804c155a889d712bc (2021-02-04): Add Kate's commandbar to Krita
file: libs/widgetutils/commandmodel.h

### The change
```
diff --git a/libs/widgetutils/commandmodel.h b/libs/widgetutils/commandmodel.h
new file mode 100644
index 0000000000..00b4a68f92
--- /dev/null
+++ b/libs/widgetutils/commandmodel.h
@@ -0,0 +1,62 @@
+/*
+    SPDX-FileCopyrightText: 2021 Waqar Ahmed <waqar.17a@gmail.com>
+
+    SPDX-License-Identifier: LGPL-2.0-or-later
+*/
+#ifndef COMMANDMODEL_H
+#define COMMANDMODEL_H
+
+#include <QAbstractTableModel>
+#include <QVector>
+
+class QAction;
+
+class CommandModel : public QAbstractTableModel
+{
+    struct Item {
+        QString component;
+        QAction *action;
+        int score;
+    };
+
+    Q_OBJECT
+public:
+    CommandModel(QObject *parent = nullptr);
+
+    enum Role { Score = Qt::UserRole + 1 };
+
+    void refresh(QVector<QPair<QString, QAction *>> actionList);
+
+    int rowCount(const QModelIndex &parent = QModelIndex()) const override
+    {
+        if (parent.isValid()) {
+            return 0;
+        }
+        return m_rows.size();
+    }
+
+    int columnCount(const QModelIndex &parent = QModelIndex()) const override
+    {
+        Q_UNUSED(parent);
+        return 2;
+    }
+
+    bool setData(const QModelIndex &index, const QVariant &value, int role) override
+    {
+        if (!index.isValid()) {
+            return false;
+        }
+        if (role == Role::Score) {
+            auto row = index.row();
+            m_rows[row].score = value.toInt();
+        }
+        return QAbstractTableModel::setData(index, value, role);
+    }
+
+    QVariant data(const QModelIndex &index, int role) const override;
+
+private:
+    QVector<Item> m_rows;
+};
+
+#endif // COMMANDMODEL_H


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    void refresh(QVector<QPair<QString, QAction *>> actionList);

    int rowCount(const QModelIndex &parent = QModelIndex()) const override
    {
        if (parent.isValid()) {
            return 0;
        }
        return m_rows.size();
    }

    int rowCount(const QModelIndex &parent = QModelIndex()) const override
    {
        if (parent.isValid()) {
            return 0;
        }
        return m_rows.size();
    }

    int columnCount(const QModelIndex &parent = QModelIndex()) const override
    {
        Q_UNUSED(parent);
        return 2;
    }

    bool setData(const QModelIndex &index, const QVariant &value, int role) override
    {
        if (!index.isValid()) {
            return false;
        }
        if (role == Role::Score) {
            auto row = index.row();
            m_rows[row].score = value.toInt();
        }
        return QAbstractTableModel::setData(index, value, role);
    }

    QVariant data(const QModelIndex &index, int role) const override;

private:
    QVector<Item> m_rows;
};

#endif // COMMANDMODEL_H

```


## base: 69f8975:kis_dlg_preferences.cc

commit 69f89751586ea9ab94a4f3beb04968177aeb775f (2020-10-20): Add a spinbox to select the application font size
file: libs/ui/dialogs/kis_dlg_preferences.cc

### The change
```
diff --git a/libs/ui/dialogs/kis_dlg_preferences.cc b/libs/ui/dialogs/kis_dlg_preferences.cc
index d196b5d8ec..586063f739 100644
--- a/libs/ui/dialogs/kis_dlg_preferences.cc
+++ b/libs/ui/dialogs/kis_dlg_preferences.cc
@@ -179,67 +179,73 @@ GeneralTab::GeneralTab(QWidget *_parent, const char *_name)
     m_cmbCursorShape->addItem(i18n("Triangle Lefthanded"));
     m_cmbCursorShape->addItem(i18n("Black Pixel"));
     m_cmbCursorShape->addItem(i18n("White Pixel"));
 
     m_cmbCursorShape->setCurrentIndex(cfg.newCursorStyle());
 
     m_cmbOutlineShape->addItem(i18nc("Display options label to not DISPLAY brush outline", "No Outline"));
     m_cmbOutlineShape->addItem(i18n("Circle Outline"));
     m_cmbOutlineShape->addItem(i18n("Preview Outline"));
     m_cmbOutlineShape->addItem(i18n("Tilt Outline"));
 
     m_cmbOutlineShape->setCurrentIndex(cfg.newOutlineStyle());
 
     m_showOutlinePainting->setChecked(cfg.showOutlineWhilePainting());
     m_changeBrushOutline->setChecked(!cfg.forceAlwaysFullSizedOutline());
 
     KoColor cursorColor(KoColorSpaceRegistry::instance()->rgb8());
     cursorColor.fromQColor(cfg.getCursorMainColor());
     cursorColorBtutton->setColor(cursorColor);
 
     //
     // Window Tab
     //
     chkUseCustomFont->setChecked(cfg.readEntry<bool>("use_custom_system_font", false));
     cmbCustomFont->setEnabled(cfg.readEntry<bool>("use_custom_system_font", false));
     cmbCustomFont->findChild <QComboBox*>("stylesComboBox")->setVisible(false);
 
     QString fontName = cfg.readEntry<QString>("custom_system_font", "");
     if (fontName.isEmpty()) {
         cmbCustomFont->setCurrentFont(qApp->font());
+
     }
     else {
-        // XXX: let the user select the font size, too?
         int pointSize = qApp->font().pointSize();
         cmbCustomFont->setCurrentFont(QFont(fontName, pointSize));
     }
-
+    int fontSize = cfg.readEntry<int>("custom_font_size", -1);
+    if (fontSize < 0) {
+        intFontSize->setValue(qApp->font().pointSize());
+    }
+    else {
+        intFontSize->setValue(fontSize);
+    }
 
     m_cmbMDIType->setCurrentIndex(cfg.readEntry<int>("mdi_viewmode", (int)QMdiArea::TabbedView));
 
     m_backgroundimage->setText(cfg.getMDIBackgroundImage());
     connect(m_bnFileName, SIGNAL(clicked()), SLOT(getBackgroundImage()));
     connect(clearBgImageButton, SIGNAL(clicked()), SLOT(clearBackgroundImage()));
 
     QString xml = cfg.getMDIBackgroundColor();
     KoColor mdiColor = KoColor::fromXML(xml);
     m_mdiColor->setColor(mdiColor);
 
     m_chkRubberBand->setChecked(cfg.readEntry<int>("mdi_rubberband", cfg.useOpenGL()));
 
     m_chkCanvasMessages->setChecked(cfg.showCanvasMessages());
 
     const QString configPath = QStandardPaths::writableLocation(QStandardPaths::GenericConfigLocation);
     QSettings kritarc(configPath + QStringLiteral("/kritadisplayrc"), QSettings::IniFormat);
     m_chkHiDPI->setChecked(kritarc.value("EnableHiDPI", true).toBool());
 #ifdef HAVE_HIGH_DPI_SCALE_FACTOR_ROUNDING_POLICY
     m_chkHiDPIFractionalScaling->setChecked(kritarc.value("EnableHiDPIFractionalScaling", true).toBool());
 #else
     m_chkHiDPIFractionalScaling->setVisible(false);
 #endif
     chkUsageLogging->setChecked(kritarc.value("LogUsage", true).toBool());
 
 
     //
     // Tools tab
     //
     m_radioToolOptionsInDocker->setChecked(cfg.toolOptionsInDocker());
@@ -330,60 +336,62 @@ GeneralTab::GeneralTab(QWidget *_parent, const char *_name)
     m_urlResourceFolder->setFileName(cfg.readEntry<QString>(KisResourceLocator::resourceLocationKey, QStandardPaths::writableLocation(QStandardPaths::AppDataLocation)));
 }
 
 void GeneralTab::setDefault()
 {
     KisConfig cfg(true);
 
     m_cmbCursorShape->setCurrentIndex(cfg.newCursorStyle(true));
     m_cmbOutlineShape->setCurrentIndex(cfg.newOutlineStyle(true));
     chkShowRootLayer->setChecked(cfg.showRootLayer(true));
     m_autosaveCheckBox->setChecked(cfg.autoSaveInterval(true) > 0);
     //convert to minutes
     m_autosaveSpinBox->setValue(cfg.autoSaveInterval(true) / 60);
     chkHideAutosaveFiles->setChecked(true);
 
     m_undoStackSize->setValue(cfg.undoStackLimit(true));
 
     m_backupFileCheckBox->setChecked(cfg.backupFile(true));
     cmbBackupFileLocation->setCurrentIndex(0);
     txtBackupFileSuffix->setText("~");
     intNumBackupFiles->setValue(1);
 
     m_showOutlinePainting->setChecked(cfg.showOutlineWhilePainting(true));
     m_changeBrushOutline->setChecked(!cfg.forceAlwaysFullSizedOutline(true));
 
     m_chkNativeFileDialog->setChecked(false);
     intMaxBrushSize->setValue(1000);
 
     chkUseCustomFont->setChecked(false);
     cmbCustomFont->setCurrentFont(qApp->font());
+    intFontSize->setValue(qApp->font().pointSize());
+
         
     m_cmbMDIType->setCurrentIndex((int)QMdiArea::TabbedView);
     m_chkRubberBand->setChecked(cfg.useOpenGL(true));
     m_favoritePresetsSpinBox->setValue(cfg.favoritePresets(true));
     KoColor mdiColor;
     mdiColor.fromXML(cfg.getMDIBackgroundColor(true));
     m_mdiColor->setColor(mdiColor);
     m_backgroundimage->setText(cfg.getMDIBackgroundImage(true));
     m_chkCanvasMessages->setChecked(cfg.showCanvasMessages(true));
     m_chkCompressKra->setChecked(cfg.compressKra(true));
     m_chkTrimKra->setChecked(cfg.trimKra(true));
     chkZip64->setChecked(cfg.useZip64(true));
     m_chkHiDPI->setChecked(false);
     m_chkHiDPI->setChecked(true);
 #ifdef HAVE_HIGH_DPI_SCALE_FACTOR_ROUNDING_POLICY
     m_chkHiDPIFractionalScaling->setChecked(true);
 #endif
     chkUsageLogging->setChecked(true);
     m_radioToolOptionsInDocker->setChecked(cfg.toolOptionsInDocker(true));
     cmbFlowMode->setCurrentIndex(0);
     m_groupBoxKineticScrollingSettings->setChecked(cfg.kineticScrollingEnabled(true));
     m_cmbKineticScrollingGesture->setCurrentIndex(cfg.kineticScrollingGesture(true));
     m_kineticScrollingSensitivitySlider->setValue(cfg.kineticScrollingSensitivity(true));
     m_chkKineticScrollingHideScrollbars->setChecked(cfg.kineticScrollingHiddenScrollbars(true));
     m_chkSwitchSelectionCtrlAlt->setChecked(cfg.switchSelectionCtrlAlt(true));
     chkEnableTouch->setChecked(!cfg.disableTouchOnCanvas(true));
     chkEnableTouchRotation->setChecked(!cfg.disableTouchRotation(true));
     chkEnableTranformToolAfterPaste->setChecked(cfg.activateTransformToolAfterPaste(true));
     m_chkConvertOnImport->setChecked(cfg.convertToImageColorspaceOnImport(true));
 
@@ -1704,63 +1712,65 @@ void KisDlgPreferences::slotDefault()
         m_inputConfiguration->setDefaults();
     }
 }
 
 bool KisDlgPreferences::editPreferences()
 {
     connect(this->buttonBox(), SIGNAL(clicked(QAbstractButton*)), this, SLOT(slotButtonClicked(QAbstractButton*)));
 
     int retval = exec();
     Q_UNUSED(retval);
 
     if (!m_cancelClicked) {
         // General settings
         KisConfig cfg(false);
         cfg.setNewCursorStyle(m_general->cursorStyle());
         cfg.setNewOutlineStyle(m_general->outlineStyle());
         cfg.setShowRootLayer(m_general->showRootLayer());
         cfg.setShowOutlineWhilePainting(m_general->showOutlineWhilePainting());
         cfg.setForceAlwaysFullSizedOutline(!m_general->m_changeBrushOutline->isChecked());
         cfg.setSessionOnStartup(m_general->sessionOnStartup());
         cfg.setSaveSessionOnQuit(m_general->saveSessionOnQuit());
 
         KConfigGroup group = KSharedConfig::openConfig()->group("File Dialogs");
         group.writeEntry("DontUseNativeFileDialog", !m_general->m_chkNativeFileDialog->isChecked());
 
         cfg.writeEntry<int>("maximumBrushSize", m_general->intMaxBrushSize->value());
 
         cfg.writeEntry<bool>("use_custom_system_font", m_general->chkUseCustomFont->isChecked());
         if (m_general->chkUseCustomFont->isChecked()) {
             cfg.writeEntry<QString>("custom_system_font", m_general->cmbCustomFont->currentFont().family());
+            cfg.writeEntry<int>("custom_font_size", m_general->intFontSize->value());
         }
         else {
             cfg.writeEntry<QString>("custom_system_font", "");
+            cfg.writeEntry<int>("custom_font_size", -1);
         }
 
         cfg.writeEntry<int>("mdi_viewmode", m_general->mdiMode());
         cfg.setMDIBackgroundColor(m_general->m_mdiColor->color().toXML());
         cfg.setMDIBackgroundImage(m_general->m_backgroundimage->text());
         cfg.setAutoSaveInterval(m_general->autoSaveInterval());
         cfg.writeEntry("autosavefileshidden", m_general->chkHideAutosaveFiles->isChecked());
 
         cfg.setBackupFile(m_general->m_backupFileCheckBox->isChecked());
         cfg.writeEntry("backupfilelocation", m_general->cmbBackupFileLocation->currentIndex());
         cfg.writeEntry("backupfilesuffix", m_general->txtBackupFileSuffix->text());
         cfg.writeEntry("numberofbackupfiles", m_general->intNumBackupFiles->value());
 
 
         cfg.setShowCanvasMessages(m_general->showCanvasMessages());
         cfg.setCompressKra(m_general->compressKra());
         cfg.setTrimKra(m_general->trimKra());
         cfg.setUseZip64(m_general->useZip64());
 
         const QString configPath = QStandardPaths::writableLocation(QStandardPaths::GenericConfigLocation);
         QSettings kritarc(configPath + QStringLiteral("/kritadisplayrc"), QSettings::IniFormat);
         kritarc.setValue("EnableHiDPI", m_general->m_chkHiDPI->isChecked());
 #ifdef HAVE_HIGH_DPI_SCALE_FACTOR_ROUNDING_POLICY
         kritarc.setValue("EnableHiDPIFractionalScaling", m_general->m_chkHiDPIFractionalScaling->isChecked());
 #endif
         kritarc.setValue("LogUsage", m_general->chkUsageLogging->isChecked());
 
         cfg.setToolOptionsInDocker(m_general->toolOptionsInDocker());
 
         cfg.writeEntry<bool>("useCreamyAlphaDarken", (bool)!m_general->cmbFlowMode->currentIndex());


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    KoColor cursorColor(KoColorSpaceRegistry::instance()->rgb8());
    cursorColor.fromQColor(cfg.getCursorMainColor());
    cursorColorBtutton->setColor(cursorColor);

    //
    // Window Tab
    //
    chkUseCustomFont->setChecked(cfg.readEntry<bool>("use_custom_system_font", false));
    cmbCustomFont->setEnabled(cfg.readEntry<bool>("use_custom_system_font", false));
    cmbCustomFont->findChild <QComboBox*>("stylesComboBox")->setVisible(false);

    QString fontName = cfg.readEntry<QString>("custom_system_font", "");
    if (fontName.isEmpty()) {
        cmbCustomFont->setCurrentFont(qApp->font());

    }

    KisConfig cfg(true);

    m_cmbCursorShape->setCurrentIndex(cfg.newCursorStyle(true));
    m_cmbOutlineShape->setCurrentIndex(cfg.newOutlineStyle(true));
    chkShowRootLayer->setChecked(cfg.showRootLayer(true));
    m_autosaveCheckBox->setChecked(cfg.autoSaveInterval(true) > 0);
    //convert to minutes
    m_autosaveSpinBox->setValue(cfg.autoSaveInterval(true) / 60);
    chkHideAutosaveFiles->setChecked(true);

    m_undoStackSize->setValue(cfg.undoStackLimit(true));

    m_backupFileCheckBox->setChecked(cfg.backupFile(true));
    cmbBackupFileLocation->setCurrentIndex(0);
    txtBackupFileSuffix->setText("~");
    intNumBackupFiles->setValue(1);

    m_showOutlinePainting->setChecked(cfg.showOutlineWhilePainting(true));
    m_changeBrushOutline->setChecked(!cfg.forceAlwaysFullSizedOutline(true));

    m_chkNativeFileDialog->setChecked(false);
    intMaxBrushSize->setValue(1000);

    chkUseCustomFont->setChecked(false);
    cmbCustomFont->setCurrentFont(qApp->font());
    intFontSize->setValue(qApp->font().pointSize());

        
    m_cmbMDIType->setCurrentIndex((int)QMdiArea::TabbedView);
    m_chkRubberBand->setChecked(cfg.useOpenGL(true));
    m_favoritePresetsSpinBox->setValue(cfg.favoritePresets(true));
    KoColor mdiColor;
    mdiColor.fromXML(cfg.getMDIBackgroundColor(true));
    m_mdiColor->setColor(mdiColor);
    m_backgroundimage->setText(cfg.getMDIBackgroundImage(true));
    m_chkCanvasMessages->setChecked(cfg.showCanvasMessages(true));
    m_chkCompressKra->setChecked(cfg.compressKra(true));
    m_chkTrimKra->setChecked(cfg.trimKra(true));
    chkZip64->setChecked(cfg.useZip64(true));
    m_chkHiDPI->setChecked(false);
    m_chkHiDPI->setChecked(true);
#ifdef HAVE_HIGH_DPI_SCALE_FACTOR_ROUNDING_POLICY
    m_chkHiDPIFractionalScaling->setChecked(true);
#endif
    chkUsageLogging->setChecked(true);
    m_radioToolOptionsInDocker->setChecked(cfg.toolOptionsInDocker(true));
    cmbFlowMode->setCurrentIndex(0);
    m_groupBoxKineticScrollingSettings->setChecked(cfg.kineticScrollingEnabled(true));
    m_cmbKineticScrollingGesture->setCurrentIndex(cfg.kineticScrollingGesture(true));
    m_kineticScrollingSensitivitySlider->setValue(cfg.kineticScrollingSensitivity(true));
    m_chkKineticScrollingHideScrollbars->setChecked(cfg.kineticScrollingHiddenScrollbars(true));
    m_chkSwitchSelectionCtrlAlt->setChecked(cfg.switchSelectionCtrlAlt(true));
    chkEnableTouch->setChecked(!cfg.disableTouchOnCanvas(true));
    chkEnableTouchRotation->setChecked(!cfg.disableTouchRotation(true));
    chkEnableTranformToolAfterPaste->setChecked(cfg.activateTransformToolAfterPaste(true));
    m_chkConvertOnImport->setChecked(cfg.convertToImageColorspaceOnImport(true));

    KoColor cursorColor(KoColorSpaceRegistry::instance()->rgb8());
    cursorColor.fromQColor(cfg.getCursorMainColor(true));
    cursorColorBtutton->setColor(cursorColor);

    m_chkAutoPin->setChecked(cfg.autoPinLayersToTimeline(true));

    m_urlCacheDbLocation->setFileName(cfg.readEntry<QString>(KisResourceCacheDb::dbLocationKey, QStandardPaths::writableLocation(QStandardPaths::AppDataLocation)));
    m_urlResourceFolder->setFileName(cfg.readEntry<QString>(KisResourceLocator::resourceLocationKey, QStandardPaths::writableLocation(QStandardPaths::AppDataLocation)));
}

CursorStyle GeneralTab::cursorStyle()
{
    return (CursorStyle)m_cmbCursorShape->currentIndex();
}

OutlineStyle GeneralTab::outlineStyle()
{
    return (OutlineStyle)m_cmbOutlineShape->currentIndex();
}

KisConfig::SessionOnStartup GeneralTab::sessionOnStartup() const
{
    return (KisConfig::SessionOnStartup)cmbStartupSession->currentIndex();
}

bool GeneralTab::saveSessionOnQuit() const
{
    return chkSaveSessionOnQuit->isChecked();
}

bool GeneralTab::showRootLayer()
{
    return chkShowRootLayer->isChecked();
}

int GeneralTab::autoSaveInterval()
{
    //convert to seconds
    return m_autosaveCheckBox->isChecked() ? m_autosaveSpinBox->value() * 60 : 0;
}

int GeneralTab::undoStackSize()
{
    return m_undoStackSize->value();
}

bool GeneralTab::showOutlineWhilePainting()
{
    return m_showOutlinePainting->isChecked();
}

int GeneralTab::mdiMode()
{
    return m_cmbMDIType->currentIndex();
}

int GeneralTab::favoritePresets()
{
    return m_favoritePresetsSpinBox->value();
}

bool GeneralTab::showCanvasMessages()
{
    return m_chkCanvasMessages->isChecked();
}

bool GeneralTab::compressKra()
{
    return m_chkCompressKra->isChecked();
}

bool GeneralTab::trimKra()
{
    return m_chkTrimKra->isChecked();
}

bool GeneralTab::useZip64()
{
    return chkZip64->isChecked();
}

bool GeneralTab::toolOptionsInDocker()
{
    return m_radioToolOptionsInDocker->isChecked();
}

bool GeneralTab::kineticScrollingEnabled()
{
    return m_groupBoxKineticScrollingSettings->isChecked();
}

int GeneralTab::kineticScrollingGesture()
{
    return m_cmbKineticScrollingGesture->currentIndex();
}

int GeneralTab::kineticScrollingSensitivity()
{
    return m_kineticScrollingSensitivitySlider->value();
}

bool GeneralTab::kineticScrollingHiddenScrollbars()
{
    return m_chkKineticScrollingHideScrollbars->isChecked();
}

bool GeneralTab::switchSelectionCtrlAlt()
{
    return m_chkSwitchSelectionCtrlAlt->isChecked();
}

bool GeneralTab::convertToImageColorspaceOnImport()
{
    return m_chkConvertOnImport->isChecked();
}

bool GeneralTab::autopinLayersToTimeline()
{
    return m_chkAutoPin->isChecked();
}

void GeneralTab::getBackgroundImage()
{
    KoFileDialog dialog(this, KoFileDialog::OpenFile, "BackgroundImages");
    dialog.setCaption(i18n("Select a Background Image"));
    dialog.setDefaultDir(QStandardPaths::writableLocation(QStandardPaths::PicturesLocation));
    dialog.setImageFilters();

    QString fn = dialog.filename();
    // dialog box was canceled or somehow no file was selected
    if (fn.isEmpty()) {
        return;
    }

        KisConfig cfg(false);
        cfg.setNewCursorStyle(m_general->cursorStyle());
        cfg.setNewOutlineStyle(m_general->outlineStyle());
        cfg.setShowRootLayer(m_general->showRootLayer());
        cfg.setShowOutlineWhilePainting(m_general->showOutlineWhilePainting());
        cfg.setForceAlwaysFullSizedOutline(!m_general->m_changeBrushOutline->isChecked());
        cfg.setSessionOnStartup(m_general->sessionOnStartup());
        cfg.setSaveSessionOnQuit(m_general->saveSessionOnQuit());

        KConfigGroup group = KSharedConfig::openConfig()->group("File Dialogs");
        group.writeEntry("DontUseNativeFileDialog", !m_general->m_chkNativeFileDialog->isChecked());

        cfg.writeEntry<int>("maximumBrushSize", m_general->intMaxBrushSize->value());

        cfg.writeEntry<bool>("use_custom_system_font", m_general->chkUseCustomFont->isChecked());
        if (m_general->chkUseCustomFont->isChecked()) {
            cfg.writeEntry<QString>("custom_system_font", m_general->cmbCustomFont->currentFont().family());
            cfg.writeEntry<int>("custom_font_size", m_general->intFontSize->value());
        }

```


## base: 0a52657:SvgSymbolCollectionDocker.cpp

commit 0a526577fd41c44e5d1b3d6aeb62c6fc3f863c48 (2024-04-18): Improve thumbnails of symbols in Symbol Libraries
file: plugins/dockers/svgcollectiondocker/SvgSymbolCollectionDocker.cpp

### The change
```
diff --git a/plugins/dockers/svgcollectiondocker/SvgSymbolCollectionDocker.cpp b/plugins/dockers/svgcollectiondocker/SvgSymbolCollectionDocker.cpp
index f16c3a02f4..b0dad358c1 100644
--- a/plugins/dockers/svgcollectiondocker/SvgSymbolCollectionDocker.cpp
+++ b/plugins/dockers/svgcollectiondocker/SvgSymbolCollectionDocker.cpp
@@ -24,61 +24,61 @@
 #include <KoDrag.h>
 
 #include "kis_icon_utils.h"
 #include <kconfiggroup.h>
 #include <ksharedconfig.h>
 
 #include "ui_WdgSvgCollection.h"
 
 #include <resources/KoSvgSymbolCollectionResource.h>
 
 //
 // SvgCollectionModel
 //
 SvgCollectionModel::SvgCollectionModel(QObject *parent)
     : QAbstractListModel(parent)
 {
 }
 
 QVariant SvgCollectionModel::data(const QModelIndex &index, int role) const
 {
     if (!index.isValid() || index.row() > m_symbolCollection->symbols().count()) {
         return QVariant();
     }
 
     switch (role) {
     case Qt::ToolTipRole:
         return m_symbolCollection->symbols()[index.row()]->title;
 
     case Qt::DecorationRole:
     {
-        QPixmap px = QPixmap::fromImage(m_symbolCollection->symbols()[index.row()]->icon());
+        QPixmap px = QPixmap::fromImage(m_symbolCollection->symbols()[index.row()]->icon(m_iconSize));
         QIcon icon(px);
         return icon;
     }
     case Qt::UserRole:
         return m_symbolCollection->symbols()[index.row()]->id;
 
     case Qt::DisplayRole:
         return m_symbolCollection->symbols()[index.row()]->title;
 
     default:
         return QVariant();
     }
 
     return QVariant();
 }
 
 int SvgCollectionModel::rowCount(const QModelIndex &parent) const
 {
     Q_UNUSED(parent);
     return m_symbolCollection->symbols().count();
 }
 
 QMimeData *SvgCollectionModel::mimeData(const QModelIndexList &indexes) const
 {
     if (indexes.isEmpty()) {
         return 0;
     }
 
     QModelIndex index = indexes.first();
 
@@ -90,60 +90,64 @@ QMimeData *SvgCollectionModel::mimeData(const QModelIndexList &indexes) const
         return 0;
     }
 
     QList<KoShape*> shapes;
     shapes.append(m_symbolCollection->symbols()[index.row()]->shape);
     KoDrag drag;
     drag.setSvg(shapes);
     QMimeData *mimeData = drag.mimeData();
 
     return mimeData;
 }
 
 QStringList SvgCollectionModel::mimeTypes() const
 {
     return QStringList() << SHAPETEMPLATE_MIMETYPE << "image/svg+xml";
 }
 
 Qt::ItemFlags SvgCollectionModel::flags(const QModelIndex &index) const
 {
     if (index.isValid()) {
         return QAbstractListModel::flags(index) | Qt::ItemIsDragEnabled;
     }
     return QAbstractListModel::flags(index);
 }
 
 Qt::DropActions SvgCollectionModel::supportedDragActions() const
 {
     return Qt::CopyAction;
 }
 
+void SvgCollectionModel::setIconSize(int size)
+{
+    m_iconSize = size;
+}
 void SvgCollectionModel::setSvgSymbolCollectionResource(QSharedPointer<KoSvgSymbolCollectionResource> resource)
 {
     m_symbolCollection = resource;
 }
 
 
 
 //
 // SvgSymbolCollectionDockerFactory
 //
 
 SvgSymbolCollectionDockerFactory::SvgSymbolCollectionDockerFactory()
     : KoDockFactoryBase()
 {
 }
 
 QString SvgSymbolCollectionDockerFactory::id() const
 {
     return QString("SvgSymbolCollectionDocker");
 }
 
 QDockWidget *SvgSymbolCollectionDockerFactory::createDockWidget()
 {
     SvgSymbolCollectionDocker *docker = new SvgSymbolCollectionDocker();
 
     return docker;
 }
 
 //
 // SvgSymbolCollectionDocker
@@ -156,146 +160,156 @@ SvgSymbolCollectionDocker::SvgSymbolCollectionDocker(QWidget *parent)
     setWindowTitle(i18n("Symbol Libraries"));
     QWidget* mainWidget = new QWidget(this);
     setWidget(mainWidget);
     m_wdgSvgCollection->setupUi(mainWidget);
 
     connect(m_wdgSvgCollection->cmbCollections, SIGNAL(activated(int)), SLOT(collectionActivated(int)));
 
     m_resourceModel = new KisResourceModel(ResourceType::Symbols, this);
 
     m_wdgSvgCollection->cmbCollections->setModel(m_resourceModel);
     m_wdgSvgCollection->cmbCollections->setModelColumn(KisAbstractResourceModel::Name);
 
     m_wdgSvgCollection->listCollection->setDragEnabled(true);
     m_wdgSvgCollection->listCollection->setDragDropMode(QAbstractItemView::DragOnly);
     m_wdgSvgCollection->listCollection->setSelectionMode(QListView::SingleSelection);
 
     QScroller *scroller = KisKineticScroller::createPreconfiguredScroller(m_wdgSvgCollection->listCollection);
     if (scroller) {
         connect(scroller, SIGNAL(stateChanged(QScroller::State)),
                 this, SLOT(slotScrollerStateChanged(QScroller::State)));
     }
 
     // thumbnail icon changer
     QMenu* configureMenu = new QMenu(this);
     configureMenu->setStyleSheet("margin: 6px");
     m_wdgSvgCollection->vectorPresetsConfigureButton->setIcon(KisIconUtils::loadIcon("view-choose"));
     m_wdgSvgCollection->vectorPresetsConfigureButton->setPopupMode(QToolButton::InstantPopup);
     m_wdgSvgCollection->vectorPresetsConfigureButton->setAutoRaise(true);
 
 
+    m_configGroup = KSharedConfig::openConfig()->group("SvgSymbolCollection");
 
     // add horizontal slider for changing the icon size
     m_iconSizeSlider = new QSlider(this);
     m_iconSizeSlider->setOrientation(Qt::Horizontal);
     m_iconSizeSlider->setRange(20, 80);
-    m_iconSizeSlider->setValue(20);  // defaults to small icon size
+    m_iconSizeSlider->setValue(m_configGroup.readEntry<int>("iconSize", 20));  // defaults to small icon size
     m_iconSizeSlider->setMinimumHeight(20);
     m_iconSizeSlider->setMinimumWidth(40);
     m_iconSizeSlider->setTickInterval(10);
 
 
     QWidgetAction *sliderAction= new QWidgetAction(this);
     sliderAction->setDefaultWidget(m_iconSizeSlider);
 
     configureMenu->addSection(i18n("Icon Size"));
     configureMenu->addAction(sliderAction);
 
     m_wdgSvgCollection->vectorPresetsConfigureButton->setMenu(configureMenu);
     connect(m_iconSizeSlider, SIGNAL(sliderReleased()), this, SLOT(slotSetIconSize())); // resizing while sliding is too heavy of an operation
 
-
-    KConfigGroup cfg =  KSharedConfig::openConfig()->group("SvgSymbolCollection");
-    int i = cfg.readEntry("currentCollection", 0);
+    int i = m_configGroup.readEntry("currentCollection", 0);
     if (i > m_wdgSvgCollection->cmbCollections->count()) {
         i = 0;
     }
     m_wdgSvgCollection->cmbCollections->setCurrentIndex(i);
     collectionActivated(i);
 
     connect(m_resourceModel, SIGNAL(modelAboutToBeReset()), this, SLOT(slotResourceModelAboutToBeReset()));
     connect(m_resourceModel, SIGNAL(modelReset()), this, SLOT(slotResourceModelReset()));
+
+    slotSetIconSize();
 }
 
 SvgSymbolCollectionDocker::~SvgSymbolCollectionDocker()
 {
     clearModels();
 }
 
 void SvgSymbolCollectionDocker::slotSetIconSize()
 {
-    m_wdgSvgCollection->listCollection->setIconSize(QSize(m_iconSizeSlider->value(),m_iconSizeSlider->value()));
+    int size = m_iconSizeSlider->value();
+    m_configGroup.writeEntry("iconSize", size);
+    m_wdgSvgCollection->listCollection->setIconSize(QSize(size, size));
+    QAbstractItemModel* model = m_wdgSvgCollection->listCollection->model();
+    if (model) {
+        SvgCollectionModel* svgModel = dynamic_cast<SvgCollectionModel*>(model);
+        svgModel->setIconSize(size*devicePixelRatioF());
+    }
+}
 }
 
 void SvgSymbolCollectionDocker::slotResourceModelAboutToBeReset()
 {
     int index = m_wdgSvgCollection->cmbCollections->currentIndex();
     QModelIndex idx = m_resourceModel->index(index, 0);
     int id = m_resourceModel->data(idx, Qt::UserRole + KisAbstractResourceModel::Id).toInt();
     m_rememberedSvgCollectionId = id;
 }
 
 void SvgSymbolCollectionDocker::slotResourceModelReset()
 {
      int indexToSet = 0;
     if (m_rememberedSvgCollectionId < 0) {
         indexToSet = 0;
     } else {
         for (int i = 0; i < m_resourceModel->rowCount(); i++) {
             QModelIndex idx = m_resourceModel->index(i, 0);
             int id = m_resourceModel->data(idx, Qt::UserRole + KisAbstractResourceModel::Id).toInt();
             if (id == m_rememberedSvgCollectionId) {
                 indexToSet = i;
                 break;
             }
         }
     }
     // remove the current model from the view
     m_wdgSvgCollection->listCollection->setModel(0);
     // delete all models
     clearModels();
     // setting current index will create and set the model
     m_wdgSvgCollection->cmbCollections->setCurrentIndex(indexToSet);
     collectionActivated(indexToSet);
     m_rememberedSvgCollectionId = -1;
 }
 
 void SvgSymbolCollectionDocker::setCanvas(KoCanvasBase *canvas)
 {
     setEnabled(canvas != 0);
 }
 
 void SvgSymbolCollectionDocker::unsetCanvas()
 {
     setEnabled(false);
 }
 
 void SvgSymbolCollectionDocker::collectionActivated(int index)
 {
     if (index < m_resourceModel->rowCount()) {
         SvgCollectionModel *model;
         if (m_collectionsModelsCache.contains(index)) {
             model = m_collectionsModelsCache.value(index);
         } else {
             QModelIndex idx = m_resourceModel->index(index, 0);
             QSharedPointer<KoSvgSymbolCollectionResource> r = m_resourceModel->resourceForIndex(idx).dynamicCast<KoSvgSymbolCollectionResource>();
             model = new SvgCollectionModel();
             model->setSvgSymbolCollectionResource(r);
             m_collectionsModelsCache.insert(index, model);
         }
 
-        KConfigGroup cfg =  KSharedConfig::openConfig()->group("SvgSymbolCollection");
-        cfg.writeEntry("currentCollection", index);
+
+        m_configGroup.writeEntry("currentCollection", index);
 
         m_wdgSvgCollection->listCollection->setModel(model);
 
     }
+    slotSetIconSize(); // to ensure the icon size is correct and they are not scaled up or down by the listview
 
 }
 
 void SvgSymbolCollectionDocker::clearModels()
 {
     Q_FOREACH(int key, m_collectionsModelsCache.keys()) {
         delete m_collectionsModelsCache.value(key);
     }
     m_collectionsModelsCache.clear();
 }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        return QVariant();
    }

    switch (role) {
    case Qt::ToolTipRole:
        return m_symbolCollection->symbols()[index.row()]->title;

    case Qt::DecorationRole:
    {
        QPixmap px = QPixmap::fromImage(m_symbolCollection->symbols()[index.row()]->icon(m_iconSize));
        QIcon icon(px);
        return icon;
    }

    return QStringList() << SHAPETEMPLATE_MIMETYPE << "image/svg+xml";
}

Qt::ItemFlags SvgCollectionModel::flags(const QModelIndex &index) const
{
    if (index.isValid()) {
        return QAbstractListModel::flags(index) | Qt::ItemIsDragEnabled;
    }

    : QDockWidget(parent)
    , m_wdgSvgCollection(new Ui_WdgSvgCollection())
{
    setWindowTitle(i18n("Symbol Libraries"));
    QWidget* mainWidget = new QWidget(this);
    setWidget(mainWidget);
    m_wdgSvgCollection->setupUi(mainWidget);

    connect(m_wdgSvgCollection->cmbCollections, SIGNAL(activated(int)), SLOT(collectionActivated(int)));

    m_resourceModel = new KisResourceModel(ResourceType::Symbols, this);

    m_wdgSvgCollection->cmbCollections->setModel(m_resourceModel);
    m_wdgSvgCollection->cmbCollections->setModelColumn(KisAbstractResourceModel::Name);

    m_wdgSvgCollection->listCollection->setDragEnabled(true);
    m_wdgSvgCollection->listCollection->setDragDropMode(QAbstractItemView::DragOnly);
    m_wdgSvgCollection->listCollection->setSelectionMode(QListView::SingleSelection);

    QScroller *scroller = KisKineticScroller::createPreconfiguredScroller(m_wdgSvgCollection->listCollection);
    if (scroller) {
        connect(scroller, SIGNAL(stateChanged(QScroller::State)),
                this, SLOT(slotScrollerStateChanged(QScroller::State)));
    }

    // thumbnail icon changer
    QMenu* configureMenu = new QMenu(this);
    configureMenu->setStyleSheet("margin: 6px");
    m_wdgSvgCollection->vectorPresetsConfigureButton->setIcon(KisIconUtils::loadIcon("view-choose"));
    m_wdgSvgCollection->vectorPresetsConfigureButton->setPopupMode(QToolButton::InstantPopup);
    m_wdgSvgCollection->vectorPresetsConfigureButton->setAutoRaise(true);


    m_configGroup = KSharedConfig::openConfig()->group("SvgSymbolCollection");

    // add horizontal slider for changing the icon size
    m_iconSizeSlider = new QSlider(this);
    m_iconSizeSlider->setOrientation(Qt::Horizontal);
    m_iconSizeSlider->setRange(20, 80);
    m_iconSizeSlider->setValue(m_configGroup.readEntry<int>("iconSize", 20));  // defaults to small icon size
    m_iconSizeSlider->setMinimumHeight(20);
    m_iconSizeSlider->setMinimumWidth(40);
    m_iconSizeSlider->setTickInterval(10);


    QWidgetAction *sliderAction= new QWidgetAction(this);
    sliderAction->setDefaultWidget(m_iconSizeSlider);

    configureMenu->addSection(i18n("Icon Size"));
    configureMenu->addAction(sliderAction);

    m_wdgSvgCollection->vectorPresetsConfigureButton->setMenu(configureMenu);
    connect(m_iconSizeSlider, SIGNAL(sliderReleased()), this, SLOT(slotSetIconSize())); // resizing while sliding is too heavy of an operation

    int i = m_configGroup.readEntry("currentCollection", 0);
    if (i > m_wdgSvgCollection->cmbCollections->count()) {
        i = 0;
    }
    m_wdgSvgCollection->cmbCollections->setCurrentIndex(i);
    collectionActivated(i);

    connect(m_resourceModel, SIGNAL(modelAboutToBeReset()), this, SLOT(slotResourceModelAboutToBeReset()));
    connect(m_resourceModel, SIGNAL(modelReset()), this, SLOT(slotResourceModelReset()));

    slotSetIconSize();
}

```


## base: 8e5dc92:KoSvgTextShapeMarkupConverter.h

commit 8e5dc920a35a7725106551c4b059ef4514d01831 (2023-07-16): flake: Handle new SVG wrapping modes for QTextDoc conversion
file: libs/flake/text/KoSvgTextShapeMarkupConverter.h

### The change
```
diff --git a/libs/flake/text/KoSvgTextShapeMarkupConverter.h b/libs/flake/text/KoSvgTextShapeMarkupConverter.h
index 1c0dbd2581..272a136787 100644
--- a/libs/flake/text/KoSvgTextShapeMarkupConverter.h
+++ b/libs/flake/text/KoSvgTextShapeMarkupConverter.h
@@ -1,46 +1,48 @@
 /*
  *  SPDX-FileCopyrightText: 2017 Dmitry Kazakov <dimula73@gmail.com>
  *
  *  SPDX-License-Identifier: GPL-2.0-or-later
  */
 
 #ifndef KOSVGTEXTSHAPEMARKUPCONVERTER_H
 #define KOSVGTEXTSHAPEMARKUPCONVERTER_H
 
 #include "kritaflake_export.h"
 
 #include <QScopedPointer>
 #include <QList>
 #include <QTextDocument>
 #include <QTextCharFormat>
 
+#include <optional>
+
 class QRectF;
 class KoSvgTextShape;
 
 /**
  * KoSvgTextShapeMarkupConverter is a utility class for converting a
  * KoSvgTextShape to/from user-editable markup/svg representation.
  *
  * Please note that the converted SVG is **not** the same as when saved into
  * .kra! Some attributes are dropped to make the editing is easier for the
  * user.
  */
 class KRITAFLAKE_EXPORT KoSvgTextShapeMarkupConverter
 {
 public:
     KoSvgTextShapeMarkupConverter(KoSvgTextShape *shape);
     ~KoSvgTextShapeMarkupConverter();
 
     /**
      * Convert the text shape into two strings: text and styles. Styles string
      * is non-empty only when the text has some gradient/pattern attached. It is
      * intended to be places into a separate tab in the GUI.
      *
      * @return true on success
      */
     bool convertToSvg(QString *svgText, QString *stylesText);
 
     /**
      * @brief upload the svg representation of text into the shape
      * @param svgText \<text\> part of SVG
      * @param stylesText \<defs\> part of SVG (used only for gradients and patterns)
@@ -73,60 +75,131 @@ public:
      * @param svgText the converted svg text element
      * @return @c true if the conversion was successful
      */
     bool convertDocumentToSvg(const QTextDocument *doc, QString *svgText);
 
     /**
      * @brief convertSvgToDocument
      * @param svgText the \<text\> element and it's children as a string.
      * @param doc the QTextDocument that the conversion is written to.
      * @return @c true if the conversion was successful
      */
     bool convertSvgToDocument(const QString &svgText, QTextDocument *doc);
 
 
     /**
      * A list of errors happened during loading the user's text
      */
     QStringList errors() const;
 
     /**
      * A list of warnings produced during loading the user's text
      */
     QStringList warnings() const;
 
     /**
      * @brief style
      * creates a style string based on the blockformat and the format.
      * @param format the textCharFormat of the current text.
      * @param blockFormat the block format of the current text.
      * @param mostCommon the most common format to compare the format to.
+     * @param includeLineHeight whether the style should include `line-height`.
      * @return a string that can be written into a style element.
      */
-    QString style(QTextCharFormat format, QTextBlockFormat blockFormat, QTextCharFormat mostCommon = QTextCharFormat());
+    QString style(QTextCharFormat format, QTextBlockFormat blockFormat, QTextCharFormat mostCommon = QTextCharFormat(), bool includeLineHeight = false);
+
+    struct ExtraStyles;
 
     /**
      * @brief stylesFromString
      * returns a qvector with two textformats:
      * at 0 is the QTextCharFormat
      * at 1 is the QTextBlockFormat
      * @param styles a style string split at ";"
      * @param currentCharFormat the current charformat to compare against.
      * @param currentBlockFormat the current blockformat to compare against.
+     * @param[out] extraStyles other styles.
      * @return A QVector with at 0 a QTextCharFormat and at 1 a QBlockCharFormat.
      */
-    static QVector<QTextFormat> stylesFromString(QStringList styles, QTextCharFormat currentCharFormat, QTextBlockFormat currentBlockFormat);
+    static QVector<QTextFormat> stylesFromString(QStringList styles, QTextCharFormat currentCharFormat, QTextBlockFormat currentBlockFormat, ExtraStyles &extraStyles);
     /**
      * @brief formatDifference
      * A class to get the difference between two text-char formats.
      * @param test the format to test
      * @param reference the format to test against.
      * @return the difference between the two.
      */
     QTextFormat formatDifference(QTextFormat test, QTextFormat reference);
 
 private:
     struct Private;
     const QScopedPointer<Private> d;
+
+public:
+    /*
+     * Members for dealing with special document-level properties not supported
+     * by Qt: We abuse QTextFormat a bit to store our special properties in the
+     * top-level root QTextFrame of the QTextDocument.
+     */
+
+    /**
+     * The wrapping mode for the conversion between QTextDocument and SVG.
+     */
+    enum class WrappingMode {
+        /**
+         * Use the legacy conversion with line breaks performed by setting `dy`
+         * on `<tspan>` with offsets calculated from `QTextLayout`.
+         */
+        QtLegacy = 0,
+        /**
+         * Use `white-space: pre` and output hard line-breaks in the SVG.
+         */
+        WhiteSpacePre,
+        /**
+         * Use `white-space: pre-wrap` and output hard line-breaks in the SVG.
+         * `inline-size` is also set to enable automatic wrapping.
+         */
+        WhiteSpacePreWrap,
+    };
+
+    static constexpr QTextFormat::Property WrappingModeProperty =
+        static_cast<QTextFormat::Property>(QTextFormat::UserProperty + 56784);
+    static constexpr QTextFormat::Property InlineSizeProperty =
+        static_cast<QTextFormat::Property>(WrappingModeProperty + 1);
+
+    /**
+     * @brief Get the Wrapping Mode from the frameFormat of the rootFrame of a
+     * QTextDocument
+     * 
+     * @param frameFormat
+     * @return WrappingMode if set, or the default value WrappingMode::QtLegacy
+     */
+    static WrappingMode getWrappingMode(const QTextFrameFormat &frameFormat);
+    /**
+     * @brief Set the Wrapping Mode on a frame format to be applied to the
+     * rootFrame of a QTextDocument
+     * 
+     * @param frameFormat pointer to the franeFormat to be modified
+     * @param wrappingMode
+     */
+    static void setWrappingMode(QTextFrameFormat *frameFormat, WrappingMode wrappingMode);
+
+    /**
+     * @brief Get the inline-size from the frameFormat of the rootFrame of a
+     * QTextDocument
+     * 
+     * @param frameFormat
+     * @return std::optional<double> the inline-size if set, or std::nullopt
+     */
+    static std::optional<double> getInlineSize(const QTextFrameFormat &frameFormat);
+    /**
+     * @brief Set or unset the inline-size on a frameFormat to be applied to
+     * the rootFrame of a QTextDocument
+     * 
+     * @param frameFormat pointer to the frameFormat to be modified
+     * @param inlineSize the inline-size; pass a negative value to unset the
+     * property
+     */
+    static void setInlineSize(QTextFrameFormat *frameFormat, double inlineSize);
 };
 
 #endif // KOSVGTEXTSHAPEMARKUPCONVERTER_H


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    QStringList warnings() const;

    /**
     * @brief style
     * creates a style string based on the blockformat and the format.
     * @param format the textCharFormat of the current text.
     * @param blockFormat the block format of the current text.
     * @param mostCommon the most common format to compare the format to.
     * @param includeLineHeight whether the style should include `line-height`.
     * @return a string that can be written into a style element.
     */
    QString style(QTextCharFormat format, QTextBlockFormat blockFormat, QTextCharFormat mostCommon = QTextCharFormat(), bool includeLineHeight = false);

    struct ExtraStyles;

    /**
     * @brief stylesFromString
     * returns a qvector with two textformats:
     * at 0 is the QTextCharFormat
     * at 1 is the QTextBlockFormat
     * @param styles a style string split at ";"
     * @param currentCharFormat the current charformat to compare against.
     * @param currentBlockFormat the current blockformat to compare against.
     * @param[out] extraStyles other styles.
     * @return A QVector with at 0 a QTextCharFormat and at 1 a QBlockCharFormat.
     */
    static QVector<QTextFormat> stylesFromString(QStringList styles, QTextCharFormat currentCharFormat, QTextBlockFormat currentBlockFormat, ExtraStyles &extraStyles);
    /**
     * @brief formatDifference
     * A class to get the difference between two text-char formats.
     * @param test the format to test
     * @param reference the format to test against.
     * @return the difference between the two.
     */
    QTextFormat formatDifference(QTextFormat test, QTextFormat reference);

private:
    struct Private;
    const QScopedPointer<Private> d;

public:
    /*
     * Members for dealing with special document-level properties not supported
     * by Qt: We abuse QTextFormat a bit to store our special properties in the
     * top-level root QTextFrame of the QTextDocument.
     */

    /**
     * The wrapping mode for the conversion between QTextDocument and SVG.
     */
    enum class WrappingMode {
        /**
         * Use the legacy conversion with line breaks performed by setting `dy`
         * on `<tspan>` with offsets calculated from `QTextLayout`.
         */
        QtLegacy = 0,
        /**
         * Use `white-space: pre` and output hard line-breaks in the SVG.
         */
        WhiteSpacePre,
        /**
         * Use `white-space: pre-wrap` and output hard line-breaks in the SVG.
         * `inline-size` is also set to enable automatic wrapping.
         */
        WhiteSpacePreWrap,
    };

    QString style(QTextCharFormat format, QTextBlockFormat blockFormat, QTextCharFormat mostCommon = QTextCharFormat(), bool includeLineHeight = false);

    struct ExtraStyles;

    /**
     * @brief stylesFromString
     * returns a qvector with two textformats:
     * at 0 is the QTextCharFormat
     * at 1 is the QTextBlockFormat
     * @param styles a style string split at ";"
     * @param currentCharFormat the current charformat to compare against.
     * @param currentBlockFormat the current blockformat to compare against.
     * @param[out] extraStyles other styles.
     * @return A QVector with at 0 a QTextCharFormat and at 1 a QBlockCharFormat.
     */
    static QVector<QTextFormat> stylesFromString(QStringList styles, QTextCharFormat currentCharFormat, QTextBlockFormat currentBlockFormat, ExtraStyles &extraStyles);
    /**
     * @brief formatDifference
     * A class to get the difference between two text-char formats.
     * @param test the format to test
     * @param reference the format to test against.
     * @return the difference between the two.
     */
    QTextFormat formatDifference(QTextFormat test, QTextFormat reference);

private:
    struct Private;
    const QScopedPointer<Private> d;

public:
    /*
     * Members for dealing with special document-level properties not supported
     * by Qt: We abuse QTextFormat a bit to store our special properties in the
     * top-level root QTextFrame of the QTextDocument.
     */

    /**
     * The wrapping mode for the conversion between QTextDocument and SVG.
     */
    enum class WrappingMode {
        /**
         * Use the legacy conversion with line breaks performed by setting `dy`
         * on `<tspan>` with offsets calculated from `QTextLayout`.
         */
        QtLegacy = 0,
        /**
         * Use `white-space: pre` and output hard line-breaks in the SVG.
         */
        WhiteSpacePre,
        /**
         * Use `white-space: pre-wrap` and output hard line-breaks in the SVG.
         * `inline-size` is also set to enable automatic wrapping.
         */
        WhiteSpacePreWrap,
    };

    QTextFormat formatDifference(QTextFormat test, QTextFormat reference);

private:
    struct Private;
    const QScopedPointer<Private> d;

public:
    /*
     * Members for dealing with special document-level properties not supported
     * by Qt: We abuse QTextFormat a bit to store our special properties in the
     * top-level root QTextFrame of the QTextDocument.
     */

    /**
     * The wrapping mode for the conversion between QTextDocument and SVG.
     */
    enum class WrappingMode {
        /**
         * Use the legacy conversion with line breaks performed by setting `dy`
         * on `<tspan>` with offsets calculated from `QTextLayout`.
         */
        QtLegacy = 0,
        /**
         * Use `white-space: pre` and output hard line-breaks in the SVG.
         */
        WhiteSpacePre,
        /**
         * Use `white-space: pre-wrap` and output hard line-breaks in the SVG.
         * `inline-size` is also set to enable automatic wrapping.
         */
        WhiteSpacePreWrap,
    };

```


## base: 1b3b0a2:KisResourceThumbnailCache.cpp

commit 1b3b0a279a4b360a2d310b89a0899c201014051c (2023-01-30): Resources: Add a centralized class for ThumbnailCaching
file: libs/resources/KisResourceThumbnailCache.cpp

### The change
```
diff --git a/libs/resources/KisResourceThumbnailCache.cpp b/libs/resources/KisResourceThumbnailCache.cpp
new file mode 100644
index 0000000000..50cfd10b9c
--- /dev/null
+++ b/libs/resources/KisResourceThumbnailCache.cpp
@@ -0,0 +1,199 @@
+/*
+ * SPDX-FileCopyrightText: 2023 Sharaf Zaman <shzam@sdf.org>
+ *
+ * SPDX-License-Identifier: LGPL-2.0-or-later
+ */
+
+#include "KisResourceThumbnailCache.h"
+
+#include <QMap>
+#include <QModelIndex>
+#include <QSize>
+
+#include <KisResourceLocator.h>
+#include <KisResourceModel.h>
+
+#include <kis_global.h>
+
+Q_GLOBAL_STATIC(KisResourceThumbnailCache, s_instance);
+
+struct ImageScalingParameters {
+    QSize size;
+    Qt::AspectRatioMode aspectRatioMode;
+    Qt::TransformationMode transformationMode;
+
+    bool operator<(const ImageScalingParameters &other) const
+    {
+        if (size != other.size) {
+            if (size.width() != other.size.width()) {
+                return size.width() < other.size.width();
+            } else {
+                return size.height() < other.size.height();
+            }
+        } else if (aspectRatioMode != other.aspectRatioMode) {
+            return aspectRatioMode < other.aspectRatioMode;
+        } else if (transformationMode != other.transformationMode) {
+            return transformationMode < other.transformationMode;
+        } else {
+            // they're the same
+            return false;
+        }
+    }
+};
+
+namespace
+{
+using ResourceKey = QPair<QString, QString>;
+using ThumbnailCacheT = QMap<ImageScalingParameters, QImage>;
+}
+
+struct KisResourceThumbnailCache::Private {
+    QMap<ResourceKey, ThumbnailCacheT> scaledThumbnailCache;
+    QMap<ResourceKey, QImage> originalImageCache;
+
+    QImage getExactMatch(const ResourceKey &key, ImageScalingParameters param) const;
+    QImage getOriginal(const ResourceKey &key) const;
+    void insertOriginal(const ResourceKey &key, const QImage &image);
+    bool containsOriginal(const ResourceKey &key) const;
+
+    ResourceKey
+    key(const QString &storageLocation, const QString &resourceType, const QString &filename) const;
+};
+
+QImage KisResourceThumbnailCache::Private::getExactMatch(const ResourceKey &key,
+                                                         ImageScalingParameters param) const
+{
+    if (scaledThumbnailCache.contains(key) && scaledThumbnailCache[key].contains(param)) {
+        return scaledThumbnailCache[key][param];
+    } else if (originalImageCache.contains(key) && originalImageCache[key].size() == param.size) {
+        return originalImageCache[key];
+    } else {
+        return QImage();
+    }
+}
+
+QImage KisResourceThumbnailCache::Private::getOriginal(const ResourceKey &key) const
+{
+    return originalImageCache[key];
+}
+
+void KisResourceThumbnailCache::Private::insertOriginal(const ResourceKey &key, const QImage &image)
+{
+    // Someone else has added the image to this cache, when the only path to here is from a method which
+    // checks whether this cache contains it or not.
+    KIS_ASSERT(!originalImageCache.contains(key));
+    originalImageCache.insert(key, image);
+}
+
+bool KisResourceThumbnailCache::Private::containsOriginal(const ResourceKey &key) const
+{
+    return originalImageCache.contains(key);
+}
+
+ResourceKey KisResourceThumbnailCache::Private::key(const QString &storageLocation,
+                                                    const QString &resourceType,
+                                                    const QString &filename) const
+{
+    return {storageLocation, resourceType + "/" + filename};
+}
+
+KisResourceThumbnailCache *KisResourceThumbnailCache::instance()
+{
+    return s_instance;
+}
+
+KisResourceThumbnailCache::KisResourceThumbnailCache()
+    : m_d(new Private)
+{
+}
+
+KisResourceThumbnailCache::~KisResourceThumbnailCache()
+{
+}
+
+QImage KisResourceThumbnailCache::originalImage(const QString &storageLocation,
+                                                const QString &resourceType,
+                                                const QString &filename) const
+{
+    const ResourceKey key = m_d->key(storageLocation, resourceType, filename);
+    return m_d->containsOriginal(key) ? m_d->getOriginal(key) : QImage();
+}
+
+void KisResourceThumbnailCache::insert(const QString &storageLocation,
+                                                    const QString &resourceType,
+                                                    const QString &filename,
+                                                    const QImage &image)
+{
+    insert(m_d->key(storageLocation, resourceType, filename), image);
+}
+
+void KisResourceThumbnailCache::insert(const QPair<QString, QString> &key, const QImage &image)
+{
+    m_d->insertOriginal(key, image);
+}
+
+void KisResourceThumbnailCache::remove(const QString &storageLocation,
+                                       const QString &resourceType,
+                                       const QString &filename)
+{
+    remove(m_d->key(storageLocation, resourceType, filename));
+}
+
+void KisResourceThumbnailCache::remove(const QPair<QString, QString> &key)
+{
+    if (m_d->originalImageCache.contains(key)) {
+        m_d->originalImageCache.remove(key);
+
+        if (m_d->scaledThumbnailCache.contains(key)) {
+            m_d->scaledThumbnailCache.remove(key);
+        }
+    } else {
+        // Something must have gone wrong for thumbnail to exist in scaledThumbnailCache but not be in
+        // original.
+        KIS_ASSERT(!m_d->scaledThumbnailCache.contains(key));
+    }
+}
+
+QImage KisResourceThumbnailCache::getImage(const QModelIndex &index,
+                                           const QSize size,
+                                           Qt::AspectRatioMode aspectMode,
+                                           Qt::TransformationMode transformMode)
+{
+    const QString storageLocation = KisResourceLocator::instance()->makeStorageLocationAbsolute(
+        index.data(Qt::UserRole + KisAbstractResourceModel::Location).value<QString>());
+    const QString resourceType =
+        index.data(Qt::UserRole + KisAbstractResourceModel::ResourceType).value<QString>();
+    const QString filename = index.data(Qt::UserRole + KisAbstractResourceModel::Filename).value<QString>();
+
+    const ImageScalingParameters param = {size, aspectMode, transformMode};
+
+    ResourceKey key = m_d->key(storageLocation, resourceType, filename);
+
+    QImage result = m_d->getExactMatch(key, param);
+    if (!result.isNull()) {
+        return result;
+    } else if (m_d->containsOriginal(key)) {
+        result = m_d->getOriginal(key);
+    } else {
+        result = index.data(Qt::UserRole + KisAbstractResourceModel::Thumbnail).value<QImage>();
+        // KisResourceQueryMapper should have inserted the image, so we don't have to.
+        // Why there? Because most of the API usage for Thumbnail is going to be from index.data(), so we just
+        // remove the dependency that our user has to know this class for just accessing the cached original
+        // thumbnail.
+        KIS_ASSERT(m_d->containsOriginal(key));
+    }
+    // if the size that the has been demanded, we will then cache the size and then pass it.
+    if (param.size.isValid()) {
+        const QImage scaledImage = result.scaled(param.size, param.aspectRatioMode, param.transformationMode);
+        if (m_d->scaledThumbnailCache.contains(key)) {
+            m_d->scaledThumbnailCache[key].insert(param, scaledImage);
+        } else {
+            ThumbnailCacheT scaledCacheMap;
+            scaledCacheMap.insert(param, scaledImage);
+            m_d->scaledThumbnailCache.insert(key, scaledCacheMap);
+        }
+        return scaledImage;
+    } else {
+        return result;
+    }
+}


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    QImage getExactMatch(const ResourceKey &key, ImageScalingParameters param) const;
    QImage getOriginal(const ResourceKey &key) const;
    void insertOriginal(const ResourceKey &key, const QImage &image);
    bool containsOriginal(const ResourceKey &key) const;

    ResourceKey
    key(const QString &storageLocation, const QString &resourceType, const QString &filename) const;
};

QImage KisResourceThumbnailCache::Private::getExactMatch(const ResourceKey &key,
                                                         ImageScalingParameters param) const
{
    if (scaledThumbnailCache.contains(key) && scaledThumbnailCache[key].contains(param)) {
        return scaledThumbnailCache[key][param];
    } else if (originalImageCache.contains(key) && originalImageCache[key].size() == param.size) {
        return originalImageCache[key];
    } else {
        return QImage();
    }

    QImage getOriginal(const ResourceKey &key) const;
    void insertOriginal(const ResourceKey &key, const QImage &image);
    bool containsOriginal(const ResourceKey &key) const;

    ResourceKey
    key(const QString &storageLocation, const QString &resourceType, const QString &filename) const;
};

QImage KisResourceThumbnailCache::Private::getExactMatch(const ResourceKey &key,
                                                         ImageScalingParameters param) const
{
    if (scaledThumbnailCache.contains(key) && scaledThumbnailCache[key].contains(param)) {
        return scaledThumbnailCache[key][param];
    } else if (originalImageCache.contains(key) && originalImageCache[key].size() == param.size) {
        return originalImageCache[key];
    } else {
        return QImage();
    }

    void insertOriginal(const ResourceKey &key, const QImage &image);
    bool containsOriginal(const ResourceKey &key) const;

    ResourceKey
    key(const QString &storageLocation, const QString &resourceType, const QString &filename) const;
};

QImage KisResourceThumbnailCache::Private::getExactMatch(const ResourceKey &key,
                                                         ImageScalingParameters param) const
{
    if (scaledThumbnailCache.contains(key) && scaledThumbnailCache[key].contains(param)) {
        return scaledThumbnailCache[key][param];
    } else if (originalImageCache.contains(key) && originalImageCache[key].size() == param.size) {
        return originalImageCache[key];
    } else {
        return QImage();
    }

    bool containsOriginal(const ResourceKey &key) const;

    ResourceKey
    key(const QString &storageLocation, const QString &resourceType, const QString &filename) const;
};

QImage KisResourceThumbnailCache::Private::getExactMatch(const ResourceKey &key,
                                                         ImageScalingParameters param) const
{
    if (scaledThumbnailCache.contains(key) && scaledThumbnailCache[key].contains(param)) {
        return scaledThumbnailCache[key][param];
    } else if (originalImageCache.contains(key) && originalImageCache[key].size() == param.size) {
        return originalImageCache[key];
    } else {
        return QImage();
    }

        return QImage();
    }
}

QImage KisResourceThumbnailCache::Private::getOriginal(const ResourceKey &key) const
{
    return originalImageCache[key];
}

void KisResourceThumbnailCache::Private::insertOriginal(const ResourceKey &key, const QImage &image)
{
    // Someone else has added the image to this cache, when the only path to here is from a method which
    // checks whether this cache contains it or not.
    KIS_ASSERT(!originalImageCache.contains(key));
    originalImageCache.insert(key, image);
}

bool KisResourceThumbnailCache::Private::containsOriginal(const ResourceKey &key) const
{
    return originalImageCache.contains(key);
}

ResourceKey KisResourceThumbnailCache::Private::key(const QString &storageLocation,
                                                    const QString &resourceType,
                                                    const QString &filename) const
{
    return {storageLocation, resourceType + "/" + filename};
}

KisResourceThumbnailCache *KisResourceThumbnailCache::instance()
{
    return s_instance;
}

KisResourceThumbnailCache::KisResourceThumbnailCache()
    : m_d(new Private)
{
}

KisResourceThumbnailCache::~KisResourceThumbnailCache()
{
}

QImage KisResourceThumbnailCache::originalImage(const QString &storageLocation,
                                                const QString &resourceType,
                                                const QString &filename) const
{
    const ResourceKey key = m_d->key(storageLocation, resourceType, filename);
    return m_d->containsOriginal(key) ? m_d->getOriginal(key) : QImage();
}

void KisResourceThumbnailCache::insert(const QString &storageLocation,
                                                    const QString &resourceType,
                                                    const QString &filename,
                                                    const QImage &image)
{
    insert(m_d->key(storageLocation, resourceType, filename), image);
}

void KisResourceThumbnailCache::insert(const QPair<QString, QString> &key, const QImage &image)
{
    m_d->insertOriginal(key, image);
}

void KisResourceThumbnailCache::remove(const QString &storageLocation,
                                       const QString &resourceType,
                                       const QString &filename)
{
    remove(m_d->key(storageLocation, resourceType, filename));
}

void KisResourceThumbnailCache::remove(const QPair<QString, QString> &key)
{
    if (m_d->originalImageCache.contains(key)) {
        m_d->originalImageCache.remove(key);

        if (m_d->scaledThumbnailCache.contains(key)) {
            m_d->scaledThumbnailCache.remove(key);
        }

    : m_d(new Private)
{
}

```


## base: 6091c8c:KisPart.h

commit 6091c8cd683a99142ebd2be407f002321e8908cd (2020-03-04): API Improvement for Priority Stack (Animation Cache Correction)
file: libs/ui/KisPart.h

### The change
```
diff --git a/libs/ui/KisPart.h b/libs/ui/KisPart.h
index 845df6fa8b..a6e539d132 100644
--- a/libs/ui/KisPart.h
+++ b/libs/ui/KisPart.h
@@ -125,61 +125,62 @@ public:
     const QList<QPointer<KisMainWindow> >& mainWindows() const;
 
     /**
      * @return the number of shells for the main window
      */
     int mainwindowCount() const;
 
     void addRecentURLToAllMainWindows(QUrl url, QUrl oldUrl = QUrl());
 
     /**
      * @return the currently active main window.
      */
     KisMainWindow *currentMainwindow() const;
 
     KisMainWindow *windowById(QUuid id) const;
 
     /**
      * @return the application-wide KisIdleWatcher.
      */
     KisIdleWatcher *idleWatcher() const;
 
     // ----------------- Cache Populator Management -----------------
     /**
      * @return the application-wide AnimationCachePopulator.
      */
     KisAnimationCachePopulator *cachePopulator() const;
 
     /**
      * Adds a frame time index to a priority stack, which should be
      * cached immediately and irregardless of whether it is the
-     * the currently occupied frame.
+     * the currently occupied frame. The process of regeneration is
+     * started immediately.
      */
     void prioritizeFrameForCache(KisImageSP image, int frame);
 
 public Q_SLOTS:
 
     /**
      * This slot loads an existing file.
      * @param url the file to load
      */
     void openExistingFile(const QUrl &url);
 
     /**
      * This slot loads a template and deletes the sender.
      * @param url the template to load
      */
     void openTemplate(const QUrl &url);
 
 
     /**
      * @brief startCustomDocument adds the given document to the document list and deletes the sender()
      * @param doc
      */
     void startCustomDocument(KisDocument *doc);
 
 private Q_SLOTS:
 
     void updateIdleWatcherConnections();
 
     void updateShortcuts();
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    void addRecentURLToAllMainWindows(QUrl url, QUrl oldUrl = QUrl());

    /**
     * @return the currently active main window.
     */
    KisMainWindow *currentMainwindow() const;

    KisMainWindow *windowById(QUuid id) const;

    /**
     * @return the application-wide KisIdleWatcher.
     */
    KisIdleWatcher *idleWatcher() const;

    // ----------------- Cache Populator Management -----------------
    /**
     * @return the application-wide AnimationCachePopulator.
     */
    KisAnimationCachePopulator *cachePopulator() const;

    /**
     * Adds a frame time index to a priority stack, which should be
     * cached immediately and irregardless of whether it is the
     * the currently occupied frame. The process of regeneration is
     * started immediately.
     */
    void prioritizeFrameForCache(KisImageSP image, int frame);

public Q_SLOTS:

    /**
     * This slot loads an existing file.
     * @param url the file to load
     */
    void openExistingFile(const QUrl &url);

    /**
     * This slot loads a template and deletes the sender.
     * @param url the template to load
     */
    void openTemplate(const QUrl &url);


    /**
     * @brief startCustomDocument adds the given document to the document list and deletes the sender()
     * @param doc
     */
    void startCustomDocument(KisDocument *doc);

private Q_SLOTS:

    void updateIdleWatcherConnections();

    void updateShortcuts();

Q_SIGNALS:
    /**
     * emitted when a new document is opened. (for the idle watcher)
     */
    void documentOpened(const QString &ref);

    /**
     * emitted when an old document is closed. (for the idle watcher)
     */
    void documentClosed(const QString &ref);

    // These signals are for libkis or sketch
    void sigViewAdded(KisView *view);
    void sigViewRemoved(KisView *view);
    void sigDocumentAdded(KisDocument *document);
    void sigDocumentSaved(const QString &url);
    void sigDocumentRemoved(const QString &filename);
    void sigWindowAdded(KisMainWindow *window);

public:

    KisInputManager *currentInputManager();

    //------------------ View management ------------------

    /**
     * Create a new view for the document. The view is added to the list of
     * views, and if the document wasn't known yet, it's registered as well.
     */
    KisView *createView(KisDocument *document,
                        KisViewManager *viewManager,
                        QWidget *parent);

    /**
     * Adds a view to the document. If the part doesn't know yet about
     * the document, it is registered.
     *
     * This calls KisView::updateReadWrite to tell the new view
     * whether the document is readonly or not.
     */
    void addView(KisView *view);

    /**
     * Removes a view of the document.
     */
    void removeView(KisView *view);

    /**
     * @return a list of views this document is displayed in
     */
    QList<QPointer<KisView> > views() const;

    /**
     * @return number of views this document is displayed in
     */
    int viewCount(KisDocument *doc) const;

    //------------------ Session management ------------------

    void showSessionManager();

    void startBlankSession();

    /**
     * Restores a saved session by name
     */
    bool restoreSession(const QString &sessionName);

    void setCurrentSession(KisSessionResource *session);

    /**
     * Attempts to save the session and close all windows.
     * This may involve asking the user to save open files.
     * @return false, if closing was cancelled by the user
     */
    bool closeSession(bool keepWindows = false);

    /**
     * Are we in the process of closing the application through closeSession().
     */
    bool closingSession() const;

    /**
     * This function returns true if the instance has already been initialized,
     * false otherwise. This to prevent premature initialization that causes crash
     * on android see `1fbb25506a`
     * @see QGlobalStatic::exists()
     */
    static bool exists();

private Q_SLOTS:

    void slotDocumentSaved();

private:

    Q_DISABLE_COPY(KisPart)

    class Private;
    Private *const d;

};

#endif

```


## base: 0d26c98:VectorLayer.cpp

commit 0d26c98465625c804da01f850b564bf9c06c9204 (2021-05-22): Python API: Add export and import SVG strings
file: libs/libkis/VectorLayer.cpp

### The change
```
diff --git a/libs/libkis/VectorLayer.cpp b/libs/libkis/VectorLayer.cpp
index fe33a7eb69..58cfa99f8d 100644
--- a/libs/libkis/VectorLayer.cpp
+++ b/libs/libkis/VectorLayer.cpp
@@ -1,51 +1,139 @@
 /*
  *  SPDX-FileCopyrightText: 2017 Wolthera van Hövell tot Westerflier <griffinvalley@gmail.com>
  *
  *  SPDX-License-Identifier: LGPL-2.0-or-later
  */
 #include "VectorLayer.h"
 #include <kis_shape_layer.h>
 #include <kis_image.h>
+#include <SvgWriter.h>
+#include <SvgParser.h>
+#include <QBuffer>
+#include <commands/KoShapeCreateCommand.h>
 #include <KoShapeGroup.h>
+#include <KisDocument.h>
+#include <kis_processing_applicator.h>
 
+#include "Krita.h"
 #include "GroupShape.h"
 
 VectorLayer::VectorLayer(KoShapeControllerBase* shapeController, KisImageSP image, QString name, QObject *parent) :
     Node(image, new KisShapeLayer(shapeController, image, name, OPACITY_OPAQUE_U8), parent)
 {
 
 }
 
 VectorLayer::VectorLayer(KisShapeLayerSP layer, QObject *parent):
     Node(layer->image(), layer, parent)
 {
 
 }
 
 VectorLayer::~VectorLayer()
 {
 
 }
 
 QString VectorLayer::type() const
 {
     return "vectorlayer";
 }
 
 QList<Shape *> VectorLayer::shapes() const
 {
     QList<Shape*> shapes;
     KisShapeLayerSP vector = KisShapeLayerSP(dynamic_cast<KisShapeLayer*>(this->node().data()));
     if (vector) {
         QList<KoShape*> originalShapes = vector->shapes();
         std::sort(originalShapes.begin(), originalShapes.end(), KoShape::compareShapeZIndex);
         for (int i=0; i<vector->shapeCount(); i++) {
             if (dynamic_cast<KoShapeGroup*>(originalShapes.at(i))) {
                 shapes << new GroupShape(dynamic_cast<KoShapeGroup*>(originalShapes.at(i)));
             } else {
                 shapes << new Shape(originalShapes.at(i));
             }
         }
     }
     return shapes;
 }
+
+QString VectorLayer::toSvg()
+{
+    QString svgData;
+    KisShapeLayerSP vector = KisShapeLayerSP(dynamic_cast<KisShapeLayer*>(this->node().data()));
+
+    if (vector) {
+        QBuffer buffer;
+        QList<KoShape*> originalShapes = vector->shapes();
+
+        std::sort(originalShapes.begin(), originalShapes.end(), KoShape::compareShapeZIndex);
+
+        const QSizeF sizeInPx = this->node()->image()->bounds().size();
+        const QSizeF pageSize(sizeInPx.width() / this->node()->image()->xRes(),
+                          sizeInPx.height() / this->node()->image()->yRes());
+
+        buffer.open(QIODevice::WriteOnly);
+
+        SvgWriter writer(originalShapes);
+
+        writer.save(buffer, pageSize);
+        buffer.close();
+
+        svgData = QString::fromUtf8(buffer.data());
+    }
+
+    return svgData;
+
+}
+
+QList<Shape *> VectorLayer::addShapesFromSvg(const QString &svgData)
+{
+    QList<Shape*> shapes;
+    QList<KoShape*> originalShapes;
+
+    if (svgData.isEmpty() || !svgData.contains("<svg") ) {
+        return shapes;
+    }
+
+    KoShapeContainer *container = dynamic_cast<KoShapeContainer*>(this->node().data());
+
+    if (container) {
+        QSizeF fragmentSize;
+        QString errorMsg;
+        int errorLine = 0;
+        int errorColumn = 0;
+
+        QDomDocument dom = SvgParser::createDocumentFromSvg(svgData, &errorMsg, &errorLine, &errorColumn);
+
+        if (dom.isNull()) {
+            qWarning() << "Failed to process an SVG string at"
+                       << errorLine << ":" << errorColumn << "->" << errorMsg;
+            return shapes;
+        }
+
+        Document *document = Krita::instance()->activeDocument();
+        SvgParser parser(document->document()->shapeController()->resourceManager());
+
+        parser.setResolution(this->node()->image()->bounds(), this->node()->image()->xRes() * 72.0);
+
+        originalShapes = parser.parseSvg(dom.documentElement(), &fragmentSize);
+
+        KUndo2Command *cmd = new KoShapeCreateCommand(document->document()->shapeController(), originalShapes, container);
+
+        KisProcessingApplicator::runSingleCommandStroke(this->node()->image(), cmd);
+        this->node()->image()->waitForDone();
+        delete document;
+
+        std::sort(originalShapes.begin(), originalShapes.end(), KoShape::compareShapeZIndex);
+        for (int i=0; i<originalShapes.size(); i++) {
+            if (dynamic_cast<KoShapeGroup*>(originalShapes.at(i))) {
+                shapes << new GroupShape(dynamic_cast<KoShapeGroup*>(originalShapes.at(i)));
+            } else {
+                shapes << new Shape(originalShapes.at(i));
+            }
+        }
+
+    }
+
+    return shapes;
+}


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        SvgWriter writer(originalShapes);

        writer.save(buffer, pageSize);
        buffer.close();

        svgData = QString::fromUtf8(buffer.data());
    }

    return svgData;

}

QList<Shape *> VectorLayer::addShapesFromSvg(const QString &svgData)
{
    QList<Shape*> shapes;
    QList<KoShape*> originalShapes;

    if (svgData.isEmpty() || !svgData.contains("<svg") ) {
        return shapes;
    }

    KoShapeContainer *container = dynamic_cast<KoShapeContainer*>(this->node().data());

    if (container) {
        QSizeF fragmentSize;
        QString errorMsg;
        int errorLine = 0;
        int errorColumn = 0;

        QDomDocument dom = SvgParser::createDocumentFromSvg(svgData, &errorMsg, &errorLine, &errorColumn);

        if (dom.isNull()) {
            qWarning() << "Failed to process an SVG string at"
                       << errorLine << ":" << errorColumn << "->" << errorMsg;
            return shapes;
        }

        SvgParser parser(document->document()->shapeController()->resourceManager());

        parser.setResolution(this->node()->image()->bounds(), this->node()->image()->xRes() * 72.0);

        originalShapes = parser.parseSvg(dom.documentElement(), &fragmentSize);

        KUndo2Command *cmd = new KoShapeCreateCommand(document->document()->shapeController(), originalShapes, container);

        KisProcessingApplicator::runSingleCommandStroke(this->node()->image(), cmd);
        this->node()->image()->waitForDone();
        delete document;

        std::sort(originalShapes.begin(), originalShapes.end(), KoShape::compareShapeZIndex);
        for (int i=0; i<originalShapes.size(); i++) {
            if (dynamic_cast<KoShapeGroup*>(originalShapes.at(i))) {
                shapes << new GroupShape(dynamic_cast<KoShapeGroup*>(originalShapes.at(i)));
            } else {
                shapes << new Shape(originalShapes.at(i));
            }
        }

```


## base: 2192398:kis_filter_manager.cc

commit 2192398ef7cc40ccdd9e8b3e5596fedcf624d7fb (2021-06-21): delegate deletion to "closing dialog"
file: libs/ui/kis_filter_manager.cc

### The change
```
diff --git a/libs/ui/kis_filter_manager.cc b/libs/ui/kis_filter_manager.cc
index f57dfc0354..44381f5e60 100644
--- a/libs/ui/kis_filter_manager.cc
+++ b/libs/ui/kis_filter_manager.cc
@@ -39,61 +39,65 @@
 #include "kis_canvas_resource_provider.h"
 #include "dialogs/kis_dlg_filter.h"
 #include "strokes/kis_filter_stroke_strategy.h"
 #include "krita_utils.h"
 #include "kis_icon_utils.h"
 #include "kis_layer_utils.h"
 #include <KisGlobalResourcesInterface.h>
 
 struct KisFilterManager::Private {
     KisAction* reapplyAction = nullptr;
     KisAction* reapplyActionReprompt = nullptr;
     QHash<QString, KActionMenu*> filterActionMenus;
     QHash<KisFilter*, QAction *> filters2Action;
     KActionCollection *actionCollection = nullptr;
     KisActionManager *actionManager = nullptr;
     KisViewManager *view = nullptr;
 
     KisFilterConfigurationSP lastConfiguration;
     KisFilterConfigurationSP currentlyAppliedConfiguration;
     KisStrokeId currentStrokeId;
     QSharedPointer<QAtomicInt> cancelSilentlyHandle;
     KisFilterStrokeStrategy::IdleBarrierData::IdleBarrierCookie idleBarrierCookie;
     QRect initialApplyRect;
     QRect lastProcessRect;
     QRect lastExtendedUpdateRect;
 
     bool filterAllSelectedFrames = false;
 
     KisSignalMapper actionsMapper;
 
-    QPointer<KisDlgFilter> filterDialog;
+    /*!
+     * \brief The filter dialog shown to the user
+     * \note parent QWidget is set to mainwindow, so we delegate deletion of this widget to Qt (we don't `delete` it ourselves)
+     */
+    KisDlgFilter *filterDialog = nullptr;
 };
 
 KisFilterManager::KisFilterManager(KisViewManager * view)
     : d(new Private)
 {
     d->view = view;
 }
 
 KisFilterManager::~KisFilterManager()
 {
 }
 
 void KisFilterManager::setView(QPointer<KisView>imageView)
 {
     Q_UNUSED(imageView);
 }
 
 
 void KisFilterManager::setup(KActionCollection * ac, KisActionManager *actionManager)
 {
     d->actionCollection = ac;
     d->actionManager = actionManager;
 
     // Setup reapply action
     d->reapplyAction = d->actionManager->createAction("filter_apply_again");
     d->reapplyAction->setActivationFlags(KisAction::ACTIVE_DEVICE);
     d->reapplyAction->setEnabled(false);
 
     d->reapplyActionReprompt = d->actionManager->createAction("filter_apply_reprompt");
     d->reapplyActionReprompt->setActivationFlags(KisAction::ACTIVE_DEVICE);
@@ -222,61 +226,63 @@ void KisFilterManager::showFilterDialog(const QString &filterId, KisFilterConfig
         warnKrita << "KisFilterManager::showFilterDialog(): Filtering was requested for illegal active layer!" << d->view->activeNode();
         return;
     }
 
     KisFilterSP filter = KisFilterRegistry::instance()->value(filterId);
 
     if (dev->colorSpace()->willDegrade(filter->colorSpaceIndependence())) {
         // Warning bells!
         if (filter->colorSpaceIndependence() == TO_LAB16) {
             if (QMessageBox::warning(d->view->mainWindow(),
                                      i18nc("@title:window", "Krita"),
                                      i18n("The %1 filter will convert your %2 data to 16-bit L*a*b* and vice versa. ",
                                           filter->name(),
                                           dev->colorSpace()->name()),
                                      QMessageBox::Ok | QMessageBox::Cancel, QMessageBox::Ok)
                     != QMessageBox::Ok) return;
 
         } else if (filter->colorSpaceIndependence() == TO_RGBA16) {
             if (QMessageBox::warning(d->view->mainWindow(),
                                      i18nc("@title:window", "Krita"),
                                      i18n("The %1 filter will convert your %2 data to 16-bit RGBA and vice versa. ",
                                           filter->name() , dev->colorSpace()->name()),
                                      QMessageBox::Ok | QMessageBox::Cancel, QMessageBox::Ok)
                     != QMessageBox::Ok) return;
         }
     }
 
     if (filter->showConfigurationWidget()) {
         if (!d->filterDialog) {
             d->filterDialog = new KisDlgFilter(d->view , d->view->activeNode(), this, d->view->mainWindow());
-            d->filterDialog->setAttribute(Qt::WA_DeleteOnClose);
+            d->filterDialog->setAttribute(Qt::WA_DeleteOnClose); // make sure that the dialog is deleted when calling `done()`
+            connect(d->filterDialog, SIGNAL(finished(int)),
+                    this, SLOT(filterDialogHasFinished(int)));
         }
 
         d->filterDialog->setFilter(filter, overrideDefaultConfig);
         d->filterDialog->setVisible(true);
     } else {
         KisFilterConfigurationSP defaultConfiguration =
             overrideDefaultConfig ? overrideDefaultConfig : filter->defaultConfiguration(KisGlobalResourcesInterface::instance());
         apply(defaultConfiguration);
         finish();
     }
 }
 
 void KisFilterManager::apply(KisFilterConfigurationSP _filterConfig)
 {
     KisFilterConfigurationSP filterConfig = _filterConfig->cloneWithResourcesSnapshot();
 
     KisFilterSP filter = KisFilterRegistry::instance()->value(filterConfig->name());
     KisImageWSP image = d->view->image();
 
     if (d->currentStrokeId) {
         if (isIdle()) {
             d->lastExtendedUpdateRect = d->lastProcessRect;
         }
 
         d->cancelSilentlyHandle->ref();
         image->cancelStroke(d->currentStrokeId);
 
         d->currentStrokeId.clear();
         d->cancelSilentlyHandle.clear();
         d->idleBarrierCookie.clear();
@@ -370,70 +376,71 @@ void KisFilterManager::finish()
     d->lastConfiguration = d->currentlyAppliedConfiguration;
     d->reapplyAction->setEnabled(true);
     d->reapplyAction->setText(i18n("Apply Filter Again: %1", filter->name()));
 
     d->cancelSilentlyHandle.clear();
     d->idleBarrierCookie.clear();
     d->currentlyAppliedConfiguration.clear();
     d->lastProcessRect = QRect();
     d->lastExtendedUpdateRect = QRect();
 }
 
 void KisFilterManager::cancelRunningStroke()
 {
     Q_ASSERT(d->currentStrokeId);
 
     d->view->image()->cancelStroke(d->currentStrokeId);
 
     d->currentStrokeId.clear();
     d->cancelSilentlyHandle.clear();
     d->idleBarrierCookie.clear();
     d->currentlyAppliedConfiguration.clear();
     d->lastProcessRect = QRect();
     d->lastExtendedUpdateRect = QRect();
 
 }
 
 void KisFilterManager::cancelDialog()
 {
     cancelRunningStroke();
 
-    // d->filterDialog.deleteLater();
-    QTimer::singleShot(0, [filterDialog = std::move(d->filterDialog)]()
-            {
-            delete filterDialog;
-            });
+    d->filterDialog->reject();
 }
 
 bool KisFilterManager::isStrokeRunning() const
 {
     return d->currentStrokeId;
 }
 
 bool KisFilterManager::isIdle() const
 {
     return !d->idleBarrierCookie;
 }
 
 void KisFilterManager::setFilterAllSelectedFrames(bool filterAllSelectedFrames)
 {
     d->filterAllSelectedFrames = filterAllSelectedFrames;
 }
 
 bool KisFilterManager::filterAllSelectedFrames()
 {
     return d->filterAllSelectedFrames;
 }
 
 void KisFilterManager::slotStrokeEndRequested()
 {
     if (d->currentStrokeId && d->filterDialog) {
         d->filterDialog->accept();
     }
 }
 
 void KisFilterManager::slotStrokeCancelRequested()
 {
     if (d->currentStrokeId && d->filterDialog) {
         d->filterDialog->reject();
     }
 }
+void KisFilterManager::filterDialogHasFinished(int)
+{
+    // as far as we are concerned, filterDialog has been deleted
+    d->filterDialog = nullptr;
+}


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    QRegion extraUpdateRegion(d->lastExtendedUpdateRect);

    if (!extraUpdateRegion.isEmpty()) {
        QVector<QRect> rects;
        std::copy(extraUpdateRegion.begin(), extraUpdateRegion.end(), std::back_inserter(rects));

        image->addJob(d->currentStrokeId,
                      new KisFilterStrokeStrategy::ExtraCleanUpUpdates(rects));
    }

```


## base: e22c62f:SvgUtil.cpp

commit e22c62f2385964a99ae77c8280bca62922070480 (2023-07-25): flake/svg: Avoid slight viewBox scaling caused by precision loss
file: libs/flake/svg/SvgUtil.cpp

### The change
```
diff --git a/libs/flake/svg/SvgUtil.cpp b/libs/flake/svg/SvgUtil.cpp
index c8d34a92f7..cdc11e1f97 100644
--- a/libs/flake/svg/SvgUtil.cpp
+++ b/libs/flake/svg/SvgUtil.cpp
@@ -123,77 +123,85 @@ QString SvgUtil::transformToString(const QTransform &transform)
 
 void SvgUtil::writeTransformAttributeLazy(const QString &name, const QTransform &transform, KoXmlWriter &shapeWriter)
 {
     const QString value = transformToString(transform);
 
     if (!value.isEmpty()) {
         shapeWriter.addAttribute(name.toLatin1().data(), value);
     }
 }
 
 bool SvgUtil::parseViewBox(const QDomElement &e,
                            const QRectF &elementBounds,
                            QRectF *_viewRect, QTransform *_viewTransform)
 {
     KIS_ASSERT(_viewRect);
     KIS_ASSERT(_viewTransform);
 
     QString viewBoxStr = e.attribute("viewBox");
     if (viewBoxStr.isEmpty()) return false;
 
     bool result = false;
 
     QRectF viewBoxRect;
     // this is a workaround for bug 260429 for a file generated by blender
     // who has px in the viewbox which is wrong.
     // reported as bug https://developer.blender.org/T30971
     viewBoxStr.remove("px");
 
     QStringList points = viewBoxStr.replace(',', ' ').simplified().split(' ');
     if (points.count() == 4) {
-        viewBoxRect.setX(SvgUtil::fromUserSpace(points[0].toFloat()));
-        viewBoxRect.setY(SvgUtil::fromUserSpace(points[1].toFloat()));
-        viewBoxRect.setWidth(SvgUtil::fromUserSpace(points[2].toFloat()));
-        viewBoxRect.setHeight(SvgUtil::fromUserSpace(points[3].toFloat()));
+        viewBoxRect.setX(SvgUtil::fromUserSpace(points[0].toDouble()));
+        viewBoxRect.setY(SvgUtil::fromUserSpace(points[1].toDouble()));
+        viewBoxRect.setWidth(SvgUtil::fromUserSpace(points[2].toDouble()));
+        viewBoxRect.setHeight(SvgUtil::fromUserSpace(points[3].toDouble()));
 
         result = true;
     } else {
         // TODO: WARNING!
     }
 
     if (!result) return false;
 
+    qreal scaleX = 1;
+    if (!qFuzzyCompare(elementBounds.width(), viewBoxRect.width())) {
+        scaleX = elementBounds.width() / viewBoxRect.width();
+    }
+    qreal scaleY = 1;
+    if (!qFuzzyCompare(elementBounds.height(), viewBoxRect.height())) {
+        scaleY = elementBounds.height() / viewBoxRect.height();
+    }
+
     QTransform viewBoxTransform =
         QTransform::fromTranslate(-viewBoxRect.x(), -viewBoxRect.y()) *
-        QTransform::fromScale(elementBounds.width() / viewBoxRect.width(),
-                                  elementBounds.height() / viewBoxRect.height()) *
-            QTransform::fromTranslate(elementBounds.x(), elementBounds.y());
+        QTransform::fromScale(scaleX, scaleY) *
+        QTransform::fromTranslate(elementBounds.x(), elementBounds.y());
 
     const QString aspectString = e.attribute("preserveAspectRatio");
     // give initial value if value not defined
     PreserveAspectRatioParser p( (!aspectString.isEmpty())? aspectString : QString("xMidYMid meet"));
     parseAspectRatio(p, elementBounds, viewBoxRect, &viewBoxTransform);
 
     *_viewRect = viewBoxRect;
     *_viewTransform = viewBoxTransform;
 
     return result;
 }
 
 void SvgUtil::parseAspectRatio(const PreserveAspectRatioParser &p, const QRectF &elementBounds, const QRectF &viewBoxRect, QTransform *_viewTransform)
 {
     if (p.mode != Qt::IgnoreAspectRatio) {
         QTransform viewBoxTransform = *_viewTransform;
 
         const qreal tan1 = viewBoxRect.height() / viewBoxRect.width();
         const qreal tan2 = elementBounds.height() / elementBounds.width();
 
         const qreal uniformScale =
             (p.mode == Qt::KeepAspectRatioByExpanding) ^ (tan1 > tan2) ?
                 elementBounds.height() / viewBoxRect.height() :
                 elementBounds.width() / viewBoxRect.width();
 
         viewBoxTransform =
             QTransform::fromTranslate(-viewBoxRect.x(), -viewBoxRect.y()) *
             QTransform::fromScale(uniformScale, uniformScale) *
             QTransform::fromTranslate(elementBounds.x(), elementBounds.y());
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

        return QString("matrix(%1 %2 %3 %4 %5 %6)")
                     .arg(KisDomUtils::toString(transform.m11()))
                     .arg(KisDomUtils::toString(transform.m12()))
                     .arg(KisDomUtils::toString(transform.m21()))
                     .arg(KisDomUtils::toString(transform.m22()))
                     .arg(KisDomUtils::toString(toUserSpace(transform.dx())))
                     .arg(KisDomUtils::toString(toUserSpace(transform.dy())));
    }
}

void SvgUtil::writeTransformAttributeLazy(const QString &name, const QTransform &transform, KoXmlWriter &shapeWriter)
{
    const QString value = transformToString(transform);

    if (!value.isEmpty()) {
        shapeWriter.addAttribute(name.toLatin1().data(), value);
    }
}

bool SvgUtil::parseViewBox(const QDomElement &e,
                           const QRectF &elementBounds,
                           QRectF *_viewRect, QTransform *_viewTransform)
{
    KIS_ASSERT(_viewRect);
    KIS_ASSERT(_viewTransform);

    QString viewBoxStr = e.attribute("viewBox");
    if (viewBoxStr.isEmpty()) return false;

    bool result = false;

    QRectF viewBoxRect;
    // this is a workaround for bug 260429 for a file generated by blender
    // who has px in the viewbox which is wrong.
    // reported as bug https://developer.blender.org/T30971
    viewBoxStr.remove("px");

    QStringList points = viewBoxStr.replace(',', ' ').simplified().split(' ');
    if (points.count() == 4) {
        viewBoxRect.setX(SvgUtil::fromUserSpace(points[0].toDouble()));
        viewBoxRect.setY(SvgUtil::fromUserSpace(points[1].toDouble()));
        viewBoxRect.setWidth(SvgUtil::fromUserSpace(points[2].toDouble()));
        viewBoxRect.setHeight(SvgUtil::fromUserSpace(points[3].toDouble()));

        result = true;
    } else {
        // TODO: WARNING!
    }

    if (!result) return false;

    qreal scaleX = 1;
    if (!qFuzzyCompare(elementBounds.width(), viewBoxRect.width())) {
        scaleX = elementBounds.width() / viewBoxRect.width();
    }
    qreal scaleY = 1;
    if (!qFuzzyCompare(elementBounds.height(), viewBoxRect.height())) {
        scaleY = elementBounds.height() / viewBoxRect.height();
    }

    QTransform viewBoxTransform =
        QTransform::fromTranslate(-viewBoxRect.x(), -viewBoxRect.y()) *
        QTransform::fromScale(scaleX, scaleY) *
        QTransform::fromTranslate(elementBounds.x(), elementBounds.y());

    const QString aspectString = e.attribute("preserveAspectRatio");
    // give initial value if value not defined
    PreserveAspectRatioParser p( (!aspectString.isEmpty())? aspectString : QString("xMidYMid meet"));
    parseAspectRatio(p, elementBounds, viewBoxRect, &viewBoxTransform);

    *_viewRect = viewBoxRect;
    *_viewTransform = viewBoxTransform;

    return result;
}

void SvgUtil::parseAspectRatio(const PreserveAspectRatioParser &p, const QRectF &elementBounds, const QRectF &viewBoxRect, QTransform *_viewTransform)
{
    if (p.mode != Qt::IgnoreAspectRatio) {
        QTransform viewBoxTransform = *_viewTransform;

        const qreal tan1 = viewBoxRect.height() / viewBoxRect.width();
        const qreal tan2 = elementBounds.height() / elementBounds.width();

        const qreal uniformScale =
            (p.mode == Qt::KeepAspectRatioByExpanding) ^ (tan1 > tan2) ?
                elementBounds.height() / viewBoxRect.height() :
                elementBounds.width() / viewBoxRect.width();

        viewBoxTransform =
            QTransform::fromTranslate(-viewBoxRect.x(), -viewBoxRect.y()) *
            QTransform::fromScale(uniformScale, uniformScale) *
            QTransform::fromTranslate(elementBounds.x(), elementBounds.y());

        const QPointF viewBoxAnchor = viewBoxTransform.map(p.rectAnchorPoint(viewBoxRect));
        const QPointF elementAnchor = p.rectAnchorPoint(elementBounds);
        const QPointF offset = elementAnchor - viewBoxAnchor;

        viewBoxTransform = viewBoxTransform * QTransform::fromTranslate(offset.x(), offset.y());

        *_viewTransform = viewBoxTransform;
    }
}

qreal SvgUtil::parseUnit(SvgGraphicsContext *gc, const QString &unit, bool horiz, bool vert, const QRectF &bbox)
{
    if (unit.isEmpty())
        return 0.0;
    QByteArray unitLatin1 = unit.toLatin1();
    // TODO : percentage?
    const char *start = unitLatin1.data();
    if (!start) {
        return 0.0;
    }
    qreal value = 0.0;
    const char *end = parseNumber(start, value);

    if (int(end - start) < unit.length()) {
        if (unit.right(2) == "px")
            value = SvgUtil::fromUserSpace(value);
        else if (unit.right(2) == "pt")
            value = ptToPx(gc, value);
        else if (unit.right(2) == "cm")
            value = ptToPx(gc, CM_TO_POINT(value));
        else if (unit.right(2) == "pc")
            value = ptToPx(gc, PI_TO_POINT(value));
        else if (unit.right(2) == "mm")
            value = ptToPx(gc, MM_TO_POINT(value));
        else if (unit.right(2) == "in")
            value = ptToPx(gc, INCH_TO_POINT(value));
        else if (unit.right(2) == "em") {
            value = value * gc->textProperties.propertyOrDefault(KoSvgTextProperties::FontSizeId).toReal();
        }

```


## base: 60aaefc:kis_image_config.cpp

commit 60aaefc9bc628525cdefffaafde1373efac0c5da (2016-09-16): Implement instant preview for Colorize Mask
file: libs/image/kis_image_config.cpp

### The change
```
diff --git a/libs/image/kis_image_config.cpp b/libs/image/kis_image_config.cpp
index 3942856498..2ddf034055 100644
--- a/libs/image/kis_image_config.cpp
+++ b/libs/image/kis_image_config.cpp
@@ -405,30 +405,41 @@ KisProofingConfigurationSP KisImageConfig::defaultProofingconfiguration()
     proofingConfig->proofingModel = m_config.readEntry("defaultProofingProfileModel", "CMYKA");
     proofingConfig->proofingDepth = m_config.readEntry("defaultProofingProfileDepth", "U8");
     proofingConfig->intent = (KoColorConversionTransformation::Intent)m_config.readEntry("defaultProofingProfileIntent", 3);
     if (m_config.readEntry("defaultProofingBlackpointCompensation", true)) {
         proofingConfig->conversionFlags  |= KoColorConversionTransformation::ConversionFlag::BlackpointCompensation;
     } else {
                 proofingConfig->conversionFlags  = proofingConfig->conversionFlags & ~KoColorConversionTransformation::ConversionFlag::BlackpointCompensation;
     }
     QColor def;
     def =  m_config.readEntry("defaultProofingGamutwarning", QColor(Qt::gray));
     KoColor col(KoColorSpaceRegistry::instance()->rgb8());
     col.fromQColor(def);
     col.setOpacity(1.0);
     proofingConfig->warningColor = col;
     proofingConfig->adaptationState = (double)m_config.readEntry("defaultProofingAdaptationState", 1.0);
     return toQShared(proofingConfig);
 }
 
 void KisImageConfig::setDefaultProofingConfig(const KoColorSpace *proofingSpace, int proofingIntent, bool blackPointCompensation, KoColor warningColor, double adaptationState)
 {
     m_config.writeEntry("defaultProofingProfileName", proofingSpace->profile()->name());
     m_config.writeEntry("defaultProofingProfileModel", proofingSpace->colorModelId().id());
     m_config.writeEntry("defaultProofingProfileDepth", proofingSpace->colorDepthId().id());
     m_config.writeEntry("defaultProofingProfileIntent", proofingIntent);
     m_config.writeEntry("defaultProofingBlackpointCompensation", blackPointCompensation);
     QColor c;
     warningColor.toQColor(&c);
     m_config.writeEntry("defaultProofingGamutwarning", c);
     m_config.writeEntry("defaultProofingAdaptationState",adaptationState);
 }
+
+bool KisImageConfig::useLodForColorizeMask(bool requestDefault) const
+{
+    return !requestDefault ?
+        m_config.readEntry("useLodForColorizeMask", false) : false;
+}
+
+void KisImageConfig::setUseLodForColorizeMask(bool value)
+{
+    m_config.writeEntry("useLodForColorizeMask", value);
+}


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    return toQShared(proofingConfig);
}

void KisImageConfig::setDefaultProofingConfig(const KoColorSpace *proofingSpace, int proofingIntent, bool blackPointCompensation, KoColor warningColor, double adaptationState)
{
    m_config.writeEntry("defaultProofingProfileName", proofingSpace->profile()->name());
    m_config.writeEntry("defaultProofingProfileModel", proofingSpace->colorModelId().id());
    m_config.writeEntry("defaultProofingProfileDepth", proofingSpace->colorDepthId().id());
    m_config.writeEntry("defaultProofingProfileIntent", proofingIntent);
    m_config.writeEntry("defaultProofingBlackpointCompensation", blackPointCompensation);
    QColor c;
    warningColor.toQColor(&c);
    m_config.writeEntry("defaultProofingGamutwarning", c);
    m_config.writeEntry("defaultProofingAdaptationState",adaptationState);
}

bool KisImageConfig::useLodForColorizeMask(bool requestDefault) const
{
    return !requestDefault ?
        m_config.readEntry("useLodForColorizeMask", false) : false;
}

void KisImageConfig::setUseLodForColorizeMask(bool value)
{
    m_config.writeEntry("useLodForColorizeMask", value);
}

```


## base: 3b68ebd:KisWdgFilterFastColorOverlay.cpp

commit 3b68ebdaa598f9ee0b8a18d0debe3d3d4e09573a (2025-02-04): Add Normal and Tint as the suggested blend modes for Fast Color Overlay Filter
file: plugins/filters/colors/KisWdgFilterFastColorOverlay.cpp

### The change
```
diff --git a/plugins/filters/colors/KisWdgFilterFastColorOverlay.cpp b/plugins/filters/colors/KisWdgFilterFastColorOverlay.cpp
index 7207725678..42a1c11001 100644
--- a/plugins/filters/colors/KisWdgFilterFastColorOverlay.cpp
+++ b/plugins/filters/colors/KisWdgFilterFastColorOverlay.cpp
@@ -1,60 +1,112 @@
 /*
  *  SPDX-FileCopyrightText: 2020 Dmitry Kazakov <dimula73@gmail.com>
  *
  *  SPDX-License-Identifier: GPL-2.0-or-later
  */
 
 #include "KisWdgFilterFastColorOverlay.h"
 
 #include <KisViewManager.h>
 #include <kis_canvas2.h>
 #include <kis_canvas_resource_provider.h>
 #include "kis_filter_configuration.h"
 #include <ui_wdgfilterfastcoloroverlay.h>
 #include <KoCompositeOpRegistry.h>
 #include "KisFilterFastColorOverlay.h"
 #include <KisGlobalResourcesInterface.h>
 
 KisWdgFilterFastColorOverlay::KisWdgFilterFastColorOverlay(QWidget *parent)
     : KisConfigWidget(parent)
     , m_view(nullptr)
+    , m_compositeOp(KisFilterFastColorOverlay::defaultCompositeOp())
 {
     m_widget.reset(new Ui_WdgFilterFastColorOverlay());
     m_widget->setupUi(this);
 
     m_widget->intOpacity->setRange(0, 100);
     m_widget->intOpacity->setSingleStep(1);
     m_widget->intOpacity->setPageStep(10);
 
     connect(m_widget->intOpacity, SIGNAL(valueChanged(int)), SIGNAL(sigConfigurationItemChanged()));
-    connect(m_widget->cmbCompositeOp, SIGNAL(currentIndexChanged(int)), SIGNAL(sigConfigurationItemChanged()));
+    connect(m_widget->cmbCompositeOp, SIGNAL(currentIndexChanged(int)), this, SLOT(slotCompositeOpComboIndexChanged(int)));
     connect(m_widget->bnColor, SIGNAL(changed(const KoColor&)), SIGNAL(sigConfigurationItemChanged()));
+
+    connect(m_widget->radioCompositeOpNormal, SIGNAL(toggled(bool)), this, SLOT(slotCompositeOpNormalToggled(bool)));
+    connect(m_widget->radioCompositeOpTint, SIGNAL(toggled(bool)), this, SLOT(slotCompositeOpTintToggled(bool)));
+    connect(m_widget->radioCompositeOpCustom, SIGNAL(toggled(bool)), this, SLOT(slotCompositeOpCustomToggled(bool)));
 }
 
 KisWdgFilterFastColorOverlay::~KisWdgFilterFastColorOverlay() = default;
 
 void KisWdgFilterFastColorOverlay::setView(KisViewManager *view)
 {
     m_view = view;
 
     KoCanvasResourcesInterfaceSP canvasResources = view ? view->canvasBase()->resourceManager()->canvasResourcesInterface() : nullptr;
     setCanvasResourcesInterface(canvasResources);
 }
 
 void KisWdgFilterFastColorOverlay::setConfiguration(const KisPropertiesConfigurationSP config)
 {
     m_widget->intOpacity->setValue(config->getPropertyLazy("opacity", KisFilterFastColorOverlay::defaultOpacity()));
-    m_widget->cmbCompositeOp->selectCompositeOp(KoID(config->getPropertyLazy("compositeop", KisFilterFastColorOverlay::defaultCompositeOp())));
+    m_widget->cmbCompositeOp->selectCompositeOp(KoID(config->getPropertyLazy("compositeopCustom", KisFilterFastColorOverlay::defaultCompositeOp())));
     m_widget->bnColor->setColor(config->getColor("color", KoColor(KisFilterFastColorOverlay::defaultColor(), KoColorSpaceRegistry::instance()->rgb8())));
+
+    m_compositeOp = KoID(config->getPropertyLazy("compositeop", KisFilterFastColorOverlay::defaultCompositeOp()));
+
+    if (m_compositeOp.id() == COMPOSITE_OVER) {
+        m_widget->radioCompositeOpNormal->setChecked(true);
+    } else if (m_compositeOp.id() == COMPOSITE_TINT) {
+        m_widget->radioCompositeOpTint->setChecked(true);
+    } else {
+        m_widget->radioCompositeOpCustom->setChecked(true);
+    }
 }
 
 KisPropertiesConfigurationSP KisWdgFilterFastColorOverlay::configuration() const
 {
     KisFilterConfigurationSP config = new KisFilterConfiguration(KisFilterFastColorOverlay::id().id(), 1, KisGlobalResourcesInterface::instance());
 
     config->setProperty("opacity", m_widget->intOpacity->value());
-    config->setProperty("compositeop", m_widget->cmbCompositeOp->selectedCompositeOp().id());
+    config->setProperty("compositeop", m_compositeOp.id());
+    config->setProperty("compositeopCustom", m_widget->cmbCompositeOp->selectedCompositeOp().id());
     config->setProperty("color", m_widget->bnColor->color().toQColor());
 
     return config;
 }
+
+void KisWdgFilterFastColorOverlay::slotCompositeOpNormalToggled(bool checked)
+{
+    if (checked) {
+        m_compositeOp = KoID(COMPOSITE_OVER);
+
+        emit sigConfigurationItemChanged();
+    }
+}
+
+void KisWdgFilterFastColorOverlay::slotCompositeOpTintToggled(bool checked)
+{
+    if (checked) {
+        m_compositeOp = KoID(COMPOSITE_TINT);
+
+        emit sigConfigurationItemChanged();
+    }
+}
+
+void KisWdgFilterFastColorOverlay::slotCompositeOpCustomToggled(bool checked)
+{
+    m_widget->cmbCompositeOp->setEnabled(checked);
+
+    if (checked) {
+        slotCompositeOpComboIndexChanged(m_widget->cmbCompositeOp->currentIndex());
+    }
+}
+
+void KisWdgFilterFastColorOverlay::slotCompositeOpComboIndexChanged(int index)
+{
+    Q_UNUSED(index);
+
+    m_compositeOp = m_widget->cmbCompositeOp->selectedCompositeOp();
+
+    emit sigConfigurationItemChanged();
+}


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    : KisConfigWidget(parent)
    , m_view(nullptr)
    , m_compositeOp(KisFilterFastColorOverlay::defaultCompositeOp())
{
    m_widget.reset(new Ui_WdgFilterFastColorOverlay());
    m_widget->setupUi(this);

    m_widget->intOpacity->setRange(0, 100);
    m_widget->intOpacity->setSingleStep(1);
    m_widget->intOpacity->setPageStep(10);

    connect(m_widget->intOpacity, SIGNAL(valueChanged(int)), SIGNAL(sigConfigurationItemChanged()));
    connect(m_widget->cmbCompositeOp, SIGNAL(currentIndexChanged(int)), this, SLOT(slotCompositeOpComboIndexChanged(int)));
    connect(m_widget->bnColor, SIGNAL(changed(const KoColor&)), SIGNAL(sigConfigurationItemChanged()));

    connect(m_widget->radioCompositeOpNormal, SIGNAL(toggled(bool)), this, SLOT(slotCompositeOpNormalToggled(bool)));
    connect(m_widget->radioCompositeOpTint, SIGNAL(toggled(bool)), this, SLOT(slotCompositeOpTintToggled(bool)));
    connect(m_widget->radioCompositeOpCustom, SIGNAL(toggled(bool)), this, SLOT(slotCompositeOpCustomToggled(bool)));
}

        emit sigConfigurationItemChanged();
    }
}

void KisWdgFilterFastColorOverlay::slotCompositeOpTintToggled(bool checked)
{
    if (checked) {
        m_compositeOp = KoID(COMPOSITE_TINT);

        emit sigConfigurationItemChanged();
    }
}

void KisWdgFilterFastColorOverlay::slotCompositeOpCustomToggled(bool checked)
{
    m_widget->cmbCompositeOp->setEnabled(checked);

    if (checked) {
        slotCompositeOpComboIndexChanged(m_widget->cmbCompositeOp->currentIndex());
    }
}

void KisWdgFilterFastColorOverlay::slotCompositeOpComboIndexChanged(int index)
{
    Q_UNUSED(index);

    m_compositeOp = m_widget->cmbCompositeOp->selectedCompositeOp();

    emit sigConfigurationItemChanged();
}

        emit sigConfigurationItemChanged();
    }
}

void KisWdgFilterFastColorOverlay::slotCompositeOpCustomToggled(bool checked)
{
    m_widget->cmbCompositeOp->setEnabled(checked);

    if (checked) {
        slotCompositeOpComboIndexChanged(m_widget->cmbCompositeOp->currentIndex());
    }
}

void KisWdgFilterFastColorOverlay::slotCompositeOpComboIndexChanged(int index)
{
    Q_UNUSED(index);

    m_compositeOp = m_widget->cmbCompositeOp->selectedCompositeOp();

    emit sigConfigurationItemChanged();
}

    emit sigConfigurationItemChanged();
}

```


## base: 8543a7d:kis_opengl.cpp

commit 8543a7d88c386e4079c96834d7f9c2e6870b452f (2021-09-10): KisOpenGL: remove unused code
file: libs/ui/opengl/kis_opengl.cpp

### The change
```
diff --git a/libs/ui/opengl/kis_opengl.cpp b/libs/ui/opengl/kis_opengl.cpp
index 99d6b145be..4de8b5a787 100644
--- a/libs/ui/opengl/kis_opengl.cpp
+++ b/libs/ui/opengl/kis_opengl.cpp
@@ -1,161 +1,143 @@
 /*
  *  SPDX-FileCopyrightText: 2007 Adrian Page <adrian@pagenet.plus.com>
  *
  *  SPDX-License-Identifier: GPL-2.0-or-later
  */
 
-#include <config-hdr.h>
-#include "opengl/kis_opengl.h"
-#include "opengl/kis_opengl_p.h"
+#include <boost/optional.hpp>
 
 #include <QOpenGLContext>
 #include <QOpenGLDebugLogger>
 #include <QOpenGLFunctions>
 
 #include <QApplication>
 #include <QDesktopWidget>
 #include <QPixmapCache>
 
 #include <QDir>
 #include <QFile>
 #include <QStandardPaths>
 #include <QVector>
 #include <QWindow>
+#include <QRegularExpression>
+#include <QSettings>
+#include <QScreen>
 
 #include <klocalizedstring.h>
 
-#include <kis_debug.h>
+#include <KisRepaintDebugger.h>
+#include <KisUsageLogger.h>
+#include <kis_assert.h>
 #include <kis_config.h>
+#include <kis_debug.h>
+
 #include "KisOpenGLModeProber.h"
-#include <KisRepaintDebugger.h>
+#include "opengl/kis_opengl.h"
 
-#include <KisUsageLogger.h>
-#include <boost/optional.hpp>
-#include "kis_assert.h"
-#include <QRegularExpression>
-#include <QSettings>
-#include <QScreen>
+#include <config-hdr.h>
 
 #ifndef GL_RENDERER
 #  define GL_RENDERER 0x1F01
 #endif
 
 /// openGL ES headers use a bit different names in prototypes,
 /// add a workaround for it
 #if !defined APIENTRYP && defined GL_APIENTRYP
 #define APIENTRYP GL_APIENTRYP
 #endif
 
 typedef void (APIENTRYP PFNGLINVALIDATEBUFFERDATAPROC) (GLuint buffer);
 
-using namespace KisOpenGLPrivate;
-
 namespace
 {
     // config option, set manually by main()
     bool g_isDebugSynchronous = false;
 
     bool g_sanityDefaultFormatIsSet = false;
 
     boost::optional<KisOpenGLModeProber::Result> openGLCheckResult;
 
     bool g_needsFenceWorkaround = false;
     bool g_needsPixmapCacheWorkaround = false;
 
     QString g_surfaceFormatDetectionLog;
     QString g_debugText("OpenGL Info\n  **OpenGL not initialized**");
 
     QVector<KLocalizedString> g_openglWarningStrings;
     KisOpenGL::OpenGLRenderers g_supportedRenderers;
     KisOpenGL::OpenGLRenderer g_rendererPreferredByQt;
 
     bool g_useBufferInvalidation = false;
     PFNGLINVALIDATEBUFFERDATAPROC g_glInvalidateBufferData = nullptr;
 
     bool g_forceDisableTextureBuffers = false;
 
     void overrideSupportedRenderers(KisOpenGL::OpenGLRenderers supportedRenderers, KisOpenGL::OpenGLRenderer preferredByQt) {
         g_supportedRenderers = supportedRenderers;
         g_rendererPreferredByQt = preferredByQt;
     }
 
+    void appendOpenGLWarningString(KLocalizedString warning)
+    {
+        g_openglWarningStrings << warning;
+    }
+
+    void overrideOpenGLWarningString(QVector<KLocalizedString> warnings)
+    {
+        g_openglWarningStrings = warnings;
+    }
+
     void openglOnMessageLogged(const QOpenGLDebugMessage& debugMessage) {
         qDebug() << "OpenGL:" << debugMessage;
     }
 
     KisOpenGL::OpenGLRenderer getRendererFromProbeResult(KisOpenGLModeProber::Result info) {
 
         KisOpenGL::OpenGLRenderer result = KisOpenGL::RendererDesktopGL;
 
         if (info.isOpenGLES()) {
             const QString rendererString = info.rendererString().toLower();
 
             if (rendererString.contains("basic render driver") ||
                 rendererString.contains("software")) {
 
                 result = KisOpenGL::RendererSoftware;
             } else {
                 result = KisOpenGL::RendererOpenGLES;
             }
         }
 
         return result;
     }
 }
 
-KisOpenGLPrivate::OpenGLCheckResult::OpenGLCheckResult(QOpenGLContext &context) {
-    if (!context.isValid()) {
-        return;
-    }
-
-    QOpenGLFunctions *funcs = context.functions(); // funcs is ready to be used
-
-    m_rendererString = QString(reinterpret_cast<const char *>(funcs->glGetString(GL_RENDERER)));
-    m_driverVersionString = QString(reinterpret_cast<const char *>(funcs->glGetString(GL_VERSION)));
-    m_glMajorVersion = context.format().majorVersion();
-    m_glMinorVersion = context.format().minorVersion();
-    m_supportsDeprecatedFunctions = (context.format().options() & QSurfaceFormat::DeprecatedFunctions);
-    m_isOpenGLES = context.isOpenGLES();
-}
-
-void KisOpenGLPrivate::appendOpenGLWarningString(KLocalizedString warning)
-{
-    g_openglWarningStrings << warning;
-}
-
-void KisOpenGLPrivate::overrideOpenGLWarningString(QVector<KLocalizedString> warnings)
-{
-    g_openglWarningStrings = warnings;
-}
-
-
 void KisOpenGL::initialize()
 {
     if (openGLCheckResult) return;
 
     KIS_SAFE_ASSERT_RECOVER_NOOP(g_sanityDefaultFormatIsSet);
 
     KisOpenGL::RendererConfig config;
     config.format = QSurfaceFormat::defaultFormat();
 
     openGLCheckResult =
         KisOpenGLModeProber::instance()->probeFormat(config, false);
 
 #ifdef Q_OS_WIN
 
     if (!qEnvironmentVariableIsSet("KRITA_UNLOCK_TEXTURE_BUFFERS") &&
         openGLCheckResult->rendererString().toUpper().contains("ANGLE")) {
 
         // Angle should always be openGLES...
         KIS_SAFE_ASSERT_RECOVER_NOOP(KisOpenGL::hasOpenGLES());
 
         /**
          * Angle works badly with texture buffers on DirectX. It does no distinction
          * between stream and dynamic buffers, therefore it does too many copies of the
          * data:
          *
          * source user data -> ram buffer -> staging buffer -> native buffer -> texture,
          *
          * which is extremely slow when painting with big brushes. On Angle we should
          * just use normal unbuffered texture uploads
          */


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    void appendOpenGLWarningString(KLocalizedString warning)
    {
        g_openglWarningStrings << warning;
    }

    void overrideOpenGLWarningString(QVector<KLocalizedString> warnings)
    {
        g_openglWarningStrings = warnings;
    }

```


## base: 1c3f7cf:KoTextShapeData.cpp

commit 1c3f7cf81215adeb82f63748270b68f521ec3d03 (2009-09-18): Fix Bug 187838: Variables do not work
file: libs/kotext/KoTextShapeData.cpp

### The change
```
diff --git a/libs/kotext/KoTextShapeData.cpp b/libs/kotext/KoTextShapeData.cpp
index c9a2b2e436..99ff63f353 100644
--- a/libs/kotext/KoTextShapeData.cpp
+++ b/libs/kotext/KoTextShapeData.cpp
@@ -166,62 +166,71 @@ bool KoTextShapeData::isDirty() const
     return d->dirty;
 }
 
 void KoTextShapeData::fireResizeEvent()
 {
     emit relayout();
 }
 
 void KoTextShapeData::setShapeMargins(const KoInsets &margins)
 {
     d->margins = margins;
 }
 
 KoInsets KoTextShapeData::shapeMargins() const
 {
     return d->margins;
 }
 
 void KoTextShapeData::setPageDirection(KoText::Direction direction)
 {
     d->direction = direction;
 }
 
 KoText::Direction KoTextShapeData::pageDirection() const
 {
     return d->direction;
 }
 
 void KoTextShapeData::setPage(KoTextPage* textpage)
 {
+    int oldPageNumber = d->textpage ? d->textpage->pageNumber(): -1;
     delete d->textpage;
     d->textpage = textpage;
+    if ( d->textpage && d->textpage->pageNumber() != oldPageNumber ) {
+        foul();
+        KoTextDocumentLayout *layout = qobject_cast<KoTextDocumentLayout*>(d->document->documentLayout());
+        if ( layout ) {
+            layout->interruptLayout();
+        }
+        fireResizeEvent();
+    }
 }
 
 KoTextPage* KoTextShapeData::page() const
 {
     return d->textpage;
 }
 
 bool KoTextShapeData::loadOdf(const KoXmlElement & element, KoShapeLoadingContext & context)
 {
     KoTextLoader loader(context);
 
     QTextCursor cursor(document());
 #if 0
     // TODO if this is really needed we need to keep the format when removing the selection
     // maybe it should be done in the text shape instead
     cursor.select(QTextCursor::Document);
     cursor.removeSelectedText();
 #endif
     loader.loadBody(element, cursor);   // now let's load the body from the ODF KoXmlElement.
     KoTextEditor *editor = KoTextDocument(document()).textEditor();
     if (editor) // at one point we have to get the position from the odf doc instead.
         editor->setPosition(0);
 
     return true;
 }
 
 void KoTextShapeData::saveOdf(KoShapeSavingContext &context, int from, int to) const
 {
     KoTextWriter writer(context);
     writer.write(d->document, from, to);


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    emit relayout();
}

void KoTextShapeData::setShapeMargins(const KoInsets &margins)
{
    d->margins = margins;
}

KoInsets KoTextShapeData::shapeMargins() const
{
    return d->margins;
}

void KoTextShapeData::setPageDirection(KoText::Direction direction)
{
    d->direction = direction;
}

KoText::Direction KoTextShapeData::pageDirection() const
{
    return d->direction;
}

void KoTextShapeData::setPage(KoTextPage* textpage)
{
    int oldPageNumber = d->textpage ? d->textpage->pageNumber(): -1;
    delete d->textpage;
    d->textpage = textpage;
    if ( d->textpage && d->textpage->pageNumber() != oldPageNumber ) {
        foul();
        KoTextDocumentLayout *layout = qobject_cast<KoTextDocumentLayout*>(d->document->documentLayout());
        if ( layout ) {
            layout->interruptLayout();
        }
        fireResizeEvent();
    }

```


## base: 98f1288:kis_resources_snapshot.cpp

commit 98f1288039f9f2f96ce48b85e4dae4164d8364ea (2020-05-04): Check pointers before dereferencing
file: libs/ui/tool/kis_resources_snapshot.cpp

### The change
```
diff --git a/libs/ui/tool/kis_resources_snapshot.cpp b/libs/ui/tool/kis_resources_snapshot.cpp
index 6b5bf202fb..7112fb0352 100644
--- a/libs/ui/tool/kis_resources_snapshot.cpp
+++ b/libs/ui/tool/kis_resources_snapshot.cpp
@@ -287,71 +287,77 @@ bool KisResourcesSnapshot::needsMaskingBrushRendering() const
     return m_d->currentPaintOpPreset && m_d->currentPaintOpPreset->hasMaskingPreset();
 }
 
 KisSelectionSP KisResourcesSnapshot::activeSelection() const
 {
     /**
      * It is possible to have/use the snapshot without the image. Such
      * usecase is present for example in the scratchpad.
      */
     if (m_d->hasOverrideSelection) {
         return m_d->selectionOverride;
     }
 
     KisSelectionSP selection = m_d->image ? m_d->image->globalSelection() : 0;
 
     KisLayerSP layer = qobject_cast<KisLayer*>(m_d->currentNode.data());
     KisSelectionMaskSP mask;
     if((layer = qobject_cast<KisLayer*>(m_d->currentNode.data()))) {
          selection = layer->selection();
     } else if ((mask = dynamic_cast<KisSelectionMask*>(m_d->currentNode.data())) &&
                mask->selection() == selection) {
 
          selection = 0;
     }
 
     return selection;
 }
 
 bool KisResourcesSnapshot::needsAirbrushing() const
 {
-    return m_d->currentPaintOpPreset->settings()->isAirbrushing();
+    return (   m_d->currentPaintOpPreset
+            && m_d->currentPaintOpPreset->settings()
+            && m_d->currentPaintOpPreset->settings()->isAirbrushing());
 }
 
 qreal KisResourcesSnapshot::airbrushingInterval() const
 {
-    return m_d->currentPaintOpPreset->settings()->airbrushInterval();
+    return (   m_d->currentPaintOpPreset
+            && m_d->currentPaintOpPreset->settings()
+            && m_d->currentPaintOpPreset->settings()->airbrushInterval());
 }
 
 bool KisResourcesSnapshot::needsSpacingUpdates() const
 {
-    return m_d->currentPaintOpPreset->settings()->useSpacingUpdates();
+    return (   m_d->currentPaintOpPreset
+            && m_d->currentPaintOpPreset->settings()
+            && m_d->currentPaintOpPreset->settings()->useSpacingUpdates());
 }
 
 void KisResourcesSnapshot::setOpacity(qreal opacity)
 {
     m_d->opacity = opacity * OPACITY_OPAQUE_U8;
 }
 
 quint8 KisResourcesSnapshot::opacity() const
 {
     return m_d->opacity;
 }
 
 const KoCompositeOp* KisResourcesSnapshot::compositeOp() const
 {
     return m_d->compositeOp;
 }
 
 QString KisResourcesSnapshot::compositeOpId() const
 {
     return m_d->compositeOpId;
 }
 
 KoPatternSP KisResourcesSnapshot::currentPattern() const
 {
     return m_d->currentPattern;
 }
 
 KoColor KisResourcesSnapshot::currentFgColor() const
 {
     return m_d->currentFgColor;

```


## base: 97e0a9b:KoSvgTextShape_p_layout.cpp

commit 97e0a9bd47d23024346f9a0890106f1e47e641fd (2025-11-11): Make ligature caret position retrieval only happen when necessary.
file: libs/flake/text/KoSvgTextShape_p_layout.cpp

### The change
```
diff --git a/libs/flake/text/KoSvgTextShape_p_layout.cpp b/libs/flake/text/KoSvgTextShape_p_layout.cpp
index 8b4a0b299c..17cdc3712a 100644
--- a/libs/flake/text/KoSvgTextShape_p_layout.cpp
+++ b/libs/flake/text/KoSvgTextShape_p_layout.cpp
@@ -508,97 +508,117 @@ void KoSvgTextShape::Private::relayout()
 
                 start += length;
             }
         }
         debugFlake << "text-length:" << text.size();
     }
     // set very first character as anchored chunk.
     if (!result.empty()) {
         result[0].anchored_chunk = true;
     }
 
     if (raqm_layout(layout.data())) {
         debugFlake << "layout succeeded";
     }
 
     // 2. Set flags and assign initial positions
     // We also retrieve a glyph path here.
     size_t count = 0;
     const raqm_glyph_t *glyphs = raqm_get_glyphs(layout.data(), &count);
     if (!glyphs) {
         return;
     }
 
     QPointF totalAdvanceFTFontCoordinates;
     QMap<int, int> logicalToVisual;
     this->isBidi = false;
 
 
     KIS_ASSERT(count <= INT32_MAX);
 
+    // For detecting ligatures.
+    int previousGlyph = -1;
+    int previousCluster = -1;
+
     for (int i = 0; i < static_cast<int>(count); i++) {
         raqm_glyph_t currentGlyph = glyphs[i];
         KIS_ASSERT(currentGlyph.cluster <= INT32_MAX);
         const int cluster = static_cast<int>(currentGlyph.cluster);
         if (!result[cluster].addressable) {
             continue;
         }
         CharacterResult charResult = result[cluster];
 
         const FT_Int32 faceLoadFlags = KoFontRegistry::loadFlagsForFace(currentGlyph.ftface, isHorizontal, 0, textRendering);
 
 
         const char32_t codepoint = getUcs4At(text, cluster);
         debugFlake << "glyph" << i << "cluster" << cluster << currentGlyph.index << codepoint;
 
         charResult.cursorInfo.rtl = raqm_get_direction_at_index(layout.data(), cluster) == RAQM_DIRECTION_RTL;
         if (charResult.cursorInfo.rtl != (charResult.direction == KoSvgText::DirectionRightToLeft)) {
             this->isBidi = true;
         }
 
         if (!this->loadGlyph(resHandler,
                              faceLoadFlags,
                              isHorizontal,
                              codepoint,
                              textRendering,
                              currentGlyph,
                              charResult,
                              totalAdvanceFTFontCoordinates)) {
             continue;
         }
 
+        /// Ligature caret testing. We try to test when there's a gap between clusters and glyphs.
+        /// This gap happens because a single glyph covers multiple clusters.
+        /// We do this because testing for caret positions is surprisingly heavy.
+        if (((cluster - previousCluster) > (i-previousGlyph)) && previousCluster >= 0) {
+            raqm_glyph_t previousGlyph = glyphs[i];
+            result[previousCluster].cursorInfo.offsets = getLigatureCarets(resHandler, isHorizontal, previousGlyph);
+        }
+        // Always test last one.
+        if (i+1 == count) {
+            charResult.cursorInfo.offsets = getLigatureCarets(resHandler, isHorizontal, currentGlyph);
+        }
+
         charResult.visualIndex = i;
         logicalToVisual.insert(cluster, i);
 
         charResult.middle = false;
 
         result[cluster] = charResult;
+        if (previousCluster != cluster) {
+            previousGlyph = i;
+            previousCluster = cluster;
+        }
     }
 
     // fix it so that characters that are in the 'middle' due to either being
     // surrogates or part of a ligature, are marked as such. Also set the css
     // position so that anchoring will work correctly later.
     int firstCluster = -1;
     bool graphemeBreakNext = false;
     for (int i = 0; i < result.size(); i++) {
         result[i].middle = result.at(i).visualIndex == -1;
         if (result[i].addressable && !result.at(i).middle) {
             if (result.at(i).plaintTextIndex > -1 && firstCluster > -1) {
                 CursorInfo info = result.at(firstCluster).cursorInfo;
                 // ensure the advance gets added to the ligature carets if we found them,
                 // so they don't get overwritten by the synthesis code.
                 if (!info.offsets.isEmpty()) {
                     info.offsets.append(result.at(firstCluster).advance);
                 }
                 info.graphemeIndices.append(result.at(i).plaintTextIndex);
                 result[firstCluster].cursorInfo = info;
             }
             firstCluster = i;
         } else {
             int fC = qMax(0, firstCluster);
             if (text[fC].isSpace() == text[i].isSpace()) {
                 if (result[fC].breakType != BreakType::HardBreak) {
                     result[fC].breakType = result.at(i).breakType;
                 }
                 if (result[fC].lineStart == LineEdgeBehaviour::NoChange) {
                     result[fC].lineStart = result.at(i).lineStart;
                 }

```


## base: c80482e:KoLabColorSpace.cpp

commit c80482e567dbe69882a6c12e80d7bde62a222e5f (2010-04-23): use standard compositeops
file: libs/pigment/colorspaces/KoLabColorSpace.cpp

### The change
```
diff --git a/libs/pigment/colorspaces/KoLabColorSpace.cpp b/libs/pigment/colorspaces/KoLabColorSpace.cpp
index f77dbe8136..8490c82d7a 100644
--- a/libs/pigment/colorspaces/KoLabColorSpace.cpp
+++ b/libs/pigment/colorspaces/KoLabColorSpace.cpp
@@ -3,82 +3,75 @@
  *  Copyright (c) 2006 Cyrille Berger <cberger@cberger.net>
  *
  *  This program is free software; you can redistribute it and/or modify
  *  it under the terms of the GNU Lesser General Public License as published by
  *  the Free Software Foundation; either version 2 of the License, or
  *  (at your option) any later version.
  *
  *  This program is distributed in the hope that it will be useful,
  *  but WITHOUT ANY WARRANTY; without even the implied warranty of
  *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
  *  GNU Lesser General Public License for more details.
  *
  *  You should have received a copy of the GNU Lesser General Public License
  *  along with this program; if not, write to the Free Software
  *  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
  */
 #include "KoLabColorSpace.h"
 
 #include <limits.h>
 #include <stdlib.h>
 
 #include <QImage>
 #include <QBitArray>
 
 #include <klocale.h>
 
 #include "KoChannelInfo.h"
 #include "KoID.h"
 #include "KoIntegerMaths.h"
 
-#include "../compositeops/KoCompositeOpOver.h"
-#include "../compositeops/KoCompositeOpErase.h"
-#include "../compositeops/KoCompositeOpMultiply.h"
-#include "../compositeops/KoCompositeOpDivide.h"
-#include "../compositeops/KoCompositeOpBurn.h"
+#include "../compositeops/KoCompositeOps.h"
 
 KoLabColorSpace::KoLabColorSpace() :
         KoSimpleColorSpace<KoLabU16Traits>(colorSpaceId(),
                                            i18n("L*a*b* (16-bit integer/channel, unmanaged)"),
                                            LABAColorModelID,
                                            Integer16BitsColorDepthID)
 {
     addChannel(new KoChannelInfo(i18n("Lightness"), CHANNEL_L     * sizeof(quint16), CHANNEL_L, KoChannelInfo::COLOR, KoChannelInfo::UINT16, sizeof(quint16), QColor(100, 100, 100)));
     addChannel(new KoChannelInfo(i18n("a*"),        CHANNEL_A     * sizeof(quint16), CHANNEL_A, KoChannelInfo::COLOR, KoChannelInfo::UINT16, sizeof(quint16), QColor(150, 150, 150)));
     addChannel(new KoChannelInfo(i18n("b*"),        CHANNEL_B     * sizeof(quint16), CHANNEL_B, KoChannelInfo::COLOR, KoChannelInfo::UINT16, sizeof(quint16), QColor(200, 200, 200)));
     addChannel(new KoChannelInfo(i18n("Alpha"),     CHANNEL_ALPHA * sizeof(quint16), CHANNEL_ALPHA, KoChannelInfo::ALPHA, KoChannelInfo::UINT16, sizeof(quint16)));
 
-    addCompositeOp(new KoCompositeOpOver<KoLabU16Traits>(this));
-    addCompositeOp(new KoCompositeOpErase<KoLabU16Traits>(this));
-    addCompositeOp(new KoCompositeOpMultiply<KoLabU16Traits>(this));
-    addCompositeOp(new KoCompositeOpDivide<KoLabU16Traits>(this));
-    addCompositeOp(new KoCompositeOpBurn<KoLabU16Traits>(this));
+    // ADD, ALPHA_DARKEN, BURN, DIVIDE, DODGE, ERASE, MULTIPLY, OVER, OVERLAY, SCREEN, SUBTRACT
+    addStandardCompositeOps<KoLabU16Traits>(this);
 
 }
 
 KoLabColorSpace::~KoLabColorSpace()
 {
 }
 
 
 QString KoLabColorSpace::colorSpaceId()
 {
     return QString("LABA");
 }
 
 
 KoColorSpace* KoLabColorSpace::clone() const
 {
     return new KoLabColorSpace();
 }
 
 void KoLabColorSpace::fromQColor(const QColor& c, quint8 *dst, const KoColorProfile * /*profile*/) const
 {
     // Convert between RGB and CIE-Lab color spaces
     // Uses ITU-R recommendation BT.709 with D65 as reference white.
     // algorithm contributed by "Mark A. Ruzon" <ruzon@CS.Stanford.EDU>
 
     int R, G, B, A;
     c.getRgb(&R, &G, &B, &A);
 
     double X, Y, Z, fX, fY, fZ;
 


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 *  Copyright (c) 2006 Cyrille Berger <cberger@cberger.net>
 *
 *  This program is free software; you can redistribute it and/or modify
 *  it under the terms of the GNU Lesser General Public License as published by
 *  the Free Software Foundation; either version 2 of the License, or
 *  (at your option) any later version.
 *
 *  This program is distributed in the hope that it will be useful,
 *  but WITHOUT ANY WARRANTY; without even the implied warranty of
 *  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 *  GNU Lesser General Public License for more details.
 *
 *  You should have received a copy of the GNU Lesser General Public License
 *  along with this program; if not, write to the Free Software
 *  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
 */
#include "KoLabColorSpace.h"

#include <limits.h>
#include <stdlib.h>

#include <QImage>
#include <QBitArray>

#include <klocale.h>

#include "KoChannelInfo.h"
#include "KoID.h"
#include "KoIntegerMaths.h"

#include "../compositeops/KoCompositeOps.h"

KoLabColorSpace::KoLabColorSpace() :
        KoSimpleColorSpace<KoLabU16Traits>(colorSpaceId(),
                                           i18n("L*a*b* (16-bit integer/channel, unmanaged)"),
                                           LABAColorModelID,
                                           Integer16BitsColorDepthID)
{
    addChannel(new KoChannelInfo(i18n("Lightness"), CHANNEL_L     * sizeof(quint16), CHANNEL_L, KoChannelInfo::COLOR, KoChannelInfo::UINT16, sizeof(quint16), QColor(100, 100, 100)));
    addChannel(new KoChannelInfo(i18n("a*"),        CHANNEL_A     * sizeof(quint16), CHANNEL_A, KoChannelInfo::COLOR, KoChannelInfo::UINT16, sizeof(quint16), QColor(150, 150, 150)));
    addChannel(new KoChannelInfo(i18n("b*"),        CHANNEL_B     * sizeof(quint16), CHANNEL_B, KoChannelInfo::COLOR, KoChannelInfo::UINT16, sizeof(quint16), QColor(200, 200, 200)));
    addChannel(new KoChannelInfo(i18n("Alpha"),     CHANNEL_ALPHA * sizeof(quint16), CHANNEL_ALPHA, KoChannelInfo::ALPHA, KoChannelInfo::UINT16, sizeof(quint16)));

    // ADD, ALPHA_DARKEN, BURN, DIVIDE, DODGE, ERASE, MULTIPLY, OVER, OVERLAY, SCREEN, SUBTRACT
    addStandardCompositeOps<KoLabU16Traits>(this);

}

```


## base: 3b53cb0:RectangleShapeFactory.cpp

commit 3b53cb047764574fcfeb20bb154918e9572231e7 (2016-11-29): Move pointer-related functions from kis_global.h into a separate header
file: plugins/flake/pathshapes/rectangle/RectangleShapeFactory.cpp

### The change
```
diff --git a/plugins/flake/pathshapes/rectangle/RectangleShapeFactory.cpp b/plugins/flake/pathshapes/rectangle/RectangleShapeFactory.cpp
index e1290a81c5..7a5538670a 100644
--- a/plugins/flake/pathshapes/rectangle/RectangleShapeFactory.cpp
+++ b/plugins/flake/pathshapes/rectangle/RectangleShapeFactory.cpp
@@ -2,61 +2,61 @@
  * Copyright (C) 2006 Thomas Zander <zander@kde.org>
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
 
 #include "RectangleShapeFactory.h"
 #include "RectangleShape.h"
 #include "RectangleShapeConfigWidget.h"
 #include "KoShapeStroke.h"
 #include <KoXmlNS.h>
 #include <KoXmlReader.h>
 #include <KoGradientBackground.h>
 #include <KoShapeLoadingContext.h>
 
 #include <KoIcon.h>
 #include <klocalizedstring.h>
 
-#include "kis_global.h"
+#include "kis_pointer_utils.h"
 
 RectangleShapeFactory::RectangleShapeFactory()
     : KoShapeFactoryBase(RectangleShapeId, i18n("Rectangle"))
 {
     setToolTip(i18n("A rectangle"));
     setIconName(koIconNameCStr("rectangle-shape"));
     setFamily("geometric");
     setLoadingPriority(1);
 
     QList<QPair<QString, QStringList> > elementNamesList;
     elementNamesList.append(qMakePair(QString(KoXmlNS::draw), QStringList("rect")));
     elementNamesList.append(qMakePair(QString(KoXmlNS::svg), QStringList("rect")));
     setXmlElements(elementNamesList);
 }
 
 KoShape *RectangleShapeFactory::createDefaultShape(KoDocumentResourceManager *) const
 {
     RectangleShape *rect = new RectangleShape();
 
     rect->setStroke(toQShared(new KoShapeStroke(1.0)));
     rect->setShapeId(KoPathShapeId);
 
     QLinearGradient *gradient = new QLinearGradient(QPointF(0, 0), QPointF(1, 1));
     gradient->setCoordinateMode(QGradient::ObjectBoundingMode);
 
     gradient->setColorAt(0.0, Qt::white);
     gradient->setColorAt(1.0, Qt::green);
     rect->setBackground(QSharedPointer<KoGradientBackground>(new KoGradientBackground(gradient)));
 
     return rect;


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 * Copyright (C) 2006 Thomas Zander <zander@kde.org>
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

#include "RectangleShapeFactory.h"
#include "RectangleShape.h"
#include "RectangleShapeConfigWidget.h"
#include "KoShapeStroke.h"
#include <KoXmlNS.h>
#include <KoXmlReader.h>
#include <KoGradientBackground.h>
#include <KoShapeLoadingContext.h>

#include <KoIcon.h>
#include <klocalizedstring.h>

#include "kis_pointer_utils.h"

RectangleShapeFactory::RectangleShapeFactory()
    : KoShapeFactoryBase(RectangleShapeId, i18n("Rectangle"))
{
    setToolTip(i18n("A rectangle"));
    setIconName(koIconNameCStr("rectangle-shape"));
    setFamily("geometric");
    setLoadingPriority(1);

    QList<QPair<QString, QStringList> > elementNamesList;
    elementNamesList.append(qMakePair(QString(KoXmlNS::draw), QStringList("rect")));
    elementNamesList.append(qMakePair(QString(KoXmlNS::svg), QStringList("rect")));
    setXmlElements(elementNamesList);
}

```


## base: 8ccd100:Krita.cpp

commit 8ccd100bb4fb97214dd1328896a4f21e2b52d2ab (2017-07-26): Implement recentDocuments
file: libs/libkis/Krita.cpp

### The change
```
diff --git a/libs/libkis/Krita.cpp b/libs/libkis/Krita.cpp
index 2d14fa3154..16fa24b322 100644
--- a/libs/libkis/Krita.cpp
+++ b/libs/libkis/Krita.cpp
@@ -274,61 +274,68 @@ QMap<QString, Resource *> Krita::resources(const QString &type) const
     }
     else if (type == "brush") {
         KisBrushResourceServer* server = KisBrushServer::instance()->brushServer();
         Q_FOREACH (KisBrushSP res, server->resources()) {
             resources[res->name()] = new Resource(res.data());
         }
     }
     else if (type == "preset") {
         KisPaintOpPresetResourceServer* server = KisResourceServerProvider::instance()->paintOpPresetServer();
         Q_FOREACH (KisPaintOpPresetSP res, server->resources()) {
             resources[res->name()] = new Resource(res.data());
         }
     }
     else if (type == "palette") {
         KoResourceServer<KoColorSet>* server = KoResourceServerProvider::instance()->paletteServer();
         Q_FOREACH (KoResource *res, server->resources()) {
             resources[res->name()] = new Resource(res);
         }
     }
     else if (type == "workspace") {
         KoResourceServer< KisWorkspaceResource >* server = KisResourceServerProvider::instance()->workspaceServer();
         Q_FOREACH (KoResource *res, server->resources()) {
             resources[res->name()] = new Resource(res);
         }
     }
     return resources;
 }
 
 QStringList Krita::recentDocuments() const
 {
-    return QStringList();
+    KConfigGroup grp = KSharedConfig::openConfig()->group(QString("RecentFiles"));
+    QStringList keys = grp.keyList();
+    QStringList recentDocuments;
+
+    for(int i = 0; i <= keys.filter("File").count(); i++)
+        recentDocuments << grp.readEntry(QString("File%1").arg(i), QString(""));
+
+    return recentDocuments;
 }
 
 Document* Krita::createDocument(int width, int height, const QString &name, const QString &colorModel, const QString &colorDepth, const QString &profile)
 {
     KisDocument *document = KisPart::instance()->createDocument();
     KisPart::instance()->addDocument(document);
     const KoColorSpace *cs = KoColorSpaceRegistry::instance()->colorSpace(colorModel, colorDepth, profile);
     Q_ASSERT(cs);
 
     QColor qc(Qt::white);
     qc.setAlpha(0);
     KoColor bgColor(qc, cs);
 
     if (!document->newImage(name, width, height, cs, bgColor, true, 1, "", 100.0)) {
         qDebug() << "Could not create a new image";
         return 0;
     }
 
     Q_ASSERT(document->image());
     qDebug() << document->image()->objectName();
 
     return new Document(document);
 }
 
 Document* Krita::openDocument(const QString &filename)
 {
     KisDocument *document = KisPart::instance()->createDocument();
     KisPart::instance()->addDocument(document);
     document->openUrl(QUrl::fromLocalFile(filename), KisDocument::OPEN_URL_FLAG_DO_NOT_ADD_TO_RECENT_FILES);
     return new Document(document);


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    else if (type == "workspace") {
        KoResourceServer< KisWorkspaceResource >* server = KisResourceServerProvider::instance()->workspaceServer();
        Q_FOREACH (KoResource *res, server->resources()) {
            resources[res->name()] = new Resource(res);
        }
    }

```


## base: 5d95667:roundmarker_paintop_plugin.cpp

commit 5d95667f368bb8bd37606da6b7268f6482a6c4e2 (2016-09-13): Use the icon by Timothee Giet for Quick brush
file: plugins/paintops/roundmarker/roundmarker_paintop_plugin.cpp

### The change
```
diff --git a/plugins/paintops/roundmarker/roundmarker_paintop_plugin.cpp b/plugins/paintops/roundmarker/roundmarker_paintop_plugin.cpp
index e576227568..b000064930 100644
--- a/plugins/paintops/roundmarker/roundmarker_paintop_plugin.cpp
+++ b/plugins/paintops/roundmarker/roundmarker_paintop_plugin.cpp
@@ -12,38 +12,38 @@
  *  GNU General Public License for more details.
  *
  *  You should have received a copy of the GNU General Public License
  *  along with this program; if not, write to the Free Software
  *  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
  */
 
 #include "roundmarker_paintop_plugin.h"
 
 #include <klocalizedstring.h>
 
 #include <kis_debug.h>
 #include <kpluginfactory.h>
 
 #include <brushengine/kis_paintop_registry.h>
 #include "kis_roundmarkerop_settings.h"
 
 #include "kis_roundmarkerop.h"
 #include "kis_roundmarkerop_settings_widget.h"
 #include "kis_simple_paintop_factory.h"
 
 #include "kis_global.h"
 
 K_PLUGIN_FACTORY_WITH_JSON(RoundMarkerPaintOpPluginFactory, "kritaroundmarkerpaintop.json", registerPlugin<RoundMarkerPaintOpPlugin>();)
 
 
 RoundMarkerPaintOpPlugin::RoundMarkerPaintOpPlugin(QObject* parent, const QVariantList&):
     QObject(parent)
 {
     KisPaintOpRegistry::instance()->add(new KisSimplePaintOpFactory<KisRoundMarkerOp, KisRoundMarkerOpSettings, KisRoundMarkerOpSettingsWidget>(
-                                            "roundmarker", i18n("Quick Brush"), KisPaintOpFactory::categoryStable(), "krita-colorsmudge.png",
+                                            "roundmarker", i18n("Quick Brush"), KisPaintOpFactory::categoryStable(), "krita_roundmarkerop.svg",
                                             QString(), QStringList(), 3)
                                        );
 }
 
 RoundMarkerPaintOpPlugin::~RoundMarkerPaintOpPlugin() { }
 
 #include "roundmarker_paintop_plugin.moc"


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

 *  Copyright (c) 2016 Dmitry Kazakov <dimula73@gmail.com>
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

#include "roundmarker_paintop_plugin.h"

#include <klocalizedstring.h>

#include <kis_debug.h>
#include <kpluginfactory.h>

#include <brushengine/kis_paintop_registry.h>
#include "kis_roundmarkerop_settings.h"

#include "kis_roundmarkerop.h"
#include "kis_roundmarkerop_settings_widget.h"
#include "kis_simple_paintop_factory.h"

#include "kis_global.h"

K_PLUGIN_FACTORY_WITH_JSON(RoundMarkerPaintOpPluginFactory, "kritaroundmarkerpaintop.json", registerPlugin<RoundMarkerPaintOpPlugin>();)


RoundMarkerPaintOpPlugin::RoundMarkerPaintOpPlugin(QObject* parent, const QVariantList&):
    QObject(parent)
{
    KisPaintOpRegistry::instance()->add(new KisSimplePaintOpFactory<KisRoundMarkerOp, KisRoundMarkerOpSettings, KisRoundMarkerOpSettingsWidget>(
                                            "roundmarker", i18n("Quick Brush"), KisPaintOpFactory::categoryStable(), "krita_roundmarkerop.svg",
                                            QString(), QStringList(), 3)
                                       );
}

```


## base: b67fbd6:DateVariable.cpp

commit b67fbd6b69011dc0b962676e5f1a15f8fdf28259 (2007-07-18): Rewrite the way date/time fields are handled. Now, most of the work is done by DateVariable... I'd like comments about the changes in DateVariable, I'm pretty sure things can be improved there...
file: plugins/variables/DateVariable.cpp

### The change
```
diff --git a/plugins/variables/DateVariable.cpp b/plugins/variables/DateVariable.cpp
index 044d48583f..8afda58202 100644
--- a/plugins/variables/DateVariable.cpp
+++ b/plugins/variables/DateVariable.cpp
@@ -1,63 +1,161 @@
 /* This file is part of the KDE project
  * Copyright (C) 2006-2007 Thomas Zander <zander@kde.org>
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
 
 #include "DateVariable.h"
 #include "FixedDateFormat.h"
 
 #include <KoProperties.h>
 
 DateVariable::DateVariable(DateType type)
     : KoVariable(),
     m_type(type),
-    m_offset(0)
+    m_displayType(Custom),
+    m_daysOffset(0),
+    m_monthsOffset(0),
+    m_yearsOffset(0),
+    m_secsOffset(0)
 {
     m_time = QDateTime::currentDateTime();
 }
 
 void DateVariable::setProperties(const KoProperties *props) {
     m_definition = props->stringProperty("definition");
-    m_offset = props->intProperty("offset", 0);
+    if (!props->stringProperty("time").isEmpty())
+        m_time = QDateTime::fromString(props->stringProperty("time"), Qt::ISODate);
+    if (props->boolProperty("fixed"))
+        m_type = Fixed;
+    else
+        m_type = AutoUpdate;
+    QString displayTypeProp = props->stringProperty("displayType", "custom");
+    if (displayTypeProp == "custom")
+        m_displayType = Custom;
+    else if (displayTypeProp == "date")
+        m_displayType = Date;
+    else if (displayTypeProp == "time")
+        m_displayType = Time;
+    QString adjustTime = props->stringProperty("adjust");
+    if (!adjustTime.isEmpty()) {
+        m_daysOffset = 0;
+        m_monthsOffset = 0;
+        m_yearsOffset = 0;
+        m_secsOffset = 0;
+        int multiplier = 1;
+        if (adjustTime.contains("-"))
+            multiplier = -1;
+        QString timePart, datePart;
+        QStringList parts = adjustTime.mid(adjustTime.indexOf('P') + 1).split('T');
+        datePart = parts[0];
+        if (parts.size() > 1)
+            timePart = parts[1];
+        QRegExp rx("([0-9]+)([DHMSY])");
+        int value;
+        bool valueOk;
+        if (!timePart.isEmpty()) {
+            int pos = 0;
+            while ((pos = rx.indexIn(timePart, pos)) != -1) {
+                value = rx.cap(1).toInt(&valueOk);
+                if (valueOk) {
+                    if (rx.cap(2) == "H")
+                        m_secsOffset += multiplier * 3600 * value;
+                    else if (rx.cap(2) == "M")
+                        m_secsOffset += multiplier * 60 * value;
+                    else if (rx.cap(2) == "S")
+                        m_secsOffset += multiplier * value;
+                }
+                pos += rx.matchedLength();
+            }
+        }
+        if (!datePart.isEmpty()) {
+            int pos = 0;
+            while ((pos = rx.indexIn(datePart, pos)) != -1) {
+                value = rx.cap(1).toInt(&valueOk);
+                if (valueOk) {
+                    if (rx.cap(2) == "Y")
+                        m_yearsOffset += multiplier * value;
+                    else if (rx.cap(2) == "M")
+                        m_monthsOffset += multiplier * value;
+                    else if (rx.cap(2) == "D")
+                        m_daysOffset += multiplier * value;
+                }
+                pos += rx.matchedLength();
+            }
+        }
+    }
     update();
 }
 
 QWidget *DateVariable::createOptionsWidget() {
     switch(m_type) {
         case Fixed:
             return new FixedDateFormat(this);
     }
     return 0;
 }
 
 void DateVariable::setDefinition(const QString &definition) {
     m_definition = definition;
     update();
 }
 
-void DateVariable::setOffset(int offset) {
-    m_offset = offset;
+void DateVariable::setSecsOffset(int offset) {
+    m_secsOffset = offset;
+    update();
+}
+
+void DateVariable::setDaysOffset(int offset) {
+    m_daysOffset = offset;
+    update();
+}
+
+void DateVariable::setMonthsOffset(int offset) {
+    m_monthsOffset = offset;
+    update();
+}
+
+void DateVariable::setYearsOffset(int offset) {
+    m_yearsOffset = offset;
     update();
 }
 
 void DateVariable::update() {
+    QDateTime target;
     switch(m_type) {
         case Fixed:
-            setValue(m_time.addDays(m_offset).toString(m_definition));
+            target = m_time;
+            break;
+        case AutoUpdate:
+            target = QDateTime::currentDateTime();
+            break;
+    }
+    target = target.addSecs(m_secsOffset);
+    target = target.addDays(m_daysOffset);
+    target = target.addMonths(m_monthsOffset);
+    target = target.addYears(m_yearsOffset);
+    switch (m_displayType) {
+        case Custom:
+            setValue(target.toString(m_definition));
+            break;
+        case Time:
+            setValue(target.time().toString(Qt::LocalDate));
+            break;
+        case Date:
+            setValue(target.date().toString(Qt::LocalDate));
             break;
     }
 }


────────────────────────────────────────────────────────────
# Full function context (WaRF function-aware diff)

    : KoVariable(),
    m_type(type),
    m_displayType(Custom),
    m_daysOffset(0),
    m_monthsOffset(0),
    m_yearsOffset(0),
    m_secsOffset(0)
{
    m_time = QDateTime::currentDateTime();
}

    else if (displayTypeProp == "date")
        m_displayType = Date;
    else if (displayTypeProp == "time")
        m_displayType = Time;
    QString adjustTime = props->stringProperty("adjust");
    if (!adjustTime.isEmpty()) {
        m_daysOffset = 0;
        m_monthsOffset = 0;
        m_yearsOffset = 0;
        m_secsOffset = 0;
        int multiplier = 1;
        if (adjustTime.contains("-"))
            multiplier = -1;
        QString timePart, datePart;
        QStringList parts = adjustTime.mid(adjustTime.indexOf('P') + 1).split('T');
        datePart = parts[0];
        if (parts.size() > 1)
            timePart = parts[1];
        QRegExp rx("([0-9]+)([DHMSY])");
        int value;
        bool valueOk;
        if (!timePart.isEmpty()) {
            int pos = 0;
            while ((pos = rx.indexIn(timePart, pos)) != -1) {
                value = rx.cap(1).toInt(&valueOk);
                if (valueOk) {
                    if (rx.cap(2) == "H")
                        m_secsOffset += multiplier * 3600 * value;
                    else if (rx.cap(2) == "M")
                        m_secsOffset += multiplier * 60 * value;
                    else if (rx.cap(2) == "S")
                        m_secsOffset += multiplier * value;
                }
                pos += rx.matchedLength();
            }
        }
        if (!datePart.isEmpty()) {
            int pos = 0;
            while ((pos = rx.indexIn(datePart, pos)) != -1) {
                value = rx.cap(1).toInt(&valueOk);
                if (valueOk) {
                    if (rx.cap(2) == "Y")
                        m_yearsOffset += multiplier * value;
                    else if (rx.cap(2) == "M")
                        m_monthsOffset += multiplier * value;
                    else if (rx.cap(2) == "D")
                        m_daysOffset += multiplier * value;
                }
                pos += rx.matchedLength();
            }
        }
    }

    else if (displayTypeProp == "time")
        m_displayType = Time;
    QString adjustTime = props->stringProperty("adjust");
    if (!adjustTime.isEmpty()) {
        m_daysOffset = 0;
        m_monthsOffset = 0;
        m_yearsOffset = 0;
        m_secsOffset = 0;
        int multiplier = 1;
        if (adjustTime.contains("-"))
            multiplier = -1;
        QString timePart, datePart;
        QStringList parts = adjustTime.mid(adjustTime.indexOf('P') + 1).split('T');
        datePart = parts[0];
        if (parts.size() > 1)
            timePart = parts[1];
        QRegExp rx("([0-9]+)([DHMSY])");
        int value;
        bool valueOk;
        if (!timePart.isEmpty()) {
            int pos = 0;
            while ((pos = rx.indexIn(timePart, pos)) != -1) {
                value = rx.cap(1).toInt(&valueOk);
                if (valueOk) {
                    if (rx.cap(2) == "H")
                        m_secsOffset += multiplier * 3600 * value;
                    else if (rx.cap(2) == "M")
                        m_secsOffset += multiplier * 60 * value;
                    else if (rx.cap(2) == "S")
                        m_secsOffset += multiplier * value;
                }
                pos += rx.matchedLength();
            }
        }
        if (!datePart.isEmpty()) {
            int pos = 0;
            while ((pos = rx.indexIn(datePart, pos)) != -1) {
                value = rx.cap(1).toInt(&valueOk);
                if (valueOk) {
                    if (rx.cap(2) == "Y")
                        m_yearsOffset += multiplier * value;
                    else if (rx.cap(2) == "M")
                        m_monthsOffset += multiplier * value;
                    else if (rx.cap(2) == "D")
                        m_daysOffset += multiplier * value;
                }
                pos += rx.matchedLength();
            }
        }
    }

        QRegExp rx("([0-9]+)([DHMSY])");
        int value;
        bool valueOk;
        if (!timePart.isEmpty()) {
            int pos = 0;
            while ((pos = rx.indexIn(timePart, pos)) != -1) {
                value = rx.cap(1).toInt(&valueOk);
                if (valueOk) {
                    if (rx.cap(2) == "H")
                        m_secsOffset += multiplier * 3600 * value;
                    else if (rx.cap(2) == "M")
                        m_secsOffset += multiplier * 60 * value;
                    else if (rx.cap(2) == "S")
                        m_secsOffset += multiplier * value;
                }
                pos += rx.matchedLength();
            }
        }

                    else if (rx.cap(2) == "M")
                        m_secsOffset += multiplier * 60 * value;
                    else if (rx.cap(2) == "S")
                        m_secsOffset += multiplier * value;
                }
                pos += rx.matchedLength();
            }
        }
        if (!datePart.isEmpty()) {
            int pos = 0;
            while ((pos = rx.indexIn(datePart, pos)) != -1) {
                value = rx.cap(1).toInt(&valueOk);
                if (valueOk) {
                    if (rx.cap(2) == "Y")
                        m_yearsOffset += multiplier * value;
                    else if (rx.cap(2) == "M")
                        m_monthsOffset += multiplier * value;
                    else if (rx.cap(2) == "D")
                        m_daysOffset += multiplier * value;
                }
                pos += rx.matchedLength();
            }
        }
    }
    update();
}

QWidget *DateVariable::createOptionsWidget() {
    switch(m_type) {
        case Fixed:
            return new FixedDateFormat(this);
    }
    return 0;
}

void DateVariable::setDefinition(const QString &definition) {
    m_definition = definition;
    update();
}

void DateVariable::setSecsOffset(int offset) {
    m_secsOffset = offset;
    update();
}

void DateVariable::setDaysOffset(int offset) {
    m_daysOffset = offset;
    update();
}

void DateVariable::setMonthsOffset(int offset) {
    m_monthsOffset = offset;
    update();
}

void DateVariable::setYearsOffset(int offset) {
    m_yearsOffset = offset;
    update();
}

void DateVariable::update() {
    QDateTime target;
    switch(m_type) {
        case Fixed:
            target = m_time;
            break;
        case AutoUpdate:
            target = QDateTime::currentDateTime();
            break;
    }
    target = target.addSecs(m_secsOffset);
    target = target.addDays(m_daysOffset);
    target = target.addMonths(m_monthsOffset);
    target = target.addYears(m_yearsOffset);
    switch (m_displayType) {
        case Custom:
            setValue(target.toString(m_definition));
            break;
        case Time:
            setValue(target.time().toString(Qt::LocalDate));
            break;
        case Date:
            setValue(target.date().toString(Qt::LocalDate));
            break;
    }
}

                    else if (rx.cap(2) == "S")
                        m_secsOffset += multiplier * value;
                }
                pos += rx.matchedLength();
            }
        }
        if (!datePart.isEmpty()) {
            int pos = 0;
            while ((pos = rx.indexIn(datePart, pos)) != -1) {
                value = rx.cap(1).toInt(&valueOk);
                if (valueOk) {
                    if (rx.cap(2) == "Y")
                        m_yearsOffset += multiplier * value;
                    else if (rx.cap(2) == "M")
                        m_monthsOffset += multiplier * value;
                    else if (rx.cap(2) == "D")
                        m_daysOffset += multiplier * value;
                }
                pos += rx.matchedLength();
            }
        }
    }
    update();
}

QWidget *DateVariable::createOptionsWidget() {
    switch(m_type) {
        case Fixed:
            return new FixedDateFormat(this);
    }
    return 0;
}

void DateVariable::setDefinition(const QString &definition) {
    m_definition = definition;
    update();
}

void DateVariable::setSecsOffset(int offset) {
    m_secsOffset = offset;
    update();
}

void DateVariable::setDaysOffset(int offset) {
    m_daysOffset = offset;
    update();
}

void DateVariable::setMonthsOffset(int offset) {
    m_monthsOffset = offset;
    update();
}

void DateVariable::setYearsOffset(int offset) {
    m_yearsOffset = offset;
    update();
}

void DateVariable::update() {
    QDateTime target;
    switch(m_type) {
        case Fixed:
            target = m_time;
            break;
        case AutoUpdate:
            target = QDateTime::currentDateTime();
            break;
    }
    target = target.addSecs(m_secsOffset);
    target = target.addDays(m_daysOffset);
    target = target.addMonths(m_monthsOffset);
    target = target.addYears(m_yearsOffset);
    switch (m_displayType) {
        case Custom:
            setValue(target.toString(m_definition));
            break;
        case Time:
            setValue(target.time().toString(Qt::LocalDate));
            break;
        case Date:
            setValue(target.date().toString(Qt::LocalDate));
            break;
    }
}

                    else if (rx.cap(2) == "M")
                        m_monthsOffset += multiplier * value;
                    else if (rx.cap(2) == "D")
                        m_daysOffset += multiplier * value;
                }
                pos += rx.matchedLength();
            }
        }
    }
    update();
}

QWidget *DateVariable::createOptionsWidget() {
    switch(m_type) {
        case Fixed:
            return new FixedDateFormat(this);
    }
    return 0;
}

void DateVariable::setDefinition(const QString &definition) {
    m_definition = definition;
    update();
}

void DateVariable::setSecsOffset(int offset) {
    m_secsOffset = offset;
    update();
}

void DateVariable::setDaysOffset(int offset) {
    m_daysOffset = offset;
    update();
}

void DateVariable::setMonthsOffset(int offset) {
    m_monthsOffset = offset;
    update();
}

void DateVariable::setYearsOffset(int offset) {
    m_yearsOffset = offset;
    update();
}

void DateVariable::update() {
    QDateTime target;
    switch(m_type) {
        case Fixed:
            target = m_time;
            break;
        case AutoUpdate:
            target = QDateTime::currentDateTime();
            break;
    }
    target = target.addSecs(m_secsOffset);
    target = target.addDays(m_daysOffset);
    target = target.addMonths(m_monthsOffset);
    target = target.addYears(m_yearsOffset);
    switch (m_displayType) {
        case Custom:
            setValue(target.toString(m_definition));
            break;
        case Time:
            setValue(target.time().toString(Qt::LocalDate));
            break;
        case Date:
            setValue(target.date().toString(Qt::LocalDate));
            break;
    }
}

                    else if (rx.cap(2) == "D")
                        m_daysOffset += multiplier * value;
                }
                pos += rx.matchedLength();
            }
        }
    }
    update();
}

QWidget *DateVariable::createOptionsWidget() {
    switch(m_type) {
        case Fixed:
            return new FixedDateFormat(this);
    }
    return 0;
}

void DateVariable::setDefinition(const QString &definition) {
    m_definition = definition;
    update();
}

void DateVariable::setSecsOffset(int offset) {
    m_secsOffset = offset;
    update();
}

void DateVariable::setDaysOffset(int offset) {
    m_daysOffset = offset;
    update();
}

void DateVariable::setMonthsOffset(int offset) {
    m_monthsOffset = offset;
    update();
}

void DateVariable::setYearsOffset(int offset) {
    m_yearsOffset = offset;
    update();
}

void DateVariable::update() {
    QDateTime target;
    switch(m_type) {
        case Fixed:
            target = m_time;
            break;
        case AutoUpdate:
            target = QDateTime::currentDateTime();
            break;
    }
    target = target.addSecs(m_secsOffset);
    target = target.addDays(m_daysOffset);
    target = target.addMonths(m_monthsOffset);
    target = target.addYears(m_yearsOffset);
    switch (m_displayType) {
        case Custom:
            setValue(target.toString(m_definition));
            break;
        case Time:
            setValue(target.time().toString(Qt::LocalDate));
            break;
        case Date:
            setValue(target.date().toString(Qt::LocalDate));
            break;
    }
}

```

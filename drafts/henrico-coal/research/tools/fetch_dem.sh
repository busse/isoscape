#!/bin/bash
# 3DEP dynamic elevation, 1 m, UTM 18N (EPSG:26918), box + 300 m margin, 6 tiles
cd /home/claude/work/lidar
for i in 0 1; do for j in 0 1 2; do
 x0=$((264200+i*2550)); x1=$((x0+2550)); y0=$((4164000+j*2750)); y1=$((y0+2750))
 f=t_${i}_${j}.tif; [ -s $f ] && continue
 curl -s -m 600 -G "https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/exportImage" \
  --data-urlencode "bbox=$x0,$y0,$x1,$y1" --data-urlencode "bboxSR=26918" --data-urlencode "imageSR=26918" \
  --data-urlencode "size=2550,2750" --data-urlencode "format=tiff" --data-urlencode "pixelType=F32" \
  --data-urlencode "noData=-9999" --data-urlencode "interpolation=RSP_BilinearInterpolation" --data-urlencode "f=image" -o $f
 echo "$f $(stat -c %s $f)"
done; done

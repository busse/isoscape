#!/bin/bash
# east extension: x 269300-273550 (3 cols of ~1417 m? use 2 cols 2125 m), y 4164000-4172250
cd /home/claude/work/lidar2
for i in 0 1; do for j in 0 1 2; do
 x0=$((269300+i*2125)); x1=$((x0+2125)); y0=$((4164000+j*2750)); y1=$((y0+2750))
 f=t_${i}_${j}.tif
 for k in 1 2 3 4; do
  [ -s $f ] && [ $(stat -c %s $f) -gt 1000000 ] && break
  curl -s -m 600 -G "https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/exportImage" \
   --data-urlencode "bbox=$x0,$y0,$x1,$y1" --data-urlencode "bboxSR=26918" --data-urlencode "imageSR=26918" \
   --data-urlencode "size=2125,2750" --data-urlencode "format=tiff" --data-urlencode "pixelType=F32" \
   --data-urlencode "noData=-9999" --data-urlencode "interpolation=RSP_BilinearInterpolation" --data-urlencode "f=image" -o $f
  sleep 5
 done
 echo "$f $(stat -c %s $f)"
done; done

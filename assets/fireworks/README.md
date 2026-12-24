# Level-up fireworks sprites

The pixel-art source sheet was generated specifically for Metricon's fictional
Charts segment. The transparent 5-column by 2-row sheet contains two color
families across five animation stages. frame-00.png through frame-04.png
are golden fireworks from launch to fading sparks. frame-05.png through
frame-09.png are the turquoise and magenta variant.

The PNG frames were cropped directly from the source sheet with ImageMagick.
Each PNG is stored in a matching .png.b64 text file for repository transport.
programming_video.py decodes and animates those supplied frames. Keep their
alpha transparency and use nearest-neighbor scaling so the pixel edges stay
crisp.

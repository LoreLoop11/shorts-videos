d=$1
convert $d/hall_bg.png -resize 702x -blur 0x7 $d/hall_blur.png &
convert $d/work.png -resize 702x -blur 0x7 $d/work_blur.png &
convert -size 702x1248 gradient:'#1f62d8'-'#cfeaff' -fill white -draw "fill-opacity .85 ellipse 170,330 120,34 0,360 ellipse 220,300 70,44 0,360 ellipse 540,520 130,36 0,360 ellipse 500,490 70,42 0,360 ellipse 330,760 110,28 0,360 ellipse 120,900 90,22 0,360" -blur 0x2 $d/sky.png &
convert $d/hall_bg.png -resize 1100x -blur 0x3 $d/hall_blur2.png &
wait

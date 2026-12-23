#!/bin/sh
# contact sheet of a model pack: sheet.sh pack out.png [row] [extra query]
node tools/shot.js "/tools/house/view.html?p=$1&row=${3:-4}&yaw=.35&pit=.18$4" $2 ${5:-1200} ${6:-900}

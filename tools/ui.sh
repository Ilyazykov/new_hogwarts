# ui.sh out w,h hash : with the interface
D=$(mktemp -d); "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --user-data-dir=$D --use-angle=metal --enable-gpu --hide-scrollbars --window-size=$2 --virtual-time-budget=9000 --screenshot=$PWD/$1.png "file://$PWD/${4:-index.html}#$3" >/dev/null 2>&1 & P=$!; (sleep 50; pkill -f "$D") & wait $P

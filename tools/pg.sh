# pg.sh in.html out.png w,h
D=$(mktemp -d); "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --user-data-dir=$D --hide-scrollbars --window-size=$3 --screenshot=$PWD/$2 file://$PWD/$1 >/dev/null 2>&1 & P=$!; (sleep 25; pkill -f "$D") & wait $P

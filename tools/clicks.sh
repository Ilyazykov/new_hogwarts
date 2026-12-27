# presses every view button and prints what happened: bash tools/clicks.sh
cat index.html tools/clicktest.txt > lab_clicks.html; D=$(mktemp -d)
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --user-data-dir=$D --use-angle=metal --enable-gpu --window-size=900,500 --enable-logging=stderr --virtual-time-budget=4000 --screenshot=$PWD/r_clicks.png "file://$PWD/lab_clicks.html" 2>&1 | grep -o 'RES .*day"' | tr '|' '\n' & P=$!; (sleep 45; pkill -f "$D") & wait $P

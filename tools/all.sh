# all views, four at a time, then one sheet: bash tools/all.sh (from the root of the repository) -> r_sheet.png
go(){ for v in $1;do bash tools/rv.sh $v ${v#*-};done; }
go "day-lawn winter-north day-green day-hut day-hall day-gate" & go "day-fly day-high day-broom day-yard day-clo day-exit winter-stand" & go "day-stad day-rink day-grot day-wall day-map day-lawns" & go "night-pier night-boat night-dusk night-lake night-near night-west winter-topi night-stat" & wait
cp tools/sheet.html lab_sheet.html; bash tools/pg.sh lab_sheet.html r_sheet.png 2000,1610

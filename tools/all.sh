# all views, four at a time, then one sheet: bash tools/all.sh (from the root of the repository) -> r_sheet.png
go(){ for v in $1;do bash tools/rv.sh $v ${v#*-};done; }
go "day-lawn winter-north day-green day-hut day-hall" & go "day-fly day-high day-broom day-yard day-clo" & go "day-stad day-rink day-grot day-wall day-map" & go "night-pier night-boat night-dusk night-lake night-near day-west" & wait
cp tools/sheet.html lab_sheet.html; bash tools/pg.sh lab_sheet.html r_sheet.png 2000,1380

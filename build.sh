#!/bin/sh
# assembles src/*.part into the single index.html (dev helper; index.html is the deliverable)
cd "$(dirname "$0")/src" || exit 1
B=$(cat burst.txt)
{ sed "s|__BURST__|$B|" head.part; cat cfg_top.part brands.part cfg_bottom.part js.part; } > ../index.html

#!/bin/bash
# Cache the EEBO scans of the lifetime printings (EDITION-RULES 1.4), one folder each.
set -e
W=~/Projects/fgbooks/work/the-bruised-reed
get() { y=$1; s=$2; id=bim_early-english-books-1475-1640_$s; mkdir -p $W/scan-$y/source
  [ -s $W/scan-$y/source/scan-$y.pdf ] || curl -sSL -o $W/scan-$y/source/scan-$y.pdf "https://archive.org/download/$id/$id.pdf"
  echo "$y done $(du -h $W/scan-$y/source/scan-$y.pdf | cut -f1)"; }
get 1630 the-bruised-reed-and-smo_sibbes-richard_1630
get 1631 the-bruised-reede-_sibbes-r_1631
get 1635 the-bruised-reed-and-smo_sibbes-richard_1635
get 1631-3rd the-bruised-reed-and-smo_sibbes-richard_1631
get 1632 the-bruised-reede-and-s_sibbes-richard_1632

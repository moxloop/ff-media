# chosen takes -> v1-v9.mp3; four quick ones slowed 2 to 5% (pitch kept) to match sample B's pace
for p in 1:1 2:1 3:.95 4:.975 5:1 6:.955 7:.95 8:1 9:1; do k=${p%%:*}; r=${p##*:}
if [ $r = 1 ]; then cp takes/s$k.mp3 v$k.mp3; else ffmpeg -v error -y -i takes/s$k.mp3 -af rubberband=tempo=$r:pitchq=quality:formant=preserved -b:a 192k v$k.mp3 || ffmpeg -v error -y -i takes/s$k.mp3 -af atempo=$r -b:a 192k v$k.mp3; fi; done

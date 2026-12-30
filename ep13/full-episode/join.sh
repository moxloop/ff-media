printf "file mA.mp4\nfile mB.mp4\n" > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -f f32le -ar 48000 -ac 2 -i final.f32 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart E13_full_episode.mp4

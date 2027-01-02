# joins the approved first 3 minutes (mA, mB: unchanged frames) and the rest (mC, mD) with the sound; one light encode keeps the file under the file host's 100 MB limit
printf "file mA.mp4\nfile mB.mp4\nfile mC.mp4\nfile mD.mp4\n" > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -f f32le -ar 48000 -ac 2 -i final.f32 -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 192k -movflags +faststart E16_full_episode.mp4

"""Makes the cover the first picture of a film: for Instagram through vidIQ, which can't choose a cover there (Instagram then shows picture 0).
  python3 ig_cover.py <film>.mp4 <cover>.jpg <out>.mp4        about 3 minutes; the sound and the length stay as they are, one thirtieth of a second shows the cover"""
import subprocess, sys
film, cover, out = sys.argv[1:4]
size = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', film]).decode().strip().split(',')
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', film, '-i', cover, '-filter_complex', f'[1]scale={size[0]}:{size[1]}[c];[0][c]overlay=0:0:enable=\'eq(n,0)\':eof_action=repeat,format=yuv420p[v]', '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', '-c:a', 'copy', '-movflags', '+faststart', out], check=True)
print(out, subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size', '-of', 'csv=p=0', out]).decode().strip())

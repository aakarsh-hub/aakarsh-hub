"""Makes the cover the first picture of a film: for Instagram through vidIQ, which can't choose a cover there (Instagram then shows picture 0).
  python3 ig_cover.py <film>.mp4 <cover>.jpg <out>.mp4
Only the first shot is encoded again, with the film's own settings; everything after it is copied bit by bit. So it takes seconds, the picture doesn't lose anything
and the copy stays as small as the film: vidIQ and Buffer refuse more than 100 MB for Instagram (31 Dec 2026: the old way made 122 MB out of 64).  Sound and length stay as they are."""
import os, subprocess, sys, tempfile

LIMIT = 100 * 1024 * 1024 * .97      # room for the AI mark
COLOR = ['-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709']


def ff(*a): subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', *a], check=True)
def probe(f, *a): return subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', *a, '-of', 'csv=p=0', f]).decode().split()
def one(f, what): return probe(f, '-show_entries', f'stream={what}')[0].strip(',')
def pictures(f, start=0): return subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f, '-map', '0:v', '-vf', f'select=gte(n\\,{start})', '-fps_mode', 'passthrough', '-f', 'md5', '-']).decode().strip()


def main(film, cover, out):
    w, h = one(film, 'width'), one(film, 'height'); fps = eval(one(film, 'r_frame_rate')); total = int(one(film, 'nb_frames')); scale = one(film, 'time_base').split('/')[1]
    keys = [float(x.strip(',')) for x in probe(film, '-skip_frame', 'nokey', '-show_entries', 'frame=pts_time')]; n0 = round(keys[1] * fps) if len(keys) > 1 else total
    lay = f'[1]scale={w}:{h}:out_color_matrix=bt709:out_range=tv,format=yuv420p[c];[0][c]overlay=0:0:enable=\'eq(n,0)\':eof_action=repeat:format=yuv420'
    with tempfile.TemporaryDirectory(dir=os.path.dirname(os.path.abspath(out))) as d:
        a, lst = os.path.join(d, 'a.mp4'), os.path.join(d, 'list.txt'); ok = False
        if n0 < total:
            ff('-i', film, '-i', cover, '-filter_complex', f'{lay},trim=end_frame={n0},format=yuv420p[v]', '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '18', '-preset', 'slow', '-maxrate', '9M', '-bufsize', '18M', *COLOR, '-video_track_timescale', scale, a)
            ff('-i', film, '-map', '0:v', '-c', 'copy', '-f', 'segment', '-segment_frames', str(n0), '-reset_timestamps', '1', '-segment_format', 'mp4', '-segment_format_options', f'video_track_timescale={scale}', os.path.join(d, 'p%d.mp4'))
            head = lambda f: subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=extradata_hash', '-show_data_hash', 'sha256', '-of', 'csv=p=0', f])
            if head(a) == head(film) and int(one(a, 'nb_frames')) == n0:
                open(lst, 'w').write(f"file '{a}'\nfile '{os.path.join(d, 'p1.mp4')}'\n")
                ff('-f', 'concat', '-safe', '0', '-i', lst, '-i', film, '-map', '0:v', '-map', '1:a', '-c', 'copy', '-video_track_timescale', scale, '-movflags', '+faststart', out)
                ok = int(one(out, 'nb_frames')) == total and pictures(out, n0) == pictures(film, n0)
        if not ok:                                               # another encoder made the film: encode all of it, never above the limit
            sec = total / fps; rate = int(min(9e6, LIMIT * 8 / sec - 256e3)); print('  the first shot does not fit to the rest: encoding the whole film')
            ff('-i', film, '-i', cover, '-filter_complex', f'{lay},format=yuv420p[v]', '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'slow', '-maxrate', str(rate), '-bufsize', str(2 * rate), *COLOR, '-c:a', 'copy', '-movflags', '+faststart', out)
    size = os.path.getsize(out); print(f'{out}: {size / 1048576:.1f} MB, {one(out, "nb_frames")} pictures (film: {total}), first shot {n0 / fps:.1f} s' + ('' if size < LIMIT else '  TOO BIG for Instagram'))
    return 0 if size < LIMIT and int(one(out, 'nb_frames')) == total else 1


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:4]))

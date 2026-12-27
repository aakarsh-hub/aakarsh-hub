# 27 Dec batch: moves a picture and its clip down (mirrored top), so the big title doesn't cover the thing or Nev's face.
import subprocess, sys
from PIL import Image, ImageOps
def down(name, k, mode="reflect"):          # k in picture pixels (1152x2048)
    im = Image.open(f"img/{name}.jpg").convert("RGB"); W, H = im.size
    top = ImageOps.flip(im.crop((0, 0, W, k))) if mode == "reflect" else im.crop((0, 0, W, 2)).resize((W, k))
    o = Image.new("RGB", (W, H)); o.paste(top, (0, 0)); o.paste(im.crop((0, 0, W, H - k)), (0, k)); o.save(f"img/{name}_d.jpg", quality=93)
    f = f"[0:v]scale={W}:{H}:flags=lanczos,split[a][b];" + (f"[a]crop={W}:{k}:0:0,vflip[t];" if mode == "reflect" else f"[a]crop={W}:2:0:0,scale={W}:{k}[t];") + f"[b]crop={W}:{H-k}:0:0[m];[t][m]vstack[v]"
    subprocess.run(["ffmpeg","-y","-v","error","-i",f"clips/{name}.mp4","-filter_complex",f,"-map","[v]","-an","-c:v","libx264","-crf","16","-preset","fast",f"clips/{name}_d.mp4"],check=True)
if __name__ == "__main__":
    down("pm_door", 220, "edge"); down("br_cloud", 270); down("bt_thermostat", 110)

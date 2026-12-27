# 27 Dec batch: engine that spins (from the still), re-timed pieces of the clips, one clip file per line of the floor story.
import numpy as np, subprocess, os, sys
from PIL import Image
from scipy.ndimage import map_coordinates
def ff(*a): subprocess.run(["ffmpeg","-y","-v","error",*a],check=True)
def spin(out, secs, w0, w1, b0, b1, fps=30):
    im=np.asarray(Image.open("img/pm_engine.jpg").convert("RGB")).astype(np.float32); H,W,_=im.shape
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    def polar(cx,cy,r):
        d=np.hypot(xx-cx,yy-cy); m=np.clip((r-d)/5,0,1); y0,y1,x0,x1=int(cy-r-6),int(cy+r+7),int(cx-r-6),int(cx+r+7)
        return d[y0:y1,x0:x1],np.arctan2(yy-cy,xx-cx)[y0:y1,x0:x1],m[y0:y1,x0:x1,None],(y0,y1,x0,x1)
    def tab(cx,cy,r):
        A=1440; th=np.linspace(-np.pi,np.pi,A,endpoint=False); R=np.arange(int(r)+8)
        X=cx+np.outer(R,np.cos(th)); Y=cy+np.outer(R,np.sin(th))
        return np.stack([map_coordinates(im[...,c],[Y,X],order=1,mode="nearest") for c in range(3)],-1)
    fan=(565,853,430); hub=(570,846,206); F=tab(*fan); S=tab(*hub); pf=polar(*fan); ph=polar(*hub)
    p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(fps),"-i","-","-c:v","libx264","-crf","17","-preset","veryfast","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE)
    ang=0.; n=int(secs*fps)
    def blur(T,w):
        w=max(1,int(w)); 
        if w==1: return T
        c=np.cumsum(np.concatenate([T[:,-w:],T],1),1); return (c[:,w:]-c[:,:-w])/w
    def put(f,T,P):
        d,a,m,(y0,y1,x0,x1)=P; g=np.stack([map_coordinates(T[...,c],[d,((a-ang+np.pi)%(2*np.pi))/(2*np.pi)*1440],order=1,mode="grid-wrap") for c in range(3)],-1)
        f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-m)+g*m
    for i in range(n):
        k=i/max(1,n-1); w=w0+(w1-w0)*k; b=b0+(b1-b0)*k; ang+=w/fps*2*np.pi
        f=im.copy(); put(f,blur(F,min(1300,b*3.2)),pf); put(f,blur(S,b),ph); p.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
def seg(src,out,a,b,T,crop=None,rev=False,extra=""):
    """seconds a..b of src stretched to T seconds, crop=(x,y,w) in 768x1344 pixels (9:16)"""
    v=f"trim={a}:{b},setpts=PTS-STARTPTS"
    if rev: v+=",reverse"
    if crop: x,y,w=crop; v+=f",crop={w}:{int(w*16/9)//2*2}:{x}:{y}"
    r=T/(b-a); v+=f",setpts={r:.4f}*PTS"+(",minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1" if r>1.12 else ",fps=30")+extra+",scale=1152:2048:flags=lanczos,tpad=stop_mode=clone:stop_duration=0.4"
    ff("-i",src,"-vf",v,"-an","-c:v","libx264","-crf","17","-preset","veryfast","-pix_fmt","yuv420p",out)

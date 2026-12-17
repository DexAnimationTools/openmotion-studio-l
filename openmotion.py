"""Render a simple animated educational title card as an MP4."""
import argparse
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import imageio.v2 as imageio

def render(output, title, seconds=4, fps=30):
    w, h = 720, 1280
    font = ImageFont.truetype('DejaVuSans.ttf', 32)
    with imageio.get_writer(output, fps=fps, codec='libx264', macro_block_size=8) as writer:
        for i in range(round(seconds*fps)):
            t = i/fps
            im = Image.new('RGB', (w,h), '#101b32')
            d = ImageDraw.Draw(im)
            d.text((w//2, 220), title, font=font, anchor='mm', fill='white')
            x = w//2 + 110*math.sin(t*2)
            y = 650 - 100*abs(math.sin(t*3))
            d.ellipse((x-90, 760, x+90, 780), fill='#25334a')
            d.rounded_rectangle((x-65,y,x+65,y+110), radius=35, fill='#55c7b9')
            d.ellipse((x-75,y-120,x+75,y+30), fill='#f5ce67')
            for dx in (-25,25):
                d.ellipse((x+dx-8,y-65,x+dx+8,y-49), fill='#101b32')
            d.arc((x-22,y-45,x+22,y-15),0,180,fill='#101b32',width=4)
            writer.append_data(np.asarray(im))

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', default='demo.mp4')
    p.add_argument('--title', default='Motion makes learning fun')
    p.add_argument('--seconds', type=float, default=4)
    args = p.parse_args()
    if not 0 < args.seconds <= 60:
        p.error('seconds must be greater than 0 and at most 60')
    render(args.output, args.title, args.seconds)

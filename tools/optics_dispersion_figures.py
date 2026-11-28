#!/usr/bin/env python3
"""Trace illustrative prism/drop rays and compare one red beam's wavelengths."""
from html import escape
from math import cos, radians, sin, sqrt
import os
from pathlib import Path
from tempfile import gettempdir

ROOT=Path(__file__).resolve().parents[1]
ASSETS=ROOT/'assets/optics-notes'
COLORS={'red':'#bf3434','violet':'#7040ad','orange':'#b24c20','teal':'#086b72'}


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def refract(direction, opposing_normal, n_from, n_to):
    ratio=n_from/n_to
    ci=-dot(direction,opposing_normal)
    discriminant=1-ratio*ratio*(1-ci*ci)
    if discriminant<0:
        raise ValueError('Selected ray has no propagating transmitted direction')
    return tuple(ratio*direction[i]+(ratio*ci-sqrt(discriminant))*opposing_normal[i] for i in (0,1))


def line(points, color, arrow=False, width=2.7, dashed=False):
    d='M'+'L'.join(f'{x:.3f} {y:.3f}' for x,y in points)
    stroke=COLORS.get(color,color)
    extra=f' marker-end="url(#{color})"' if arrow else ''
    if dashed: extra+=' stroke-dasharray="7 5"'
    return f'<path d="{d}" stroke="{stroke}" stroke-width="{width}" fill="none"{extra}/>'


def arrow(start,end,color):
    a=tuple(start[i]+.38*(end[i]-start[i]) for i in (0,1))
    b=tuple(start[i]+.60*(end[i]-start[i]) for i in (0,1))
    return line([a,b],color,True)


def start(title,description,width=960,height=560):
    markers=''.join(f'<marker id="{name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 10 5 0 10Z" fill="{color}"/></marker>' for name,color in COLORS.items())
    return [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>
<defs>{markers}<style>text{{font-family:Arial,Helvetica,sans-serif;font-size:20px;fill:#203440}}.title{{font-size:26px;font-weight:700;fill:#075d64}}.small{{font-size:17px}}.label{{font-weight:700}}</style></defs>
<rect width="{width}" height="{height}" fill="#fff"/>
<text x="26" y="42" class="title">{escape(title)}</text>''']


def prism_ray(n):
    apex=(430.,130.)
    entry=(350.,130+80*sqrt(3))
    incoming=(cos(radians(-20)),sin(radians(-20)))
    inward=(cos(radians(30)),sin(radians(30)))
    inside=refract(incoming,tuple(-x for x in inward),1.,n)
    outward=(cos(radians(30)),-sin(radians(30)))
    distance=dot(tuple(apex[i]-entry[i] for i in (0,1)),outward)/dot(inside,outward)
    exit=tuple(entry[i]+distance*inside[i] for i in (0,1))
    outgoing=refract(inside,tuple(-x for x in outward),n,1.)
    return entry,inside,exit,outgoing


def build_prism():
    svg=start('A prism separates colours already in white light',
              'White light enters a triangular glass prism. Representative red and violet '
              'paths are traced with Snell law using illustrative indices 1.51 and 1.53. '
              'Violet is deflected farther toward the base. Intermediate colours are omitted.')
    svg += ['<rect x="12" y="61" width="936" height="486" rx="12" fill="none" stroke="#cadbdd" stroke-width="2"/>',
            '<path d="M430 130L260 424.449L600 424.449Z" fill="#edf6f8" stroke="#086b72" stroke-width="2"/>',
            '<text x="387" y="380" class="label">Glass prism</text>',
            '<text x="52" y="400">Incoming white light</text>']
    entry=prism_ray(1.51)[0]
    source=(entry[0]-260*cos(radians(-20)),entry[1]-260*sin(radians(-20)))
    svg += [line([source,entry],'#647a84',width=9),line([source,entry],'#fff',width=5)]
    for n,color in ((1.51,'red'),(1.53,'violet')):
        p,d,q,out=prism_ray(n)
        end=(880.,q[1]+(880-q[0])*out[1]/out[0])
        svg += [line([p,q,end],color),arrow(q,end,color)]
    for n,color,leader_y in ((1.51,'red',295),(1.53,'violet',425)):
        _,_,q,out=prism_ray(n)
        target=(800.,q[1]+(800-q[0])*out[1]/out[0])
        svg.append(line([(770.,leader_y),target],color,width=1.2))
    svg += [f'<text x="670" y="284" style="fill:{COLORS["red"]}">Red: less deflection</text>',
            f'<text x="670" y="444" style="fill:{COLORS["violet"]}">Violet: more deflection</text>',
            '<text x="40" y="488" class="small">Only two representative colours are shown; white light contains the colours between them.</text>',
            '<text x="40" y="522" class="small">Illustrative glass indices: n(red) = 1.51; n(violet) = 1.53. Paths calculated from Snell’s law.</text>',
            '</svg>']
    (ASSETS/'prism-dispersion-rays.svg').write_text('\n'.join(svg)+'\n')


def drop_path(impact,reflections,n=1.33):
    point=(-sqrt(1-impact*impact),impact)
    direction=refract((1.,0.),point,1.,n)
    points=[point]
    for step in range(reflections+1):
        distance=-2*dot(point,direction)
        point=tuple(point[i]+distance*direction[i] for i in (0,1))
        points.append(point)
        if step<reflections:
            projection=dot(direction,point)
            direction=tuple(direction[i]-2*projection*point[i] for i in (0,1))
    outgoing=refract(direction,tuple(-x for x in point),n,1.)
    return points,outgoing


def build_rainbow():
    svg=start('Primary and secondary rainbows: count the reflections',
              'Two representative rays through spherical drops of water with index 1.33. '
              'The primary ray refracts on entry, reflects once, then refracts on exit. '
              'The secondary ray reflects twice before exiting. Colour splitting is omitted '
              'in the paths. Edge labels show red outside violet inside for the primary, '
              'and violet outside red inside for the secondary.',1000,600)
    for index,(name,impact,count) in enumerate((('Primary',-.86,1),('Secondary',.95,2))):
        left=14+494*index
        centre=(left+245,260.)
        points,outgoing=drop_path(impact,count)
        mapped=[(centre[0]+100*p[0],centre[1]+100*p[1]) for p in points]
        source=(left+24,mapped[0][1])
        end=tuple(mapped[-1][i]+130*outgoing[i] for i in (0,1))
        svg += [f'<rect x="{left}" y="64" width="480" height="500" rx="12" fill="none" stroke="#cadbdd" stroke-width="2"/>',
                f'<text x="{left+18}" y="99" class="title">{name}: {count} internal reflection'+('s' if count>1 else '')+'</text>',
                f'<circle cx="{centre[0]}" cy="{centre[1]}" r="100" fill="#edf6f8" stroke="#086b72" stroke-width="2"/>',
                line([source,*mapped,end],'orange'),arrow(source,mapped[0],'orange'),arrow(mapped[-1],end,'orange'),
                f'<text x="{left+24}" y="{mapped[0][1]+(-22 if count==1 else 32):.1f}" class="small">Sunlight →</text>']
        for j,(a,b) in enumerate(zip(mapped,mapped[1:])):
            svg.append(arrow(a,b,'orange'))
        for j,(p,xy) in enumerate(zip(points,mapped),1):
            x,y=xy[0]+24*p[0],xy[1]+24*p[1]
            svg += [f'<circle cx="{x:.2f}" cy="{y:.2f}" r="12" fill="#fff" stroke="#647a84"/>',
                    f'<text x="{x:.2f}" y="{y+6:.2f}" text-anchor="middle" class="small">{j}</text>']
        svg += [f'<text x="{left+25}" y="465" class="small">'+('1 Enter · 2 Reflect · 3 Exit' if count==1 else '1 Enter · 2–3 Reflect · 4 Exit')+'</text>']
        for x,color,label in ((left+25,'red' if count==1 else 'violet','Outer edge'),
                              (left+250,'violet' if count==1 else 'red','Inner edge')):
            name_color=color.capitalize()
            svg += [f'<rect x="{x}" y="499" width="15" height="15" fill="{COLORS[color]}"/>',
                    f'<text x="{x+24}" y="512" class="small">{label}: {name_color}</text>']
    svg += ['<text x="24" y="589" class="small">Representative ray paths; colour splitting and other escaping light are omitted.</text>','</svg>']
    (ASSETS/'rainbow-reflection-paths.svg').write_text('\n'.join(svg)+'\n')


def build_wavelength_graph():
    os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'tmp/notes-matplotlib'))
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    with plt.rc_context({'svg.fonttype':'none','svg.hashsalt':'physics11-red-wavelength',
                         'font.family':'DejaVu Sans','font.size':14,'text.color':'#203440'}):
        fig,ax=plt.subplots(figsize=(9.6,5.2))
        fig.subplots_adjust(left=.24,right=.95,bottom=.23,top=.71)
        fig.suptitle('Same red light: shorter wavelength in water',x=.52,y=.96,
                     fontsize=17,fontweight='bold',color='#075d64')
        fig.text(.52,.85,'Frequency stays fixed: f ≈ 4.62 × 10¹⁴ Hz',ha='center',fontsize=14)
        labels=('Air: n ≈ 1.00','Water: n = 1.33');values=(650.,650/1.33)
        ax.barh([1,0],values,height=.42,color=COLORS['red'])
        ax.set(yticks=[1,0],yticklabels=labels,xlim=(0,750),ylim=(-.55,1.55),xlabel='Wavelength in that medium (nm)')
        for y,value in zip([1,0],values):
            ax.text(value+12,y,f'{value:.0f} nm',va='center',fontsize=14)
        ax.grid(axis='x',alpha=.18);ax.set_axisbelow(True)
        ax.spines[['top','right']].set_visible(False)
        fig.text(.24,.075,'Both bars describe the same beam; the red colour is unchanged.',fontsize=12)
        fig.text(.24,.025,'Calculated from the example: λ(water) ≈ 650 nm / 1.33.',fontsize=11,color='#526875')
        fig.savefig(ASSETS/'wavelength-in-media.svg',format='svg',metadata={'Date':None})
        fig.savefig(Path(gettempdir())/'physics11-wavelength-in-media.png',dpi=140)
        plt.close(fig)


def build_dispersion_figures():
    ASSETS.mkdir(exist_ok=True)
    build_prism();build_rainbow();build_wavelength_graph()
    print('Built prism dispersion, rainbow reflection paths, and wavelength comparison.')


if __name__=='__main__':
    build_dispersion_figures()

#!/usr/bin/env python3
"""Trace illustrative prism/drop rays and compare one red beam's wavelengths."""
from html import escape
from math import cos, radians, sin, sqrt, tan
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


def prism_entry_detail(rays):
    entry=(156.,169.)
    source=(80.,entry[1]+(entry[0]-80)*tan(radians(20)))
    detail=['<rect x="35" y="76" width="327" height="160" rx="10" fill="#fff" stroke="#cadbdd" stroke-width="2"/>',
            '<path d="M176.8 133H348V209H132.9Z" fill="#edf6f8"/>',
            '<path d="M176.8 133L132.9 209" stroke="#086b72" stroke-width="2"/>',
            '<text x="51" y="106" class="label">First surface</text>',
            '<text x="51" y="226" class="small">Ray separation exaggerated</text>',
            line([source,entry],'#647a84',width=9),line([source,entry],'#fff',width=5)]
    slopes=[inside[1]/inside[0] for _,(_,inside,_,_) in rays]
    mean_slope=sum(slopes)/len(slopes)
    for (color,_),slope in zip(rays,slopes):
        # Spread the rays about their mean direction while keeping one entry point.
        shown_slope=mean_slope+32*(slope-mean_slope)
        end=(276.,entry[1]+(276-entry[0])*shown_slope)
        detail += [line([entry,end],color),arrow(entry,end,color),
                   f'<text x="286" y="{end[1]+6:.1f}" class="small label" style="fill:{COLORS[color]}">{color.capitalize()}</text>']
    return detail


def build_prism():
    svg=start('A prism separates colours already in white light',
              'White light enters a triangular glass prism. Representative red and violet '
              'paths are traced with Snell’s law using illustrative indices 1.51 and 1.53. '
              'An inset exaggerates the small split as the rays enter at the same point. '
              'Violet bends farther toward the base. Intermediate colours are omitted.')
    svg += ['<rect x="12" y="61" width="936" height="486" rx="12" fill="none" stroke="#cadbdd" stroke-width="2"/>',
            '<path d="M430 130L260 424.449L600 424.449Z" fill="#edf6f8" stroke="#086b72" stroke-width="2"/>',
            '<text x="387" y="380" class="label">Glass prism</text>',
            '<text x="52" y="400">Incoming white light</text>']
    rays=[(color,prism_ray(n)) for color,n in (('red',1.51),('violet',1.53))]
    entry=rays[0][1][0]
    source=(entry[0]-260*cos(radians(-20)),entry[1]-260*sin(radians(-20)))
    svg += [line([source,entry],'#647a84',width=9),line([source,entry],'#fff',width=5)]
    for color,(p,_,q,out) in rays:
        end=(880.,q[1]+(880-q[0])*out[1]/out[0])
        svg += [line([p,q,end],color),arrow(q,end,color)]
    for (color,(_,_,q,out)),leader_y in zip(rays,(295,425)):
        target=(800.,q[1]+(800-q[0])*out[1]/out[0])
        svg.append(line([(770.,leader_y),target],color,width=1.2))
    svg += [line([(320.,236.),(343.,257.)],'#647a84',width=1.5),
            f'<circle cx="{entry[0]:.3f}" cy="{entry[1]:.3f}" r="13" fill="none" stroke="#647a84" stroke-width="1.5"/>']
    svg += prism_entry_detail(rays)
    svg += [f'<text x="670" y="284" style="fill:{COLORS["red"]}">Red: less deflection</text>',
            f'<text x="670" y="444" style="fill:{COLORS["violet"]}">Violet: more deflection</text>',
            '<text x="40" y="488" class="small">Only two representative colours are shown; white light contains the colours between them.</text>',
            '<text x="40" y="522" class="small">Illustrative glass indices: n(red) = 1.51; n(violet) = 1.53. Paths calculated from Snell’s law.</text>',
            '</svg>']
    (ASSETS/'prism-dispersion-rays.svg').write_text('\n'.join(svg)+'\n')


def drop_path(impact,reflections,n):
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
    svg=start('How raindrops separate red and violet',
              'In each spherical drop, red and violet enter in the same white beam and bend '
              'by slightly different amounts. Follow both coloured rays from the shared entry '
              'point to one internal reflection in the primary panel or two in the secondary. '
              'The rays refract again on exit and travel in different directions. Red is on '
              'the outer edge of the primary bow, while violet is on the outer edge of the secondary.',1000,628)
    radius=124
    colours=(('red',1.331),('violet',1.342))
    panels=(('Primary',-.86,1,275,249,(196,154)),
            ('Secondary',.95,2,294,257,(145,162)))
    for index,(name,impact,count,cx,cy,lengths) in enumerate(panels):
        left=14+494*index
        centre=(left+cx,cy)
        entry=(centre[0]-radius*sqrt(1-impact*impact),centre[1]+radius*impact)
        source=(left+24,entry[1])
        svg += [f'<rect x="{left}" y="64" width="480" height="518" rx="12" fill="none" stroke="#cadbdd" stroke-width="2"/>',
                f'<text x="{left+18}" y="99" class="title">{name}: {count} internal reflection'+('s' if count>1 else '')+'</text>',
                f'<circle cx="{centre[0]}" cy="{centre[1]}" r="{radius}" fill="#edf6f8" stroke="#086b72" stroke-width="2"/>',
                line([source,entry],'#647a84',width=9),line([source,entry],'#fff',width=5),
                f'<text x="{left+24}" y="{entry[1]+(-20 if count==1 else 29):.1f}" class="small">White sunlight →</text>']
        paths=[]
        for (color,n),length in zip(colours,lengths):
            points,outgoing=drop_path(impact,count,n)
            paths.append(points)
            mapped=[(centre[0]+radius*x,centre[1]+radius*y) for x,y in points]
            end=tuple(mapped[-1][i]+length*outgoing[i] for i in (0,1))
            svg += [line([*mapped,end],color,True,width=2.5),
                    f'<text x="{end[0]-11:.1f}" y="{end[1]+5:.1f}" text-anchor="end" class="label" style="fill:{COLORS[color]}">{color.capitalize()}</text>']
        for j,((rx,ry),(vx,vy)) in enumerate(zip(*paths),1):
            x=centre[0]+(radius+21)*(rx+vx)/2
            y=centre[1]+(radius+21)*(ry+vy)/2
            svg += [f'<circle cx="{x:.2f}" cy="{y:.2f}" r="12" fill="#fff" stroke="#647a84"/>',
                    f'<text x="{x:.2f}" y="{y+6:.2f}" text-anchor="middle" class="small">{j}</text>']
        svg += [f'<text x="{left+25}" y="536" class="small">'+('1 Enter · 2 Reflect · 3 Exit' if count==1 else '1 Enter · 2–3 Reflect · 4 Exit')+'</text>']
        for x,color,label in ((left+25,'red' if count==1 else 'violet','Outer edge'),
                              (left+250,'violet' if count==1 else 'red','Inner edge')):
            name_color=color.capitalize()
            svg += [f'<rect x="{x}" y="553" width="15" height="15" fill="{COLORS[color]}"/>',
                    f'<text x="{x+24}" y="566" class="small">{label} · {name_color}</text>']
    svg += ['<text x="24" y="611" class="small">Water indices used · 1.331 for red and 1.342 for violet. Two colours are shown.</text>','</svg>']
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

#!/usr/bin/env python3
"""Question-setup SVGs for all twelve examples in the optional relativity notes.

Only given values appear. Schematic sizes and arrow lengths are not measurements.
"""
from relativity_figures import BLUE, GREY, TEAL, dot, line, save, text


def ship(x, y, width=170):
    """Right-facing ship, with no exhaust implying acceleration."""
    return (f'<g transform="translate({x} {y}) scale({width / 170})">'
            f'<path d="M0 12H115Q140 12 170 38Q140 64 115 64H0L14 38Z" '
            f'fill="#edf6f4" stroke="{TEAL}" stroke-width="3"/>'
            f'<path d="M25 12 10 0H60L80 12M25 64 10 76H60L80 64" '
            f'fill="#edf6f4" stroke="{TEAL}" stroke-width="3"/>'
            f'<circle cx="115" cy="38" r="13" fill="white" stroke="{TEAL}" stroke-width="3"/>'
            '</g>')


def earth(x, y, radius=29):
    return (f'<circle cx="{x}" cy="{y}" r="{radius}" fill="#e9f2ff" stroke="{BLUE}" stroke-width="3"/>'
            f'<path d="M{x-radius*.7} {y-radius*.3}q{radius*.7} {-radius*.5} {radius*.9} {radius*.2}'
            f'l{-radius*.35} {radius*.45}l{radius*.4} {radius*.4}" fill="none" stroke="{TEAL}" stroke-width="6"/>')


def clock(x, y, label):
    # A blank face avoids inventing a start time or extra measured interval.
    return (f'<circle cx="{x}" cy="{y}" r="40" fill="white" stroke="{TEAL}" stroke-width="3"/>'
            + text(x, y+7, label, 22, 'middle'))


def ruler(x, y, width):
    s = (f'<rect x="{x}" y="{y}" width="{width}" height="30" rx="3" '
         f'fill="#fff4d7" stroke="{GREY}" stroke-width="2"/>')
    for i in range(11):
        s += line(x+width*i/10, y, x+width*i/10, y+(16 if i % 5 == 0 else 8), GREY)
    return s


def dimension(x1, x2, y, label):
    return (line(x1, y-10, x1, y+10, GREY) + line(x2, y-10, x2, y+10, GREY)
            + line(x1, y, x2, y, GREY) + text((x1+x2)/2, y+29, label, 21, 'middle'))


def build_example_figures():
    save('example-boat', 'Boat in a current: name each frame',
         EXAMPLE_FIGURES[0][2], 425, [
             text(24, 77, 'Riverbank / Earth frame · downstream is +x →', 21),
             '<rect x="24" y="100" width="632" height="165" rx="12" fill="#e9f2ff"/>',
             '<path d="M120 160H300L275 202H145Z" fill="#edf6f4" stroke="#086b72" stroke-width="3"/>',
             '<path d="M164 160V125H239L270 160" fill="white" stroke="#086b72" stroke-width="3"/>',
             line(320, 170, 570, 170, arrow=True), text(326, 144, 'Boat / water: +10 km/h', 20),
             line(100, 238, 230, 238, arrow=True), text(264, 245, 'Water / Earth: +5.0 km/h', 20),
             line(50, 292, 620, 292, GREY), text(24, 331, 'Find: boat / Earth velocity = ?'),
             text(24, 369, 'Find: riverbank / boat velocity = ?'),
             text(24, 405, 'Arrows show direction; labels specify the measuring frame.', 19),
         ])
    save('example-headlight', 'A headlight, two inertial observers',
         EXAMPLE_FIGURES[1][2], 440, [
             text(24, 78, 'Earth frame: ship moves at 0.50c →'),
             earth(72, 186), text(72, 244, 'Earth observer', 19, 'middle'),
             ship(205, 145), line(380, 183, 610, 183, arrow=True),
             text(490, 156, 'Light in vacuum →', 20, 'middle'),
             text(24, 302, 'Pilot measures beam speed = ?'),
             text(24, 343, 'Earth observer measures beam speed = ?'),
             text(24, 396, 'Each speed is measured with that frame’s rulers and clocks.', 20),
         ])
    save('example-flashes', 'Two lamps beside a passing train',
         EXAMPLE_FIGURES[2][2], 440, [
             text(24, 78, 'Platform frame: both lamps emit at the same time', 21),
             line(70, 177, 610, 177, GREY),
             line(100, 134, 100, 177, GREY), line(565, 134, 565, 177, GREY),
             dot(100, 134), dot(565, 134),
             text(100, 116, 'Lamp A', 21, 'middle'), text(565, 116, 'Lamp B', 21, 'middle'),
             text(100, 210, 'Same emission time', 19),
             '<rect x="185" y="255" width="300" height="62" rx="10" fill="#edf6f4" stroke="#086b72" stroke-width="3"/>',
             '<path d="M220 266H270V293H220ZM310 266H360V293H310ZM400 266H450V293H400Z" fill="white" stroke="#086b72" stroke-width="2"/>',
             dot(235, 323), dot(435, 323), line(490, 282, 610, 282, arrow=True),
             text(333, 242, 'Train moving toward B', 20, 'middle'),
             text(24, 374, 'Train frame: which lamp emits first?'),
             text(24, 414, 'Compare emission times after correcting for light travel.', 20),
         ])
    save('example-light-tick', 'One light-clock tick aboard the ship',
         EXAMPLE_FIGURES[3][2], 420, [
             text(24, 78, 'Ship speed relative to outside frame: 0.80c →', 21),
             line(115, 135, 255, 135, GREY), line(115, 270, 255, 270, GREY),
             line(169, 266, 169, 139, arrow=True), line(201, 139, 201, 266, arrow=True),
             text(300, 165, 'Top mirror'), text(300, 245, 'Bottom mirror'),
             text(300, 205, 'Light goes up and returns', 20),
             text(24, 320, 'Ship clock: Δτ = 3.0 ns per full round trip'),
             text(24, 360, 'Find: γ = ?   and outside-frame Δt = ?'),
             text(24, 397, 'Start and end occur at the same mirror in the ship frame.', 20),
         ])
    save('example-one-hour', 'Two ticks on a moving clock',
         EXAMPLE_FIGURES[4][2], 430, [
             text(24, 78, 'Clock speed relative to outside frame: 0.500c →', 21),
             clock(150, 180, 'Tick 1'), clock(525, 180, 'Tick 2'),
             line(215, 180, 460, 180, arrow=True),
             text(340, 232, 'The same onboard clock at two events', 20, 'middle'),
             text(24, 288, 'Onboard elapsed time: Δτ = 1 h'),
             text(24, 330, 'Outside elapsed time: Δt = ?'),
             text(24, 372, 'Difference between the intervals: Δt − Δτ = ?'),
             text(24, 410, 'Tick positions differ in the outside frame.', 20),
         ])
    save('example-muon', 'A muon travelling toward the ground',
         EXAMPLE_FIGURES[5][2], 470, [
             text(24, 77, 'Earth frame', 23), text(370, 77, 'Muon frame', 23),
             dot(125, 132), text(145, 139, 'Muon'),
             line(125, 158, 125, 277, arrow=True), text(24, 309, 'Downward speed: 0.998c', 19),
             line(35, 337, 305, 337, GREY), text(35, 365, 'Ground'),
             line(285, 132, 285, 337, GREY), text(158, 248, '7.0 km', 20),
             dot(470, 132), text(490, 139, 'At rest'),
             line(375, 337, 645, 337, GREY), line(470, 310, 470, 192, arrow=True),
             text(386, 368, 'Ground approaches at 0.998c', 19),
             text(510, 252, 'Distance?', 20),
             text(24, 410, 'Given: proper mean lifetime = 2.0 μs'),
             text(24, 448, 'Find: Earth mean lifetime, mean travel distance, and muon-frame gap.', 18),
         ])
    save('example-metre-stick', 'A metre stick passing lengthwise',
         EXAMPLE_FIGURES[6][2], 430, [
             text(24, 80, 'Stick rest frame: proper length L₀ = 1.00 m'),
             ruler(100, 110, 480),
             text(24, 204, 'Your frame: stick moves at 0.995c →'),
             ruler(205, 235, 280), dimension(205, 485, 293, 'Measured length L = ?'),
             line(515, 248, 620, 248, arrow=True),
             text(24, 364, 'Record both endpoints at the same time in your frame.', 21),
             text(24, 405, 'Schematic only: the moving-stick drawing does not set L.', 20),
         ])
    save('example-round-trip', 'Out and back: compare ages at reunion',
         EXAMPLE_FIGURES[7][2], 465, [
             earth(95, 185), text(95, 244, 'Earth', 21, 'middle'),
             dot(568, 185), text(568, 244, 'Turnaround', 21, 'middle'),
             line(140, 151, 553, 151, arrow=True), text(340, 127, 'Outward cruise: 0.80c', 21, 'middle'),
             line(553, 214, 140, 214, arrow=True), text(340, 254, 'Return cruise: 0.80c', 21, 'middle'),
             ship(265, 165, 100),
             text(24, 322, 'Earth’s total elapsed time: 10.0 years'),
             text(24, 364, 'Traveller’s total elapsed time: ?'),
             text(24, 410, 'Ignore the time spent turning around.', 21),
             text(24, 445, 'Arrows separate the cruise legs; this is a route schematic.', 20),
         ])
    save('example-probe', 'A probe launched from a moving ship',
         EXAMPLE_FIGURES[8][2], 440, [
             text(24, 78, 'Earth frame · forward is +x →'),
             earth(65, 185), text(65, 240, 'Earth', 20, 'middle'),
             ship(180, 150), ship(470, 164, 100),
             line(190, 125, 350, 125, arrow=True), text(160, 100, 'Ship / Earth: +0.70c', 20),
             line(450, 125, 610, 125, arrow=True), text(395, 275, 'Probe / ship: +0.50c', 20),
             text(24, 333, 'Find: probe / Earth velocity = ?'),
             text(24, 385, 'The two given speeds belong to different frames.', 21),
             text(24, 419, 'Use relativistic velocity addition along the same line.', 20),
         ])
    save('example-momentum', 'One particle, two momentum models',
         EXAMPLE_FIGURES[9][2], 390, [
             text(24, 78, 'Use the same measuring frame for both calculations.', 21),
             '<circle cx="120" cy="160" r="29" fill="#edf6f4" stroke="#086b72" stroke-width="3"/>',
             text(120, 168, 'm', 25, 'middle'), line(180, 160, 595, 160, arrow=True),
             text(390, 132, 'v = 0.87c →', 23, 'middle'),
             text(24, 242, 'Newtonian model: p = mv → p/(mc) = ?'),
             text(24, 286, 'Relativistic model: p = γmv → p/(mc) = ?'),
             text(24, 336, 'Invariant mass m stays the same in both models.', 21),
             text(24, 372, 'p/(mc) is a ratio with no units.', 20),
         ])
    save('example-mass-energy', 'Mass equivalent of usable energy',
         EXAMPLE_FIGURES[10][2], 410, [
             text(24, 78, 'Assumption: complete conversion into usable energy', 21),
             '<rect x="60" y="123" width="170" height="115" rx="12" fill="#edf6f4" stroke="#086b72" stroke-width="3"/>',
             text(145, 168, 'Mass', 23, 'middle'), text(145, 206, '1.00 mg', 23, 'middle'),
             line(255, 180, 425, 180, arrow=True), text(340, 150, 'E = mc²', 23, 'middle'),
             '<path d="M515 118 478 186H516L495 243 568 159H529L550 118Z" fill="#fff4d7" stroke="#086b72" stroke-width="3"/>',
             text(24, 305, 'Energy E = ? joules'), text(24, 348, 'The same energy E = ? kilowatt-hours'),
             text(24, 389, 'This is an energy equivalent under the stated assumption.', 20),
         ])
    save('example-measurements', 'Which frame made each measurement?',
         EXAMPLE_FIGURES[11][2], 550, [
             text(24, 78, 'Ship speed relative to Earth: 0.80c →', 21),
             text(24, 125, 'Length measurement in the Earth frame', 23),
             ship(200, 138, 240), dimension(200, 440, 264, 'Earth measures L = 60 m'),
             text(24, 333, 'Find the ship’s rest-frame length: L₀ = ?'),
             text(24, 384, 'Separate clock test aboard the ship', 23),
             clock(105, 445, '12 s'), text(180, 430, 'Ship clock: Δτ = 12 s'),
             text(180, 474, 'Find Earth-frame interval: Δt = ?'),
             text(24, 530, 'The given length and given time belong to different frames.', 20),
         ])


# Placement and accessibility metadata: one prompt-only illustration per example.
EXAMPLE_FIGURES = (
    ('EXAMPLE_BOAT', 'example-boat',
     'Boat moving downstream at 10 km/h relative to water. Water moves downstream at 5.0 km/h relative to Earth. Find boat relative to Earth and riverbank relative to boat velocities.',
     'Question setup. Read each velocity label as object relative to frame; downstream is positive.'),
    ('EXAMPLE_HEADLIGHT', 'example-headlight',
     'A ship moves right at 0.50c relative to Earth and emits a forward light beam in vacuum. The pilot and an inertial Earth observer each measure the beam speed, which is left unknown.',
     'Question setup. Ship motion and light travel point forward; each observer measures the light in their own frame.'),
    ('EXAMPLE_FLASHES', 'example-flashes',
     'Platform lamps A and B emit simultaneously in the platform frame. B is ahead in the direction of the moving train. Which emission is first in the train frame is left unanswered.',
     'Question setup. Lamp positions are fixed to the platform. The question asks about emission times assigned in the train frame.'),
    ('EXAMPLE_LIGHT_TICK', 'example-light-tick',
     'A ship moves at 0.80c relative to an outside observer. Light travels up and returns to the same bottom mirror in 3.0 ns on the ship clock. Find gamma and outside elapsed time.',
     'Question setup. One tick includes both legs of the light path. No mirror spacing is supplied or needed.'),
    ('EXAMPLE_ONE_HOUR', 'example-one-hour',
     'The same clock at two successive ticks moves at 0.500c relative to the outside frame. Its onboard interval is one hour. Find the outside interval and the difference between them.',
     'Question setup. Both ticks occur on one onboard clock. Compare two frame assignments to that same pair of events.'),
    ('EXAMPLE_MUON', 'example-muon',
     'In Earth’s frame, a muon is 7.0 km above the ground, moving downward at 0.998c. Its proper mean lifetime is 2.0 microseconds. In the muon frame, the ground moves toward it. All requested lifetime and distance results are left unknown.',
     'Question setup. Compare Earth’s description with the muon’s frame. Mean lifetime describes a population, not a guaranteed decay time.'),
    ('EXAMPLE_METRE_STICK', 'example-metre-stick',
     'A stick has rest-frame length 1.00 m and moves lengthwise at 0.995c relative to the observer. The measured moving length is unknown and requires simultaneous endpoint positions in the observer frame.',
     'Question setup. Stick drawings are schematic and not to scale; do not measure the drawing to calculate contraction.'),
    ('EXAMPLE_ROUND_TRIP', 'example-round-trip',
     'Earth and a turnaround point mark outward and return cruise legs. Each has speed magnitude 0.80c. Earth measures 10.0 years total; turnaround time is ignored. The traveller’s elapsed time is unknown.',
     'Question setup. Compare the clocks when they meet again. The two arrows distinguish the outward and return legs.'),
    ('EXAMPLE_PROBE', 'example-probe',
     'Earth sees a ship moving forward at 0.70c. A probe is launched forward at 0.50c relative to that ship. Find the probe velocity relative to Earth using those two different frame measurements.',
     'Question setup. Both velocities point along +x, but the probe’s given launch velocity is relative to the ship.'),
    ('EXAMPLE_MOMENTUM', 'example-momentum',
     'One particle with invariant mass m moves at 0.87c in the measuring frame. Compare p divided by mc from the Newtonian and relativistic momentum models. Both results are unknown.',
     'Question setup. Use the same particle mass and speed for both models; p/(mc) has no units.'),
    ('EXAMPLE_MASS_ENERGY', 'example-mass-energy',
     'A mass of 1.00 mg is hypothetically fully converted into usable energy. Find the equivalent energy in joules and kilowatt-hours. The arrow denotes energy conversion, not an additional velocity.',
     'Question setup. The given complete-conversion assumption defines an energy-equivalent calculation.'),
    ('EXAMPLE_MEASUREMENTS', 'example-measurements',
     'A ship moves at 0.80c relative to Earth. Earth measures the ship’s length as 60 m. A separate onboard clock test records 12 s between ticks. Find the rest length and Earth-frame clock interval.',
     'Question setup. The 60 m is an Earth-frame length; the 12 s is an onboard proper time from a separate measurement.'),
)


if __name__ == '__main__':
    from relativity_figures import ASSETS
    ASSETS.mkdir(parents=True, exist_ok=True)
    build_example_figures()

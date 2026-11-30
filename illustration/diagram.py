"""Three embedded finite patches of the classified complex lattices."""

from math import sqrt

title = "Three maximal extrapolation lattices"
subtitle = "Different heights distinguish the three complex planes"
formula = "Basis 1, lambda in each plane"
notes = [
    "Each plane is a patch of a two-dimensional lattice.",
    "Horizontal coordinates are real and imaginary parts.",
    "",
    "The three base choices have discriminants",
    "−4, −3 and −7, from bottom to top.",
    "",
    "Orange marks the distinguished generator lambda.",
    "The seeds are 0 and 1 in each plane.",
    "Height separates the examples only.",
]
alt = "Three parallel planes hold patches of the Gaussian, Eisenstein and discriminant minus seven lattices."
lines = []
dots = []
labels = []
for height, name, real, imag in ((-.95, 'D = -4', 0, 1),
                                  (0, 'D = -3', .5, sqrt(3) / 2),
                                  (.95, 'D = -7', .5, sqrt(7) / 2)):
    points = {(a,b): (.45 * (a + b * real), .45 * b * imag, height)
              for a in range(-2, 3) for b in range(-1, 2)}
    for (a, b), point in points.items():
        for neighbor in ((a+1, b), (a, b+1)):
            if neighbor in points:
                lines.append(('grid', [point, points[neighbor]]))
    lines.append(('curve', [points[0,0], points[1,0]]))
    lines.append(('tangent', [points[0,0], points[0,1]]))
    dots.extend([('open', points[0,0]), ('open', points[1,0]), ('focus', points[0,1])])
    labels.append((name, points[2,-1], 9, -9))

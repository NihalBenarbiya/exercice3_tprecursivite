import pylab
import matplotlib

# Fonction pour dessiner un cercle de centre (x,y) et de rayon r
def cercle(x, y, r):
    F = pylab.gca()
    F.add_patch(pylab.Circle([x, y], radius=r, fill=False))

# Fonction récursive qui dessine des cercles à droite et en bas
def CerclesRec(x, y, r):
    if r < 0.5:
        return
    cercle(x, y, r)
    rn = r / 2 # rayon des cercles enfants
    d = r + rn # distance entre les centres des cercles
    CerclesRec(x + d, y,     rn)   # enfant droite
    CerclesRec(x,     y - d, rn)   # enfant bas

# Fonction récursive qui dessine des cercles dans 3 directions
def CerclesRec3(x, y, r, fx, fy):
    if r < 0.5:
        return
    cercle(x, y, r)
    rn = r / 2 # rayon des cercles enfants
    d = r + rn # distance entre les centres des cercles
    # appels récursifs dans différentes directions
    CerclesRec3(x + d*fx,    y + d*fy,    rn,  fx,  fy)   # avant
    CerclesRec3(x + d*(-fy), y + d*fx,    rn, -fy,  fx)   # gauche (+90°)
    CerclesRec3(x + d*fy,    y + d*(-fx), rn,  fy, -fx)   # droite (-90°)

# Fonction qui démarre la récursion dans 4 directions
def CerclesRec4(x, y, r):
    cercle(x, y, r)
    rn = r / 2
    d = r + rn
    # directions : droite, haut, gauche, bas
    for fx, fy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
        CerclesRec3(x + d*fx, y + d*fy, rn, fx, fy)



# Figure 3.1

pylab.figure()
F = pylab.gca()
CerclesRec(0, 0, 10)
pylab.axis('scaled')



# Figure 3.2

pylab.figure()
F = pylab.gca()
CerclesRec4(0, 0, 10)
pylab.axis('scaled')

# afficher les figures

pylab.show()

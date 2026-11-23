"""Modèle 3D SIMPLIFIÉ du capteur de particules NextPM (Tera Sensor), redessiné
à partir des cotes publiques du datasheet (page « Mechanical specifications »)
et du guide utilisateur (§5.2 : air, fixation). Pour la visualisation et les
essais d'ajustement, pas une reproduction du capteur.

Usage :
    ~/.venvs/cad3d/bin/python scripts_3d/nextpm.py

Sortie (docs/assets/3d_files/nextPM/) :
    nextpm_simplifie_v1.stl  (une seule pièce, pour la CAO / l'ajustement)
    nextpm_simplifie_v1.glb  (couleurs : boîtier métal + parties noires)

Repère (mm) : origine au coin du corps, X = longueur (59.85), Y = largeur (50),
Z = hauteur ; Z=0 = dos (trous de fixation), dessus = tube d'entrée d'air.
Vue de dessus : bloc ventilateur en haut à droite, tube d'entrée en bas à droite,
connecteur Molex sur la face avant (Y=0), sortie d'air sur le côté droit (X max).
"""
from pathlib import Path

import numpy as np
import trimesh
from shapely.geometry import box

from takachi_wp import SEG, cyl, diff, union

OUT = Path(__file__).resolve().parent.parent / "docs/assets/3d_files/nextPM"

L, W, H = 59.85, 50.0, 18.4          # corps
H_TOT = 23.6                          # avec bloc ventilateur et tube
TOP = H_TOT - H                       # 5.2 mm au-dessus du corps
R_BODY = 2.0
METAL_X = 40.0                        # au-delà : partie en plastique noir


def rbox(x0, y0, x1, y1, z0, z1, r):
    r = min(r, (x1 - x0) / 2 - 0.01, (y1 - y0) / 2 - 0.01)
    poly = box(x0 + r, y0 + r, x1 - r, y1 - r).buffer(r, quad_segs=SEG // 4)
    m = trimesh.creation.extrude_polygon(poly, z1 - z0)
    m.apply_translation([0, 0, z0])
    return m


def build():
    metal = rbox(0, 0, METAL_X + 1.0, W, 0, H, R_BODY)
    black = rbox(METAL_X, 0, L, W, 0, H, R_BODY)
    metal = diff(metal, [rbox(METAL_X, -1, L + 1, W + 1, -1, H + 1, 0.01)])

    # Bloc ventilateur / sortie d'air (dessus, en haut à droite)
    fan = rbox(37.7, 25.4, 59.2, W - 0.4, H - 0.5, H_TOT, 3.0)
    # Tube d'entrée d'air (dessus, en bas à droite) : Ø11 ext., Ø8 int.
    tube = diff(cyl(11.0, TOP + 0.5, 51.8, 7.0, H - 0.5), [cyl(8.0, TOP + 2, 51.8, 7.0, H - 1.5)])
    # Fente de sortie d'air sur le côté droit du bloc
    black = union([black, fan, tube])
    black = diff(black, [rbox(L - 1.5, 30.0, L + 1.0, 45.0, H + 0.8, H_TOT - 1.0, 0.5)])

    # Clips latéraux (encombrement 62.03 x 52.49 avec les clips)
    clip_x = (62.03 - L) / 2
    clip_y = 52.49 - W
    clips = [
        rbox(-clip_x, 18.0, 0.2, 27.0, 5.0, 13.0, 0.4),
        rbox(L - 0.2, 18.0, L + clip_x, 27.0, 5.0, 13.0, 0.4),
        rbox(26.0, W - 0.2, 37.0, W + clip_y, 5.0, 13.0, 0.4),
    ]

    # Connecteur Molex 6 broches (face avant, côté gauche) : logement
    molex = rbox(8.0, -0.5, 22.0, 4.0, 5.0, 11.0, 0.3)
    metal = diff(union([metal] + clips[:1] + clips[2:]), [molex])
    black = union([black, clips[1]])

    # Trous de fixation M2.5 au dos (profondeur 5 mm), guide §5.2.2 :
    # vus de dos, trou 2 à 5.4 mm du bord droit et 10.4 mm du bas, trou 1 à
    # 29 mm à gauche et 32 mm au-dessus. Vu de dessus, X est inversé.
    h2 = (5.4, 10.4)
    h1 = (5.4 + 29.0, 10.4 + 32.0)
    holes = [cyl(2.2, 5.0 + 1, x, y, -1) for x, y in (h1, h2)]
    metal = diff(metal, holes)
    black = diff(black, holes)
    return metal, black


# --- Intérieur (illustration) ------------------------------------------------
# Relevé sur le schéma public Tera Sensor (vue de dessus, capot retiré) : l'air
# entre par le tube, descend dans la chambre d'entrée (en bas à droite), part
# vers la gauche, passe sous l'îlot central en J, remonte le long du canal de
# gauche où le faisceau laser croise l'air devant 2 photodétecteurs (2 angles
# de détection), puis repart à droite vers le ventilateur et sort sur le côté.
# Positions approchées, pour la visualisation.
CH_Z = 9.0                 # hauteur de l'axe du canal
CH_W = 5.2                 # largeur du canal
CH_FLOOR, CH_TOP = 2.0, 16.0
WALL_T = 0.8
CHANNEL = [(51.6, 16.6), (39.4, 16.6), (35.2, 13.9), (34.0, 7.9), (29.7, 5.4), (20.0, 5.4),
           (15.8, 8.5), (17.0, 15.1), (17.0, 26.0), (17.6, 32.1), (20.6, 34.5), (27.3, 33.5),
           (37.0, 33.3), (44.3, 33.3)]
INLET_BOX = (40.0, 1.6, 57.6, 13.0)      # chambre d'entrée sous le tube
FAN_BOX = (40.0, 29.0, 57.6, 46.0)       # logement du ventilateur
FAN_C, FAN_R = (48.8, 37.5), 7.0
LASER_BOX = (29.7, 22.2, 51.6, 26.4)     # module laser (pointe vers la gauche)
DETECT = (17.0, 24.6)                    # zone de mesure : croisement laser / air
PHOTODIODES = [((17.0, 24.6), 0.0, CH_FLOOR + 0.8), ((10.9, 30.4), 45.0, CH_Z)]


def interior():
    """Pièces intérieures, repère du NextPM : {nom: (maillage, rôle)}.
    Rôles : parois, fond, laser, faisceau, photodiode, ventilateur."""
    from shapely import affinity
    from shapely.geometry import LineString, Point
    from shapely.ops import unary_union
    canal = LineString(CHANNEL).buffer(CH_W / 2, quad_segs=12)
    canal = unary_union([canal, box(*INLET_BOX), box(*FAN_BOX),
                         LineString([(51.6, 10.0), (51.6, 17.0)]).buffer(CH_W / 2)])
    outer = canal.buffer(WALL_T, quad_segs=8, join_style=2)
    walls = trimesh.creation.extrude_polygon(outer.difference(canal), CH_TOP - CH_FLOOR)
    walls.apply_translation([0, 0, CH_FLOOR])
    floor = trimesh.creation.extrude_polygon(outer, 0.6)
    floor.apply_translation([0, 0, CH_FLOOR - 0.6])
    # laser : module noir + pastille rouge à sa pointe + faisceau jusqu'à la zone de mesure
    x0, y0, x1, y1 = LASER_BOX
    yl = (y0 + y1) / 2
    laser = rbox(x0, y0, x1, y1, CH_Z - 2.2, CH_Z + 2.2, 0.6)
    tip = trimesh.creation.cylinder(radius=1.3, height=0.8, sections=32)
    tip.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [0, 1, 0]))
    tip.apply_translation([x0 - 0.4, yl, CH_Z])
    beam_len = x0 - DETECT[0] + 1.5
    beam = trimesh.creation.cylinder(radius=0.35, height=beam_len, sections=16)
    beam.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [0, 1, 0]))
    beam.apply_translation([x0 - beam_len / 2, yl, CH_Z])
    # photodétecteurs : petits carrés, un sous la zone de mesure, un en biais
    pds = []
    for (x, y), ang, z in PHOTODIODES:
        sq = affinity.rotate(box(x - 1.6, y - 1.6, x + 1.6, y + 1.6), ang, origin=(x, y))
        m = trimesh.creation.extrude_polygon(sq, 1.2)
        m.apply_translation([0, 0, z - 0.6])
        pds.append(m)
    # ventilateur : moyeu + 7 pales
    cx, cy = FAN_C
    fan = [cyl(4.0, 6.0, cx, cy, CH_Z - 3.0)]
    blade = box(1.6, -0.5, FAN_R, 0.5)
    for k in range(7):
        b = affinity.rotate(affinity.rotate(blade, 18, origin=(1.6, 0)), k * 360 / 7, origin=(0, 0))
        m = trimesh.creation.extrude_polygon(affinity.translate(b, cx, cy), 5.0)
        m.apply_translation([0, 0, CH_Z - 2.5])
        fan.append(m)
    return {
        "parois": (walls, "parois"), "fond": (floor, "fond"),
        "laser": (laser, "laser"), "laser_pointe": (tip, "faisceau"), "faisceau": (beam, "faisceau"),
        "photodiodes": (trimesh.util.concatenate(pds), "photodiode"),
        "ventilateur": (trimesh.util.concatenate(fan), "ventilateur"),
    }


def flow_points():
    """Trajet de l'air dans le NextPM (repère du NextPM), du haut du tube
    d'entrée jusqu'à la sortie latérale."""
    z = CH_Z
    pts = [(51.8, 7.0, H_TOT - 1.0), (51.8, 7.0, H - 2.0), (51.8, 7.5, z + 1.5), (51.6, 12.0, z)]
    pts += [(x, y, z) for x, y in CHANNEL]
    pts += [(FAN_C[0], FAN_C[1], z + 1.0), (FAN_C[0] + 2.0, FAN_C[1], H + 2.0),
            (L - 2.0, 37.5, H + 2.6), (L + 6.0, 37.5, H + 2.6)]
    return pts


def paint(m, rgba, rough):
    m.visual = trimesh.visual.TextureVisuals(material=trimesh.visual.material.PBRMaterial(
        baseColorFactor=rgba, metallicFactor=0.0, roughnessFactor=rough))
    return m


def main():
    metal, black = build()
    OUT.mkdir(parents=True, exist_ok=True)
    whole = union([metal, black])
    whole.export(OUT / "nextpm_simplifie_v1.stl")

    scene = trimesh.Scene()
    scene.add_geometry(paint(metal, [175, 180, 186, 255], 0.45), node_name="nextpm_metal", geom_name="nextpm_metal")
    scene.add_geometry(paint(black, [32, 34, 37, 255], 0.7), node_name="nextpm_noir", geom_name="nextpm_noir")
    # glTF : Y vers le haut, en mètres ; capteur posé à plat (dessus vers le haut)
    scene.apply_transform(trimesh.transformations.rotation_matrix(-np.pi / 2, [1, 0, 0]))
    scene.apply_translation(-scene.bounds.mean(axis=0))
    scene.apply_scale(0.001)
    scene.export(OUT / "nextpm_simplifie_v1.glb")
    ext = whole.extents.round(2)
    print(f"NextPM : étanche={whole.is_watertight} encombrement={ext} mm faces={len(whole.faces)}")


if __name__ == "__main__":
    main()

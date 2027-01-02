# El pastorcillo: niño con cayado, zamarra de borrego y un corderito en brazos. Dibujado a mano, sin lámina.
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dibujo import Dib, clip, menos, mas
from mano import ojos_abiertos, ojos_cerrados, sonrisa, mejillas, nariz, PIEL, PIEL_S, LIN

def pastorcillo(alto=520):
    D = Dib(96, 40, 420, 486, alto, semilla=71)
    TUN, TUN_O, TUN_C = '#6f8fa8', '#5a7890', '#86a5bc'
    ZAM, ZAM_O = '#f3eadb', '#e2d5bf'
    PANO, PANO_O, RAYA = '#eadfc6', '#d8c9aa', '#b4553f'
    MAD, MAD_C = '#8b5a35', '#a9744a'
    # cayado (detrás de todo)
    cay = mas(D.linea([(158, 474), (156, 300), (160, 118)], 10),
              D.linea([(160, 122), (158, 92), (170, 70), (192, 64), (210, 76), (212, 100)], 10))
    D.pieza(cay, MAD, alto=0.2)
    D.pieza(D.linea([(156, 466), (155, 300), (158, 130)], 3), MAD_C, alto=0.05, volumen=0, grad=0, sil=False)
    # pañuelo que cae por la espalda
    D.pieza(D.blob([(206, 128), (232, 98), (290, 92), (318, 126), (326, 190), (322, 244), (296, 252), (250, 250), (206, 246), (196, 190)]), PANO_O, alto=0.5)
    # piernas y sandalias
    for x in (238, 282):
        D.pieza(D.poli([(x - 10, 398), (x + 10, 398), (x + 9, 462), (x - 9, 462)]), PIEL_S, alto=0.4)
        D.pieza(D.elip(x + 2, 466, 19, 8), '#7a5236', alto=0.5)
        D.pieza(D.linea([(x - 9, 452), (x + 9, 452)], 3.5, curva=False), '#7a5236', alto=0.2, volumen=0)
    # túnica
    tun = D.pieza(D.blob([(228, 204), (292, 204), (314, 232), (322, 300), (332, 372), (338, 410), (290, 418), (230, 418), (182, 410),
                          (190, 372), (198, 300), (206, 232)]), TUN, alto=0.9)
    for pts in ([(236, 340), (228, 414)], [(262, 350), (262, 416)], [(292, 340), (300, 414)]):
        D.pieza(clip(D.linea(pts, 5), tun), TUN_O, alto=0.2, volumen=0)
    D.pieza(clip(D.poli([(170, 398), (350, 398), (350, 420), (170, 420)]), tun), TUN_C, alto=0.3)
    # zamarra de borrego (chaleco de lana) con el borde en bucles
    zam = D.blob([(220, 208), (246, 214), (242, 268), (236, 330), (212, 338), (196, 330), (200, 270), (206, 224)])
    zam2 = D.blob([(300, 208), (276, 214), (282, 268), (288, 330), (312, 338), (326, 330), (320, 270), (314, 224)])
    for z in (zam, zam2):
        D.pieza(z, ZAM, alto=0.8)
    for (cx, cy) in ((242, 236), (240, 262), (238, 290), (236, 318), (280, 236), (282, 262), (284, 290), (286, 318), (204, 334), (224, 338), (304, 338), (322, 334)):
        D.pieza(D.elip(cx, cy, 8, 7), ZAM, alto=0.35, sil=False)
        D.pieza(D.arco(cx, cy, 5, 200, 340, 1.8), ZAM_O, alto=0.05, volumen=0, sil=False)
    # cinturón de cuerda
    D.pieza(D.linea([(240, 322), (262, 326), (284, 322)], 5), '#8b5a35', alto=0.3, volumen=0)
    D.pieza(D.linea([(268, 326), (272, 350), (266, 362)], 3.5), '#8b5a35', alto=0.2, volumen=0)
    # brazo derecho (a la izquierda) agarrando el cayado
    D.pieza(D.blob([(206, 214), (224, 226), (214, 262), (196, 294), (176, 300), (170, 286), (186, 252)]), TUN, alto=0.85)
    D.pieza(D.blob([(170, 282), (180, 290), (184, 304), (174, 314), (162, 312), (160, 300), (148, 296), (150, 286)]), TUN_C, alto=0.3, sil=False)
    D.pieza(D.blob([(146, 272), (162, 266), (172, 272), (174, 288), (166, 298), (150, 298), (142, 288)]), PIEL, alto=0.9)
    D.pieza(D.linea([(148, 280), (170, 279)], 1.7), '#d49c7a', alto=0.03, volumen=0, grad=0, sil=False)
    D.pieza(D.linea([(148, 289), (169, 289)], 1.7), '#d49c7a', alto=0.03, volumen=0, grad=0, sil=False)
    # el corderito en brazos
    LANA, LANA_O = '#fbf7ef', '#ece3d3'
    lana = np.zeros((D.H, D.W), np.float32)
    for cx, cy, r in ((296, 262, 24), (322, 256, 22), (340, 270, 20), (330, 292, 22), (304, 292, 24), (282, 282, 20), (316, 276, 24)):
        lana = np.maximum(lana, D.elip(cx, cy, r, r * 0.92))
    D.pieza(lana, LANA, alto=0.9)
    for cx, cy, r in ((304, 270, 11), (328, 276, 10), (312, 292, 10)):
        D.pieza(clip(D.arco(cx, cy, r, 200, 340, 2.4), lana), LANA_O, alto=0.08, volumen=0)
    for x in (300, 324):   # patitas colgando
        D.pieza(D.linea([(x, 304), (x + 2, 322)], 7), '#efe4d4', alto=0.4)
        D.pieza(D.linea([(x + 1, 318), (x + 2, 324)], 7), '#7a5a45', alto=0.2)
    D.pieza(D.blob([(360, 226), (374, 222), (380, 232), (370, 238)]), '#efc3b4', alto=0.4)
    cab = D.pieza(D.blob([(336, 236), (350, 222), (370, 222), (384, 236), (384, 256), (368, 268), (348, 266), (336, 252)]), '#f4dcc6', alto=0.8)
    D.pieza(D.blob([(338, 232), (350, 216), (368, 214), (380, 226), (366, 228), (352, 230), (342, 240)]), LANA, alto=0.5)
    D.pieza(D.blob([(328, 240), (338, 234), (344, 244), (334, 250)]), '#efc3b4', alto=0.4)
    for s_ in (-1, 1): D.rasgo(D.arco(360 + s_ * 9, 244, 4, 20, 160, 1.9, ry=3))
    D.pieza(D.elip(360, 256, 3.2, 2.4), '#e39a97', alto=0.08, volumen=0, grad=0)
    # brazo izquierdo (a la derecha) rodeando al cordero
    D.pieza(D.blob([(298, 212), (314, 226), (312, 256), (300, 280), (282, 292), (264, 296), (258, 284), (276, 270), (294, 246)]), TUN, alto=0.95)
    D.pieza(D.blob([(252, 280), (266, 276), (276, 284), (274, 298), (262, 304), (250, 298)]), PIEL, alto=0.95)
    # cuello
    D.pieza(D.poli([(244, 190), (276, 190), (276, 212), (244, 212)]), PIEL_S, alto=0.3)
    # cabeza: cara, pañuelo con raya y cordón en la frente
    D.pieza(D.elip(216, 158, 9, 12), PIEL_S, alto=0.5)
    D.pieza(D.elip(304, 158, 9, 12), PIEL_S, alto=0.5)
    D.pieza(D.blob([(218, 150), (222, 122), (244, 108), (276, 108), (298, 122), (302, 150), (298, 180), (284, 198), (260, 204), (236, 198), (222, 180)]), PIEL, alto=0.9)
    pano = D.blob([(206, 140), (212, 104), (236, 82), (262, 76), (288, 82), (312, 104), (316, 140), (304, 136), (298, 120), (276, 110), (244, 110), (224, 120), (218, 136)])
    D.pieza(pano, PANO, alto=0.8)
    D.pieza(clip(D.linea([(212, 118), (236, 96), (262, 90), (288, 96), (312, 118)], 5), pano), RAYA, alto=0.15, volumen=0)
    D.pieza(D.blob([(204, 134), (218, 128), (226, 166), (222, 204), (208, 200), (200, 166)]), PANO, alto=0.7)
    D.pieza(D.blob([(316, 134), (302, 128), (294, 166), (298, 204), (312, 200), (320, 166)]), PANO, alto=0.7)
    D.pieza(D.linea([(210, 132), (236, 118), (262, 114), (288, 118), (312, 132)], 7), '#7a4a2e', alto=0.45, volumen=0)
    # mechoncitos de pelo bajo el pañuelo
    for pts in ([(236, 120), (240, 134)], [(252, 118), (254, 132)], [(284, 120), (280, 134)]):
        D.pieza(D.linea_var(pts, 7, 2), '#7d4a2b', alto=0.3, volumen=0)
    ojos_abiertos(D, 260, 158, 20, 6)
    for s_ in (-1, 1): D.rasgo(D.linea([(260 + s_ * 13, 144), (260 + s_ * 21, 142), (260 + s_ * 28, 145)], 2.6), '#7d4a2b')
    nariz(D, 260, 172, 4.5)
    sonrisa(D, 260, 180, 8, 2.4)
    mejillas(D, [(234, 178), (286, 178)], 8, 5)
    return D

def pastorcilla(alto=520):
    """niña con trenzas y pañuelo, delantal y una cesta con pan y huevos para el Niño"""
    D = Dib(150, 56, 372, 476, alto, semilla=83)
    SAY, SAY_O, SAY_C = '#c27860', '#a8604b', '#d4907a'
    COR, COR_O = '#4c5a80', '#3c4868'
    CAM, CAM_O = '#f5ede0', '#e4d8c4'
    DEL, DEL_O, RAYA = '#f1e6cf', '#ddcfb2', '#6f8a6a'
    PANO, PANO_O, PUNTO = '#e9c66f', '#d2ac52', '#fff4d6'
    PELO, PELO_O = '#74442a', '#5e3520'
    MIM, MIM_O, MIM_C = '#c8955a', '#a8773f', '#ddb276'
    # zapatitos asomando
    for x in (240, 282):
        D.pieza(D.elip(x, 458, 17, 8), '#6e4a33', alto=0.5)
    # saya larga
    say = D.pieza(D.blob([(230, 206), (290, 206), (306, 232), (314, 300), (330, 380), (346, 448), (296, 456), (224, 456), (174, 448),
                          (190, 380), (206, 300), (214, 232)]), SAY, alto=0.9)
    for pts in ([(214, 380), (196, 450)], [(306, 380), (324, 450)]):
        D.pieza(clip(D.linea(pts, 5), say), SAY_O, alto=0.2, volumen=0)
    D.pieza(clip(D.poli([(160, 436), (360, 436), (360, 460), (160, 460)]), say), SAY_C, alto=0.3)
    # delantal con una franja verde
    dl = D.pieza(D.blob([(222, 300), (298, 300), (310, 360), (318, 428), (260, 434), (202, 428), (210, 360)]), DEL, alto=0.75)
    D.pieza(clip(D.poli([(190, 408), (330, 408), (330, 418), (190, 418)]), dl), RAYA, alto=0.15, volumen=0)
    for pts in ([(240, 330), (234, 426)], [(282, 330), (288, 426)]):
        D.pieza(clip(D.linea(pts, 3), dl), DEL_O, alto=0.08, volumen=0, grad=0)
    # blusa y corpiño con cordones
    D.pieza(D.blob([(226, 206), (294, 206), (300, 236), (296, 304), (224, 304), (220, 236)]), CAM, alto=0.5)
    cor = D.pieza(D.blob([(230, 236), (290, 236), (296, 304), (224, 304)]), COR, alto=0.8)
    for y in (252, 270, 288):
        D.pieza(D.linea([(252, y), (268, y + 8)], 2.4, curva=False), CAM, alto=0.1, volumen=0, grad=0, sil=False)
        D.pieza(D.linea([(268, y), (252, y + 8)], 2.4, curva=False), CAM, alto=0.1, volumen=0, grad=0, sil=False)
    D.pieza(D.linea([(226, 302), (294, 302)], 7, curva=False), DEL_O, alto=0.3, volumen=0)      # cintas del delantal
    # brazos: manguitas abullonadas y antebrazos hacia la cesta
    for s_ in (-1, 1):
        D.pieza(D.elip(260 + s_ * 40, 222, 20, 18), CAM, alto=0.85)
        D.pieza(D.arco(260 + s_ * 40, 222, 12, 20, 160, 2), CAM_O, alto=0.05, volumen=0, grad=0, sil=False)
        D.pieza(D.linea([(260 + s_ * 46, 236), (260 + s_ * 58, 284), (260 + s_ * 50, 322)], 17), '#f0c9a8', alto=0.8)
    # trenzas por delante del corpiño, con lazo rojo
    for s_ in (-1, 1):
        x0 = 260 + s_ * 29
        for i, y in enumerate(range(196, 262, 12)):
            D.pieza(D.elip(x0 + s_ * (1.5 if i % 2 else -1.5), y, 8.5, 7.5), PELO if i % 2 else PELO_O, alto=0.55)
        D.pieza(D.blob([(x0 - 11, 266), (x0, 261), (x0 + 11, 266), (x0 + 9, 274), (x0, 270), (x0 - 9, 274)]), '#b4463d', alto=0.4)
        D.pieza(D.linea_var([(x0, 272), (x0 + s_ * 2, 286)], 7, 2), PELO, alto=0.3)
    # la cesta de mimbre, con un paño de cuadros, un pan redondo y huevos
    D.pieza(D.linea([(206, 340), (214, 290), (260, 272), (306, 290), (314, 340)], 7), MIM_O, alto=0.4)
    D.pieza(D.blob([(214, 320), (262, 314), (306, 320), (310, 330), (210, 330)]), '#eddcc0', alto=0.5)                       # paño
    for x in range(222, 306, 14):
        D.pieza(D.linea([(x, 318), (x + 4, 330)], 4, curva=False), '#c2544a', alto=0.05, volumen=0, grad=0, sil=False)
    D.pieza(D.elip(244, 312, 26, 16), '#c98a45', alto=0.7)                                                                   # pan
    D.pieza(D.linea([(228, 306), (238, 312), (250, 306), (260, 312)], 3), '#e8b870', alto=0.05, volumen=0, grad=0, sil=False)
    for cx, cy in ((276, 316), (292, 314)):
        D.pieza(D.elip(cx, cy, 9, 11), '#fbf3e3', alto=0.6)
    cesta = D.pieza(D.blob([(200, 326), (320, 326), (314, 352), (298, 366), (222, 366), (206, 352)]), MIM, alto=0.9)
    for y in (336, 348, 360):
        D.pieza(clip(D.linea([(200, y), (320, y)], 2.6, curva=False), cesta), MIM_O, alto=0.06, volumen=0, grad=0)
    for x in range(212, 316, 12):
        D.pieza(clip(D.linea([(x, 328), (x - 2, 366)], 2, curva=False), cesta), MIM_C, alto=0.05, volumen=0, grad=0, sil=False)
    D.pieza(D.linea([(200, 328), (320, 328)], 6, curva=False), MIM_O, alto=0.3, volumen=0)
    # manos sobre el borde de la cesta
    for x in (212, 308):
        D.pieza(D.elip(x, 330, 11, 10), PIEL, alto=0.95)
    # cuello y cabeza, con el pelo asomando por los lados hacia las trenzas
    D.pieza(D.blob([(214, 132), (232, 126), (240, 170), (236, 200), (222, 204), (212, 170)]), PELO_O, alto=0.5)
    D.pieza(D.blob([(306, 132), (288, 126), (280, 170), (284, 200), (298, 204), (308, 170)]), PELO_O, alto=0.5)
    D.pieza(D.poli([(246, 188), (274, 188), (274, 210), (246, 210)]), PIEL_S, alto=0.3)
    D.pieza(D.blob([(220, 150), (224, 122), (246, 108), (274, 108), (296, 122), (300, 150), (296, 178), (282, 196), (260, 202), (238, 196), (224, 178)]), PIEL, alto=0.9)
    # flequillo
    D.pieza(D.blob([(226, 132), (240, 112), (262, 106), (284, 112), (296, 132), (282, 126), (268, 132), (256, 124), (242, 132)]), PELO, alto=0.5)
    # pañuelo amarillo de lunares, anudado a un lado
    pano = D.blob([(210, 142), (214, 106), (236, 84), (262, 78), (288, 84), (308, 106), (312, 142), (300, 136), (294, 118), (274, 108),
                   (246, 108), (228, 118), (222, 136)])
    D.pieza(pano, PANO, alto=0.8)
    for cx, cy in ((236, 98), (258, 90), (282, 94), (302, 116), (222, 122), (270, 104)):
        D.pieza(clip(D.elip(cx, cy, 3.4, 3.4), pano), PUNTO, alto=0.05, volumen=0, grad=0, sil=False)
    D.pieza(D.linea([(212, 130), (236, 114), (262, 110), (288, 114), (310, 130)], 4), PANO_O, alto=0.2, volumen=0)
    D.pieza(D.blob([(302, 132), (318, 124), (330, 132), (322, 144), (308, 144)]), PANO_O, alto=0.6)
    D.pieza(D.blob([(318, 140), (334, 146), (340, 168), (328, 166), (318, 152)]), PANO, alto=0.5)
    D.pieza(D.blob([(310, 142), (318, 148), (316, 172), (306, 168)]), PANO, alto=0.5)
    # cara
    ojos_cerrados(D, 260, 156, 19, 7, anc=2.6)
    nariz(D, 260, 170, 4.2)
    sonrisa(D, 260, 178, 8, 2.4)
    mejillas(D, [(235, 174), (285, 174)], 8, 5)
    return D

CAJA_FAROL = (120, 34, 380, 486)
MANO_FAROL, LUZ_FAROL = (168, 314), (168, 372)      # de dónde cuelga el farolillo, y el centro de la luz

def farolillo(alto=520):
    """el farolillo solo, en el mismo lienzo que su pastor (para colgarlo de la mano y que se balancee)"""
    D = Dib(*CAJA_FAROL, alto, semilla=98)
    LATON, LATON_O = '#c99a45', '#a57a33'
    D.pieza(D.arco(168, 324, 9, 180, 360, 3.2), LATON_O, alto=0.2, volumen=0)
    D.pieza(D.poli([(150, 346), (168, 328), (186, 346)]), LATON, alto=0.6)
    D.pieza(D.elip(168, 328, 4, 4), LATON_O, alto=0.3)
    D.pieza(D.poli([(150, 346), (186, 346), (184, 398), (152, 398)]), '#ffe08a', alto=0.5)
    D.pieza(D.elip(168, 372, 12, 17), '#fff3c4', alto=0.15, volumen=0, grad=0, sil=False)
    D.pieza(D.blob([(168, 358), (174, 372), (172, 382), (164, 382), (162, 372)]), '#f2a33a', alto=0.2, volumen=0, sil=False)
    for x in (150, 168, 186):
        D.pieza(D.linea([(x, 346), (x - (x - 168) * 0.05, 398)], 3, curva=False), LATON_O, alto=0.2, volumen=0, sil=False)
    D.pieza(D.poli([(146, 396), (190, 396), (188, 406), (148, 406)]), LATON, alto=0.6)
    return D

def pastor_farol(alto=520, con_farol=True):
    """otro pastorcillo, sencillo como los de los belenes: la cabeza descubierta con rizos, túnica lisa con cinturón de cuerda,
    capa de lana parda y un farolillo para alumbrar el camino al portal"""
    D = Dib(*CAJA_FAROL, alto, semilla=97)
    TUN, TUN_O, TUN_C = '#8e9a6a', '#77825a', '#a3ae7f'
    CAPA, CAPA_O, CAPA_C = '#8a6748', '#72543a', '#9e7a58'
    PELO, PELO_O = '#5e3520', '#4a2917'
    # la capa, por detrás del cuerpo, cayendo hasta casi los pies
    D.pieza(D.blob([(214, 200), (306, 200), (326, 250), (338, 330), (344, 420), (300, 430), (220, 430), (178, 420), (184, 330), (196, 250)]), CAPA_O, alto=0.5)
    # piernas con sandalias
    for x in (240, 280):
        D.pieza(D.poli([(x - 10, 396), (x + 10, 396), (x + 9, 460), (x - 9, 460)]), PIEL_S, alto=0.4)
        D.pieza(D.elip(x + 1, 464, 18, 8), '#6e4a33', alto=0.5)
        D.pieza(D.linea([(x - 9, 452), (x + 9, 452)], 3.5, curva=False), '#6e4a33', alto=0.2, volumen=0)
    # túnica lisa
    tun = D.pieza(D.blob([(230, 204), (290, 204), (308, 232), (316, 300), (322, 360), (326, 406), (288, 414), (232, 414), (194, 406),
                          (198, 360), (204, 300), (212, 232)]), TUN, alto=0.9)
    for pts in ([(242, 336), (236, 410)], [(280, 336), (286, 410)]):
        D.pieza(clip(D.linea(pts, 5), tun), TUN_O, alto=0.2, volumen=0)
    D.pieza(clip(D.poli([(180, 394), (340, 394), (340, 416), (180, 416)]), tun), TUN_C, alto=0.3)
    # cinturón de cuerda, con el nudo colgando
    D.pieza(D.linea([(210, 312), (260, 318), (310, 312)], 5), '#8b5a35', alto=0.3, volumen=0)
    D.pieza(D.linea([(252, 318), (248, 342), (254, 354)], 3.5), '#8b5a35', alto=0.2, volumen=0)
    # brazo izquierdo (a la derecha), bajando junto al cuerpo
    D.pieza(D.blob([(296, 212), (314, 226), (320, 268), (322, 312), (310, 322), (300, 310), (300, 266)]), TUN, alto=0.85)
    D.pieza(D.elip(314, 322, 11, 10), PIEL, alto=0.95)
    # brazo derecho (a la izquierda), estirado con el farolillo
    D.pieza(D.blob([(214, 212), (230, 228), (214, 262), (192, 296), (174, 310), (164, 300), (178, 262), (196, 228)]), TUN, alto=0.85)
    D.pieza(D.elip(168, 310, 11, 11), PIEL, alto=0.95)
    # el farolillo va en su propia pieza (farolillo), colgado de esta mano
    if con_farol:
        F = farolillo(alto)
        D.L.rgb = D.L.rgb * (1 - F.L.a[..., None]) + F.L.rgb * F.L.a[..., None]; D.L.a = np.maximum(D.L.a, F.L.a)
    # los bordes de la capa por delante de los hombros, atada al cuello con un cordón
    for s_ in (-1, 1):
        D.pieza(D.blob([(260 + s_ * 18, 198), (260 + s_ * 50, 204), (260 + s_ * 60, 232), (260 + s_ * 52, 250), (260 + s_ * 40, 236), (260 + s_ * 24, 214)]), CAPA, alto=0.8)
        D.pieza(D.linea([(260 + s_ * 24, 208), (260 + s_ * 46, 222)], 3), CAPA_C, alto=0.05, volumen=0, grad=0, sil=False)
    D.pieza(D.linea([(246, 206), (260, 212), (274, 206)], 3.5), '#e9dcc0', alto=0.2, volumen=0)
    # cuello y cabeza, descubierta, con el pelo rizado
    D.pieza(D.poli([(246, 186), (274, 186), (274, 206), (246, 206)]), PIEL_S, alto=0.3)
    D.pieza(D.elip(218, 156, 9, 12), PIEL_S, alto=0.5)
    D.pieza(D.elip(302, 156, 9, 12), PIEL_S, alto=0.5)
    D.pieza(D.blob([(212, 150), (214, 110), (236, 84), (262, 78), (288, 84), (308, 110), (310, 150), (296, 132), (226, 132)]), PELO_O, alto=0.5)
    D.pieza(D.blob([(220, 148), (224, 120), (246, 106), (274, 106), (296, 120), (300, 148), (296, 176), (282, 194), (260, 200), (238, 194), (224, 176)]), PIEL, alto=0.9)
    for cx, cy, r in ((222, 132, 11), (230, 112, 12), (248, 98, 12), (268, 94, 12), (288, 102, 12), (300, 120, 11), (304, 140, 9), (216, 150, 8),
                      (240, 118, 9), (258, 112, 9), (278, 116, 9)):
        D.pieza(D.elip(cx, cy, r, r * 0.92), PELO, alto=0.5)
        D.pieza(D.arco(cx, cy, r * 0.55, 200, 330, 1.8), PELO_O, alto=0.03, volumen=0, grad=0, sil=False)
    # cara contenta, con la boca abierta de la emoción
    ojos_abiertos(D, 260, 158, 20, 6)
    for s_ in (-1, 1): D.rasgo(D.linea([(260 + s_ * 13, 143), (260 + s_ * 21, 140), (260 + s_ * 28, 143)], 2.6), PELO)
    nariz(D, 260, 172, 4.5)
    D.pieza(D.blob([(250, 180), (270, 180), (266, 190), (260, 193), (254, 190)]), '#a8524a', alto=0.1, volumen=0, grad=0)
    D.pieza(D.elip(260, 189, 5, 2.6), '#e88a8a', alto=0.05, volumen=0, grad=0, sil=False)
    mejillas(D, [(234, 178), (286, 178)], 8, 5)
    return D

CAJA_PERRO = (30, 24, 280, 300)
BASE_COLA = (100, 250)            # por donde la cola sale del cuerpo (de ahí menea)

def perro_cola(alto=360):
    """la cola del perro sola, en el mismo lienzo que el perro, para que menee"""
    D = Dib(*CAJA_PERRO, alto, semilla=104)
    D.pieza(D.linea([(104, 252), (72, 234), (62, 200), (76, 178)], 16), '#b5814f', alto=0.5)
    D.pieza(D.linea([(72, 190), (78, 176)], 14), '#f7f0e4', alto=0.4)
    return D

def perro(alto=360):
    """el perro del pastor, sentado, con collar rojo y cascabel, la lengua fuera (la cola va aparte: perro_cola)"""
    D = Dib(*CAJA_PERRO, alto, semilla=103)
    PEL, PEL_O, PEL_C = '#b5814f', '#946437', '#c99667'
    BL, BL_O = '#f7f0e4', '#e6dccb'
    OREJ = '#7a4e2e'
    # el anca y la pata de atrás
    D.pieza(D.elip(120, 232, 52, 44), PEL_O, alto=0.7)
    D.pieza(D.elip(116, 276, 26, 10), BL, alto=0.6)
    # cuerpo y pecho blanco
    cue = D.pieza(D.blob([(124, 128), (196, 126), (214, 170), (214, 236), (200, 278), (132, 280), (118, 236), (114, 170)]), PEL, alto=0.85)
    D.pieza(clip(D.blob([(138, 140), (184, 140), (196, 190), (186, 250), (136, 250), (128, 190)]), cue), BL, alto=0.5)
    # patas de delante
    for x in (146, 184):
        D.pieza(D.poli([(x - 11, 222), (x + 11, 222), (x + 10, 280), (x - 10, 280)]), BL, alto=0.7)
        D.pieza(D.elip(x, 282, 15, 9), BL, alto=0.75)
        for d in (-5, 4): D.pieza(D.linea([(x + d, 278), (x + d, 288)], 1.8, curva=False), BL_O, alto=0.03, volumen=0, grad=0, sil=False)
    # collar con cascabel
    D.pieza(D.linea([(128, 150), (165, 158), (202, 150)], 9), '#b4463d', alto=0.35, volumen=0)
    D.pieza(D.elip(165, 166, 8, 8), '#e0b352', alto=0.5)
    D.pieza(D.linea([(159, 168), (171, 168)], 1.8, curva=False), '#a57a33', alto=0.03, volumen=0, grad=0, sil=False)
    # orejas caídas
    for s_ in (-1, 1):
        D.pieza(D.blob([(165 + s_ * 40, 50), (165 + s_ * 62, 62), (165 + s_ * 66, 100), (165 + s_ * 56, 122), (165 + s_ * 44, 112), (165 + s_ * 38, 76)]), OREJ, alto=0.6)
    # cabeza con la mancha blanca y el hocico
    cab = D.pieza(D.blob([(122, 74), (136, 46), (165, 36), (194, 46), (208, 74), (206, 110), (190, 134), (165, 142), (140, 134), (124, 110)]), PEL, alto=0.9)
    D.pieza(clip(D.blob([(158, 38), (172, 38), (176, 90), (196, 110), (190, 136), (165, 144), (140, 136), (134, 110), (154, 90)]), cab), BL, alto=0.5)
    D.pieza(D.elip(165, 116, 26, 18), BL, alto=0.6)
    D.pieza(D.elip(165, 104, 8, 6), '#3b2a22', alto=0.4)
    D.pieza(D.elip(162, 102, 2.6, 1.8), '#8a7466', alto=0.05, volumen=0, grad=0, sil=False)
    D.rasgo(D.linea([(165, 110), (165, 118)], 2.2))
    D.rasgo(D.arco(157, 118, 8, 20, 150, 2.2, ry=5))
    D.rasgo(D.arco(173, 118, 8, 30, 160, 2.2, ry=5))
    D.pieza(D.blob([(158, 124), (172, 124), (174, 136), (165, 142), (156, 136)]), '#e88a8a', alto=0.4)
    D.pieza(D.linea([(165, 126), (165, 136)], 1.6, curva=False), '#c86a6a', alto=0.03, volumen=0, grad=0, sil=False)
    ojos_abiertos(D, 165, 84, 22, 5.5)
    mejillas(D, [(138, 106), (192, 106)], 7, 4.5)
    return D

def gallina(alto=240, blanca=False):
    """una gallina de corral, mirando a la izquierda, con su cresta roja (marrón o blanca)"""
    D = Dib(20, 20, 250, 250, alto, semilla=111 if blanca else 112)
    if blanca: PL, PL_O, PL_C = '#f7f1e6', '#e3d8c6', '#fffaf2'
    else: PL, PL_O, PL_C = '#c0773f', '#9c5a2c', '#d8955a'
    CRESTA, PICO, PATA = '#cf4a3f', '#e9a93b', '#e39a3b'
    # patas
    for x0, x1 in ((124, 120), (154, 156)):
        D.pieza(D.linea([(x0, 196), (x1, 230)], 5.5, curva=False), PATA, alto=0.3)
        for dx in (-9, 0, 9):
            D.pieza(D.linea([(x1, 230), (x1 + dx, 238)], 3.5, curva=False), PATA, alto=0.2, volumen=0)
    # cola de plumas, hacia arriba
    for pts in ([(196, 118), (206, 70), (224, 56), (232, 76), (222, 126)], [(204, 126), (226, 84), (244, 80), (246, 102), (226, 140)],
                [(190, 112), (194, 64), (206, 46), (216, 62), (210, 118)]):
        D.pieza(D.blob(pts), PL_O, alto=0.5)
    # cuerpo
    cue = D.pieza(D.blob([(70, 120), (100, 92), (150, 86), (200, 100), (224, 130), (216, 170), (188, 196), (130, 204), (86, 190), (62, 160)]), PL, alto=0.9)
    # ala con sus plumas
    ala = D.pieza(clip(D.blob([(116, 124), (150, 112), (190, 122), (204, 150), (184, 174), (146, 178), (120, 160)]), cue), PL_O, alto=0.4)
    for cx, cy in ((150, 160), (172, 158), (190, 150)):
        D.pieza(clip(D.arco(cx, cy, 12, 20, 160, 2.2), ala), PL_C, alto=0.05, volumen=0, grad=0, sil=False)
    D.pieza(clip(D.blob([(76, 150), (120, 160), (150, 196), (96, 190)]), cue), PL_C, alto=0.1, volumen=0, grad=0, sil=False)
    # cabeza con cresta, pico y barbilla
    for cx, cy, r in ((64, 48, 9), (78, 42, 10), (93, 48, 9)):
        D.pieza(D.elip(cx, cy, r, r), CRESTA, alto=0.5)
    D.pieza(D.elip(78, 80, 31, 30), PL, alto=0.9)
    D.pieza(D.poli([(52, 74), (32, 84), (52, 92)]), PICO, alto=0.5)
    D.pieza(D.elip(56, 102, 7, 10), CRESTA, alto=0.5)
    D.pieza(D.elip(72, 74, 4.6, 5.2), '#3b2a22', alto=0.2, volumen=0)
    D.pieza(D.elip(70.5, 72, 1.6, 1.6), '#ffffff', alto=0.05, volumen=0, grad=0, sil=False)
    D.pieza(D.elip(86, 90, 7, 4.5), '#f1a493', alto=0.05, volumen=0, grad=0, sil=False)
    return D

CAJA_PANDERETA = (140, 70, 372, 476)
MANO_PANDERETA = (204, 300)         # donde la mano agarra la pandereta (de ahí se mece)

def pandereta(alto=500):
    """la pandereta sola, con la mano que la agarra por el aro, en el mismo lienzo que la pastorcilla (para que se meza)"""
    D = Dib(*CAJA_PANDERETA, alto, semilla=122)
    MAD, MAD_O = '#cf9a55', '#a9773a'
    import math
    cx, cy, r = 186, 336, 34
    for pts, c in (([(cx - 6, cy + r - 2), (cx - 12, cy + r + 18), (cx - 6, cy + r + 36)], '#b4463d'),   # cintas, colgando
                   ([(cx + 6, cy + r - 2), (cx + 10, cy + r + 16), (cx + 6, cy + r + 30)], '#e0b352')):
        D.pieza(D.linea_var(pts, 6, 3.5), c, alto=0.3)
    D.pieza(D.elip(cx, cy, r, r), MAD, alto=0.6)
    D.pieza(D.elip(cx, cy, r - 7, r - 7), '#f6ecd6', alto=0.4)
    D.pieza(D.arco(cx, cy, r - 14, 200, 300, 2.4), '#e6d6b6', alto=0.03, volumen=0, grad=0, sil=False)
    D.pieza(D.arco(cx, cy, r - 3.5, 0, 360, 1.6), MAD_O, alto=0.03, volumen=0, grad=0, sil=False)
    for k in range(6):                                  # las sonajas de latón
        a = math.radians(-90 + 30 + k * 60)
        x, y = cx + math.cos(a) * (r - 0.5), cy + math.sin(a) * (r - 0.5)
        D.pieza(D.elip(x, y, 7.5, 7.5), MAD_O, alto=0.3)
        D.pieza(D.elip(x, y, 5, 5), '#e8c15a', alto=0.5)
        D.pieza(D.elip(x - 1.4, y - 1.4, 1.7, 1.7), '#fff3c4', alto=0.05, volumen=0, grad=0, sil=False)
    D.pieza(D.elip(cx - 6, cy - 2, 6.5, 4.6), '#c2544a', alto=0.05, volumen=0, grad=0, sil=False)                # una flor pintada
    for dx, dy in ((-16, 4), (-4, 8), (-10, -12)):
        D.pieza(D.elip(cx + dx, cy + dy, 3.8, 2.8), '#6f8a6a', alto=0.05, volumen=0, grad=0, sil=False)
    D.pieza(D.elip(*MANO_PANDERETA, 11, 10), PIEL, alto=0.95)                                                    # la mano, por el aro
    return D

def pastorcilla_pandereta(alto=500, con_pandereta=True):
    """otra pastorcilla, tranquila, con su pandereta en la mano junto a la falda: melena morena con diadema roja,
    toquilla cruzada y falda verde con cintas"""
    D = Dib(*CAJA_PANDERETA, alto, semilla=121)
    FAL, FAL_O, FAL_C = '#4f7f7b', '#3f6a66', '#6a9a94'
    TOQ, TOQ_O = '#b9555f', '#9c424c'
    CAM, CAM_O = '#f5ede0', '#e4d8c4'
    PELO, PELO_O = '#3d2618', '#2c1a10'
    # zapatitos
    for x in (242, 280):
        D.pieza(D.elip(x, 458, 16, 8), '#4a3a44', alto=0.5)
    # la melena por detrás, hasta los hombros
    D.pieza(D.blob([(214, 118), (236, 92), (262, 86), (288, 92), (308, 118), (314, 170), (312, 214), (294, 222), (262, 214), (228, 222), (210, 214), (208, 170)]), PELO_O, alto=0.5)
    # falda de vuelo, con dos cintas cerca del bajo
    fal = D.pieza(D.blob([(232, 292), (288, 292), (306, 330), (322, 390), (336, 448), (290, 456), (230, 456), (184, 448),
                          (198, 390), (214, 330)]), FAL, alto=0.9)
    for pts in ([(226, 340), (212, 448)], [(260, 336), (260, 452)], [(294, 340), (308, 448)]):
        D.pieza(clip(D.linea(pts, 4.5), fal), FAL_O, alto=0.2, volumen=0)
    for y, c in ((414, '#e0b352'), (428, '#b4463d')):
        D.pieza(clip(D.poli([(170, y), (350, y), (350, y + 6), (170, y + 6)]), fal), c, alto=0.15, volumen=0)
    D.pieza(clip(D.poli([(170, 440), (350, 440), (350, 462), (170, 462)]), fal), FAL_C, alto=0.3)
    # blusa y fajín
    D.pieza(D.blob([(228, 206), (292, 206), (300, 240), (294, 298), (226, 298), (220, 240)]), CAM, alto=0.5)
    D.pieza(D.linea([(224, 296), (296, 296)], 8, curva=False), FAL_O, alto=0.35, volumen=0)
    # los dos brazos caídos junto al cuerpo: la mano derecha (a la izquierda) lleva la pandereta
    for s_ in (-1, 1):
        D.pieza(D.elip(260 + s_ * 40, 222, 19, 17), CAM, alto=0.85)
        D.pieza(D.linea([(260 + s_ * 46, 228), (260 + s_ * 52, 266), (260 + s_ * 56, 292)], 16), CAM, alto=0.8)
        D.pieza(D.arco(260 + s_ * 50, 262, 9, 200, 340, 2), CAM_O, alto=0.05, volumen=0, grad=0, sil=False)
    D.pieza(D.elip(316, 302, 10, 10), PIEL, alto=0.95)
    if con_pandereta:
        P = pandereta(alto)
        D.L.rgb = D.L.rgb * (1 - P.L.a[..., None]) + P.L.rgb * P.L.a[..., None]; D.L.a = np.maximum(D.L.a, P.L.a)
    # la toquilla de lana cruzada sobre el pecho
    for s_ in (-1, 1):
        D.pieza(D.blob([(260 + s_ * 34, 202), (260 + s_ * 44, 218), (260 - s_ * 8, 282), (260 - s_ * 16, 270)]), TOQ if s_ < 0 else TOQ_O, alto=0.7)
    D.pieza(D.blob([(242, 200), (278, 200), (284, 214), (260, 246), (236, 214)]), TOQ, alto=0.75)
    # cuello y cara
    D.pieza(D.poli([(246, 188), (274, 188), (274, 206), (246, 206)]), PIEL_S, alto=0.3)
    D.pieza(D.blob([(220, 150), (224, 122), (246, 108), (274, 108), (296, 122), (300, 150), (296, 178), (282, 196), (260, 202), (238, 196), (224, 178)]), PIEL, alto=0.9)
    # pelo: raya al medio, mechones cayendo por los lados, y la diadema roja con una florecita
    D.pieza(D.blob([(218, 150), (220, 116), (240, 96), (262, 92), (260, 110), (236, 122), (226, 150), (230, 196), (218, 206), (212, 180)]), PELO, alto=0.55)
    D.pieza(D.blob([(302, 150), (300, 116), (280, 96), (262, 92), (264, 110), (288, 122), (296, 150), (292, 196), (304, 206), (310, 180)]), PELO, alto=0.55)
    D.pieza(D.arco(261, 124, 41, 196, 344, 7, ry=34), '#b4463d', alto=0.35, volumen=0)
    import math
    for k in range(5):
        a = math.radians(k * 72 - 90)
        D.pieza(D.elip(296 + math.cos(a) * 6, 100 + math.sin(a) * 6, 5, 5), '#fbf3e3', alto=0.45)
    D.pieza(D.elip(296, 100, 3.6, 3.6), '#e0b352', alto=0.5)
    # cara serena, con una sonrisa cerrada
    ojos_abiertos(D, 260, 156, 19, 5.2)
    nariz(D, 260, 170, 4.2)
    sonrisa(D, 260, 178, 8, 2.4)
    mejillas(D, [(235, 174), (285, 174)], 8, 5)
    return D

CAJA_PERRO2 = (20, 20, 330, 250)
BASE_COLA2 = (272, 118)           # por donde la cola sale del cuerpo

def perro_pastor_cola(alto=300):
    """la cola del perro pastor sola, en el mismo lienzo, para que la menee"""
    D = Dib(*CAJA_PERRO2, alto, semilla=132)
    D.pieza(D.linea_var([(270, 120), (296, 100), (312, 72), (306, 48)], 20, 12), '#38323a', alto=0.5)
    D.pieza(D.linea_var([(310, 64), (306, 46)], 13, 8), '#f7f0e4', alto=0.4)
    return D

def perro_pastor(alto=300):
    """un perro pastor blanco y negro, de pie y de perfil, mirando a la izquierda, con collar azul (la cola va aparte)"""
    D = Dib(*CAJA_PERRO2, alto, semilla=131)
    NEG, NEG_O, NEG_C = '#38323a', '#29242b', '#4a434c'
    BL, BL_O = '#f7f0e4', '#e6dccb'
    # patas de atrás (la del otro lado, más oscura)
    D.pieza(D.linea([(246, 160), (252, 226)], 17), NEG_O, alto=0.5)
    D.pieza(D.elip(254, 230, 13, 7), BL_O, alto=0.5)
    D.pieza(D.linea([(258, 150), (270, 190), (262, 228)], 19), NEG, alto=0.7)
    D.pieza(D.linea([(265, 204), (262, 228)], 15), BL, alto=0.6)
    D.pieza(D.elip(266, 232, 14, 7), BL, alto=0.7)
    # patas de delante
    D.pieza(D.linea([(140, 160), (136, 226)], 16), BL_O, alto=0.5)
    D.pieza(D.elip(132, 230, 13, 7), BL_O, alto=0.5)
    D.pieza(D.linea([(118, 158), (112, 228)], 17), BL, alto=0.7)
    D.pieza(D.elip(108, 232, 14, 7), BL, alto=0.75)
    # cuerpo
    cue = D.pieza(D.blob([(100, 112), (150, 98), (220, 96), (270, 106), (286, 132), (276, 170), (230, 176), (160, 176), (112, 170), (94, 142)]), NEG, alto=0.85)
    D.pieza(clip(D.blob([(86, 118), (130, 120), (150, 150), (138, 184), (100, 184), (84, 150)]), cue), BL, alto=0.5)            # pecho blanco
    D.pieza(clip(D.blob([(150, 164), (240, 160), (250, 182), (150, 184)]), cue), BL, alto=0.4)                                  # barriga
    for pts in ([(180, 112), (186, 136)], [(206, 110), (212, 134)], [(232, 112), (238, 136)]):
        D.pieza(clip(D.linea(pts, 2.4, curva=False), cue), NEG_C, alto=0.04, volumen=0, grad=0, sil=False)                      # pelo
    # collar azul con su chapita
    D.pieza(D.linea([(86, 104), (104, 124), (118, 118)], 9), '#4c5a80', alto=0.35, volumen=0)
    D.pieza(D.elip(100, 130, 6.5, 6.5), '#e0b352', alto=0.5)
    # cabeza: el negro con la lista blanca y el hocico blanco
    cab = D.pieza(D.blob([(64, 70), (80, 46), (108, 40), (128, 56), (130, 84), (116, 106), (90, 112), (66, 108), (44, 102), (34, 90), (40, 78)]), NEG, alto=0.9)
    D.pieza(clip(D.blob([(86, 42), (98, 42), (96, 70), (76, 86), (62, 90), (60, 80), (80, 68)]), cab), BL, alto=0.5)
    D.pieza(clip(D.blob([(30, 86), (50, 80), (76, 86), (92, 100), (86, 114), (54, 110), (32, 100)]), cab), BL, alto=0.55)
    D.pieza(D.elip(36, 88, 7, 6), '#2a2428', alto=0.45)                                                                       # trufa
    D.pieza(D.elip(34, 86, 2.2, 1.6), '#8a7466', alto=0.05, volumen=0, grad=0, sil=False)
    D.pieza(D.blob([(52, 104), (62, 104), (64, 122), (58, 128), (52, 122)]), '#e88a8a', alto=0.4)                                 # lengua
    D.pieza(D.linea([(57, 108), (58, 120)], 1.5, curva=False), '#c86a6a', alto=0.03, volumen=0, grad=0, sil=False)
    D.rasgo(D.linea([(40, 98), (54, 102), (66, 100)], 2.2))
    # la oreja medio levantada, con la punta doblada
    D.pieza(D.blob([(100, 50), (112, 22), (124, 20), (128, 34), (124, 58)]), NEG, alto=0.7)
    D.pieza(D.blob([(112, 24), (124, 20), (132, 30), (124, 34)]), NEG_O, alto=0.5)
    D.pieza(D.blob([(108, 50), (116, 30), (121, 34), (118, 54)]), '#5a4a52', alto=0.1, volumen=0, grad=0, sil=False)
    # ojo y mejilla
    D.pieza(D.elip(78, 66, 5.2, 5.6), '#2b201c', alto=0.2, volumen=0)
    D.pieza(D.elip(76.4, 64.2, 1.7, 1.7), '#ffffff', alto=0.05, volumen=0, grad=0, sil=False)
    D.pieza(D.elip(74, 94, 7, 4.5), '#f1a493', alto=0.05, volumen=0, grad=0, sil=False)
    return D

if __name__ == '__main__':
    D = pastorcilla_pandereta() if 'pandereta' in sys.argv else perro_pastor() if 'pastor2' in sys.argv else pastorcilla() if 'pastorcilla' in sys.argv else pastor_farol() if 'farol' in sys.argv else perro() if 'perro' in sys.argv else pastorcillo()
    D.imagen(11).save(sys.argv[-1] if len(sys.argv) > 1 and sys.argv[-1].endswith('.png') else 'pastor.png')

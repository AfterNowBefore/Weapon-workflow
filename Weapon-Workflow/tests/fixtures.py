"""Two non-production regression fixtures. Units are mm. These exercise the API."""
def part(op,name,material,**kw):return dict(op=op,name=name,material=material,**kw)
def fixture(kind):
    blade=[ [0,-.48],[0,.48],[.14,1],[.60,.78],[1,.035],[1,-.035],[.60,-.78],[.14,-1] ]
    if kind=='sword':
        parts=[
            part('turn','Grip','Grip',stations=[[-192,16],[-160,16],[54,16],[70,17]]),
            part('turn','Heel','Trim',stations=[[-220,10],[-208,21],[-188,17]]),
            part('wrap','Crossed braid','Trim',start=-160,end=48,radius=17,turns=9),
            part('plate','Quillons','Trim',loops=[[[50,86],[87,65],[114,0],[87,-65],[50,-86],[65,0]],
                [[64,66],[80,40],[86,59]]],y0=-18,y1=18,bevel=.5),
            part('blade','Rising edge','Steel',stations=[[82,24,-21,7],[425,32,-14,6],[855,66,18,5],[1070,112,74,3],[1140,132,131,.3]],
                 section=blade,side_regions=['Steel','Steel','Steel','Edge','Edge','Edge','Steel','Steel']),
            part('sweep','Inlay','Trim',path=[[94,-6,7,1.2],[420,-5,12,1],[840,-4,42,.55],[1030,-3,95,.15]])]
        anchors={'Heel':[-220,0,0],'Tip':[1140,0,132],'Grip':[0,0,0]}
    else:
        parts=[
            part('turn','Shaft','Grip',stations=[[-1230,13],[-250,15],[250,15],[900,14]],sides=20),
            part('turn','Grip','Steel',stations=[[-165,15],[-151,17],[151,17],[165,15]]),
            part('turn','Tail ferrule','Trim',stations=[[-1380,.5],[-1260,22],[-1210,14]]),
            part('turn','Socket','Trim',stations=[[840,14],[865,23],[900,19],[974,13]]),
            part('plate','Open head','Steel',loops=[[[925,0],[1080,81],[1210,58],[1550,0],[1210,-58],[1080,-81]],
                 [[1030,0],[1120,-49],[1410,0],[1120,49]]],y0=-8,y1=8,wall='Edge',bevel=.9),
            part('loft','Fin','Edge',rings=[[[888,-6,0],[888,6,0],[888,0,20]],[[990,-7,3],[990,7,3],[990,0,71]],[[1040,-.4,85],[1040,.4,85],[1040,0,87]]])]
        anchors={'Heel':[-1380,0,0],'Tip':[1550,0,0],'Grip':[0,0,0],'Socket':[900,0,0]}
    return dict(parts=parts,anchors=anchors)

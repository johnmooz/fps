"""Catalogue des matières : texture, taille d'un carreau en mètres, teinte, rugosité, métal, bruit de pas."""
import json,os,numpy as np,cv2
TEX=os.environ.get('TEX','/tmp/t/tex')
M={}
def m(i,t,met=2,c='#ffffff',r=1,k=0,s='pierre',n=1): M[i]=dict(t=t,m=met,c=c,r=r,k=k,s=s,n=n)
# désert
m('sable','sand_01',4,'#e8cfa4',1,0,'sable');m('gres','sandstone_blocks_05',2.4);m('torchis','plastered_wall',3,'#d4b490');m('torchis2','patterned_clay_plaster',2.4,'#fff0dc');m('chaux','plastered_wall',3,'#f3e2c8');m('dalleS','patio_tiles',2.4,'#e9d2b5');m('terre','patio_tiles',2,'#d5a184');m('mosaique','square_tiles_02',1.4,'#bcd6e0')
# port
m('asphalte','asphalt_04',4,'#8f9296');m('asphalte2','asphalt_02',4,'#d0d0d0');m('beton','concrete_wall_008',3,'#dcdcd6');m('beton2','grey_plaster',3,'#d6d8d4');m('betonSol','concrete_floor_worn_001',3,'#d5d5d0');m('hangarSol','hangar_concrete_floor',4,'#cfc9c0');m('tole','corrugated_iron_02',2.2,'#dfe6ea',.8,.35,'metal');m('toleB','corrugated_iron_02',2.2,'#6f9ec4',.8,.2,'metal');m('conteneurV','container_side',2.4,'#c7d9c2',.8,.1,'metal');m('conteneurR','box_profile_metal_sheet',2.4,'#ffb9a8',.8,.1,'metal');m('conteneurB','blue_metal_plate',2.6,'#d9ecff',.8,.1,'metal');m('conteneurJ','box_profile_metal_sheet',2.4,'#ffffff',.8,.1,'metal');m('brique','factory_brick',2.4);m('rouille','rusty_metal_02',2,'#c9b9a8',1,.3,'metal');m('larmee','metal_plate',1,'#aeb3b8',.7,.6,'metal',1);m('acier','metal_plate_02',1.6,'#c9d0d6',.6,.7,'metal',.6)
# neige
m('neige','snow_02',4,'#ffffff',1,0,'sable');m('neige2','snow_floor',2.5,'#ffffff',1,0,'sable');m('rondins','wood_plank_wall',2,'#ffdcb4',1,0,'bois');m('planchesB','weathered_brown_planks',2,'#e9c9a4',1,0,'bois');m('parquet','wooden_floor_02',2,'#e8c8a2',1,0,'bois');m('moellon','stone_wall',2.2,'#d5d5d8');m('ardoise','roof_slates_02',2.4,'#8d98a6');m('roche','rock_face',5,'#9aa0a8')
# village
m('paves','cobblestone_floor_08',2.6);m('pavesM','cobblestone_floor_04',2.6);m('briqueR','red_brick_03',2);m('enduitB','white_plaster_02',3,'#fbf6ea');m('enduitJ','white_plaster_02',3,'#f0d08f');m('enduitR','white_plaster_02',3,'#dc9c84');m('enduitV','white_plaster_02',3,'#a9c0a4');m('tuiles','clay_roof_tiles_02',2,'#d8a896');m('chevron','herringbone_parquet',1.8,'#ffffff',.8,0,'bois');m('trottoir','pavement_02',2.6);m('damier','floor_tiles_06',2.4,'#ffffff',.6);m('volet','wood_shutter',1.2,'#ffffff',1,0,'bois');m('boisF','dark_wood',1.6,'#8a8078',.9,0,'bois');m('herbe','leafy_grass',3,'#b9d08a',1,0,'sable')
# bureaux
m('blanc','white_stucco',3,'#f4f4f2');m('grisC','white_stucco',3,'#aeb4ba');m('bleuN','white_stucco',3,'#3d5f7e');m('orange','white_stucco',3,'#d9793a');m('dalleG','large_grey_tiles',2.4,'#c5cbd0',.35);m('marbre','marble_01',2.4,'#f2efe8',.35);m('moquette','dirty_carpet',2,'#7f93a8',1,0,'sable');m('moquette2','dirty_carpet',2,'#b9b2a8',1,0,'sable');m('chene','oak_veneer_01',1.6,'#ffffff',.6,0,'bois');m('noyer','walnut_veneer',1.6,'#ffffff',.6,0,'bois');m('plafond','white_stucco',3,'#e6e6e2');m('gravier','concrete_tiles_02',2.4,'#a9adb0');m('carrelage','long_white_tiles',1.6,'#ffffff',.4)
# accessoires
m('caisse','plywood',1.4,'#ffffff',1,0,'bois');m('planches','brown_planks_03',1.6,'#e9d9c4',1,0,'bois');m('table','wood_table_worn',1.2,'#ffffff',.8,0,'bois');m('vertA','green_metal_rust',1.6,'#ffffff',.9,.1,'metal');m('noir','white_stucco',2,'#26282b',.55,0,'metal');m('grisF','white_stucco',2,'#5d6368',.6,.2,'metal');m('blancM','white_stucco',2,'#e8eaec',.4,.1,'metal');m('rougeM','white_stucco',2,'#b3322a',.4,.1,'metal');m('jauneM','white_stucco',2,'#e0a92c',.45,.1,'metal');m('jute','hessian_230',.6,'#b9b092',1,0,'sable');m('toile','hessian_230',.5,'#8b9a6a',1,0,'sable');m('toileR','hessian_230',.5,'#c8553a',1,0,'sable');m('toileB','hessian_230',.5,'#4f7fa6',1,0,'sable');m('cuir','white_stucco',.5,'#3a2a22',.5,0,'sable');m('tissu','dirty_carpet',.5,'#44586e',1,0,'sable');m('carton','plywood',2,'#d2a878',1,0,'bois');m('ecorce','bark_brown_02',1.2,'#ffffff',1,0,'bois');m('verreB','white_stucco',2,'#2d5a44',.1,0,'pierre',0);m('ecran','white_stucco',2,'#0c1016',.12,0,'pierre',0)
# armes
m('gAcier','white_stucco',.4,'#1c1d20',.46,.55,'metal',.12);m('gAcier_u','white_stucco',.4,'#46484c',.42,.6,'metal',.12);m('gPoly','white_stucco',.16,'#131416',.6,0,'metal',.7);m('gPoly_u','white_stucco',.16,'#222427',.5,0,'metal',.3);m('gTan','white_stucco',.16,'#5a4c34',.7,0,'metal',.6);m('gTan_u','white_stucco',.16,'#6f6147',.6,0,'metal',.3);m('gInox','white_stucco',.4,'#5d6064',.36,.85,'metal',.1);m('gInox_u','white_stucco',.4,'#8f9296',.3,.85,'metal',.1);m('gBois','walnut_veneer',.5,'#8a6a4c',.5,0,'bois',.5);m('gBois_u','walnut_veneer',.5,'#a5825f',.45,0,'bois',.5);m('gLaiton','white_stucco',.4,'#c99a3c',.3,1,'metal',.1);m('gRouge','white_stucco',.4,'#a3261e',.5,0,'metal',.2);m('gVerre','white_stucco',2,'#0a1626',.04,.4,'metal',0)
# lumineux et feuillages (dessinés dans le moteur)
m('lampe',None,1,'#fff1d8');m('lampeF',None,1,'#e6f1ff');m('neonR',None,1,'#ff5a3c');m('neonB',None,1,'#4fb7ff');m('ecranA',None,1,'#7fb8e8');m('sapin','@sapin',1,'#ffffff',1,0,'sable');m('palme','@palme',1,'#ffffff',1,0,'sable');m('feuille','@feuille',1,'#ffffff',1,0,'sable')
m('ville','@ville',1,'#ffffff');m('eau','white_stucco',9,'#0f2a35',.08,0,'sable',2.5)
def lin(h): c=np.array([int(h[i:i+2],16) for i in(1,3,5)])/255;return np.where(c<.04045,c/12.92,((c+.055)/1.055)**2.4)
def albedo():
    A={}
    for i,d in M.items():
        t=lin(d['c'])
        if d['t'] and d['t'][0]!='@':
            im=cv2.imread(f"{TEX}/{d['t']}_c.webp")[:,:,::-1]/255.;t=t*np.where(im<.04045,im/12.92,((im+.055)/1.055)**2.4).mean((0,1))
        elif d['t']: t=np.array([.05,.09,.03])
        A[i]=np.clip(t,0,.85)
    return A
if __name__=='__main__':
    import shutil
    D='../jeu/tex';os.makedirs(D,exist_ok=True);[os.remove(f'{D}/{f}') for f in os.listdir(D) if f.endswith('.webp')]
    for t in {d['t'] for d in M.values() if d['t'] and d['t'][0]!='@'}:
        for s in 'cn': shutil.copy(f'{TEX}/{t}_{s}.webp',f'{D}/{t}_{s}.webp')
    open('../jeu/js/materiaux.js','w').write('// généré par outils/materiaux.py\nexport const MATERIAUX='+json.dumps(M,separators=(',',':'))+';\n');print(len(M),'matières',sum(os.path.getsize(f'{D}/{f}') for f in os.listdir(D))//1024,'Ko')

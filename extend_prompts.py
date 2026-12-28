import json
from pathlib import Path
p=Path('prompts.json')
a=json.loads(p.read_text())[:12]
additional=[
("animal anatomy","A sharp wildlife photograph of a kingfisher perched on a thin branch above a river, blue and orange feathers, one small fish in its beak, soft forest background.",["kingfisher","branch above river","blue and orange plumage","fish in beak","coherent bird anatomy"]),
("macro nature","An extreme macro photograph of a dew-covered rose petal with a small ladybug near its edge, soft morning light, shallow depth of field.",["rose petal","dew droplets","one ladybug","macro detail","shallow focus"]),
("urban night","A rainy Tokyo alley at night with glowing neon shop signs, reflections in puddles, two pedestrians with umbrellas, documentary street photography.",["night alley","neon lights","wet reflections","two pedestrians","umbrellas"]),
("daylight documentary","A crowded outdoor vegetable market at midday, stalls of fresh tomatoes and leafy greens, people shopping, natural candid reportage composition.",["market stalls","tomatoes","leafy greens","multiple shoppers","daylight"]),
("portrait expression","A close-up editorial portrait of an elderly man with silver hair and round spectacles, thoughtful expression, soft side lighting, neutral textured backdrop.",["elderly man","silver hair","round glasses","thoughtful expression","natural facial structure"]),
("full-body anatomy","A full-length photograph of a ballet dancer balancing on one foot in an empty dance studio, pale blue dress, arms stretched elegantly, mirror on the left.",["full body","one foot balancing","blue dress","coherent limbs","mirror on left"]),
("object interaction","A child's hands carefully folding a bright yellow paper crane on a wooden table, with three sheets of colored origami paper nearby, close-up photography.",["hands folding paper","yellow crane","wooden table","three sheets","plausible fingers"]),
("counting and color","Exactly four blue coffee mugs arranged in a straight row, and exactly one orange mug at the far right, clean white background, each handle visible.",["four blue mugs","one orange mug","orange far right","row","handles visible"]),
("nested spatial relations","A green book lies underneath a small red apple on a desk. A yellow pencil sits to the right of the book. A blue vase is behind the apple.",["green book","red apple atop book","yellow pencil right","blue vase behind","coherent scene"]),
("attribute binding","Two cats sitting side by side: the left cat is white with a red collar, and the right cat is black with a blue collar. Plain background, photographic detail.",["two cats","white left cat","red collar left","black right cat","blue collar right"]),
("negative constraint","A clean minimalist breakfast table with a single empty white plate and a stainless steel fork on the left. No food, no cup, no knife.",["one empty plate","fork on left","no food","no cup","no knife"]),
("typography simple","A bold flat poster with a bright yellow background and black text reading exactly 'MAKE IT SIMPLE'. Large centered lettering, no other text.",["yellow background","black letters","exact text","centered","no extra text"]),
("typography bilingual Chinese","A red lantern hanging outside a traditional tea shop, with a simple white sign reading exactly '茶馆' in black Chinese characters. No other writing.",["red lantern","tea shop","white sign","exact 茶馆","no extra writing"]),
("typography Hindi","A clean white cafe sign with large navy Devanagari text reading exactly 'नमस्ते', hanging on a warm wooden wall. No additional text.",["white sign","navy letters","exact नमस्ते","wooden wall","no additional text"]),
("typography Bengali","A simple blue poster with white Bengali letters reading exactly 'স্বাগতম', centered with a thin border. No other text or icons.",["blue poster","white Bengali letters","exact স্বাগতম","centered border","no extra graphics"]),
("typography numeric","A clean digital alarm clock on a bedside table displaying exactly '07:45' in bright green digits, dim bedroom light.",["alarm clock","exact 07:45","green digits","bedside table","dim light"]),
("document layout","A minimal book cover on a neutral background with the title 'THE QUIET FOREST' and author line 'MAYA SEN', centered over a green woodland illustration.",["book cover","exact title","exact author","green forest illustration","centered hierarchy"]),
("architectural geometry","A symmetrical white marble hallway with repeating archways and a checkerboard floor, centered vanishing point, soft natural illumination.",["white marble hallway","repeating arches","checkerboard floor","symmetry","perspective"]),
("interior night","A cozy reading corner at night with a deep green armchair, a warm floor lamp, a bookshelf and a large rainy window, realistic interior photography.",["green armchair","floor lamp","bookshelf","rainy window","warm interior"]),
("architecture exterior","A contemporary glass house beside a calm lake, a wooden deck and tall birch trees, reflection in water, bright overcast sky.",["glass house","lake","wooden deck","birches","coherent reflection"]),
("landscape weather","A sweeping alpine landscape with a winding turquoise river, rocky peaks covered in snow, golden autumn trees and distant mist.",["turquoise river","snowy rocky peaks","gold autumn trees","mist","depth"]),
("aerial","A top-down aerial photograph of a lush green tea plantation with curved terraced rows and a narrow path winding through them.",["aerial top-down view","green tea plantation","curved rows","winding path","coherent geometry"]),
("cinematic science fiction","A cinematic futuristic train station on a distant planet with one sleek silver train, high curved glass roof, a violet sky and tiny travelers, realistic scale.",["train station","silver train","curved glass roof","violet sky","small travelers"]),
("fantasy","A painterly fantasy illustration of a floating island with an ancient library and waterfall spilling into clouds, warm magical lanterns, richly detailed.",["floating island","ancient library","waterfall","clouds","warm lanterns"]),
("historical painting","An oil painting of a Renaissance-era harbor with wooden sailing ships, stone buildings, and merchants in period clothing under a pale morning sky.",["harbor","wooden ships","stone buildings","period clothing","oil painting"]),
("anime style","An original anime-style illustration of a young adult musician playing a violin on a rooftop at sunset, city skyline, wind moving the scarf, clean expressive line art.",["adult musician","violin","rooftop","city sunset","clean line art"]),
("pixel art","A crisp pixel-art scene of a little seaside town at dusk with a lighthouse, colorful rooftops and a small sailboat, limited palette, clearly visible square pixels.",["pixel style","seaside town","lighthouse","rooftops","one sailboat"]),
("clay render","A playful claymation-style miniature of a small orange robot watering a green plant in a tiny blue pot, pastel studio background.",["clay look","orange robot","green plant","blue pot","watering interaction"]),
("isometric game art","A clean isometric illustration of a tiny cafe with four visible tables, a counter, and potted plants, cutaway walls on a pale background.",["isometric cafe","four visible tables","counter","plants","cutaway walls"]),
("line illustration","A simple black ink botanical illustration of a fern leaf on white paper, fine engraved lines and clear negative space, no lettering.",["fern leaf","fine lines","black ink","white paper","no lettering"]),
("glass and refraction","A transparent glass of sparkling water with ice cubes and a thin lemon slice on a blue surface, sunlight passing through the glass, realistic caustic patterns.",["glass","ice cubes","lemon slice","blue surface","refraction"]),
("metal fabric texture","An elegant still life with a polished copper kettle, a folded emerald silk cloth and a dark wooden table, dramatic directional light, realistic material textures.",["copper kettle","emerald silk","wood table","directional light","distinct material textures"]),
("food arrangement","A neatly presented sushi plate with exactly six salmon nigiri, a small mound of wasabi on the left, ginger on the right, overhead photograph.",["six nigiri","salmon","wasabi left","ginger right","overhead"]),
("product packaging","A premium matte white skincare tube standing beside a matching round jar on a pale pink pedestal, soft shadows, minimal product advertising, no text.",["white tube","round jar","pink pedestal","soft shadows","no text"]),
("medical educational diagram","A clean educational illustration of a human heart cross-section with red and blue vessels, arrows showing circulation, a white background, no labels.",["heart cross-section","red vessels","blue vessels","circulation arrows","no labels"]),
("map diagram","A simplified illustrated island map with a mountain in the north, a village in the south, a beach in the east and a winding river flowing from mountain to sea.",["island map","mountain north","village south","beach east","river to sea"]),
("complex composition","A bustling train platform with a red suitcase in the foreground, a woman in a yellow coat reading a book on a bench, a blue train in the background.",["red suitcase foreground","yellow coat","book","bench","blue train background"]),
("surreal composition","A surreal realistic photograph of a giant translucent jellyfish floating above a small desert town at twilight, stars visible, warm windows contrasted with cool blue light.",["giant jellyfish","desert town","twilight stars","warm windows","cool blue glow"])
]
assert len(additional)==38
for i,(c,t,k) in enumerate(additional,13):a.append(dict(id=f'P{i:02}',category=c,prompt=t,checks=k))
assert len(a)==50 and len({x['prompt'] for x in a})==50
p.write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
labels=Path('imagenet_classes.txt').read_text().splitlines()
classes=json.loads(Path('sit-classes.json').read_text())[:12]
extra=[7,14,21,30,47,62,77,88,99,112,130,144,151,167,180,200,226,245,260,290,310,332,350,366,396,404,437,455,500,534,579,620,650,682,720,804,867,940]
assert len(extra)==38
for j,i in enumerate(extra,13):classes.append(dict(id=f'S{j:02}',category='class-conditional',class_id=i,label=labels[i],prompt=f'ImageNet class ID {i}: {labels[i]}',checks=[f'Class {labels[i]} recognizable']))
assert len(classes)==50 and len({x['class_id'] for x in classes})==50
Path('sit-classes.json').write_text(json.dumps(classes,ensure_ascii=False,indent=2)+'\n')
print('Locked',len(a),'text prompts,',len(classes),'class-condition cases')

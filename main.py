import os
line = 'Simmer miso, garlic, ginger and sesame in rich pork stock 10 minutes, pour over noodles boiled 2 minutes, season with soy and chili oil, crown with a 6-minute jammy egg, scallions and nori.'
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt","w",encoding="utf-8").write(line)
print(line)

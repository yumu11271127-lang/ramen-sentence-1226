import os
line = "Simmer miso, garlic, ginger and sesame in rich pork stock 10 minutes, pour over springy ramen noodles boiled 2 minutes, season with soy and chili oil, crown with a 6-minute jammy egg, scallions and nori."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)

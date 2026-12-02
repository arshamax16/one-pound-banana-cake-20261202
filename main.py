import os

RECIPE = """ONE POUND, ONE PERFECT BANANA CAKE

Ingredients, 1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs (about 8), very ripe bananas, mashed; plus 2 tsp baking powder, 1 tsp vanilla, a pinch of salt.

Method: Heat oven to 170C (325F). Grease and line a 23 cm tin. Beat butter and sugar 4-5 minutes until pale. Beat in eggs one at a time, then banana and vanilla. Fold in flour, baking powder and salt in two batches; stop when no dry flour shows. Bake 55-65 minutes, until a skewer comes out clean and the top springs back. Cool 15 minutes in the tin, then on a rack.

Variations: Chocolate chip - fold in 100 g dark chocolate chips. Walnut spice - add 80 g chopped walnuts and 1 tsp cinnamon.

Tips: Moist crumb - use black-spotted bananas and check at 55 minutes; overbaking dries it. Even rise - room-temperature ingredients, a fully preheated oven, no peeking for 40 minutes. Banana flavour - mash bananas until almost liquid and add the salt; riper banana, stronger flavour."""

def main():
    os.makedirs("/output", exist_ok=True)
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)

if __name__ == "__main__":
    main()

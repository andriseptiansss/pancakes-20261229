import os

LINE = (
    "1c flour:\u00bec buttermilk (4:3), 2tsp baking powder, \u00bdtsp soda, "
    "1 egg, 1T sugar, salt: don't stir smooth, rest 10min, "
    "fry \u00bcc each med-low in butter, lid on, steam tall, "
    "flip when bubbles pop, stay open."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()

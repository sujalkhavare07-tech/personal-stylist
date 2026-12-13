outfits = {
    ("casual", "hot"): "T-shirt, shorts and sneakers",
    ("casual", "cold"): "Hoodie, jeans and sneakers",
    ("formal", "hot"): "Cotton shirt, trousers and loafers",
    ("formal", "cold"): "Blazer, shirt, trousers and boots",
}

occasion = input("Occasion (casual/formal): ").strip().lower()
weather = input("Weather (hot/cold): ").strip().lower()

print(outfits.get((occasion, weather), "Sorry, try the listed options."))

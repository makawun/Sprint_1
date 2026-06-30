world_champions = {
    2002: 'Бразилия',
    2006: 'Италия',
    2010: 'Испания',
    2014: 'Германия',
    2018: 'Франция',
}

world_champions[2022] = 'Аргентина'

country = 'Италия'

for champion in world_champions.values():
    if champion == country:
        text = 'Италия cтановилась чемпионом мира по футболу в 21 веке!'
        break
    else:
        text = 'Италия не выигрывала чемпионат мира по футболу в 21 веке.'

print(text)
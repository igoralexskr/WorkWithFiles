with open('recipes.txt') as f:
    cook_book = {}

    while True:
        s = f.readline().strip()

        if s == '':
            break

        cook_book[s] = []

        for i in range(int(f.readline().strip())):
            line = f.readline().strip().split('|')
            cook_book[s].append({'ingredient_name': line[0].strip(), 'quantity': int(line[1].strip()), 'measure': line[2].strip()})
        f.readline()


    print(cook_book)
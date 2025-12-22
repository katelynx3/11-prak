for bull in range(11):
    for cow in range(21):
        for telenok in range(201):
            if bull * 10 + cow * 5 + telenok * 0.5 == 100:
                print(f'''Быков: {bull}
Коров: {cow}
Телят: {telenok}''')

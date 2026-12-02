# coding: iso-8859-1 -*-

import random


while (True):
    try:
        valik = input("Vali ülesande number (1-13): ")
        try: 
            valik = int(valik)
        except ValueError:
            print("Pead sisestama numbri!")
            continue
        if (valik < 1 or valik > 13):
            print("Pead sisestama ülesande numbri 1-13")
            continue
    except TypeError as e:
        print("Tekkis viga! ", e)
        break

    if (valik == 8):
        # 8. Võrdse pikkusega sõned
        arrays = [
            ["tamm", "taevas", "elevant"],
            ["a", "aa", "aaa", "aaaa", "aaaaa"],
            ["qweasdqweas", "q", "rteww", "ewqqqqq"],
        ]

        print("Algne: ", arrays)
        # saame kõige pikema muutuja listis
        def get_max_size(arr: list[str]) -> int:
            largest = 0
            for el in arr:
                length = len(el)
                if (length > largest):
                    largest = length
            return largest

        for i in range(len(arrays)):
            arr = arrays[i]
            suurim = get_max_size(arr)
            for i in range(len(arr)):
                # kui muutuja pole kõige pikem, lisame sellele lõppu piisavalt palju '_' sümboleid kuni see on sama pikk
                while (len(arr[i]) != suurim):
                    arr[i] += "_"

        print("Uus: ", arrays)
        break

    # 9. Nime kontroll
    elif (valik == 9):
        try:
            nimi = input("Sisesta oma nimi: ")
            if (not nimi.isalpha()):
                print("Tohid sisestada ainult tähti.")
                break
            print("Tere tulemast", nimi.capitalize(), "!")
            taishaalikud = "aeiouõäöü"
            num_tais = 0
            for c in nimi:
                if (c in taishaalikud):
                    num_tais += 1
            print(f"Sinu nimes on {len(nimi)} tähte, {num_tais} täishäälikut ja {len(nimi) - num_tais} kaashäälikut.")

            let_count = []
            jarjestikus = ""
            for c in nimi:
                if (c in let_count):
                    continue
                let_count.append(c)
                jarjestikus += c

            arr = jarjestikus.split()
            arr.sort()

            print("Sinu nimi tähestiku järjekorras ja ilma kordusteta:", "".join(arr).capitalize())
            break
        except TypeError as e:
            print("Tekkis viga! ", e)
            break
    # 10. Töötajate andmed 
    elif (valik == 10):
        nimed = ["Kalle", "Jaanus", "Ainari", "Teele"]
        palgad = [10_000, 3682, 0, 1750]
        vanused = [38, 42, 19, 34]
        
        suurim_idx = 0
        keskmine = sum(palgad) / len(palgad)
        yle: list[int] = []
        alla: list[int] = []
        for i in range(len(palgad)):
            if (palgad[i] > palgad[suurim_idx]):
                suurim_idx = i
            if (palgad[i] <= keskmine):
                alla.append(i)
            elif (palgad[i] > keskmine):
                yle.append(i) # index
        print("Suurima palgaga töötaja on", nimed[suurim_idx])
        print("Keskmine töötajate palk on", keskmine)
        print(f"{len(yle)} töötaja{"t" if len(yle) != 1 else ""} teenib üle keskmise palga")

        kesk_yle = 0
        for i in yle:
            kesk_yle += vanused[i]
        kesk_yle = kesk_yle // len(yle)

        kesk_alla = 0
        for i in alla:
            kesk_alla += vanused[i]
        kesk_alla = kesk_alla // len(alla)

        print(f"Keskmine vanus grupis kes teenivad alla keskmise palga: ", kesk_alla)
        print(f"Keskmine vanus grupis kes teenivad üle keskmise palga: ", kesk_yle)
        break

    # 13. Arva sõna ära 
    elif (valik == 13):

        def let_at_idx(suvaline: str, taht: str, arr: list[str]):
            for i in range(len(suvaline)):
                # olemas_idx = None
                # try:
                #    olemas_idx = arr.index(taht)
                # except:
                #    continue
                idx = suvaline.find(taht, i) # None if not olemas_idx.is_integer() else olemas_idx)
                if (idx != -1):
                    arr[idx] = taht


        sonad = ["aaad", "beed", "seed"]#["python", "snake", "code", "word", "wage", "soy"]
        suvaline = random.choice(sonad)
        arvatud = False
        print(f"Pead ära arvama sõna mille pikkus on {len(suvaline)} tähte.")
        arr = []
        for i in range(len(suvaline)):
            arr.append("_")

        while (not arvatud):
            if ("".join(arr) == suvaline):
                arvatud = True
                print("Arvasid sõna ära! Sõna oli \"" + suvaline + "\"!")
                break
            taht = input(f"Praegune seis: {" ".join(arr)}. Sisesta täht: ")
            if (taht not in suvaline):
                print("Seda tähte ei ole sõnas!")
                continue
            else:
                let_at_idx(suvaline, taht, arr)
        break

print("Programm lõppes.")
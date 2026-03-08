import pandas as panda

df = panda.read_excel("zkouska.xlsx")

rows = []

day_date = str(input("Zadejte datum: "))
type_entepneurship = str(input("Zadejte typ podnikání: "))
mail_specification = str(input("Zadejte specifikaci mailu: "))
row_amount = int(input("Zadejte počet řádků, které se mají vygenerovat: "))

for i in range(row_amount):
    rows.append({
        "datum": day_date,
        "typ_podnikani": type_entepneurship,
        "specifikace_mailu": mail_specification
    })

new_rows = panda.DataFrame(rows)
df = panda.concat([df, new_rows], ignore_index=True)
df.to_excel("zkouska.xlsx", index=False)
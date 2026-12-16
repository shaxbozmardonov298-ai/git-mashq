def chegirma_hisobla(asosiy_narx: int, foiz: int) -> int:
    return asosiy_narx - asosiy_narx * foiz // 100


mahsulot = "Kitob"
narx = 55_000
chegirma = 10
yakuniy_narx = chegirma_hisobla(narx, chegirma)

print(f"{mahsulot}: {narx:,} so'm")
print(f"Chegirma: {chegirma}%")
print(f"Yakuniy narx: {yakuniy_narx:,} so'm")
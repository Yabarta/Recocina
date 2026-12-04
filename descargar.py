import pandas as pd

df = pd.read_csv("hf://datasets/somosnlp/RecetasDeLaAbuela/recetasdelaabuela.csv")

df.to_json("recetas.json", orient="records", force_ascii=False, indent=2)
# Si queremos un CSV:
# df_recortado.to_csv("recetas.csv", index=False, encoding="utf-8")

print("¡Archivo generado con éxito!")
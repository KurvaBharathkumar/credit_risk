from scripts import ingestion, transformation, load

df = ingestion.run()
df_transformed = transformation.run(df)
load.run(df_transformed)
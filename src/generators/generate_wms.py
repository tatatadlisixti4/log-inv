import pandas as pd
import time
from datetime import date
import random
from faker import Faker

def generate_wms_marcas_categorias(fake, cantidad):
	total_categorias = 5
	restante = cantidad - total_categorias
	total_marcas = total_categorias + (restante // 2)
	pool = []
	for i in range(cantidad):
		pool.append(fake.unique.sentence(nb_words=1, variable_nb_words=False).replace(".", ""))
	categorias = pool[:5]
	marcas = pool[5:total_marcas]
	clasificaciones_riesgo = pool[total_marcas: cantidad]
	return marcas, categorias, clasificaciones_riesgo

def generate_wms_maestro(fake):
	total_registros = 10000
	marcas, categorias, clasificaciones_riesgo = generate_wms_marcas_categorias(fake, 40)
	print(marcas)
	print(categorias)
	print(clasificaciones_riesgo)
	maestro = []
	for	i in range(total_registros):
		registro = {
			"sku": fake.bothify("??-####").upper(),
			"ean13": fake.numerify("#############"),
			"descripcion_corta": fake.sentence(nb_words=2, variable_nb_words=False),
			"descripcion_larga": fake.sentence(nb_words=4, variable_nb_words=False),
			"marca": random.choice(marcas),
			"categoria": random.choice(categorias),
			"clasificacion_riesgo": random.choice(clasificaciones_riesgo),
			"activo": True,
			"fecha_creacion": fake.date_between(
				start_date=date(2022, 1, 1),
				end_date="today"
			).isoformat()
		}
		maestro.append(registro)
	return maestro

def generate_wmd_rdm(fake, maestro):
	df_resultante = pd.DataFrame(maestro)
	print(df_resultante.head(10).to_string(index=False))
	
def generate_wms_manager():	
	Faker.seed(123)
	random.seed(42)
	fake = Faker("es_CL")
	maestro = generate_wms_maestro(fake)
	generate_wmd_rdm(maestro)


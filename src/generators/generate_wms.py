import time
import random
import pandas as pd
from faker import Faker
from datetime import date, datetime
from .generate_vouchers import generate_documentos_manager
from .generate_solicitudes_nc import generate_solicutes_nc

def generate_wms_marcas_categorias(fake, cantidad):
	total_categorias = 5
	total_riesgos = 4
	total_marcas = cantidad - total_categorias - total_riesgos
	pool = []
	for i in range(cantidad):
		pool.append(fake.unique.sentence(nb_words=1, variable_nb_words=False).replace(".", ""))

	categorias = pool[:total_categorias]
	marcas = pool[total_categorias:total_categorias + total_marcas]
	clasificaciones_riesgo = pool[total_categorias + total_marcas:cantidad]
	return marcas, categorias, clasificaciones_riesgo

def generate_wms_maestro(fake):
	total_registros = 5000
	marcas, categorias, clasificaciones_riesgo = generate_wms_marcas_categorias(fake, 40)
	maestro = []
	for	i in range(total_registros):
		registro = {
			"id_articulo": i + 1,
			"sku": fake.bothify("??-####").upper(),
			"ean13": fake.numerify("#############"),
			"descripcion_corta": fake.sentence(nb_words=2, variable_nb_words=False).upper(),
			"descripcion_larga": fake.sentence(nb_words=4, variable_nb_words=False).upper(),
			"marca": random.choice(marcas).upper(),
			"categoria": random.choice(categorias).upper(),
			"clasificacion_riesgo": random.choice(clasificaciones_riesgo).upper(),
			"activo": True,
			"fecha_creacion": fake.date_between(
				start_date=date(2022, 1, 1),
				end_date="today"
			).isoformat()
		}
		maestro.append(registro)
	return pd.DataFrame(maestro)

def generate_wms_rdm(fake, maestro):
	documentos, detalle_documentos = generate_documentos_manager(fake, maestro)
	solicitudes_nc = generate_solicutes_nc(fake, documentos)
	rdms = []
	id_rdm = 1
	for i in range(len(solicitudes_nc)):
		fecha_dig = solicitudes_nc.iloc[i]["fecha_solicitud"]
		if isinstance(fecha_dig, str):
			fecha_dig = datetime.strptime(fecha_dig, "%Y-%m-%d").date()
		else:
			fecha_dig = fecha_dig.date()
		fecha_rec = fake.date_between(start_date=fecha_dig, end_date="today")
		fecha_cie = fake.date_between(start_date=fecha_rec, end_date="today")
		rdm = {
			"id_solicitud_nc": solicitudes_nc.iloc[i]["id_solicitud_nc"],
			"id_rdm": id_rdm,
			"numero_rdm": fake.numerify("######"),
			"sdr": fake.numerify("#####"),
			"fecha_digitacion": fecha_dig,
			"fecha_recepcion": fecha_rec,
			"fecha_cierre": fecha_cie,
			"usuario": solicitudes_nc.iloc[i]["usuario"]
		}
		rdms.append(rdm)
		id_rdm += 1
	return pd.DataFrame(rdms), documentos, solicitudes_nc

def generate_wms_detalle_rdm(fake, rmds, documentos, solicitudes_nc):
	# Obtener la catnidad de registros por documento
	# Cantidad de registros devueltos aleatorios en base a un max
	# Los articulos tienen que ser seleccionados de la factura
	# La canitdad devuelta debe se a lo mucho igual a la facturada.
	# lo unico unico de cada registro es el hu y el lote hasta cierto punto
	# lpn x clasificacion, si tengo 3 codigos de distinta clasidficacion, son 3 lpns distintos
	# creo que la clave unica es huxlote pq un lote si es unico pero puede repetirse por marca
	# Entonces yo voy a auditar los codigos y voy a tener x lpns por clasificacion (ino, suspel merma, etcm, asi son las que creamos con faker)
	
	for i in range(len(rmds)):
		for j in 



	

	

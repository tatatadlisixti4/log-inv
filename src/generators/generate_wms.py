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
	documentos, detalle_documentos, clientes = generate_documentos_manager(fake, maestro)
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
	return pd.DataFrame(rdms), documentos, solicitudes_nc, detalle_documentos, clientes

def generate_wms_detalle_rdm(fake, rmds, detalle_documentos, solicitudes_nc):
	detalle_rdms = []
	id_detalle_rdm = 1
	for i in range(len(rmds)):
		id_sol = rmds.iloc[i]["id_solicitud_nc"]
		documento = solicitudes_nc[solicitudes_nc["id_solicitud_nc"] == id_sol].iloc[0]
		detalle_documento = detalle_documentos[
			detalle_documentos["id_documento"] == documento["id_documento"]
		]
		acumulado = {}
		n_lineas = random.randint(1, len(detalle_documento))

		for j in range(n_lineas):
			articulo = detalle_documento.iloc[random.randint(0, len(detalle_documento) - 1)]
			id_art = articulo["id_articulo"]
			facturado = int(articulo["cantidad"])
			ya_devuelto = acumulado.get(id_art, 0)
			disponible = facturado - ya_devuelto
			if disponible <= 0:
				continue
			cantidad = random.randint(1, disponible)
			acumulado[id_art] = ya_devuelto + cantidad
			hu = fake.unique.numerify("########")
			lpn = fake.unique.numerify("########")
			while lpn == hu:
				lpn = fake.unique.numerify("########")
			detalle_rdm = {
				"id_detalle_rdm": id_detalle_rdm,
				"id_rdm": int(rmds.iloc[i]["id_rdm"]),
				"id_articulo": id_art,
				"cantidad": cantidad,
				"lote": fake.bothify("#?#?#"),
				"vencimiento": fake.date_between(
					start_date=date(2026, 1, 1), 
					end_date=date(2028, 12, 31)
				).isoformat(),
				"hu": hu,
				"lpn": lpn
        	}
			detalle_rdms.append(detalle_rdm)
			id_detalle_rdm += 1
	return pd.DataFrame(detalle_rdms)
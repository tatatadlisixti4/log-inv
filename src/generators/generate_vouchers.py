import random
import pandas as pd
from datetime import date
from .generate_clientes import generate_clientes
from transforms.wms_transform import df_to_xlsx

def generate_detalle_documentos(fake, documentos, maestro):
	detalle_documentos = []
	id_detalle = 1 
	for i in range(len(documentos)):
		articulos_vistos = set()
		for j in range(random.randint(1, 34)):
			cantidad = random.randint(1, 200)
			monto = round(random.uniform(1, 200000), 2)
			articulo = maestro.iloc[random.randint(0, len(maestro) - 1)]
			while articulo["id_articulo"] in articulos_vistos:
				articulo = maestro.iloc[random.randint(0, len(maestro) - 1)]
			articulos_vistos.add(articulo["id_articulo"])
	
			detalle_documento = {
				"id_detalle_documento": id_detalle,
				"id_documento": documentos.iloc[i]["id_documento"],
				"id_articulo": articulo["id_articulo"], 
				"cantidad": cantidad,
				"monto": monto,
				"importe": round(cantidad * monto, 2)
			}
			id_detalle += 1
			detalle_documentos.append(detalle_documento)
	return pd.DataFrame(detalle_documentos)

def generate_documentos(fake, clientes):
	clientes = pd.DataFrame(clientes)
	clientes_terceros = clientes[clientes["tipo"] == "TERCEROS"]
	clientes_profesionales = clientes[clientes["tipo"] == "PROFESIONALES"]
	clientes_tiendas = clientes[clientes["tipo"] == "TIENDAS"]

	total_facturas = 100 # 60 / 40
	total_djsal = 100

	documentos = []
	for i in range(total_facturas):
		if i < 60:
			cliente = clientes_terceros.iloc[random.randint(0, len(clientes_terceros) - 1)]
		else:
			cliente = clientes_profesionales.iloc[random.randint(0, len(clientes_profesionales) - 1)]
		documento = {
			"id_documento": i + 1,
			"tipo_documento": "FACTURA",
			"numero_documento": fake.unique.numerify("######"),
			"id_cliente": cliente["id_cliente"],
			"fecha_documento": fake.date_between(
				start_date=date(2026, 1, 1),
				end_date="today"
			).isoformat(),
			"oc": fake.bothify("???###")
		}
		documentos.append(documento)

	for i in range(total_djsal):
		cliente = clientes_tiendas.iloc[random.randint(0, len(clientes_tiendas) - 1)]
		documento = {
			"id_documento": (i+total_facturas) + 1,
			"tipo_documento": "DJSAL",
			"numero_documento": fake.unique.numerify("####"),
			"id_cliente": cliente["id_cliente"],
			"fecha_documento": fake.date_between(
				start_date=date(2026, 1, 1),
				end_date="today"
			).isoformat(),
		}
		documentos.append(documento)
	return pd.DataFrame(documentos)


def generate_documentos_manager(fake, maestro):
	# Mover esta logica
	clientes = generate_clientes(fake)
	documentos = generate_documentos(fake, clientes)
	detalle_documentos = generate_detalle_documentos(fake, documentos, maestro)
	df_to_xlsx(documentos, "documentos")
	df_to_xlsx(detalle_documentos, "detalle_documentos")
	return documentos, detalle_documentos
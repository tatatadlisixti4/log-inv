import random
import pandas as pd
from datetime import datetime

def generate_solicutes_nc(fake, documentos):
	motivos_devolucion = [
		"Solicitado Por Cliente",
		"Devolución Por Producto Disconforme",
		"Diferencia En Cantidad",
		"Error En Rotulación",
		"Factura Rechazada Por Cliente O Agenda Cancelada",
		"Pedido Duplicado",
		"No Entregado Por Operador Logístico"
	]
	nc_dobles = 0
	total_nc_dobles = 10
	id_solicitud_nc = 1
	solicitudes_nc = []
	for i in range(len(documentos)):
		if nc_dobles < total_nc_dobles:
			total_nc = random.choice([1, 2]) 
		else:
			total_nc = 1
		if total_nc == 2:
			nc_dobles += 1	

		fecha_doc = documentos.iloc[i]["fecha_documento"]

		if isinstance(fecha_doc, str):
			fecha_doc = datetime.strptime(fecha_doc, "%Y-%m-%d").date()
		else:
			fecha_doc = fecha_doc.date()

		for j in range(total_nc):
			solicitud_nc = {
				"id_solicitud_nc": id_solicitud_nc,
				"id_cliente": documentos.iloc[i]["id_cliente"],
				"id_documento": documentos.iloc[i]["id_documento"],
				"motivo_devolucion": random.choice(motivos_devolucion),
				"fecha_solicitud": fake.date_between(
					start_date=fecha_doc,
					end_date="today"
				).isoformat(),
				"usuario": "tguerra",
				"estado": ""
			}
			solicitudes_nc.append(solicitud_nc)
			id_solicitud_nc += 1
	return pd.DataFrame(solicitudes_nc)
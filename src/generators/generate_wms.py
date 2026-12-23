import time
import random
import pandas as pd
from faker import Faker
from datetime import date
from transforms.wms_transform import df_to_xlsx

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
	total_registros = 10000
	marcas, categorias, clasificaciones_riesgo = generate_wms_marcas_categorias(fake, 40)
	maestro = []
	for	i in range(total_registros):
		registro = {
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
	# Crear Clientes
	total_clientes_terceros = 10
	total_clientes_profesional = 10
	total_tiendas = 20
	total = total_clientes_terceros + total_clientes_profesional + total_tiendas
	clientes = []
	ruts_vistos = set()

	for i in range(total):
		if i < total_clientes_terceros:
			tipo = "TERCEROS"
		elif  i < total_clientes_terceros + total_clientes_profesional:
			tipo = "PROFESIONAL"
		else:
			tipo = "TIENDAS"
		rut = fake.numerify("########-#")
		while rut in ruts_vistos:
			rut = fake.numerify("########-#")
		ruts_vistos.add(rut)
		cliente = {
			"id_cliente": i+1,
			"nombre": fake.company(),
            "tipo": tipo,
            "rut": rut,
		}
		clientes.append(cliente)

	# Crear Vouchers y Facturas

	# Llamar a solicitudes de nc con clientes vouchers y facturas
	print(maestro.head(10).to_string(index=False))
	
def generate_wms_manager():	
	# Faker y random
	Faker.seed(123)
	random.seed(42)
	fake = Faker("es_CL")
	# Creación datos
	maestro = generate_wms_maestro(fake)
	# Exportar datos
	df_to_xlsx(maestro, "maestro")
	# Generar RDM
	generate_wms_rdm(fake, maestro)

"id_solicitud_nc"
"id_cliente"
"id_documento"
"motivo_devolucion"
"fecha_solicitud"
"usuario"
"estado"

"id_solicitud_nc"
"id_rdm"
"numero_rdm"
"sdr"
"numero_pedido"
"fecha_digitacion"
"fecha_recepcion"
"fecha_cierre"
"usuario"

"id_detalle_rdm"
"id_rdm"
"id_articulo"
"cantidad"
"lote"
"vencimiento"
"hu"
"lpn"
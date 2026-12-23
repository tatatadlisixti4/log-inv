def generate_clientes(fake):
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
			tipo = "PROFESIONALES"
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
	return clientes
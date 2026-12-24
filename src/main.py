import subprocess
import random
from faker import Faker
from transforms.wms_transform import df_to_xlsx
from generators.generate_wms import generate_wms_maestro, generate_wms_rdm, generate_wms_detalle_rdm

def generate_data():
	# Faker y random
	Faker.seed(123)
	random.seed(42)
	fake = Faker("es_CL")
	# Generación y modelado
	maestro = generate_wms_maestro(fake)
	rdms, documentos, solicitudes_nc, detalle_documentos, clientes = generate_wms_rdm(fake, maestro)
	detalle_rdms = generate_wms_detalle_rdm(fake, rdms, detalle_documentos, solicitudes_nc)
	# Exportar datos
	df_to_xlsx(maestro, "maestro")
	df_to_xlsx(clientes, "clientes")
	df_to_xlsx(documentos, "documentos")
	df_to_xlsx(detalle_documentos, "detalle_documentos")
	df_to_xlsx(solicitudes_nc, "solicitudes_nc")
	df_to_xlsx(rdms, "rdms")
	df_to_xlsx(detalle_rdms, "detalle_rdms")

def main():
	subprocess.run(["cls"], shell=True)
	opcion = 1
	match opcion:
		case 1:
			generate_data()

if __name__ == "__main__":
	main()
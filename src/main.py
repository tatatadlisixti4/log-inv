import subprocess
import random
from faker import Faker
from transforms.wms_transform import df_to_xlsx
from generators.generate_wms import generate_wms_maestro, generate_wms_rdm

def generate_data():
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


def main():
	subprocess.run(["cls"], shell=True)
	opcion = 1
	match opcion:
		case 1:
			generate_data()

if __name__ == "__main__":
	main()
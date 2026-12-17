from generators.generate_wms import generate_wms_manager
import subprocess

def main():
	subprocess.run(["cls"], shell=True)
	opcion = 1
	match opcion:
		case 1:
			generate_wms_manager()

if __name__ == "__main__":
	main()
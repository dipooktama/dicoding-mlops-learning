import argparse
import datetime

parser = argparse.ArgumentParser()
parser.add_argument('-o', '--output', action='store_true', help="Tampilkan output.")
parser.add_argument('-n', '--nama', required=True, help="Masukkan nama anda.")
parser.add_argument('-t', '--tanggallahir', required=True, help="Masukkan tanggal lahir anda (yyyy-mm-dd)")
args = parser.parse_args()

birthdate: list = args.tanggallahir.split('-')
age = datetime.datetime.now().year - int(birthdate[0])
prefix: str = "pak" if age >= 30 else "kak"

print(f"Hallo {prefix} {args.nama}, ({args.tanggallahir})")

if args.output:
    print("Hello ini merupakan sebuah output dari ArgsParsing.py")
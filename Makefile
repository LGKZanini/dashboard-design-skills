.PHONY: test package

test:
	python3 -m unittest discover -s tests -v

package:
	mkdir -p dist
	python3 -c 'import os, zipfile; root="skills/dashboard-design"; zf=zipfile.ZipFile("dist/dashboard-design.zip","w",zipfile.ZIP_DEFLATED); [zf.write(os.path.join(d,f), os.path.relpath(os.path.join(d,f), root)) for d,_,fs in os.walk(root) for f in sorted(fs) if "__pycache__" not in d]; zf.close(); print("Packaged dist/dashboard-design.zip")'

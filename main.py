import os,re
e=os.getenv
d=e("MAKEFUN_INPUT_DIR","/input")
f,=os.listdir(d)
open(e("MAKEFUN_OUTPUT_DIR","/output")+"/"+f[:-2]+"out","w").write(str(sum(map(int,re.findall(r"took=(\d{1,30})ms",open(d+"/"+f).read())))))
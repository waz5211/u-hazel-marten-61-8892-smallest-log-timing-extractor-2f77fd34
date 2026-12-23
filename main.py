import os,re
name=os.listdir('/input')[0]
open('/output/'+name[:-3]+'.out','w').write(str(sum(map(int,re.findall(r"took=(\d+)ms",open(f'/input/{name}').read())))))

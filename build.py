import json,re
js=''.join(open(f,encoding='utf-8').read() for f in ['data0.js','data1.js','data2.js','data3.js','data4.js','data5.js'])
tpl=open('template.html',encoding='utf-8').read()
open('index.html','w',encoding='utf-8').write(tpl.replace('/*DATA*/',js))
print('built', len(js))

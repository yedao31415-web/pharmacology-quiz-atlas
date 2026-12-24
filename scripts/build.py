# -*- coding: utf-8 -*-
"""把 data/questions.json 与 src/ 组装成单文件 index.html。用法：python scripts/build.py"""
import json,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data=json.load(open(os.path.join(ROOT,'data','questions.json'),encoding='utf-8'))
css=open(os.path.join(ROOT,'src','app.css'),encoding='utf-8').read()
js=open(os.path.join(ROOT,'src','app.js'),encoding='utf-8').read()
shell=open(os.path.join(ROOT,'src','shell.html'),encoding='utf-8').read()
qjson=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
html=shell.replace('__CSS__',css).replace('__APP_JS__',js).replace('__QUESTIONS__',qjson)
open(os.path.join(ROOT,'index.html'),'w',encoding='utf-8').write(html)
print('built index.html:',len(html),'chars;',len(data),'questions')

import docx, io
d=docx.Document(r"C:\Users\18397\Desktop\逯乐慧课题组_纳米酶文献汇报_专业英语课堂_15分钟中文逐页稿.docx")
out=[]
for p in d.paragraphs:
    if p.text.strip():
        out.append(p.style.name+" | "+p.text)
open('work/docx.txt','w',encoding='utf-8').write("\n".join(out))
print(len(out))


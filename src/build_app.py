import json
data = json.load(open("kettlebell_data.json"))
html = open("app_template.html").read().replace("/*__DATA__*/null", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
html = html.replace("/*__TOKENS__*/", open("tokens.css").read())
import base64
html = html.replace("__BG__", "data:image/jpeg;base64," + base64.b64encode(open("bg.jpg", "rb").read()).decode())
open("index.html", "w").write(html)
print(len(html), "bytes")

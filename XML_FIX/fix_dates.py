from datetime import datetime, timedelta
import xml.etree.ElementTree as ET

INPUT = "KYR1.xml"           # исходный файл
OUTPUT = "KYR1_ready.xml"          # готовый результат
NS = "http://webmaster.yandex.ru/schemas/feed/realty/2010-06"

ET.register_namespace('', NS)  # убираем префикс ns0:

tree = ET.parse(INPUT)
root = tree.getroot()

def adjust_to_msk(text):
    if not text:
        return text
    if text.endswith("+05:00"):
        base = text[:-6]
        try:
            dt = datetime.strptime(base, "%Y-%m-%dT%H:%M:%S")
        except ValueError:
            try:
                dt = datetime.strptime(base, "%Y-%m-%dT%H:%M")
            except:
                return text
        dt = dt - timedelta(hours=2)
        return dt.strftime("%Y-%m-%dT%H:%M:%S+03:00")
    return text

# Исправляем generation-date
gen = root.find(f"{{{NS}}}generation-date")
if gen is not None and gen.text:
    gen.text = adjust_to_msk(gen.text)

# Исправляем creation-date и last-update-date
for tag in ("creation-date", "last-update-date"):
    for el in root.findall(f".//{{{NS}}}{tag}"):
        if el is not None and el.text:
            el.text = adjust_to_msk(el.text)

tree.write(OUTPUT, encoding="utf-8", xml_declaration=True)
print("✅ Файл успешно исправлен:", OUTPUT)
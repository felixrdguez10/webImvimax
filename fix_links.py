import codecs
import glob

files = glob.glob("C:/Users/Felix/Desktop/antigravity/imvimax/*.html")

for filepath in files:
    with codecs.open(filepath, "r", "utf-8") as f:
        content = f.read()
    
    # Fix dropdown items that had href="#"
    content = content.replace(
        '<a href="#">Mantenimiento</a>',
        '<a href="planes-mantenimiento.html">Mantenimiento</a>'
    )
    content = content.replace(
        '<a href="#">Redes</a>',
        '<a href="planes-mantenimiento.html">Redes</a>'
    )
    content = content.replace(
        '<a href="#">Servidores</a>',
        '<a href="planes-mantenimiento.html">Servidores</a>'
    )
    content = content.replace(
        '<a href="#">Tarifas Móviles</a>',
        '<a href="tarifas.html">Tarifas Móviles</a>'
    )
    content = content.replace(
        '<a href="#">Fibra Óptica</a>',
        '<a href="tarifas.html">Fibra Óptica</a>'
    )
    
    with codecs.open(filepath, "w", "utf-8") as f:
        f.write(content)

print("Actualizados todos los enlaces del submenu en todos los archivos HTML.")

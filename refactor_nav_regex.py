import codecs
import glob
import re

files = glob.glob("C:/Users/Felix/Desktop/antigravity/imvimax/*.html")

for filepath in files:
    with codecs.open(filepath, "r", "utf-8") as f:
        content = f.read()

    # 1. EMPRESAS: replace any has-dropdown layout with a simple link
    content = re.sub(
        r'<div class="nav-item has-dropdown">\s*<a href="planes-mantenimiento.html">Empresas\s*<i.*?></i></a>\s*<div class="dropdown-menu">.*?</div>\s*</div>',
        '<div class="nav-item">\n                    <a href="planes-mantenimiento.html">Empresas</a>\n                </div>',
        content,
        flags=re.DOTALL
    )

    # 2. TELEFONIA: replace any has-dropdown layout with a simple link
    content = re.sub(
        r'<div class="nav-item has-dropdown">\s*<a href="tarifas.html">Telefonía\s*<i.*?></i></a>\s*<div class="dropdown-menu">.*?</div>\s*</div>',
        '<div class="nav-item">\n                    <a href="tarifas.html">Telefonía</a>\n                </div>',
        content,
        flags=re.DOTALL
    )

    # 3. REPARACIONES: Remove entirely
    content = re.sub(
        r'<div class="nav-item has-dropdown">\s*<a href="(?:index\.html)?#servicios">Reparaciones.*?</div>\s*</div>',
        '',
        content,
        flags=re.DOTALL
    )
    
    # 4. TIENDA: Ensure Reparaciones is the first item inside Tienda dropdown
    if 'index.html' not in filepath and 'tienda.html' not in filepath:
        # Other pages
        content = content.replace(
            '<a href="tienda.html?cat=pantallas">Repuestos Pantallas</a>',
            '<a href="tienda.html?cat=pantallas">Reparaciones</a>'
        )
    elif 'index.html' in filepath:
        # Index points to tienda links
        content = content.replace(
            '<a href="tienda.html?cat=pantallas">Repuestos Pantallas</a>',
            '<a href="tienda.html?cat=pantallas">Reparaciones</a>'
        )
    elif 'tienda.html' in filepath:
        # Tienda uses # based filtering
        content = content.replace(
            '<a href="#" class="shop-filter-link" data-target="pantallas">Repuestos Pantallas</a>',
            '<a href="#" class="shop-filter-link" data-target="pantallas">Reparaciones</a>\n                        <a href="#" class="shop-filter-link" data-target="otros_repuestos">Otros Repuestos</a>'
        )

    with codecs.open(filepath, "w", "utf-8") as f:
        f.write(content)

print("Redundant navigation links removed successfully.")

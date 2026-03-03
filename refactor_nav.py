import codecs
import glob

files = glob.glob("C:/Users/Felix/Desktop/antigravity/imvimax/*.html")

for filepath in files:
    with codecs.open(filepath, "r", "utf-8") as f:
        content = f.read()
    
    # 1. Quitar los dropdowns redundantes de Empresas y Telefonía
    content = content.replace(
        """<div class="nav-item has-dropdown">
                    <a href="planes-mantenimiento.html">Empresas <i class="fas fa-chevron-down text-xs ml-1"></i></a>
                    <div class="dropdown-menu">
                        <a href="planes-mantenimiento.html">Mantenimiento</a>
                        <a href="planes-mantenimiento.html">Redes</a>
                        <a href="planes-mantenimiento.html">Servidores</a>
                    </div>
                </div>""",
        """<div class="nav-item">
                    <a href="planes-mantenimiento.html">Empresas</a>
                </div>"""
    )
    
    content = content.replace(
        """<div class="nav-item has-dropdown">
                    <a href="tarifas.html">Telefonía <i class="fas fa-chevron-down text-xs ml-1"></i></a>
                    <div class="dropdown-menu">
                        <a href="tarifas.html">Tarifas Móviles</a>
                        <a href="tarifas.html">Fibra Óptica</a>
                    </div>
                </div>""",
        """<div class="nav-item">
                    <a href="tarifas.html">Telefonía</a>
                </div>"""
    )
    
    # 2. Eliminar completamente el antiguo navbar item de Reparaciones (ya que va a tienda)
    content = content.replace(
        """<div class="nav-item has-dropdown">
                    <a href="#servicios">Reparaciones <i class="fas fa-chevron-down text-xs ml-1"></i></a>
                    <div class="dropdown-menu">
                        <a href="#">Móviles</a>
                        <a href="#">Ordenadores</a>
                        <a href="#">Consolas</a>
                        <a href="#">Tablets</a>
                    </div>
                </div>""",
        ""
    )

    # 3. Mover Reparaciones al submenú de Tienda
    content = content.replace(
        """<div class="nav-item has-dropdown">
                    <a href="tienda.html">Tienda <i class="fas fa-chevron-down text-xs ml-1"></i></a>
                    <div class="dropdown-menu">
                        <a href="tienda.html?cat=pantallas">Repuestos Pantallas</a>
                        <a href="tienda.html?cat=baterias">Baterías</a>
                        <a href="tienda.html?cat=moviles">Móviles y Tablets</a>
                        <a href="tienda.html?cat=accesorios">Accesorios</a>
                    </div>
                </div>""",
        """<div class="nav-item has-dropdown">
                    <a href="tienda.html">Tienda <i class="fas fa-chevron-down text-xs ml-1"></i></a>
                    <div class="dropdown-menu">
                        <a href="tienda.html?cat=pantallas">Reparaciones</a>
                        <a href="tienda.html?cat=baterias">Baterías</a>
                        <a href="tienda.html?cat=moviles">Móviles y Tablets</a>
                        <a href="tienda.html?cat=monitores">Monitores</a>
                        <a href="tienda.html?cat=accesorios">Accesorios</a>
                    </div>
                </div>"""
    )
    
    with codecs.open(filepath, "w", "utf-8") as f:
        f.write(content)

print("Navbar simplificada y 'Reparaciones' movido a la tienda en todos los HTML.")

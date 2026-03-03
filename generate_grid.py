import json
import codecs

products = [
    # PANTALLAS (Apple)
    {"cat": "pantallas", "brand": "apple", "inches": "all", "badge": "Novedad", "img": "https://images.unsplash.com/photo-1603921326210-6ead2cd6ba59?auto=format&fit=crop&q=80&w=600", "title": "Pantalla Original iPhone 16 Pro Max", "price": "280,00 €", "old_price": ""},
    {"cat": "pantallas", "brand": "apple", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1592899677977-9c10ca588bbd?auto=format&fit=crop&q=80&w=600", "title": "Cambio Pantalla iPhone 15 Pro", "price": "239,00 €", "old_price": "260,00 €"},
    {"cat": "pantallas", "brand": "apple", "inches": "all", "badge": "Oferta", "img": "https://images.unsplash.com/photo-1512054502232-10a0a035d672?auto=format&fit=crop&q=80&w=600", "title": "Cambio Pantalla iPhone 14 Pro Max", "price": "189,00 €", "old_price": "210,00 €"},
    {"cat": "pantallas", "brand": "apple", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1585060544812-6b45742d762f?auto=format&fit=crop&q=80&w=600", "title": "Pantalla iPhone 13 Pro", "price": "145,00 €", "old_price": ""},
    {"cat": "pantallas", "brand": "apple", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1556656793-08538906a9f8?auto=format&fit=crop&q=80&w=600", "title": "Pantalla iPhone 12 Pro", "price": "99,00 €", "old_price": "120,00 €"},
    {"cat": "pantallas", "brand": "apple", "inches": "all", "badge": "Básico", "img": "https://images.unsplash.com/photo-1536844443204-58f2be41639f?auto=format&fit=crop&q=80&w=600", "title": "Pantalla iPhone 11", "price": "69,00 €", "old_price": ""},
    {"cat": "pantallas", "brand": "apple", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?auto=format&fit=crop&q=80&w=600", "title": "Cambio Pantalla iPad Pro 12.9\"", "price": "199,00 €", "old_price": ""},
    
    # PANTALLAS (Samsung)
    {"cat": "pantallas", "brand": "samsung", "inches": "all", "badge": "Premium", "img": "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?auto=format&fit=crop&q=80&w=600", "title": "Pantalla Samsung Galaxy S24 Ultra", "price": "250,00 €", "old_price": "290,00 €"},
    {"cat": "pantallas", "brand": "samsung", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1605236453673-89efdf7e3768?auto=format&fit=crop&q=80&w=600", "title": "Pantalla Samsung Galaxy S23", "price": "150,00 €", "old_price": ""},
    {"cat": "pantallas", "brand": "samsung", "inches": "all", "badge": "Rebajado", "img": "https://images.unsplash.com/photo-1541480601022-2308c0f0003e?auto=format&fit=crop&q=80&w=600", "title": "Pantalla Samsung Galaxy S22", "price": "120,00 €", "old_price": "150,00 €"},
    {"cat": "pantallas", "brand": "samsung", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1581092160562-40aa08e78837?auto=format&fit=crop&q=80&w=600", "title": "Pantalla Samsung Galaxy A54", "price": "85,00 €", "old_price": ""},
    
    # PANTALLAS (Xiaomi)
    {"cat": "pantallas", "brand": "xiaomi", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1598327105666-5b89351cb31b?auto=format&fit=crop&q=80&w=600", "title": "Pantalla Xiaomi Poco F5 Pro", "price": "110,00 €", "old_price": ""},
    {"cat": "pantallas", "brand": "xiaomi", "inches": "all", "badge": "Oferta", "img": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?auto=format&fit=crop&q=80&w=600", "title": "Pantalla Xiaomi Redmi Note 13 Pro", "price": "85,00 €", "old_price": "100,00 €"},
    {"cat": "pantallas", "brand": "xiaomi", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1586953208448-b95a792e80f4?auto=format&fit=crop&q=80&w=600", "title": "Pantalla Xiaomi Mi 11 Lite", "price": "70,00 €", "old_price": ""},

    # BATERIAS (Apple)
    {"cat": "baterias", "brand": "apple", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1616348436168-de43ad0db179?auto=format&fit=crop&q=80&w=600", "title": "Batería Original iPhone 15 Pro", "price": "79,00 €", "old_price": ""},
    {"cat": "baterias", "brand": "apple", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1585060544812-6b45742d762f?auto=format&fit=crop&q=80&w=600", "title": "Batería iPhone 14 Pro", "price": "65,00 €", "old_price": ""},
    {"cat": "baterias", "brand": "apple", "inches": "all", "badge": "Oferta", "img": "https://images.unsplash.com/photo-1591122607994-6d9e03d3f901?auto=format&fit=crop&q=80&w=600", "title": "Sustitución Batería iPhone 12", "price": "45,00 €", "old_price": "55,00 €"},
    {"cat": "baterias", "brand": "apple", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1605170439002-90845e8c0137?auto=format&fit=crop&q=80&w=600", "title": "Batería Alta Capacidad iPhone 11", "price": "39,00 €", "old_price": ""},

    # BATERIAS (Samsung)
    {"cat": "baterias", "brand": "samsung", "inches": "all", "badge": "Premium", "img": "https://images.unsplash.com/photo-1605236453806-6ff36851218e?auto=format&fit=crop&q=80&w=600", "title": "Batería Galaxy S23 Ultra", "price": "65,00 €", "old_price": ""},
    {"cat": "baterias", "brand": "samsung", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1581092160562-40aa08e78837?auto=format&fit=crop&q=80&w=600", "title": "Batería Galaxy S22", "price": "50,00 €", "old_price": ""},
    {"cat": "baterias", "brand": "samsung", "inches": "all", "badge": "Económico", "img": "https://images.unsplash.com/photo-1541480601022-2308c0f0003e?auto=format&fit=crop&q=80&w=600", "title": "Batería Original Galaxy A53", "price": "40,00 €", "old_price": ""},

    # BATERIAS (Xiaomi)
    {"cat": "baterias", "brand": "xiaomi", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?auto=format&fit=crop&q=80&w=600", "title": "Cambio Batería Xiaomi Redmi Note 12", "price": "35,00 €", "old_price": ""},
    {"cat": "baterias", "brand": "xiaomi", "inches": "all", "badge": "Oferta", "img": "https://images.unsplash.com/photo-1598327105666-5b89351cb31b?auto=format&fit=crop&q=80&w=600", "title": "Cambio Batería Xiaomi Mi 11", "price": "39,00 €", "old_price": "49,00 €"},

    # OTROS REPUESTOS (Daños por agua, carga, cámaras)
    {"cat": "otros_repuestos", "brand": "apple", "inches": "all", "badge": "Express", "img": "https://images.unsplash.com/photo-1517433670267-08bbd4be890f?auto=format&fit=crop&q=80&w=600", "title": "Terapia Mojado iPhone 13/14 (Limpieza Placa)", "price": "49,00 €", "old_price": ""},
    {"cat": "otros_repuestos", "brand": "apple", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1510557880182-3d4d3cba35a5?auto=format&fit=crop&q=80&w=600", "title": "Sustitución Lente Cámara iPhone 14 Pro", "price": "59,00 €", "old_price": "75,00 €"},
    {"cat": "otros_repuestos", "brand": "apple", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1565849904461-04a58ad377e0?auto=format&fit=crop&q=80&w=600", "title": "Reparación Puerto de Carga iPhone 12", "price": "49,00 €", "old_price": ""},
    {"cat": "otros_repuestos", "brand": "apple", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1620600121703-a15e6179b889?auto=format&fit=crop&q=80&w=600", "title": "Micrófono / Auricular iPhone 11", "price": "35,00 €", "old_price": ""},
    {"cat": "otros_repuestos", "brand": "samsung", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1581092160562-40aa08e78837?auto=format&fit=crop&q=80&w=600", "title": "Limpieza Samsung Galaxy Mojado", "price": "45,00 €", "old_price": ""},
    {"cat": "otros_repuestos", "brand": "samsung", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1516724562728-afc824a36e84?auto=format&fit=crop&q=80&w=600", "title": "Lente Cámara Galaxy S23 Ultra", "price": "40,00 €", "old_price": ""},
    {"cat": "otros_repuestos", "brand": "samsung", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1605236453673-89efdf7e3768?auto=format&fit=crop&q=80&w=600", "title": "Conector Tipo C Samsung S22", "price": "45,00 €", "old_price": ""},
    {"cat": "otros_repuestos", "brand": "xiaomi", "inches": "all", "badge": "Oferta", "img": "https://images.unsplash.com/photo-1621330396167-15d312dd51ea?auto=format&fit=crop&q=80&w=600", "title": "Sustitución Botón Encendido Xiaomi Poco", "price": "35,00 €", "old_price": "45,00 €"},
    {"cat": "otros_repuestos", "brand": "xiaomi", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1598327105666-5b89351cb31b?auto=format&fit=crop&q=80&w=600", "title": "Cámara Trasera Xiaomi Redmi Note 12 Pro", "price": "55,00 €", "old_price": ""},

    # MOVILES (Reacondicionados y Nuevos)
    {"cat": "moviles", "brand": "apple", "inches": "all", "badge": "Nuevo", "img": "https://images.unsplash.com/photo-1695048133142-1e208a1087bc?auto=format&fit=crop&w=600&q=80", "title": "iPhone 15 Pro 256GB Titanio Libre", "price": "1.099,00 €", "old_price": ""},
    {"cat": "moviles", "brand": "apple", "inches": "all", "badge": "Seminuevo", "img": "https://images.unsplash.com/photo-1603921326210-6ead2cd6ba59?auto=format&fit=crop&w=600&q=80", "title": "iPhone 14 Pro 128GB Salud 98%", "price": "799,00 €", "old_price": "899,00 €"},
    {"cat": "moviles", "brand": "apple", "inches": "all", "badge": "Ocasión", "img": "https://images.unsplash.com/photo-1510557880182-3d4d3cba35a5?auto=format&fit=crop&w=600&q=80", "title": "iPhone 13 Seminuevo 128GB", "price": "449,00 €", "old_price": "529,00 €"},
    {"cat": "moviles", "brand": "apple", "inches": "all", "badge": "Ocasión", "img": "https://images.unsplash.com/photo-1556656793-08538906a9f8?auto=format&fit=crop&w=600&q=80", "title": "iPhone 12 Mini 64GB Reacondicionado", "price": "299,00 €", "old_price": ""},
    {"cat": "moviles", "brand": "samsung", "inches": "all", "badge": "Nuevo", "img": "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?auto=format&fit=crop&q=80&w=600", "title": "Samsung Galaxy S24 Ultra 512GB", "price": "1.349,00 €", "old_price": ""},
    {"cat": "moviles", "brand": "samsung", "inches": "all", "badge": "Seminuevo", "img": "https://images.unsplash.com/photo-1581092160562-40aa08e78837?auto=format&fit=crop&q=80&w=600", "title": "Samsung Galaxy S22 Ultra Grado A", "price": "599,00 €", "old_price": "699,00 €"},
    {"cat": "moviles", "brand": "samsung", "inches": "all", "badge": "Venta Flash", "img": "https://images.unsplash.com/photo-1605236453673-89efdf7e3768?auto=format&fit=crop&q=80&w=600", "title": "Samsung Galaxy A54 5G 128GB", "price": "299,00 €", "old_price": "349,00 €"},
    {"cat": "moviles", "brand": "xiaomi", "inches": "all", "badge": "Novedad", "img": "https://images.unsplash.com/photo-1598327105666-5b89351cb31b?auto=format&fit=crop&q=80&w=600", "title": "Xiaomi Poco X6 Pro 5G 256GB", "price": "329,00 €", "old_price": ""},
    {"cat": "moviles", "brand": "xiaomi", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?auto=format&fit=crop&q=80&w=600", "title": "Xiaomi Redmi Note 13 Pro+ 5G", "price": "399,00 €", "old_price": ""},

    # MONITORES
    {"cat": "monitores", "brand": "lg", "inches": "24", "badge": "Oferta", "img": "https://images.unsplash.com/photo-1586952518485-11b180e92764?auto=format&fit=crop&q=80&w=600", "title": "Monitor LG 24\" IPS FHD Ofimática", "price": "99,00 €", "old_price": "129,00 €"},
    {"cat": "monitores", "brand": "lg", "inches": "27", "badge": "", "img": "https://images.unsplash.com/photo-1527443195645-1133f7f28990?auto=format&fit=crop&q=80&w=600", "title": "Monitor LG 27\" IPS 75Hz Diseño", "price": "149,00 €", "old_price": ""},
    {"cat": "monitores", "brand": "lg", "inches": "34", "badge": "Pro", "img": "https://images.unsplash.com/photo-1585776245991-cf89dd7fc73a?auto=format&fit=crop&q=80&w=600", "title": "LG Ultrawide 34\" 21:9 WQHD", "price": "399,00 €", "old_price": "450,00 €"},
    {"cat": "monitores", "brand": "samsung", "inches": "24", "badge": "", "img": "https://images.unsplash.com/photo-1586952518485-11b180e92764?auto=format&fit=crop&q=80&w=600", "title": "Samsung Essential 24\" FHD", "price": "119,00 €", "old_price": ""},
    {"cat": "monitores", "brand": "samsung", "inches": "27", "badge": "Más Vendido", "img": "https://images.unsplash.com/photo-1527443195645-1133f7f28990?auto=format&fit=crop&q=80&w=600", "title": "Samsung Odyssey G5 27\" Curvo 144Hz", "price": "249,00 €", "old_price": ""},
    {"cat": "monitores", "brand": "samsung", "inches": "32", "badge": "Premium", "img": "https://images.unsplash.com/photo-1616053303641-a6cebdd85db1?auto=format&fit=crop&q=80&w=600", "title": "Samsung Smart Monitor M8 32\" 4K", "price": "599,00 €", "old_price": ""},
    {"cat": "monitores", "brand": "asus", "inches": "24", "badge": "eSports", "img": "https://images.unsplash.com/photo-1511512578047-dfb367046420?auto=format&fit=crop&q=80&w=600", "title": "ASUS TUF Gaming 24\" 165Hz", "price": "179,00 €", "old_price": "210,00 €"},
    {"cat": "monitores", "brand": "asus", "inches": "27", "badge": "Gaming", "img": "https://images.unsplash.com/photo-1552831388-6a0b35077328?auto=format&fit=crop&q=80&w=600", "title": "ASUS ROG Strix 27\" 240Hz 1ms", "price": "389,00 €", "old_price": ""},
    {"cat": "monitores", "brand": "msi", "inches": "27", "badge": "", "img": "https://images.unsplash.com/photo-1527443202974-9b5974bcbfd4?auto=format&fit=crop&q=80&w=600", "title": "MSI Optix G27 27\" Curvo 165Hz", "price": "219,00 €", "old_price": ""},
    {"cat": "monitores", "brand": "msi", "inches": "32", "badge": "", "img": "https://images.unsplash.com/photo-1616053303641-a6cebdd85db1?auto=format&fit=crop&q=80&w=600", "title": "MSI Optix 32\" 4K UHD", "price": "450,00 €", "old_price": ""},

    # ACCESORIOS
    {"cat": "accesorios", "brand": "apple", "inches": "all", "badge": "Top", "img": "https://images.unsplash.com/photo-1600294037681-c80b4cb5b434?auto=format&fit=crop&q=80&w=600", "title": "AirPods Pro 2ª Generación", "price": "249,00 €", "old_price": ""},
    {"cat": "accesorios", "brand": "apple", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1606220838315-056192d5e927?auto=format&fit=crop&q=80&w=600", "title": "Funda Silicona MagSafe iPhone 15 Pro", "price": "39,00 €", "old_price": ""},
    {"cat": "accesorios", "brand": "apple", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1628236319813-fdf6968d9070?auto=format&fit=crop&q=80&w=600", "title": "Cargador Original 20W Apple", "price": "25,00 €", "old_price": ""},
    {"cat": "accesorios", "brand": "samsung", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?auto=format&fit=crop&q=80&w=600", "title": "Galaxy Buds2 Pro Inalámbricos", "price": "149,00 €", "old_price": "179,00 €"},
    {"cat": "accesorios", "brand": "samsung", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1583863788434-e58a36330cf0?auto=format&fit=crop&q=80&w=600", "title": "Cargador Carga Súper Rápida 45W", "price": "39,90 €", "old_price": ""},
    {"cat": "accesorios", "brand": "all", "inches": "all", "badge": "Básico", "img": "https://images.unsplash.com/photo-1605648813897-4c7fa436eb46?auto=format&fit=crop&q=80&w=600", "title": "Protector Cristal Templado Premium 9H", "price": "10,00 €", "old_price": ""},
    {"cat": "accesorios", "brand": "all", "inches": "all", "badge": "", "img": "https://images.unsplash.com/photo-1583863788434-e58a36330cf0?auto=format&fit=crop&q=80&w=600", "title": "Cable Datos USB-C a USB-C Trenzado", "price": "12,90 €", "old_price": ""},
    {"cat": "accesorios", "brand": "all", "inches": "all", "badge": "Gaming", "img": "https://images.unsplash.com/photo-1613040809024-b4ef7ba99bc3?auto=format&fit=crop&q=80&w=600", "title": "Auriculares Inalámbricos Bluetooth 5.3", "price": "25,00 €", "old_price": "35,00 €"}
]

with codecs.open("C:/Users/Felix/Desktop/antigravity/imvimax/tienda.html", "r", "utf-8") as f:
    content = f.read()

start_tag = "<main class=\"shop-grid\" id=\"shop-grid\">"
end_tag = "</main>"

start_idx = content.find(start_tag) + len(start_tag)
end_idx = content.find(end_tag)

html = "\n"

cat_names = {
    "pantallas": "Reparación Pantallas",
    "baterias": "Baterías",
    "otros_repuestos": "Otros Repuestos",
    "moviles": "Móviles y Tablets",
    "monitores": "Monitores",
    "accesorios": "Accesorios"
}

for p in products:
    badge_html = f"                        <div class='product-badge'>{p['badge']}</div>\n" if p.get("badge") else ""
    img_html = f"                        <img src='{p['img']}' alt='{p['title']}'>\n"
    old_price_html = f"                                <span class='price-old'>{p['old_price']}</span>\n" if p.get("old_price") else ""
    
    html += f"""                    <div class='product-card' data-category='{p['cat']}' data-brand='{p['brand']}' data-inches='{p['inches']}'>
{badge_html}                        <div class='product-image'>
    {img_html}                        </div>
                        <div class='product-info'>
                            <span class='product-category'>{cat_names[p['cat']]}</span>
                            <h4>{p['title']}</h4>
                            <div class='product-price'>
{old_price_html}                                <span class='price-current'>{p['price']}</span>
                            </div>
                            <button class='btn btn-primary btn-sm btn-product'>Ver Detalles</button>
                        </div>
                    </div>
"""

new_content = content[:start_idx] + html + "                " + content[end_idx:]

with codecs.open("C:/Users/Felix/Desktop/antigravity/imvimax/tienda.html", "w", "utf-8") as f:
    f.write(new_content)

print("HTML modified successfully.")

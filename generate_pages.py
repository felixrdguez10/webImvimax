import codecs
import re

def create_page(filename, title, content_html):
    with codecs.open("C:/Users/Felix/Desktop/antigravity/imvimax/index.html", "r", "utf-8") as f:
        html = f.read()
        
    # Extract header (up to </header>)
    header_end = html.find("</header>") + len("</header>")
    header = html[:header_end]
    
    # Extract footer (from <footer> to end)
    footer_start = html.find("<footer>")
    footer = html[footer_start:]
    
    # Replace title
    header = re.sub(r'<title>.*?</title>', f'<title>{title} | INVIMAX</title>', header)
    
    # Adjust Contacto URL in header and footer
    header = header.replace('href="#contacto"', 'href="contacto.html"')
    footer = footer.replace('href="index.html#contacto"', 'href="contacto.html"')
    header = header.replace('href="#empresas"', 'href="planes-mantenimiento.html"')
    header = header.replace('href="#telefonia"', 'href="tarifas.html"')
    header = header.replace('href="#colaboradores"', 'href="colaboradores.html"')
    
    full_html = header + "\n" + content_html + "\n" + footer
    
    with codecs.open(f"C:/Users/Felix/Desktop/antigravity/imvimax/{filename}", "w", "utf-8") as f:
        f.write(full_html)


# 1. MANTENIMIENTO
mantenimiento_content = """
    <div class="breadcrumbs">
        <div class="container">
            <a href="index.html">Inicio</a> &gt; <span>Mantenimiento</span>
        </div>
    </div>
    <section class="shop-hero">
        <div class="shop-hero-overlay"></div>
        <div class="container shop-hero-content">
            <h1>Planes de <span class="highlight">Mantenimiento</span></h1>
            <p>Asegura el funcionamiento de tu empresa con nuestros planes a medida.</p>
        </div>
    </section>
    <section class="services section-padding">
        <div class="container">
            <div class="services-grid" style="grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));">
                <div class="service-card" style="text-align: left;">
                    <h3><i class="fas fa-shield-alt highlight"></i> BÁSICO</h3>
                    <ul style="list-style: none; padding: 0; margin-top: 1rem;">
                        <li style="margin-bottom: 0.5rem;"><i class="fas fa-check text-xs highlight"></i> Tiempo de respuesta 1 hora</li>
                        <li style="margin-bottom: 0.5rem;"><i class="fas fa-check text-xs highlight"></i> Asistencia Remota o Telefónica (L-V 9:00 a 22:00)</li>
                        <li style="margin-bottom: 0.5rem;"><i class="fas fa-check text-xs highlight"></i> 2 Horas/Mes de asistencia</li>
                        <li style="margin-bottom: 0.5rem;"><i class="fas fa-check text-xs highlight"></i> Registro de equipos (QR code info)</li>
                        <li style="margin-bottom: 0.5rem;"><i class="fas fa-check text-xs highlight"></i> Informe anual</li>
                    </ul>
                    <a href="contacto.html" class="btn btn-outline" style="margin-top: 1rem; width: 100%; text-align: center;">Contratar Básico</a>
                </div>
                <div class="service-card" style="text-align: left; transform: scale(1.05); border: 1px solid var(--electric-blue); box-shadow: 0 10px 30px rgba(0, 240, 255, 0.1);">
                    <div class="product-badge" style="position: static; margin-bottom: 1rem; display: inline-block;">Recomendado</div>
                    <h3><i class="fas fa-briefcase highlight"></i> PROFESIONAL</h3>
                    <ul style="list-style: none; padding: 0; margin-top: 1rem;">
                        <li style="margin-bottom: 0.5rem;"><i class="fas fa-check text-xs highlight"></i> Todo lo del Plan Básico</li>
                        <li style="margin-bottom: 0.5rem;"><i class="fas fa-check text-xs highlight"></i> 1 visita mensual presencial (2 el primer mes)</li>
                        <li style="margin-bottom: 0.5rem;"><i class="fas fa-check text-xs highlight"></i> +1 Hora/Mes de asistencia extra</li>
                        <li style="margin-bottom: 0.5rem;"><i class="fas fa-check text-xs highlight"></i> Mantenimiento físico general cada 3 meses</li>
                        <li style="margin-bottom: 0.5rem;"><i class="fas fa-check text-xs highlight"></i> Informe mensual detallado</li>
                    </ul>
                    <a href="contacto.html" class="btn btn-primary" style="margin-top: 1rem; width: 100%; text-align: center;">Contratar Profesional</a>
                </div>
                <div class="service-card" style="text-align: left;">
                    <h3><i class="fas fa-gem highlight"></i> PREMIUM</h3>
                    <ul style="list-style: none; padding: 0; margin-top: 1rem;">
                        <li style="margin-bottom: 0.5rem;"><i class="fas fa-check text-xs highlight"></i> Todo lo del Plan Profesional</li>
                        <li style="margin-bottom: 0.5rem;"><i class="fas fa-check text-xs highlight"></i> Asistencia técnica presencial 1 Hora/Mes</li>
                        <li style="margin-bottom: 0.5rem;"><i class="fas fa-check text-xs highlight"></i> Backup semanal por cada equipo en servidor externo</li>
                        <li style="margin-bottom: 0.5rem;"><i class="fas fa-check text-xs highlight"></i> Horas ilimitadas de asistencia</li>
                        <li style="margin-bottom: 0.5rem;"><i class="fas fa-check text-xs highlight"></i> Equipo de reposición inmediata de urgencia</li>
                    </ul>
                    <a href="contacto.html" class="btn btn-outline" style="margin-top: 1rem; width: 100%; text-align: center;">Contratar Premium</a>
                </div>
            </div>
        </div>
    </section>
"""
create_page("planes-mantenimiento.html", "Mantenimiento", mantenimiento_content)

# 2. TARIFAS
tarifas_content = """
    <div class="breadcrumbs">
        <div class="container">
            <a href="index.html">Inicio</a> &gt; <span>Tarifas Móviles y Fibra</span>
        </div>
    </div>
    <section class="shop-hero">
        <div class="shop-hero-overlay"></div>
        <div class="container shop-hero-content">
            <h1>Nuestras <span class="highlight">Tarifas</span></h1>
            <p>Conecta al máximo con la mejor Fibra y Móvil de INVIMAX.</p>
        </div>
    </section>
    <section class="services section-padding">
        <div class="container">
            <h2 style="text-align: center; margin-bottom: 2rem;">Tarifas Móviles</h2>
            <div class="services-grid" style="grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); margin-bottom: 4rem;">
                <div class="service-card" style="text-align: center;">
                    <h3>Tarifa Móvil Básico</h3>
                    <div style="font-size: 2.5rem; font-weight: 800; color: var(--electric-blue); margin: 1rem 0;">9,90 €<span style="font-size:1rem; color:var(--text-light); font-weight:400;">/mes</span></div>
                    <p>Ideal para estar conectado sin complicaciones.</p>
                    <a href="contacto.html" class="btn btn-outline mt-3">Me Interesa</a>
                </div>
                <div class="service-card" style="text-align: center; border: 1px solid var(--electric-blue);">
                    <div class="product-badge" style="position: static; margin-bottom: 1rem; display: inline-block;">Compartida</div>
                    <h3>Tarifa Móvil Compartida</h3>
                    <div style="font-size: 2.5rem; font-weight: 800; color: var(--electric-blue); margin: 1rem 0;">19,80 €<span style="font-size:1rem; color:var(--text-light); font-weight:400;">/mes</span></div>
                    <p>Datos y llamadas para toda la familia con 2 líneas.</p>
                    <a href="contacto.html" class="btn btn-primary mt-3">Me Interesa</a>
                </div>
                <div class="service-card" style="text-align: center;">
                    <h3>Tarifa Móvil MAX</h3>
                    <div style="font-size: 2.5rem; font-weight: 800; color: var(--electric-blue); margin: 1rem 0;">27,90 €<span style="font-size:1rem; color:var(--text-light); font-weight:400;">/mes</span></div>
                    <p>Internet ilimitado y llamadas internacionales.</p>
                    <a href="contacto.html" class="btn btn-outline mt-3">Me Interesa</a>
                </div>
            </div>

            <h2 style="text-align: center; margin-bottom: 2rem;">Packs de Fibra Óptica</h2>
            <div class="services-grid" style="grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));">
                <div class="service-card" style="text-align: center;">
                    <h3>Pack Fibra MAX</h3>
                    <div style="font-size: 2.5rem; font-weight: 800; color: var(--electric-blue); margin: 1rem 0;">18,90 €<span style="font-size:1rem; color:var(--text-light); font-weight:400;">/mes</span></div>
                    <p>300Mb Simétricos Alta Velocidad.</p>
                    <a href="contacto.html" class="btn btn-outline mt-3">Me Interesa</a>
                </div>
                <div class="service-card" style="text-align: center;">
                    <h3>Pack Fibra MAX 2 & 3</h3>
                    <div style="font-size: 2.5rem; font-weight: 800; color: var(--electric-blue); margin: 1rem 0;">19,90 €<span style="font-size:1rem; color:var(--text-light); font-weight:400;">/mes</span></div>
                    <p>600Mb Simétricos + Fijo Incluido.</p>
                    <a href="contacto.html" class="btn btn-outline mt-3">Me Interesa</a>
                </div>
                <div class="service-card" style="text-align: center;">
                    <div class="product-badge" style="position: static; margin-bottom: 1rem; display: inline-block;">Más Popular</div>
                    <h3>Pack Fibra Hindi</h3>
                    <div style="font-size: 2.5rem; font-weight: 800; color: var(--electric-blue); margin: 1rem 0;">29,90 €<span style="font-size:1rem; color:var(--text-light); font-weight:400;">/mes</span></div>
                    <p>1000Mb Simétricos + Línea Móvil MAX.</p>
                    <a href="contacto.html" class="btn btn-primary mt-3">Me Interesa</a>
                </div>
                 <div class="service-card" style="text-align: center;">
                    <h3>Pack Fibra MAX 4</h3>
                    <div style="font-size: 2.5rem; font-weight: 800; color: var(--electric-blue); margin: 1rem 0;">29,90 €<span style="font-size:1rem; color:var(--text-light); font-weight:400;">/mes</span></div>
                    <p>1000Mb Simétricos + TV + Fijo.</p>
                    <a href="contacto.html" class="btn btn-outline mt-3">Me Interesa</a>
                </div>
            </div>
        </div>
    </section>
"""
create_page("tarifas.html", "Tarifas", tarifas_content)

# 3. COLABORADORES
colaboradores_content = """
    <div class="breadcrumbs">
        <div class="container">
            <a href="index.html">Inicio</a> &gt; <span>Colaboradores</span>
        </div>
    </div>
    <section class="shop-hero" style="padding: 4rem 0;">
        <div class="shop-hero-overlay"></div>
        <div class="container shop-hero-content">
            <h1>Acceso <span class="highlight">Colaboradores</span></h1>
            <p>Panel exclusivo para profesionales y técnicos asociados.</p>
        </div>
    </section>
    <section class="section-padding">
        <div class="container" style="max-width: 500px;">
            <div style="background: var(--dark-blue-light); padding: 2.5rem; border-radius: 12px; box-shadow: 0 10px 30px rgba(0,0,0,0.5);">
                <form>
                    <div class="form-group" style="margin-bottom: 1.5rem;">
                        <label style="display: block; margin-bottom: 0.5rem; color: var(--text-light);">Nombre de usuario o correo electrónico</label>
                        <input type="text" class="form-control" style="width: 100%; padding: 0.8rem; border-radius: 5px; border: 1px solid var(--text-light); background: transparent; color: white;" required>
                    </div>
                    <div class="form-group" style="margin-bottom: 1.5rem;">
                        <label style="display: block; margin-bottom: 0.5rem; color: var(--text-light);">Contraseña</label>
                        <input type="password" class="form-control" style="width: 100%; padding: 0.8rem; border-radius: 5px; border: 1px solid var(--text-light); background: transparent; color: white;" required>
                    </div>
                    <div class="form-group" style="margin-bottom: 1.5rem; display: flex; align-items: center; gap: 10px;">
                        <input type="checkbox" id="remember" style="accent-color: var(--electric-blue);">
                        <label for="remember" style="color: var(--text-light);">Recuérdame</label>
                    </div>
                    <button type="submit" class="btn btn-primary" style="width: 100%;">Acceder</button>
                    <p style="text-align: center; margin-top: 1.5rem; font-size: 0.9rem;">
                        ¿Olvidaste tu contraseña? <a href="#" style="color: var(--electric-blue);">Recuperar acceso</a>
                    </p>
                </form>
            </div>
        </div>
    </section>
"""
create_page("colaboradores.html", "Colaboradores", colaboradores_content)

# 4. CONTACTO
contacto_content = """
    <div class="breadcrumbs">
        <div class="container">
            <a href="index.html">Inicio</a> &gt; <span>Contacto</span>
        </div>
    </div>
    <section class="shop-hero">
        <div class="shop-hero-overlay"></div>
        <div class="container shop-hero-content">
            <h1>Visítanos o <span class="highlight">llámanos</span></h1>
            <p>Estamos en el centro de Bollullos de la Mitación para ayudarte.</p>
        </div>
    </section>
    <section id="contacto" class="contact">
        <div class="container contact-container">
            <div class="contact-info">
                <h2>¿Tienes una <span class="highlight">urgencia</span>?</h2>
                <p>Ven a vernos sin cita previa o contacta por teléfono o WhatsApp al instante.</p>
                <div class="info-list">
                    <div class="info-item">
                        <i class="fas fa-map-marker-alt"></i>
                        <div>
                            <h4>Dirección</h4>
                            <p>C. Larga, 41, local,<br>41110 Bollullos de la Mitación, Sevilla</p>
                        </div>
                    </div>
                    <div class="info-item">
                        <i class="fas fa-phone-alt"></i>
                        <div>
                            <h4>Teléfono</h4>
                            <p><a href="tel:+34610222873" class="highlight-link">610 22 28 73</a></p>
                        </div>
                    </div>
                    <div class="info-item">
                        <i class="fas fa-clock"></i>
                        <div>
                            <h4>Horario</h4>
                            <p>Lunes a Viernes</p>
                            <p style="color:#666; font-size:0.95rem;">Tardes: 17:00 a 20:30 (Sujeto a cambios)</p>
                            <div id="store-status" class="store-status mt-2">
                                <span class="status-dot"></span>
                                <span id="status-text">Cerrado · Apertura: 17:00</span>
                            </div>
                        </div>
                    </div>
                </div>
                <div style="margin-top: 30px;">
                    <a href="https://goo.gl/maps/placeholder" target="_blank" class="btn btn-primary"><i class="fas fa-directions"></i> Cómo llegar en Google Maps</a>
                </div>
            </div>

            <div class="contact-map">
                <!-- Google Maps Iframe para C. Larga 41 Bollullos -->
                <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d1585.3976373722976!2d-6.14138122394511!3d37.33989180738379!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0xd12130ff539d09f%3A0x6b1db9ec4e3c5001!2sC.%20Larga%2C%2041%2C%2041110%20Bollullos%20de%20la%20Mitaci%C3%B3n%2C%20Sevilla!5e0!3m2!1ses!2ses!4v1700000000000!5m2!1ses!2ses" width="100%" height="100%" style="border:0; min-height: 400px;" allowfullscreen="" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
            </div>
        </div>
    </section>
"""
create_page("contacto.html", "Contacto", contacto_content)

def update_global_links(filepath):
    with codecs.open(filepath, "r", "utf-8") as f:
        content = f.read()
    
    # Update navigation links
    content = content.replace('href="#empresas"', 'href="planes-mantenimiento.html"')
    content = content.replace('href="#telefonia"', 'href="tarifas.html"')
    content = content.replace('href="index.html#empresas"', 'href="planes-mantenimiento.html"')
    content = content.replace('href="index.html#telefonia"', 'href="tarifas.html"')

    # Fix footer and header contacto
    if 'index.html' not in filepath:
        content = content.replace('href="index.html#contacto"', 'href="contacto.html"')
        content = content.replace('href="#contacto"', 'href="contacto.html"')
        content = content.replace('href="index.html#colaboradores"', 'href="colaboradores.html"')
        content = content.replace('href="#colaboradores"', 'href="colaboradores.html"')
    else:
        # For index, we only want to change the navbar links, the section might be needed, 
        # but the requested URLs imply they are separate pages now. We'll change the navbar and footer.
        content = content.replace('<a href="#contacto">Contacto</a>', '<a href="contacto.html">Contacto</a>')
        content = content.replace('<a href="#colaboradores">Colaboradores</a>', '<a href="colaboradores.html">Colaboradores</a>')
        
    with codecs.open(filepath, "w", "utf-8") as f:
        f.write(content)

update_global_links("C:/Users/Felix/Desktop/antigravity/imvimax/index.html")
update_global_links("C:/Users/Felix/Desktop/antigravity/imvimax/tienda.html")

print("Created 4 new pages and updated global links successfully.")

import sqlite3

DATABASE_URL = "database.db"


def get_db_connection():
    conn = sqlite3.connect(DATABASE_URL)
    conn.row_factory = sqlite3.Row 
    return conn


def init_db():
    conn = get_db_connection()
    try:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS registros (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titular_noticia TEXT NOT NULL,
                cuerpo_texto TEXT NOT NULL,
                fecha_publicacion TEXT NOT NULL,
                fuente TEXT NOT NULL,
                sentimiento TEXT NOT NULL,
                fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        print("tabla 'registros' creada exitosamente")
    except Exception as e:
        print(f"error creando tabla: {e}")
    finally:
        conn.close()


def insert_datos_prueba():
    datos_prueba = [
        {
            'titular_noticia': 'Aumentan exportaciones de cafe desde Boyaca',
            'cuerpo_texto': 'Productores de cafe especial logran acuerdos'
                            'comerciales con mercados europeos.',
            'fecha_publicacion': '15/09/24',
            'fuente': 'agrohoy.com',
            'sentimiento': 'Positivo'
        },
        {
            'titular_noticia': 'Crisis por sequia afecta cultivos de'
            'caña en el Valle del Cauca',
            'cuerpo_texto': 'Agricultores reportan perdidas del 40% por'
            'falta de lluvias en las ultimas semanas.',
            'fecha_publicacion': '01/10/24',
            'fuente': 'elcampesino.co',
            'sentimiento': 'Negativo'
        },
        {
            'titular_noticia': 'Nuevas inversiones en agroindustria'
            ' sostenible en Colombia',
            'cuerpo_texto': 'Gobierno anuncia incentivos para la agroindustria'
            ' con enfoque verde y sostenible.',
            'fecha_publicacion': '10/11/24',
            'fuente': 'noticiasrurales.com',
            'sentimiento': 'Positivo'
        },
        {
            'titular_noticia': 'Denuncian uso excesivo de agroquimicos'
            ' en cultivos de tomate',
            'cuerpo_texto': 'Organizaciones ambientales exigen mayor'
            ' control sobre pesticidas en zonas rurales.',
            'fecha_publicacion': '30/08/24',
            'fuente': 'agriculturaverde.org',
            'sentimiento': 'Negativo'
        },
        {
            'titular_noticia': 'Lanzan plataforma digital para'
            ' comercializar productos del campo',
            'cuerpo_texto': 'Nueva app permite a agricultores vender '
            'directamente a consumidores en todo el pais.',
            'fecha_publicacion': '20/10/24',
            'fuente': 'elcampesino.co',
            'sentimiento': 'Positivo'
        }
    ]
    
    conn = get_db_connection()
    try:
        for dato in datos_prueba:
            conn.execute('''
                INSERT INTO registros (titular_noticia, cuerpo_texto,
                          fecha_publicacion, fuente, sentimiento)
                VALUES (?, ?, ?, ?, ?)
            ''', (dato['titular_noticia'], dato['cuerpo_texto'],
                  dato['fecha_publicacion'], 
                  dato['fuente'], dato['sentimiento']))
        
        conn.commit()
        print("5 registros de prueba insertados exitosamente")
    except Exception as e:
        print(f"Error insertando datos de prueba: {e}")
    finally:
        conn.close()
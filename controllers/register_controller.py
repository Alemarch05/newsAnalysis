from database.database import get_db_connection


def obtener_todos_los_registros():
    conn = get_db_connection()
    try:
        cursor = conn.execute('''
            SELECT id, titular_noticia, cuerpo_texto, fecha_publicacion,
                               fuente, sentimiento
            FROM registros 
            ORDER BY fecha_creacion DESC
        ''')
        registros = cursor.fetchall()
        
        # Convertir a lista de diccionarios
        resultado = []
        for registro in registros:
            resultado.append({
                'id': registro['id'],
                'titular_noticia': registro['titular_noticia'],
                'cuerpo_texto': registro['cuerpo_texto'],
                'fecha_publicacion': registro['fecha_publicacion'],
                'fuente': registro['fuente'],
                'sentimiento': registro['sentimiento']
            })
        
        return resultado
    except Exception as e:
        print(f"Error obteniendo registros: {e}")
        return []
    finally:
        conn.close()


def obtener_registro_por_id(registro_id: int):
    """Obtiene un registro específico por ID"""
    conn = get_db_connection()
    try:
        cursor = conn.execute('''
            SELECT id, titular_noticia, cuerpo_texto, fecha_publicacion,
                               fuente, sentimiento
            FROM registros 
            WHERE id = ?
        ''', (registro_id,))
        
        registro = cursor.fetchone()
        if registro:
            return {
                'id': registro['id'],
                'titular_noticia': registro['titular_noticia'],
                'cuerpo_texto': registro['cuerpo_texto'],
                'fecha_publicacion': registro['fecha_publicacion'],
                'fuente': registro['fuente'],
                'sentimiento': registro['sentimiento']
            }
        return None
    except Exception as e:
        print(f"Error obteniendo registro: {e}")
        return None
    finally:
        conn.close()
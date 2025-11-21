from fastapi import APIRouter, HTTPException
from controllers import register_controller
from models.register import Register

router = APIRouter()


@router.get("/registros", response_model=list[Register])
async def obtener_registros():
    try:
        registros = register_controller.obtener_todos_los_registros()
        return registros
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error servidor:{str(e)}")


@router.get("/registros/{registro_id}", response_model=Register)
async def obtener_registro(registro_id: int):
    try:
        registro = register_controller.obtener_registro_por_id(registro_id)
        if registro is None:
            raise HTTPException(status_code=404, detail="no encontrado")
        return registro
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno "
                            f"del servidor: {str(e)}")
## NOTAS IMPORTANTES

Crear un `entorno virtual`

```powershell
    python -m venv .venv
```

Activar un `entorno virtual`
```powershell
    .\.venv\Scripts\Activate.ps1
```

# Diferencia entre cargas

- **FULL:** El archivo contiene el estado completo que debe reemplazar a las tablas; podemos vaciar y volver a insertar.
- **APPEND:** Se reciben registros adicionales; no se borran los existentes, pero se debe definir que hacer con duplicados si llega de nuevo el mismo archivo.
- **INCREMENTAL:** Tambien considera modificaciones de ventas existentes
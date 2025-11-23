# Cual es el sentido de practicar?
Quiero seguir un ruta de microservicios, y en teoria deberia empezar con docker, pero para que valga la pena voy avanzando en mis conocimientos de python y ententiendo como de verdad se hace una api real.

# REST API Flask
# ¿Que haremos? Una API de practica.
La intencion es aplicar los 12 recomendaciones que encontramos en internet de como hacer un API. <br>
Esta sera una simple TODO-APP,

- CREATE
- READ
- UPDATE
- DELETE

Este proyecto lo hare en FLASK, no debere de tardarme mas de 1 hora en configurar el proyecto junto con el ORM de SQLAchemy


# TODO
- [x] Reorganizar el proyecto para que tenga un mejor esctructura. 
- [x] Generar la aplicacion inicila del proyecto. 
- [x] Obtener informacion desde una ruta. 
- [x] Crear una conexion con una BD, con ayuda de SQLAlchemy. 
- [x] Crear las validaciones para que el recibamos un json ya definido para cada metodo.
- Generar todo un CRUD, con el modelo User.
  - [x] Create
  - [x] Read
  - [x] Update
  - [x] Delete


# Notas
- Si vamos a crear un objecto global, debemos considerar que no debe verse modificado en cado peticion.
- Consistencia y convenciones para respuestas HTTP
    - Consistencia: que todas las respuestas tengan el mismo formato.
    - Claridad: saber si la operación fue exitosa o falló.
    - Debuggabilidad: en caso de error, saber qué ocurrió.
    - Extensibilidad: permitir agregar metadatos más adelante sin romper a los clientes.

## Ejemplo
``` JSON
// Success
{
  "status": "success",
  "message": "Usuario creado correctamente",
  "data": { ... }
}

// Falied
{
  "status": "error",
  "message": "El usuario no existe",
  "errors": [ ... ]   // opcional
}

```

# Cosas interesantes para aprender.
- Decoradores

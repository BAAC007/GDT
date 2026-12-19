Como primer paso para esté proyectos he creado la carpeta GDT para contener el código del proyecto.

Luego he creado los archivos: database.py - main.py - models.py - scheamas.py . He agregado al principio de cada archivo un comentario que dice que hara cada uno.

Como segundo paso creo el entorno virtual y instalos las librerias restantes como lo son: fastapi, uvicorn, sqlalchemy y pydantic.

Nuestro tercer paso es configurar el archivo database.py que se encargara de configurar el motor que hablara con SQLite y crea una sesión para hacer consultas.

Como cuarto paso creamos los modelos.py que definen como sera la tabla en la base de datos usando clases de Python (ORM).

Continuando con el quinto paso escribiremos el código de schemas que será la validacion de esquemas que se asegurará de que si alguien te manda un dato erroneo por la API (ej. un número en vez de texto), el sistema rechace antes de que toque la base de datos.

Con el sexto paso crearemos los Endpoints que definiran las rutas como: POST para crear, GET para listar. El Depends(get_db) inyecta la conexión a la base de datos en cada petición.

Como septimo paso implementamos los endpoints PUT y DELETE para cerrar el CRUD completo así agregando las acciones de actualizar y eliminar el contenido de las tablas.

Para finalizar con el octavo paso creamos el archivo requirements.txt. Este archivo sirve para listar todas las librerias o dependencias que necesita nuestro proyecto para funcionar.

Y como dato extra la base de datos SQLite (tareas.db) no se incluye en el repositorio por buenas prácticas. Se genera automáticamente al ejecutar el servidor por primera vez gracias al comando Base.metadata.create_all() en el archivo main.py.
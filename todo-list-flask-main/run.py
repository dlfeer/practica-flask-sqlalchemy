
from todor import create_app
import os

app = create_app()

# Esto solo se ejecuta si lo lanzas manualmente en tu PC
if __name__ == '__main__':
    # En local usas debug; en producción PythonAnywhere ignora este bloque
    app.run(
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 5000)),
        debug=os.getenv('FLASK_DEBUG', 'False') == 'True'
    )
"""Script para cargar datos de medicamentos a Qdrant.

Este script prepara el corpus de medicamentos desde DrugData.csv
y lo carga a Qdrant Cloud para búsqueda semántica.

Uso:
    python scripts/prepare_qdrant.py
"""

from __future__ import annotations

from pathlib import Path
import sys

# Agregar app al path para importar módulos
BACKEND_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_ROOT))

from app.rag.rag_modulo3 import prepare_corpus, load_environment

def main() -> None:
    """Ejecuta la preparación del corpus."""
    print("🚀 Iniciando carga de datos a Qdrant...")
    print()

    try:
        # Cargar variables de entorno
        load_environment()
        print("✅ Variables de entorno cargadas")

        # Preparar corpus
        prepare_corpus()

        print()
        print("✅ ¡Datos cargados exitosamente!")
        print("   Puedes verificar en Qdrant Cloud que la colección 'csv_vademecum' existe")

    except FileNotFoundError as e:
        print(f"❌ Error: Archivo no encontrado")
        print(f"   {e}")
        print()
        print("   Asegúrate de que DrugData.csv está en backend/data/")
        sys.exit(1)

    except RuntimeError as e:
        print(f"❌ Error de configuración")
        print(f"   {e}")
        print()
        print("   Configura las variables de entorno en backend/.env:")
        print("   - OPENAI_API_KEY")
        print("   - QDRANT_URL")
        print("   - QDRANT_API_KEY")
        sys.exit(1)

    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()

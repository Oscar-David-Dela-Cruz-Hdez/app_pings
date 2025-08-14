import sys
print("Usando Python desde:", sys.executable)

try:
    from androguard.misc import AnalyzeAPK # type: ignore
    print("✅ Import exitoso")
except Exception as e:
    print("❌ Error en el import:", str(e))

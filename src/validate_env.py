import sys
import platform

REQUIRED = (3, 10)

def main():
    if sys.version_info < REQUIRED:
        raise RuntimeError("Python 3.10+ required")

    import numpy as np
    import pandas as pd
    import sklearn
    import matplotlib

    print("Python:", sys.version.split()[0])
    print("OS:", platform.platform())
    print("numpy:", np.__version__)
    print("pandas:", pd.__version__)
    print("sklearn:", sklearn.__version__)
    print("matplotlib:", matplotlib.__version__)
    print("Imports OK")

if __name__ == "__main__":
    main()

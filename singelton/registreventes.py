import cls

class RegistreVentes:

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(RegistreVentes, cls).__new__(cls)
            cls._instance._ventes = []
        return cls._instance

    
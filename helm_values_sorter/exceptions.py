class HelmValuesSorterError(Exception):
    pass

class InvalidYamlError(HelmValuesSorterError):
    pass

class InvalidStructureError(HelmValuesSorterError):
    pass

class UnknownKeyWarning(UserWarning):
    pass

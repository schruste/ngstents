from ._pyconslaw import ConservationLaw

# nanobind constructs a ConservationLaw in __new__, which gets the arguments of the
# constructor call. The classes below therefore insert the name of the equation in
# __new__ and in __init__ (which only checks the arguments).


class Burgers(ConservationLaw):
    def __new__(cls, gfu, tentslab, **kwargs):
        return ConservationLaw.__new__(cls, gfu, tentslab, "burgers", **kwargs)

    def __init__(self, gfu, tentslab, **kwargs):
        """
        INPUTS:

        gridfunction : GridFunction
        tentslab     : TentSlab
        outflow      : Optional[Region]
        inflow       : Optional[Region]
        reflect      : Optional[Region]
        """
        ConservationLaw.__init__(self, gfu, tentslab, "burgers", **kwargs)


class Euler(ConservationLaw):
    def __new__(cls, gfu, tentslab, **kwargs):
        return ConservationLaw.__new__(cls, gfu, tentslab, "euler", **kwargs)

    def __init__(self, gfu, tentslab, **kwargs):
        """
        INPUTS:

        gridfunction : GridFunction
        tentslab     : TentSlab
        outflow      : Optional[Region]
        inflow       : Optional[Region]
        reflect      : Optional[Region]
        """
        ConservationLaw.__init__(self, gfu, tentslab, "euler", **kwargs)


class Wave(ConservationLaw):
    def __new__(cls, gfu, tentslab, **kwargs):
        return ConservationLaw.__new__(cls, gfu, tentslab, "wave", **kwargs)

    def __init__(self, gfu, tentslab, **kwargs):
        """
        INPUTS:

        gridfunction : GridFunction
        tentslab     : TentSlab
        outflow      : Optional[Region]
        inflow       : Optional[Region]
        reflect      : Optional[Region]
        transparent  : Optional[Region]
        """
        ConservationLaw.__init__(self, gfu, tentslab, "wave", **kwargs)


class Advection(ConservationLaw):
    def __new__(cls, gfu, tentslab, **kwargs):
        return ConservationLaw.__new__(cls, gfu, tentslab, "advection", **kwargs)

    def __init__(self, gfu, tentslab, **kwargs):
        """
        INPUTS:

        gridfunction : GridFunction
        tentslab     : TentSlab
        outflow      : Optional[Region]
        inflow       : Optional[Region]
        reflect      : Optional[Region]
        transparent  : Optional[Region]
        """
        ConservationLaw.__init__(self, gfu, tentslab, "advection", **kwargs)


class Maxwell(ConservationLaw):
    def __new__(cls, gfu, tentslab, **kwargs):
        return ConservationLaw.__new__(cls, gfu, tentslab, "maxwell", **kwargs)

    def __init__(self, gfu, tentslab, **kwargs):
        """
        INPUTS:

        gridfunction : GridFunction
        tentslab     : TentSlab
        outflow      : Optional[Region]
        inflow       : Optional[Region]
        reflect      : Optional[Region]
        """
        ConservationLaw.__init__(self, gfu, tentslab, "maxwell", **kwargs)

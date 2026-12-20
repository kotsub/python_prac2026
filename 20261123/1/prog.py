def objcount(vedro):
    vedro.counter = 0

    def obmotka(staroe, skolko):
        def shurshanie(ya, *vagon, **telezhka):
            vedro.counter += skolko
            return staroe(ya, *vagon, **telezhka)
        return shurshanie

    vedro.__init__ = obmotka(vedro.__init__, 1)

    nichego = lambda ya: None
    vedro.__del__ = obmotka(getattr(vedro, "__del__", nichego), -1)

    return vedro





import sys
exec(sys.stdin.read())

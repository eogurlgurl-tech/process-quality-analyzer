from analyzer.spec_manager import SpecManager

spec = {

    "T3":{"LSL":None,"USL":2.5},

    "T4":{"LSL":None,"USL":2.0},

    "A0":{"LSL":0.0,"USL":0.25}

}

m = SpecManager()

m.load_from_txt(spec)

print(m.get_spec())

m.update_spec("T3",usl=2.3)

print(m.get("T3"))

m.restore()

print(m.get("T3"))
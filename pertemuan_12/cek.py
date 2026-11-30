from rdflib import Graph, RDF

for nama in ["../pertemuan-09/kampus_usu_v2.ttl", "../pertemuan-11/dosen_schema.ttl"]:
    g = Graph().parse(nama, format="turtle")
    print("==", nama)
    print("Prefix:")
    for p, n in g.namespaces():
        if p in ("ex", ""):
            print("  ", repr(p), "=", n)
    print("Kelas yang dipakai:", sorted({str(o) for o in g.objects(None, RDF.type)}))
    print("Properti yang dipakai:", sorted({str(p) for p in g.predicates()}))
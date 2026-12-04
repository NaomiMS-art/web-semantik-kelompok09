# Langkah 3 Pertemuan 12 - reasoner RDFS (owlrl) pada graf kampus,
# graf asserted dan graf inferred disimpan terpisah.
from pathlib import Path
from rdflib import Graph, Namespace, URIRef, RDF, RDFS
from owlrl import DeductiveClosure, RDFS_Semantics

BASE = "https://contoh.github.io/web-semantik/251402001/kampus#"
SUMBER = Path("../pertemuan-09/kampus_usu_v2.ttl")   # graf asserted dari Pertemuan 9
EX = Namespace(BASE)
FOAF = Namespace("http://xmlns.com/foaf/0.1/")

# 1. Graf asserted: data Anda + skema kecil
asserted = Graph().parse(SUMBER, format="turtle")
asserted.update(f"""
PREFIX ex: <{BASE}>
PREFIX foaf: <http://xmlns.com/foaf/0.1/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
INSERT DATA {{
  ex:Lecturer rdfs:subClassOf ex:Pegawai .
  ex:Pegawai rdfs:subClassOf foaf:Person .
  ex:mengajar rdfs:domain ex:Lecturer ;
              rdfs:range  ex:MataKuliah .
}}""")
print("Sumber:", SUMBER, "| asserted:", len(asserted))

# 2. Closure dihitung pada salinan, inferred = selisihnya
closure = Graph() + asserted
DeductiveClosure(RDFS_Semantics).expand(closure)
inferred = closure - asserted

# 3. Simpan hanya turunan yang bermakna
TRIVIAL = {RDFS.Resource, RDF.Property}
bermakna = Graph()
bermakna.bind("ex", EX)
bermakna.bind("foaf", FOAF)
for s, p, o in inferred:
    if str(s).startswith(BASE) and o not in TRIVIAL and s != o:
        bermakna.add((s, p, o))
print("Closure:", len(closure), "| inferred:", len(inferred),
      "| bermakna:", len(bermakna))

asserted.serialize("kampus_usu_v5.ttl", format="turtle")        # sumber kebenaran
bermakna.serialize("kampus_usu_inferred.ttl", format="turtle")  # boleh dibuang

# Rincian turunan bermakna per aturan RDFS yang menghasilkannya
def aturan(s, p, o):
    if p == RDFS.subClassOf:
        return "rdfs11"
    if (s, EX.mengajar, None) in asserted and o == EX.Lecturer:
        return "rdfs2"                                   # domain ex:mengajar
    if (None, EX.mengajar, s) in asserted and o == EX.MataKuliah:
        return "rdfs3"                                   # range ex:mengajar
    return "rdfs9"                                       # naik hierarki kelas

print("Rincian turunan bermakna:")
for s, p, o in sorted(bermakna):
    print(f"  {aturan(s, p, o):6} {bermakna.namespace_manager.normalizeUri(s)}"
          f" {bermakna.namespace_manager.normalizeUri(p)}"
          f" {bermakna.namespace_manager.normalizeUri(o)}")

# 4. Bandingkan dengan hasil materialisasi Pertemuan 11
V4 = Path("../pertemuan-11/kampus_usu_v4.ttl")
if V4.exists():
    v4 = Graph().parse(V4, format="turtle")
    # v4 dibuat dengan prefix ex: NIM lain. Bila IRI-nya beda, semua triple
    # v4 terlihat "baru". Samakan dulu ke BASE agar yang dibandingkan isinya.
    ns_v4 = str(dict(v4.namespaces()).get("ex", BASE))
    if ns_v4 != BASE:
        print("Catatan: IRI ex: di v4 =", ns_v4, "-> disamakan ke BASE")
        ganti = lambda x: URIRef(BASE + str(x)[len(ns_v4):]) \
            if isinstance(x, URIRef) and str(x).startswith(ns_v4) else x
        v4_asli, v4 = v4, Graph()
        for s, p, o in v4_asli:
            v4.add((ganti(s), ganti(p), ganti(o)))
    tercampur = [t for t in v4 if t not in asserted]
    print("Triple di v4 yang tidak ada di asserted:", len(tercampur))
    print("  ...yang juga ditemukan reasoner:",
          sum(t in bermakna for t in tercampur), "dari", len(tercampur))
    print("Turunan reasoner yang tidak ada di v4:",
          len([t for t in bermakna if t not in v4]))
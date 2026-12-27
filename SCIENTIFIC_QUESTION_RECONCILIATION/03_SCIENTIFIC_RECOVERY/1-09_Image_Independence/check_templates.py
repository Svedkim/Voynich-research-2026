"""Retrospective field checks only. No model runs, image inspection or archive integrity replay."""
import csv
from collections import defaultdict
from io import StringIO
import json
import sys
from xml.etree import ElementTree as ET
from zipfile import ZipFile

if not __debug__ or len(sys.argv) != 3:
    raise SystemExit("python3 check_templates.py earlydata.zip replay.zip")


def table(data):
    return list(csv.DictReader(StringIO(data.decode("utf-8-sig"))))


with ZipFile(sys.argv[1]) as z:
    names = json.loads(z.read("provenance/official_notebook_folio_selection.json"))["selected_folio_sides"]
    assert names == [f"f{i}{s}" for i in range(1,22) if i != 12 for s in "rv"]
    notebook = json.loads(z.read("VoynichDuctus/notebooks/VoynichDuctus_Official_Learnable_Typewriter_Colab.ipynb"))
    code = ["".join(t["source"]) for t in notebook["cells"]]
    assert all(k in code[2] for k in ["MAX_FOLIOS = 40", "line_count % 10", "'label': ''"])
    assert all(k in code[3] for k in ["n: 32", "num_epochs: 600", "supervised: False", "every: 0"])
    records = json.loads(z.read("comparison/f57v3_corpus_records.json"))["records"]
    it, = [r["raw_ivtff_record"].split()[-1].split("<->") for r in records if r["source_file"] == "IT2a-n.txt"]
    roster = table(z.read("comparison/f57v3_all_69_takahashi_positions.csv"))
    xml = ET.fromstring(z.read("VoynichDuctus/data/raw/annotations/voynichese/f57v.xml"))
    labels = [w.text for w in xml.findall("word")]
assert len(it)==69 and it.count("?")==15
assert [r["takahashi_literal"] for r in roster]==it
assert [t for t in it if t!="?"]==labels[52:106]
assert [int(r["xml_index_0based"]) for r in roster if r["xml_index_0based"]]==list(range(52,106))
for j,k in zip([9,26,43,60],[60,73,86,99]):
    assert int(roster[j-1]["xml_index_0based"])==k and labels[k]==it[j-1]
    assert it[j]=="?" and not roster[j]["xml_index_0based"] and labels[k+1]=="t"
print("40 selected sides. 69 IT fields. 54 retained. Unknowns", [i for i,t in enumerate(it,1) if t=="?"])

with ZipFile(sys.argv[2]) as z:
    def work(name):
        return z.read("vdi1_audit/work/"+name)
    views=defaultdict(list)
    for row in table(work("catalog_class_reconciliation.csv")):
        views[row["view"]].append(row)
    stats=json.loads(work("catalog_summary.json"))
    lines=table(work("neural_line_pages.csv"))
    m14=[int(x["stroke_gesteme"]) for x in table(work("catalog_page_class_counts.csv"))
         if x["type_id"]=="M14" and int(x["stroke_gesteme"] or 0)>0]
assert len(m14)==9 and sum(m14)==140
assert sum(int(r["training_zip_strip_filenames"]) for r in lines)==3950
assert sum(int(r["training_zip_strip_filenames"])>0 for r in lines)==216
assert [int(r["training_zip_strip_filenames"]) for r in lines if r["page_id"]=="f57v"]==[2]
for name,expected in [("geometric_quill",(49,171005,5464,82)),("neural_sprites_quill",(55,133059,0,1883)),
                      ("neural_sprites_euler",(55,133059,10492,0))]:
    rows=views[name]
    def total(key):
        return sum(int(r[key]) for r in rows)
    assert all(int(r["page_array_count_minus_catalogue_frequency"])==0 for r in rows)
    assert all(int(r["actual_pages_absent_from_index"])+int(r["index_pages_without_class"])>0 for r in rows)
    assert (len(rows),total("catalogue_frequency"),total("actual_pages_absent_from_index"),
            total("index_pages_without_class"))==expected
    print(name,"actual, listed",total("actual_incident_page_count"),total("stored_page_count"))
assert len(views["geometric_euler"])==63
assert sum(int(r["catalogue_frequency"]) for r in views["geometric_euler"])==9867
w=stats["workbench_source_candidate"]["counts"]["word_gesteme_sequence"]
assert sum(w.values())==sum(int(r["catalogue_frequency"]) for r in views["gesteme"])==5429
assert len(views["gesteme"])==13 and all(w[r["type_id"]]!=int(r["catalogue_frequency"]) for r in views["gesteme"])
print("M14",sum(m14),len(m14),"pages. Workbench frequency matches 0/13.")
